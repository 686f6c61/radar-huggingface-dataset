# executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata

## Resumen

Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata es una adaptacion no censurada (abliterated) del modelo Qwen4-35B-A3B, publicada en Hugging Face por el usuario executionakata el 26 de diciembre de 2026. Sobre el modelo base se aplico un ajuste fino en japones (LoRA denominada Self Clean v2, con escala 0,65) y una cabecera de salida `lm_head.weight` especifica, junto con una poda de filas de vocabulario, todo ello empaquetado en el formato nativo `.strata` (version 1.2) que da nombre al proyecto.

El modelo resuelve el problema del sesgo de rechazo y del exceso de censura en tareas japonesas de escritura creativa y codigo, manteniendo al mismo tiempo el rendimiento del modelo base Qwen4-35B-A3B, de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos (la denominacion A3B indica esa cantidad de parametros activos). El autor reporta que la variante Balanced-v3 obtiene una perplejidad global de 7,081, inferior a la del modelo de referencia SC117 UD-Q8_K_XL con el mismo adaptador (7,297).

Su relevancia reside en que combina tres elementos poco habituales: una arquitectura MoE de gran eficiencia computacional, un formato de cuantizacion propietario (`.strata`) con tres niveles de precision y un ajuste enfocado a japones sin perdida de capacidades en ingles. El repositorio ocupa 128,9 GB y aloja seis configuraciones distintas: tres packs (Ultra, Balanced-v3 y Compact) multiplicados por dos perfiles (Coding y Novel).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4; transformer con expertos enrutados |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `.strata` nativo en tres niveles: Ultra (6,21 bpw, 28,08 GB), Balanced-v3 (v3 QAT, 24,87 GB), Compact (2,13 bpw, 11,49 GB); cuantizaciones `S6_K`/`S8_K` en el pack Compact; PLE en `Q8_0` recomendado |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (formato nativo Strata 1.2), con dependencias externas de `tokenizer` y tabla PLE en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales, de los cuales 3.000 millones se activan por token. La adaptacion Safe Clean V2 se construye en varias etapas. Primero se parte de `SC117/Qwen4-35B-A3B-abliterated-Strata`, un derivado abliterated (sin capas de rechazo) del modelo Qwen4 original. Posteriormente se aplica una LoRA propia en japones, 100% Apache 2.0, denominada Self Clean v2, con scale 0,65. Finalmente se sustituye la matriz `lm_head.weight` por una version condicionada para `SC117 + u65` (version v0.6.0) que anula 53.510 filas (zeroizado de filas de vocabulario). El autor reporta para это proceso un AUROC `lp1` de 0,999991, asi como una garantia de "no-zh-leak" (sin fugas de chino en la salida).

