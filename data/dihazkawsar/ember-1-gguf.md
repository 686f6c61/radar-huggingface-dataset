# dihazkawsar/Ember-1-GGUF

## Resumen

Ember 1 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado desde cero por MD Hasnat Ibn Kawsar Dihaz (Dihaz) en Bangladés. Se distribuye bajo licencia MIT y está orientado a generación de texto, razonamiento, tool calling, código y ciberseguridad. La arquitectura declarada por el autor es `MODEL_ARCH.DEEPSEEK41`, que combina un backbone MoE de 462,49 millones de parámetros con componentes propietarios denominados Engram, CSA2, ventana de contexto de 256K extendida mediante YaRN y un módulo MTP (Multi-Token Prediction) llamado DSpark.

El repositorio `dihazkawsar/Ember-1-GGUF` contiene las cuantizaciones oficiales en formato GGUF del modelo base `dihazkawsar/Ember-1`, que van desde BF16 (967,8 MiB) hasta IQ1_S (164,9 MiB), además de una matriz de importancia (`imatrix`) y un `Modelfile` para Ollama. Incluye también un adaptador de borrador especulativo externo (`Ember-1-DSpark-BF16.gguf`, 52 MiB) que permite decodificación especulativa de 5 tokens con `llama.cpp`.

Su relevancia actual radica en que ofrece un modelo compacto (menos de 1 GB en BF16) con ventana de contexto nominal de 256K, soporte declarado de tool calling y decodificación especulativa, todo ello bajo licencia MIT, lo que lo hace desplegable en hardware muy modesto (CPU, portátiles, edge). No obstante, el ecosistema y la documentación pública son escasos, y no se han publicado benchmarks independientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `MODEL_ARCH.DEEPSEEK41` (MoE + Engram + CSA2 + YaRN 256K + DSpark MTP) |
| Parámetros totales | 504.075.292 (462,49M MoE declarados en model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | 256K (nominal, vía YaRN); ejemplos de ejecución con `-c 32768` |
| Tipos de cuantización | BF16, Q8_0, Q6_K, MXFP4_MOE, Q4_K_M, Q3_K_M, Q2_K, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de cuantizaciones); BF16 safetensors en el repo base |
| Tamaño del repo | 7,6 GB |
| Adaptador especulativo | `Ember-1-DSpark-BF16.gguf` (52 MiB, `MODEL_ARCH.DFLASH`) |

## Arquitectura y entrenamiento

La arquitectura declarada es una variante MoE etiquetada como `MODEL_ARCH.DEEPSEEK41`, con 462,49 millones de parámetros en el bloque MoE y un total de 504 millones según los safetensors del repo base. Incorpora varios componentes propietarios: Engram (presumiblemente un mecanismo de memoria o embedding asociativo), CSA2 (un tipo de atención, cuya definición exacta no está documentada públicamente), extensión de contexto a 256K mediante YaRN y un módulo MTP (Multi-Token Prediction) denominado DSpark que actúa como borrador especulativo externo de 5 tokens.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similar. La model card no documenta el proceso de entrenamiento más allá de la descripción arquitectónica. La innovación técnica más destacable y verificable es la decodificación especulativa externa mediante DSpark, que se carga como modelo borrador en `llama.cpp` con `--spec-type draft-dspark`.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento (tag declarado `reasoning` en la model card).
- Tool calling / function calling (declarado, con soporte `--jinja` en `llama.cpp`).
- Generación de código (tag `coding`).
- Ciberseguridad (tag `cybersecurity`).
- Generación de SVG y contenido 3D (tags `svg`, `3d`).
- Ventana de contexto larga nominal de 256K tokens vía YaRN.
- Decodificación especulativa de 5 tokens mediante el adaptador DSpark.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- No se declara soporte de visión, audio ni modo thinking explícito más allá del tag `reasoning`.

## Casos de uso

