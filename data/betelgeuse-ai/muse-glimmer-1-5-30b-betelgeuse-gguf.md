# Betelgeuse-AI/Muse-Glimmer-1.5-30B-Betelgeuse-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Betelgeuse-GGUF es un paquete GGUF de produccion del modelo Muse Glimmer 1.5 30B en cuantizacion INT4, publicado por Betelgeuse-AI a partir de los modelos base de meta-models (`Muse-Glimmer-1.5-30B-INT4` y su asistente de decodificacion especulativa). El paquete no es un reempaquetado generico: preserva los codigos INT4 empaquetados originales, las escalas FP16 y los offsets fraccionarios FP16 (`FQ4_G256`, 4.125 bits por peso) sin recuantizacion del modelo objetivo, y anade borradores de decodificacion especulativa validados (familia DFlash-2 y un adaptador LoRA SoloSpec en F16) para el runtime Betelgeuse v0.10.1.

El modelo objetivo tiene 27.854.794.240 parametros segun los metadatos del Hub y el repositorio ocupa 18,3 GB, con un fichero principal de 14.381.453.504 bytes. La propuesta relevante ahora es de ingenieria de inferencia: en carga, Betelgeuse empaqueta las 417 proyecciones lineales no de embedding en formato MT12 (~3,04 bits por peso residentes), mantiene el embedding de tokens mapeado en host y usa BasinKV en INT8 para alcanzar hasta 1.056.768 posiciones de contexto sobre una GPU consumer de 12 GiB.

