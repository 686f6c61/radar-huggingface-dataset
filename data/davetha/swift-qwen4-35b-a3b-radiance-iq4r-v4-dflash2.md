# davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 es una cuantizacion de 4 bits del modelo Swift-Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) derivado de la familia Qwen4. Lo publica el usuario davetha como contenedor del runtime Radiance, con los expertos enrutados cuantizados en formato IQR-V4 calibrado con GPTQ y un drafter DFlash2 de RadixArk fusionado para decodificacion especulativa. El resultado es un unico archivo (`.rad`) pensado para servir en una sola GPU RDNA4.

La relevancia practica esta en que permite ejecutar un MoE de 35B parametros totales con 200K de contexto en una GPU de consumo profesional como la Radeon AI PRO R9700, con una velocidad media de decodificacion de 271,5 tok/s en un flujo unico segun la model card, y una divergencia KL media de 0,0306 frente a la version bf16 del mismo modelo. Frente al Qwen4-35B-A3B original, el modelo base Swift solo modifica 161 de 1466 tensores (proyecciones de atencion, delta-net y cabeza MTP), manteniendo expertos, routers, embeddings y `lm_head` bit a bit identicos.

Es una pieza de nicho pero muy concreta: cuantizacion agresiva con evaluacion de calidad publicada, soporte especulativo y despliegue documentado mediante Docker sobre ROCm/RDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con proyecciones de atencion, delta-net y cabeza MTP; drafter DFlash2 fusionado para decodificacion especulativa |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun sufijo A3B del nombre) |
| Longitud de contexto | 200K (segun configuracion de servicio `tp1.radiance.yaml`) |
| Tipos de cuantizacion | IQR-V4 4-bit calibrado con GPTQ para expertos enrutados; resto de pesos convertidos con las mismas recetas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`); un unico archivo de 42,8 GB en el repo |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE: 35B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente. El autor indica que el modelo base Swift-Qwen4-35B-A3B difiere del Qwen4-35B-A3B original en 161 de 1466 tensores: 130 proyecciones de atencion y delta-net (cada una con alrededor de 0,1% de cambio relativo) y 31 tensores en la cabeza MTP. Los expertos enrutados, expertos compartidos, routers, tabla n-gram, embeddings y `lm_head` son bit a bit identicos al modelo original; tokenizer y plantilla de chat no cambian.

Esta cuantizacion concreta reutiliza los expertos cuantizados de la build IQ4R-V4 del Qwen4-35B-A3B original y reconvierte los 100 pesos que leen tensores modificados en Swift, con las mismas recetas y calibracion. El drafter DFlash2 sustituye a la cabeza MTP del modelo base y fue entrenado sobre el Qwen4-35B-A3B original. La innovacion tecnica principal es la combinacion de cuantizacion 4-bit con decodificacion especulativa (DFlash2) orientada a GPUs RDNA4 con ROCm.

## Capacidades

- Generacion de texto y prosa tecnica en ingles (verificado en la model card con comprobaciones de prosa).
- Razonamiento aritmetico y matematicas basicas (verificado en la model card).
- Tool calling / function calling (verificado con una comprobacion de llamada a herramienta).
- Contexto largo: la model card reporta una prueba de needle a 73K tokens superada, y la configuracion de servicio declara 200K de contexto.
- Decodificacion especulativa integrada mediante el drafter DFlash2 para acelerar la generacion.
- Capacidad multilingue: no disponible (no se especifican idiomas soportados).
- Modo de razonamiento extendido, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia local en GPU RDNA4: el modelo esta pensado para servirse con Radiance 2.6.0 en una Radeon AI PRO R9700 con un unico archivo `.rad` y una configuracion YAML lista para usar, lo que simplifica el despliegue en entornos ROCm sin pipelines adicionales.
- Asistentes de codigo en produccion: el modelo supera comprobaciones de tool calling y prosa tecnica, y la cuantizacion IQR-V4 se evaluo sobre codigo fuente, preguntas y respuestas de codigo y llamadas a herramientas, por lo que es adecuado para integraciones de autocompletado o generacion asistida de codigo.
- Procesamiento de documentos largos: con 200K de contexto y una prueba de needle a 73K tokens superada, sirve para resumen, extraccion y Q&A sobre repositorios, manuales o expedientes extensos en una sola pasada.
- Agentes con llamadas a herramientas: el soporte de function calling y la decodificacion especulativa reducen la latencia en bucles multi-paso de agentes, donde cada turno requiere una llamada al modelo.
- Evaluacion de cuantizaciones: el repositorio incluye recetas (`qwen4-35b-a3b-iq4r-v4.recipe`, `qwen4-35b-a3b-df2.recipe`) y datos de KL frente a bf16, lo que lo convierte en una referencia reproducible para comparar esquemas de cuantizacion en MoE.
- Investigacion sobre decodificacion especulativa: al fusionar un drafter DFlash2 con un MoE cuantizado y publicar throughput medido (271,5 tok/s en un flujo unico), sirve como caso de estudio para medir el impacto del speculative decoding en modelos MoE de 35B.
- Despliegue en hardware de consumo profesional: el tamano de 42,8 GB y la cuantizacion 4-bit lo hacen viable en una sola GPU de gama profesional con memoria suficiente, evitando configuraciones multi-GPU.

## Benchmarks y rendimiento

La model card publica una evaluacion de calidad de cuantizacion (divergencia KL frente a bf16, menor es mejor), medida con el evaluador KL integrado de Radiance (`kld-record` / `kld-ref`, top-512 + cola) sobre 48 documentos retenidos y 106.780 posiciones puntuadas, cubriendo codigo fuente, Q&A de codigo, tool calling, prosa tecnica y documentos de contexto largo (~24K tokens).

| Build | KL media | Mediana | p99 | p99.9 | Top-1 match | PPL vs bf16 |
|---|---:|---:|---:|---:|---:|---:|
| Swift IQ4R-V4 (vs Swift bf16) | 0,0306 | 0,0075 | 0,308 | 1,28 | 93,6% | +0,29% |
| Stock IQ4R-V4 (vs stock bf16, referencia) | 0,0327 | 0,0077 | 0,323 | 1,49 | 93,5% | +0,33% |

Rendimiento de decodificacion reportado por el autor: 271,5 tok/s de media en decodificacion, flujo unico, en BetterBench quick (40/40 tareas), medido en una Radeon AI PRO R9700 con Radiance 2.6.0.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 42,8 GB en disco; el modelo cabe en una GPU con al menos ese orden de memoria para cargar el contenedor `.rad`, aunque la model card no desglosa el pico de VRAM en ejecucion.
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4), unica GPU verificada segun el autor. No se documentan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el modelo esta orientado a ROCm/RDNA4; no hay informacion sobre ejecucion en GPUs NVIDIA de consumo.
- Opciones de despliegue: runtime Radiance 2.5.0 o superior (probado en 2.6.0) mediante Docker, con configuracion `swift-qwen4-35b-iq4r-df2-tp1.radiance.yaml` (200K de contexto, 4 secuencias). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 271,5 tok/s de media en decodificacion con flujo unico en BetterBench quick (40/40 tareas), medido en Radeon AI PRO R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 | 35B totales / 3B activos | 200K | `.rad` (Radiance) | Apache 2.0 | Cuantizado 4-bit con drafter DFlash2; KL media 0,0306 vs bf16 |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo original; el build stock IQ4R-V4 obtiene KL media 0,0327 vs bf16 |
| Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 (via licence_link del modelo base) | Modelo base sin cuantizar; difiere del stock en 161 de 1466 tensores |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | no disponible | no disponible | no disponible | no disponible | Drafter DFlash2 entrenado sobre el stock, fusionado en este contenedor |

No se dispone de datos detallados de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo esta verificado en una Radeon AI PRO R9700 con Radiance 2.6.0; el soporte en otras GPUs o runtimes no esta documentado.
- La cuantizacion 4-bit introduce divergencia frente a bf16: KL media de 0,0306 y p99.9 de 1,28, con un 93,6% de coincidencia en top-1. Aunque el impacto en perplejidad es pequeno (+0,29%), puede degradar tareas sensibles.
- El drafter DFlash2 fue entrenado sobre el Qwen4-35B-A3B original, no sobre Swift; la model card no detalla como afecta esto a la tasa de aceptacion especulativa.
- El modelo base Swift modifica proyecciones de atencion y delta-net respecto al stock, por lo que no es intercambiable con el stock en evaluaciones ni en comparaciones directas.
- No se especifican idiomas soportados ni datos sobre sesgos; la evaluacion de calidad se limita a ingles tecnico y codigo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el `LICENSE` enlazado del modelo base por si hay condiciones adicionales.
- Riesgo de alucinacion no cuantificado en la model card; las comprobaciones de correctitud son puntuales (aritmetica, prosa, tool call, needle a 73K).
- El repositorio tiene 0 descargas y 12 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build stock de referencia: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
