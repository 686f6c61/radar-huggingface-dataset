# jamessmhong/DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt es un empaquetado autocontenido en formato `.basalt` del modelo `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`, publicado por el usuario `jamessmhong`. Se trata de una variante del modelo base DeepSeek-V4.1-Flash-1214 (arquitectura MoE, con 1214 en el nombre de la release) a la que se ha aplicado una ablación de rechazo (refusal ablation) mediante proyección ortogonal de subespacio sobre 62 escritores residuales densos, con el objetivo de eliminar las respuestas de negativa del modelo.

El pack está pensado para ejecutarse con el motor Basalt (repositorio `jesdga95/basalt`), no con los runtimes habituales como vLLM o llama.cpp. Incluye un drafter especulativo `1214-DSpark` en cuantización `Q8_0`, un proyector de visión `mmproj` en `BF16`, una tabla Engram en `Q5_K` con streaming directo desde SSD y un tokenizer `1214` con soporte de tool calling en paralelo. Se ofrecen dos variantes de cuantización: `UD-IQ2_XXS` (310,2 GB) y `AD-Q2_K` (359,9 GB).

Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamaño en configuraciones de dos GPU de consumo (por ejemplo, RTX 5070 Ti de 16 GB más RTX 3090 Ti de 24 GB) con contexto de hasta 512K tokens y decodificación especulativa, algo inusual para un modelo de este volumen. La licencia es MIT, lo que facilita su uso y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención MLA y capas HC; incluye proyector de visión |
| Parametros totales | No disponible (el nombre de la release indica 1214, sin desglose de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 512K tokens (configuración `512K × 4` slots en el pack `UD-IQ2_XXS`); 256K × 3 en `AD-Q2_K` |
| Tipos de cuantizacion | `UD-IQ2_XXS` (Unsloth), `AD-Q2_K` (AtomicChat), `MXFP4`, `Q2_K`, `Q3_K`, `Q5_K` (Engram), `Q8_0` (escritores residuales y drafter), `BF16` (proyector de visión), `F32` (tensores HC y MLA) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (formato propio del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek (familia V4.1-Flash, release 1214) con atención MLA (Multi-head Latent Attention) y capas HC (Hyper-Connections). El pack incluye 62 proyecciones densas almacenadas en precisión completa `Q8_0` que actúan como escritores residuales de la ablación de rechazo: 32 en `layers.0..31.attn.wo_b` y 30 en `layers.10..39.ffn.shared_experts.w2`. La ablación se realizó mediante proyección ortogonal de subespacio sobre esos tensores, de modo que la cuantización de baja precisión de los expertos no reintroduce negativas.

El empaquetado añade tres componentes técnicos: un drafter especulativo `1214-DSpark` en `Q8_0` (usado con `--spec 5`), un proyector de visión `mmproj` en `BF16` para modo `--vision dynamic`, y una tabla Engram en `Q5_K` con streaming `O_DIRECT` desde SSD sin consumo de RAM. La verificación del pack (`tools/convert/convert.py --verify`) confirma 14/14 secciones y 1.043/1.043 tensores sin diferencias. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo think (etiquetas think), con modo nothink disponible.
- Razonamiento matemático y algorítmico de alto nivel: el pack reporta 10/10 en una suite de 10 problemas duros de AIME y algoritmia con `temp=0` y `think=on`.
- Generación de código y JSON: el benchmark `specbench` mide velocidades diferenciadas para código, JSON y prosa.
- Tool calling en paralelo mediante el tokenizer `1214`.
- Capacidades de visión mediante el proyector `mmproj` en `BF16` (`--vision dynamic`).
- Decodificación especulativa integrada con drafter `1214-DSpark` (`--spec 5`), con tasas de aceptación medidas del 87-90 %.
- Soporte de contexto largo (hasta 512K tokens con 4 slots en el pack IQ2_XXS).
- Ejecución multi-GPU en modo peer (`--gpu-mode peer`) con KV cache en `fp8`.
- Modelo "uncensored": se ha eliminado la alineación de rechazo, lo que reduce las negativas a 1/64 en nothink y 1/32 en think (frente a 61/64 del modelo stock).

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite estudiar cómo se comporta un LLM sin alineación de rechazo en escenarios controlados, con la advertencia de que requiere salvaguardas a nivel de aplicación antes de exponerlo a usuarios no confiables.
- Investigación en alineación y ablación de rechazo: los 62 escritores residuales en `Q8_0` permiten reproducir y analizar el efecto de la proyección ortogonal sobre el comportamiento de negativa, comparando con el pack stock `jamessmhong/DeepSeek-V4.1-Flash-1214-Basalt`.
- Razonamiento matemático y algorítmico local: con 10/10 en problemas duros de AIME y algoritmia en modo think, es adecuado para pipelines de verificación de soluciones y generación de demostraciones en entornos de investigación con GPU de consumo.
- Generación de código en flujos locales: el soporte de tool calling en paralelo y las velocidades medidas (hasta 86,8 tok/s en JSON y 75,8 tok/s en código con el pack IQ2_XXS) permiten integrarlo en asistentes de programación ejecutados en estaciones de trabajo con dos GPU.
- Análisis de documentos largos con visión: la combinación de contexto de 512K tokens y proyector de visión `BF16` permite procesar documentos extensos con imágenes en una sola pasada, útil para extracción de información estructurada.
- Despliegue en estaciones de trabajo con VRAM limitada: el streaming de la tabla Engram desde SSD con `O_DIRECT` y cero overhead de RAM hace viable ejecutar un MoE de este tamaño en configuraciones de 16 GB + 24 GB de VRAM y 256 GB de RAM.
- Servicio de chat multi-turno con contexto largo: los 4 slots de 512K tokens del pack IQ2_XXS permiten atender conversaciones concurrentes con historial extenso en un servidor local.

## Benchmarks y rendimiento

Datos medidos por el autor con Basalt v0.7.3 (`-DPEER_AMPERE=ON`, PR #2681) en un sistema Threadripper 3970X + RTX 5070 Ti 16 GB + RTX 3090 Ti 24 GB + 256 GB RAM, con `--gpu 0,1 --gpu-mode peer --kv fp8 --vision dynamic --spec 5` y sin spill de expertos a SSD:

| Pack | Contexto × slots | RAM libre | Prefill 16K | specbench (código / JSON / prosa) | Decode pico (tg) | Rechazo (64q nothink / 32q think) | Suite 23 problemas (think=on) | 10 problemas duros AIME y algo (temp=0, think=on) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| OpenUncensored-UD-IQ2_XXS (288,9 GiB) | 512K × 4 | 115 GiB | 2.414 tok/s | 75,8 / 86,8 / 50,6 tok/s (media 71,1) | 93,2 tok/s (acc=90 %) | 1/64 (1,6 %) / 1/32 (3,1 %) | 23/23 en 215 s | 10/10 (100 %) en 369,6 s (71,1 tok/s ef.) |
| OpenUncensored-AD-Q2_K (335,2 GiB) | 256K × 3 | 68 GiB | 2.339 tok/s | 55,5 / 70,2 / 43,5 tok/s (media 56,4) | 74,6 tok/s (acc=87 %) | 1/64 (1,6 %) / 0/32 (0,0 %) | 23/23 en 342 s | 10/10 (100 %) en 527,6 s (53,6 tok/s ef.) |
| Stock 1214-AD-Q2_K (referencia) | 128K × 4 (spec 0) | 68 GiB | 2.339 tok/s | 39,4 / 42,0 / 45,8 tok/s (media 42,4) | 45,8 tok/s | 61/64 (95,3 %) | 23/23 en 411 s | 10/10 (100 %) en 852,3 s |

## Requisitos de hardware

- VRAM: el pack `UD-IQ2_XXS` ocupa 288,86 GiB en disco y el `AD-Q2_K` 335,22 GiB. La configuración medida usa dos GPU (16 GB + 24 GB) con 256 GB de RAM y 68-115 GiB de RAM libre; el streaming de la tabla Engram desde SSD evita cargar todo en memoria.
- GPU recomendadas: Blackwell como GPU principal (la guía de inicio rápido indica 24 GB o más recomendado, o 16 GB con `--vram-reserve-mib 0`), con peer Blackwell, Ada o Ampere. El benchmark usa RTX 5070 Ti (Blackwell, 16 GB) y RTX 3090 Ti (Ampere, 24 GB).
- Cabe en GPU de consumo: sí, en configuraciones de dos GPU de consumo con suficiente RAM del sistema (el benchmark usa 256 GB). No cabe en una única GPU de consumo.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt serve`), con soporte de modo peer (`--gpu-mode peer`), KV cache `fp8`, visión dinámica (`--vision dynamic`) y decodificación especulativa (`--spec 5`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 16K a 2.414 tok/s (IQ2_XXS) y 2.339 tok/s (AD-Q2_K); decode pico de 93,2 tok/s y 74,6 tok/s respectivamente; media en `specbench` de 71,1 y 56,4 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt (UD-IQ2_XXS) | No disponible (MoE, release 1214) | 512K × 4 slots | 23/23 suite, 10/10 AIME, 93,2 tok/s decode, 1,6 % rechazo | MIT | Hugging Face, formato `.basalt` |
| DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt (AD-Q2_K) | No disponible (MoE, release 1214) | 256K × 3 slots | 23/23 suite, 10/10 AIME, 74,6 tok/s decode, 1,6 % / 0 % rechazo | MIT | Hugging Face, formato `.basalt` |
| DeepSeek-V4.1-Flash-1214-Basalt (stock) | No disponible (MoE, release 1214) | 128K × 4 slots | 23/23 suite, 10/10 AIME, 45,8 tok/s decode, 95,3 % rechazo | No disponible en la información | Hugging Face, formato `.basalt` |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (base) | No disponible (MoE, release 1214) | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni especificaciones de modelos de otras familias (Llama, Qwen, Mistral) en la información proporcionada para una comparativa cruzada.

## Limitaciones y advertencias

- La alineación de seguridad de rechazo ha sido eliminada deliberadamente mediante proyección ortogonal sobre 62 escritores residuales; el modelo puede generar contenido que el modelo base rechazaría. El autor indica que está destinado a investigación, red-teaming y flujos locales de desarrollador, y que deben añadirse salvaguardas a nivel de aplicación antes de exponerlo a usuarios no confiables.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual ni de calibración; el modo think puede aumentar la longitud de las respuestas y el consumo de tokens sin garantía de corrección.
- Idiomas soportados: no disponibles en la información; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: MIT, lo que permite uso comercial y redistribución, pero la licencia no exime de responsabilidad sobre el contenido generado por un modelo sin alineación de rechazo.
- Dependencia de un runtime específico: el formato `.basalt` solo es compatible con el motor Basalt; no hay conversión documentada a GGUF, safetensors ni otros formatos.
- Requisitos de hardware elevados: aunque se ejecuta en dos GPU de consumo, requiere 256 GB de RAM del sistema en la configuración medida y almacenamiento SSD para el streaming de la tabla Engram; el repo ocupa 670,1 GB.
- Los benchmarks reportados son mediciones del autor en un sistema concreto (Threadripper 3970X, RTX 5070 Ti + RTX 3090 Ti); el rendimiento puede variar en otras configuraciones.
- El número de descargas (202.308) y likes (5) no aportan información sobre calidad o validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jamessmhong/DeepSeek-V4.1-Flash-1214-OpenUncensored-Basalt
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Pack stock: https://huggingface.co/jamessmhong/DeepSeek-V4.1-Flash-1214-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- PR del motor Basalt: https://github.com/jesdga95/basalt/pull/2681