La licencia es Apache 2.0, con una politica de uso adicional (`USAGE_POLICY.md`) heredada del modelo original. El shard de vision queda excluido: el objetivo es solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante en la informacion disponible) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.056.768 posiciones con BasinKV INT8; 4.096 nativas en modo base; 262.144 en modo `agent` |
| Tipos de cuantizacion | FQ4_G256 (4.125 bpw, codigos INT4 empaquetados + escalas FP16 + offsets FP16); empaquetado residente MT12 (~3,04 bpw); borradores DFlash-2 con capas Q3_K y precision superior; SoloSpec en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` de Meta Muse Glimmer) |
| Formato de pesos | GGUF (principal + 4 borradores en `drafts/`) |
| Tamano del fichero principal | 14.381.453.504 bytes |
| Tamano del repositorio | 18,3 GB |
| Runtime requerido | Betelgeuse v0.10.1 (Linux x86-64, CUDA SM86) |
| Modos de inferencia | `base`, `agent`, `da2`, `solo` |
| Decodificacion especulativa | DFlash-2 (mix, 32223, 43224) y SoloSpec F16 (profundidad 4) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo que si se documenta es la cadena de cuantizacion y el pipeline de inferencia: el objetivo conserva los codigos INT4 empaquetados, las escalas FP16 y los offsets fraccionarios FP16 del modelo `meta-models/Muse-Glimmer-1.5-30B-INT4` con cero recuantizacion, lo que evita la degradacion acumulada tipica de los pipelines de cuantizacion en dos etapas.

Las innovaciones tecnicas destacables son de runtime, no de entrenamiento: empaquetado MT12 de las 417 proyecciones lineales no de embedding (~3,04 bpw residentes), embedding de tokens mapeado en host, verificacion ZipVerify, cache de KV BasinKV en INT8 con capacidad de hasta 1.056.768 posiciones, y decodificacion especulativa con borradores DFlash-2 de distinta precision (Q3_K en capas de borde para modo agente, mayor precision para contextos cortos o de 1M) mas un fallback SoloSpec F16 en un solo pase con profundidad 4. El paquete tambien expone un modo de razonamiento desactivable (`--reasoning off` o `"reasoning_effort": "none"`), que reescribe la directiva de plantilla a `Reasoning strength: 0.`, prellena los prompts sin herramientas con `<|start|>assistant to=user<|message|>` y elimina la regla `to=self` de las gramaticas de herramientas.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo configurable: activado por defecto y desactivable a nivel de generacion mediante `--reasoning off` o `reasoning_effort: none`.
- Uso de herramientas y function calling: el modo `agent` y las gramaticas de herramientas con regla `to=self` indican soporte de llamadas a herramientas y esquemas.
- Flujos agente multi-paso: modo `agent` con contexto de 262.144 posiciones y borrador DFlash-2 recomendado (`mix`).
- Contexto ultralargo: hasta 1.056.768 posiciones en modo `da2` con BasinKV INT8.
- Codigo: el modo `agent` se describe como "daily agentic coding server" y existe una opcion de lookup de n-gramas de codigo (`--glimmer-ngram`) con traza por rondas en stderr.
- Decodificacion especulativa: cuatro borradores alternativos (DFlash-2 mix, 32223, 43224 y SoloSpec F16) seleccionables por modo.
- Capacidades multilingues: no disponible.
- Vision: no soportada (el shard de vision 4 se excluye explicitamente; objetivo solo texto).
- Audio: no disponible.

## Casos de uso

- Servidor de codigo agentico diario: el modo `agent` con contexto de 262.144 posiciones y el borrador `Muse-Glimmer-DFlash-mix.gguf` esta pensado para un servidor local (`bel-server`) que atiende a un unico cliente con temperatura 0. Es adecuado porque el paquete incluye el borrador recomendado y la configuracion de referencia cabe en una RTX 3060 de 12 GiB.
- Analisis de repositorios completos: con el modo `da2` y 1.056.768 posiciones de capacidad en BasinKV INT8, el modelo puede ingerir arboles de codigo y ficheros largos en una sola ventana, algo inviable en modelos de 30B sin cache KV comprimida.
- Asistentes de edicion con function calling: las gramaticas de herramientas y la regla `to=self` permiten integrar el modelo en pipelines que invocan herramientas (busqueda, ejecucion de tests, lectura de ficheros) con salida estructurada.
- Despliegue en estaciones de trabajo con GPU consumer: la referencia es una RTX 3060 de 12 GiB con 16 GiB de RAM; el modelo residente en MT12 (~3,04 bpw) mas KV INT8 deja margen para 4K nativo o 256K en modo agente, lo que lo hace apto para entornos sin GPU de datacenter.
- Generacion de codigo en CI/CD local: el modo `base` sin especulacion ni asignacion de borradores reduce el consumo de memoria y es adecuado para tareas de un solo turno con contexto de 4.096 posiciones, como revisiones de diffs o generacion de tests.
- Evaluacion de decodificacion especulativa: el repositorio incluye cuatro borradores con SHA256 publicado y modos conmutables, lo que permite comparar latencia y calidad entre DFlash-2 y SoloSpec en el mismo hardware.
- Modo sin razonamiento para respuestas de baja latencia: con `--reasoning off` se elimina la generacion de razonamiento en lugar de ocultarla, util en tareas de extraccion o clasificacion donde el coste de los tokens de pensamiento no aporta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento documentado es de memoria: en la referencia RTX 3060 12 GiB (SM86), el modo 4K nativo requiere >= 11.600 MiB libres de GPU y ~4 GiB de RAM libre; el modo 256K INT8 BasinKV (`agent`) requiere ~6 GiB de RAM libre con un pico RSS medido de ~4,68 GiB; el modo `da2` con capacidad de 1.056.768 posiciones requiere ~12,3 GiB de RAM libre (6,92 GiB de KV fijado + 1,83 GiB de pesos fijados + espacio de trabajo).

## Requisitos de hardware

- VRAM estimada: el fichero principal pesa 14,38 GB en disco, pero el empaquetado residente MT12 (~3,04 bpw) reduce la huella; la referencia documentada es una GPU SM86 de 12 GiB con >= 11.600 MiB libres.
- GPU recomendadas: RTX 3060 12 GiB (SM86) como sistema de referencia documentado. No se documentan otras GPU, aunque el requisito de CUDA SM86 sugiere compatibilidad con Ampere y posteriores.
- Cabe en GPU consumer: si, en RTX 3060 12 GiB; no se documenta el comportamiento en GPU de 8 GiB o menos.
- RAM de sistema: ~4 GiB libres para 4K nativo, ~6 GiB para 256K (`agent`), ~12,3 GiB para 1.056.768 posiciones (`da2`). El embedding de tokens se mapea en host.
- Opciones de despliegue: exclusivamente Betelgeuse v0.10.1 (`bel-server`, `bel-cli`) sobre Linux x86-64 con CUDA SM86 y driver NVIDIA 580+. Las builds genericas de llama.cpp sin soporte `FQ4_G256` no pueden cargar el objetivo. No se documenta vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash-2 y SoloSpec esta disenada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. La comparativa se limita a los artefactos de la misma familia presentes en el repositorio:

| Artefacto | Rol | Tamano (bytes) | Precision |
|---|---|---|---|
| `Muse-Glimmer-1.5-30B-FQ4-G256.gguf` | Objetivo | 14.381.453.504 | FQ4_G256 (4.125 bpw) |
| `drafts/Muse-Glimmer-DFlash-mix.gguf` | Borrador recomendado para agente | 1.109.625.280 | DFlash-2 mixto |
| `drafts/Muse-Glimmer-DFlash-32223.gguf` | Borrador Q3_K de capas de borde | 1.190.615.488 | DFlash-2 Q3_K |
| `drafts/Muse-Glimmer-DFlash-43224.gguf` | Borrador de mayor precision | 1.337.020.864 | DFlash-2 |
| `drafts/Muse-Glimmer-SoloSpec-F16.gguf` | Fallback SoloSpec | 235.297.504 | F16 LoRA |

Alternativas de otros autores: no disponible.

## Limitaciones y advertencias

- Dependencia fuerte del runtime: el objetivo solo carga en Betelgeuse con soporte `FQ4_G256`; llama.cpp generico, vLLM, TGI u Ollama no pueden usarlo tal cual.
- Plataforma restringida: Linux x86-64 y CUDA SM86; no se documenta soporte para Windows, macOS, CPU ni GPU SM80/SM89/SM90.
- Objetivo solo texto: el shard de vision 4 esta excluido explicitamente, por lo que no hay capacidades multimodales.
- Idiomas soportados no documentados: no se puede asumir calidad multilingue sin evaluacion previa.
- Licencia Apache 2.0 con `USAGE_POLICY.md` adicional de Meta Muse Glimmer: conviene revisar la politica de uso antes de despliegues comerciales.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni de tasas de alucinacion; el modo sin razonamiento (`--reasoning off`) puede aumentar el riesgo en tareas que requieren verificacion.
- La decodificacion especulativa altera el camino de generacion: los borradores DFlash-2 y SoloSpec deben validarse en la tarea concreta antes de fijarlos en produccion.
- Consumo de RAM de sistema elevado en modo `da2`: ~12,3 GiB libres, lo que puede ser limitante en equipos con 16 GiB totales.
- Repositorio con 0 descargas en el momento de la consulta: ecosistema de usuarios muy reducido, sin evidencia comunitaria de robustez.
- El modo `agent` con 262.144 posiciones usa KV en INT8: la cuantizacion de la cache puede afectar a la precision en contextos muy largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Betelgeuse-AI/Muse-Glimmer-1.5-30B-Betelgeuse-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Adaptador SoloSpec: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF
- Repositorio del runtime Betelgeuse: https://github.com/Betelgeuse-AI/Betelgeuse