La innovacion tecnica principal es la preservacion exacta de los pesos del modelo abliterated: los pesos de la seccion `S1` se trasplantan al formato nativo `.strata` sin cambios (diferencia de 0 bytes) y los 6.656 expertos enrutados de la seccion `S4` se mantienen intactos byte a byte. El propio autor documenta que el formato `.strata` v1.2 no admite `--expert-cache-device1 auto` en memoria multi-GPU, por lo que el despliegue recomendado es en una unica GPU con la ruta principal oficial. Requiere como componentes obligatorios el `tokenizer` del repositorio SC117 y la tabla PLE (se recomienda el archivo BF16 N-gram de ISTA-DASLab para evitar bucles de razonamiento). El autor recomienda ademas un muestreo concreto: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repeat_penalty=1.0`.

## Capacidades

- Generacion de texto en japones e ingles, con un ajuste especifico en japones para escritura creativa y novela.
- Programacion y generacion de codigo (el pack Coding esta orientado a este dominio).
- Escritura creativa, explicitamente "novela" y "дарк novel" (ficcion oscura), sin rechazo en contenidos sensibles.
- Descenso de rechazos (modelo abliterated), es decir, mayor probabilidad de cumplir peticiones que el modelo base rechazaria.
- Capacidades de agente y razonamiento multi-paso, segun el autor, con perplejidad medida en benchmarks de agente (18,734 en Balanced-v3).
- Razonamiento mediante el modo "thinking" (se mencionan etiquetas think como recomendacion de muestreo).
- Control de fugas de idioma: etiqueta "no-zh-leak", que evita que aparezca caracter chino en un modelo entrenado tambien en chino.
- No se documentan capacidades de vision, audio ni tool calling/function calling en la informacion disponible.

## Aplicaciones practicas

- Escritura de ficcion oscura en japones: el modelo incorpora un ajuste (Self Clean v2) y una cabecera sin censura que permiten generar narrativa sin rechazos; el autor reporta perplejidad de 29,225 en `ja_novel`, lo que indica coherencia especifica en este dominio.
- Generacion y asistencia de codigo: el pack Coding esta entrenado para reducir errores de sintaxis; la perplejidad medida en codigo (1,850 en Balanced-v3) es la mas baja de los dominios evaluados, por lo que es el escenario mas favorable.
- Traduccion y contenido en japones e ingles: los dos idiomas declarados cubren la mayor parte de casos de uso bilingues; la capacidad "no-zh-leak" reduce el riesgo de mezclar texto chino en salidas japonesas.
- Investigacion sobre desbloqueo de modelos: es un caso de estudio para estudiar el efecto de la abliteracion y de la poda de `lm_head` sobre perplejidad y comportamiento de rechazo, con datos numericos concretos publicados por el autor.
- Despliegue en una GPU de consumo de 12 GB: el pack Compact (2,13 bpw, 11,49 GB) permite ejecutar el modelo en GPU de gama media-alta, lo que lo hace viable para prototipado local.
- Evaluacion de formatos de cuantizacion: el repositorio expone seis configuraciones con distintas precisiones, por lo que sirve para medir el compromiso entre tamano (11,49 GB y 28,08 GB) y calidad (perplejidad) en un mismo modelo.
- Chat de rol o generacion creativa sin moderacion corporativa: el autor cita "dark novel sin rechazo" a 95,5-101,3 tok/s en una GPU de 16 GB, lo que indica un caso de uso en tiempo real.
- Sistema de agentes con razonamiento: el ajuste incluye un benchmark de "agent" con perplejidad 18,734 (Balanced-v3), lo que sugiere el uso en tareas de varios pasos, aunque no hay contratos de herramientas documentados.

## Benchmarks y rendimiento

Tabla publicada por el autor (`SC117 Balanced-v3`, Strata 0.1.94, PLE `Q8_0`, 5.994 posiciones):

| Modelo | all PPL ↓ | ja_novel ↓ | code ↓ | english ↓ | agent ↓ | KL frente a SC117 UD-Q8_K_XL ↓ | Top-1 coincidencia ↑ |
|---|---|---|---|---|---|---|---|
| SC117 Balanced-v3.strata + u65 Coding (este repo) | 7,081 | 29,225 | 1,850 | 5,207 | 18,734 | 0,04895 (ja 0,0324; code 0,0121) | 92 (dato truncado en la fuente) |
| SC117 UD-Q8_K_XL + u65 | 7,297 | 29,561 | 1,865 | no disponible | 20,846 | no disponible | no disponible |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la evaluacion se limita a perplejidad y divergencia KL de la cuantizacion.

## Requisitos de hardware

- VRAM estimada: el pack Compact (11,49 GB de archivo) esta pensado para GPU de 12 GB; Balanced-v3 (24,87 GB) para GPU de 24 GB; Ultra (28,08 GB) para GPU de 32 GB. Son tamanos de archivo, no de VRAM total, por lo que hay que anadir memoria para contexto, KV cache y el componente PLE.
- GPU recomendadas: el autor clasifica los packs por capacidad de GPU (12, 24 y 32 GB). No nombre modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- GPU de consumo: si, el pack Compact cabe en GPU de 12 GB y el Balanced-v3 en GPU de 24 GB; el autor reporta ejecucion en "una GPU de 16 GB" con Balanced-v3 a 95,5-101,3 tok/s.
- Despliegue: mediante el runtime Strata version 0.1.94, en ruta de GPU unica (`CUDA_VISIBLE_DEVICES=0`). No se documentan vLLM, llama.cpp ni Ollama para este formato. El componente PLE puede servirse como GGUF (Q8_0 o Q4), y el n-gram BF16 proviene de ISTA-DASLab.
- Latencia y throughput: 95,5 a 101,3 tokens por segundo en una GPU de 16 GB con el pack Balanced-v3, segun datos del autor. No se publica latencia por peticion ni throughput con otros packs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata (este repo) | 35B totales, 3B activos (MoE) | no disponible | PPL all 7,081; code 1,850 (Balanced-v3) | Apache 2.0 | `.strata` nativo, seis configuraciones |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B totales, 3B activos | no disponible | No disponible en la fuente | No disponible | Punto de partida upstream |
| SC117 UD-Q8_K_XL + u65 | 35B totales, 3B activos | no disponible | PPL all 7,297; code 1,865 | No disponible | GGUF UD-Q8_K_XL |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | No disponible en la fuente | Apache 2.0 | Modelo original de Qwen |

La comparativa directa mas relevante es contra el propio SC117 UD-Q8_K_XL con el mismo adaptador: el `.strata` Balanced-v3 obtiene perplejidad inferior en las cinco categorias evaluadas (7,081 frente a 7,297 en global; 1,850 frente a 1,865 en codigo; 18,734 frente a 20,846 en agente).

## Limitaciones y advertencias

- Modelo abliterated: elimina deliberadamente mecanismos de rechazo, por lo que no ofrece las garantias de seguridad del Qwen4-35B-A3B original. El autor pide de forma explicita cumplir la legislacion aplicable e implantar moderacion independiente antes de exponerlo a usuarios.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de precision factual ni de tasas de alucinacion en la informacion disponible.
- Limitaciones de idioma: solo se declaran japones e ingles; el tag "no-zh-leak" indica un esfuerzo activo para evitar chino, lo que sugiere que el modelo base podria filtrar texto en idiomas no previstos.
- Contexto: la longitud de contexto del modelo no figura en la informacion disponible y no puede asumirse, limitando su uso en documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las garantias del modelo abliterated y los componentes de terceros (tokenizer de SC117, PLE de ISTA-DASLab) pueden tener sus propias condiciones.
- Infraestructura: el formato `.strata` 1.2 no soporta memoria multi-GPU con `--expert-cache-device1 auto`; el repositorio es de 128,9 GB y requiere componentes externos (tokenizer y PLE) para funcionar.
- Muestreo sensible: el mal rendimiento con `top_k` distinto de 20 puede provocar bucles de razonamiento segun el autor.
- Madurez: el repositorio se publico el 26 de diciembre de 2026, con 0 descargas y 0 me gusta en el momento de la consulta, y el autor lo marcas como version 0.6.0.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Modelo upstream (abliterated): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Version `.strata` estandar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Version UD-GGUF no censurada: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Version UD-GGUF CHiPS-Abliterated: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Version GSQ-RCO SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Version UD-GGUF estandar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Version GSQ-RCO estandar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Repositorio del toolkit: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Codigo y CLI en GitHub: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- N-gram BF16 recomendado (PLE): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Archivo Coding Ultra: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata/resolve/main/Coding/Ultra/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Coding-Ultra.strata
- Archivo Novel Balanced-v3: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata/resolve/main/Novel/Balanced-v3/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Novel-Balanced-v3.strata
- Archivo Coding Compact: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata/resolve/main/Coding/Compact/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Coding-Compact.strata