- Asistencia conversacional en local para portátiles y equipos de gama baja: con cuantizaciones Q4_K_M (313,8 MiB) o Q8_0 (517,4 MiB) el modelo cabe en cualquier equipo con 1-2 GB de RAM libre y se ejecuta vía `llama.cpp` u Ollama sin GPU.
- Despliegue en edge y dispositivos embebidos: las variantes IQ1_S (164,9 MiB) e IQ2_XXS (182,6 MiB) permiten ejecutar el modelo en Raspberry Pi o dispositivos con memoria muy limitada, a costa de calidad.
- Prototipado rápido de agentes con tool calling: el soporte `--jinja` en `llama.cpp` y el formato OpenAI-compatible de `llama-server` permiten integrarlo en pipelines de agentes sin infraestructura dedicada.
- Generación de código y snippets en entornos de desarrollo con restricciones de red: al ser MIT y ejecutable offline, encaja en entornos air-gapped donde no se puede llamar a APIs externas.
- Tareas de ciberseguridad asistida (análisis de configuraciones, generación de scripts de reconocimiento): el tag `cybersecurity` sugiere orientación a este dominio, aunque sin benchmarks que lo respalden.
- Generación de gráficos SVG y contenido 3D descriptivo: útil para prototipado de assets vectoriales en herramientas de diseño, dado el tag `svg`/`3d`.
- Experimentación académica con decodificación especulativa: el adaptador DSpark permite estudiar el impacto del MTP externo en latencia sin necesidad de GPUs grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (967,8 MiB); entre 165 MiB y 517 MiB según cuantización.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, iGPU modernas) y en CPU sin GPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), Ollama (vía `hf.co/dihazkawsar/Ember-1-GGUF:Q4_K_M` o `Modelfile` propio), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. El autor no publica métricas de tokens/s. La decodificación especulativa con DSpark está pensada para reducir latencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ember 1 | 504M totales (462,49M MoE) | 256K (YaRN) | MIT | GGUF + HF | Sin benchmarks publicados |
| Qwen2.5-0.5B | 494M | 32K | Apache 2.0 | GGUF, safetensors | Benchmarks públicos, ecosistema maduro |
| SmolLM2-360M | 362M | 8K | Apache 2.0 | GGUF, safetensors | Benchmarks públicos, HuggingFace |
| TinyLlama-1.1B | 1,1B | 2K | Apache 2.0 | GGUF, safetensors | Benchmarks públicos, amplia adopción |

La comparación es aproximada: Ember 1 declara contexto mucho mayor (256K) que sus competidores de tamaño similar, pero carece de benchmarks verificables y de un ecosistema de adopción comparable. Los modelos alternativos cuentan con evaluaciones públicas y soporte comunitario amplio.

## Limitaciones y advertencias

- Ausencia total de benchmarks públicos: no hay datos verificables de MMLU, HumanEval, GSM8K ni similares, lo que impide evaluar su calidad real frente a alternativas.
- Documentación arquitectónica incompleta: Engram, CSA2 y DSpark no están descritos en detalle; la arquitectura `MODEL_ARCH.DEEPSEEK41` no es estándar y su implementación exacta no está publicada.
- Solo inglés: el campo `language` declara únicamente `en`; no hay soporte multilingüe verificado.
- Riesgo de alucinación: al ser un modelo de 500M parámetros, la fiabilidad factual es limitada por capacidad, independientemente del entrenamiento.
- Contexto nominal de 256K: los ejemplos de la model card usan `-c 32768`; no está claro que el modelo mantenga calidad en ventanas muy largas ni que el YaRN esté validado empíricamente.
- Adopción muy baja: 2069 descargas y 1 like en el momento de la ficha; comunidad mínima, sin issues ni discusiones públicas documentadas.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías ni soporte.
- Fecha de creación futura (2026-12-07): metadato atípico que conviene verificar antes de confiar en el repo para producción.
- Etiquetas de razonamiento: si la model card menciona etiquetas think, no están documentadas explícitamente en el material proporcionado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dihazkawsar/Ember-1-GGUF
- Modelo base BF16: https://huggingface.co/dihazkawsar/Ember-1
- Ejecución vía Ollama: `ollama run hf.co/dihazkawsar/Ember-1-GGUF:Q4_K_M`
- No se han encontrado papers, blogs, repos de código ni demos adicionales en la información disponible.
