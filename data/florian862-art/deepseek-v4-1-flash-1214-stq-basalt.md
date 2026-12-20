# florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-STQ-Basalt es una cuantización de terceros del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario florian862-art bajo el formato propietario `.basalt` v2. El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de visión, desarrollado por DeepSeek, y esta versión aplica cuantización STQ `PAIR1` v8 con codificación trellis sobre bloques rotados por Hadamard y asignación de precisión mixta por experto.

La ficha resulta relevante porque el pack está diseñado para ejecutarse en estaciones de trabajo con GPU NVIDIA y memorias DDR5, reduciendo el requisito de RAM+VRAM activa a un rango de 122-217 GiB según el tier elegido, con la tabla Engram de 150,2 GiB en formato `Q6_K` transmitida directamente desde NVMe sin ocupar RAM. El repositorio ocupa 1404,2 GB y acumula 536.098 descargas, lo que indica una adopción considerable dentro de la comunidad de inferencia local de modelos MoE de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41) con backbone nativo MXFP8/BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el pack declara 40 capas MoE y 15.360 expertos enrutados, sin cifra de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ `PAIR1` v8 (trellis sobre bloques rotados por Hadamard, precision mixta por experto); backbone en MXFP8/BF16 nativo; proyector de vision en BF16; drafter especulativo DSpark en `Q8_0`; tabla Engram en `Q6_K` |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (archivo unico autocontenido, libreria Basalt) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE con 40 capas de mezcla de expertos y 15.360 expertos enrutados, acompañado de expertos compartidos, embeddings y `lm_head`. La versión publicada conserva el backbone nativo en MXFP8/BF16 y el proyector de visión en BF16, e incorpora un drafter especulativo DSpark en `Q8_0` para decodificación especulativa. La cuantización STQ `PAIR1` se aplica exclusivamente a los expertos enrutados, con calibración propia y asignación de bitrate mixto por experto, de modo que los expertos de mayor impacto reciben más precisión y los expertos fríos se comprimen más.

El autor declara que la cuantización se realizó desde cero sobre los pesos oficiales de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, sin usar GGUF de terceros ni pesos de expertos reempaquetados. La tabla Engram se convirtió a `Q6_K` con una similitud coseno superior a 0,9997 frente a la versión MXFP8, lo que ahorra 38,6 GiB en disco y permite cargarla con `--ple-io direct` sin consumo de RAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en ingles y chino.
- Capacidades multimodales de imagen a texto mediante el proyector de visión BF16, con modo `--vision dynamic`.
- Decodificación especulativa mediante el drafter DSpark en `Q8_0`.
- Soporte de tool calling en paralelo, según las pruebas declaradas por el autor.
- Estabilidad en bucles de razonamiento de hasta 16k tokens, verificada en las pruebas del pack.
- Ejecución de inferencia en estaciones de trabajo con GPU NVIDIA y CPU con AVX2 mediante kernels de decodificación optimizados.
- Multi-GPU con modo `--gpu-mode peer` y slots peer compactos.

## Casos de uso

- Inferencia local de un MoE multimodal en estaciones de trabajo con 192 GiB de RAM y GPU de gran memoria: el pack permite mantener los expertos residentes en VRAM y elimina el spill a SSD, algo crítico para modelos de este tamaño.
- Asistentes de visión para análisis de documentos e imágenes en chino e ingles: el proyector BF16 y el pipeline image-text-to-text permiten describir, resumir y responder preguntas sobre imágenes sin enviar datos a la nube.
- Pipelines de agentes con tool calling en paralelo: el soporte declarado de llamadas a herramientas concurrentes encaja en orquestadores que consultan varias APIs en un mismo turno.
- Generación de código asistida en entornos con requisitos de soberanía de datos: al ejecutarse en hardware propio, el modelo evita la exposición de código propietario a servicios externos.
- Investigación sobre cuantización trellis en MoE: el pack sirve como referencia reproducible de STQ `PAIR1` v8 con calibración propia y comparativas de KLD por dominio.
- Evaluación de decodificación especulativa en modelos grandes: el drafter DSpark en `Q8_0` permite medir ganancias de throughput en entornos con cuello de botella de ancho de banda de memoria.
- Despliegue en servidores con NVMe rápido y RAM limitada: la carga de la tabla Engram con `--ple-io direct` reduce el requisito de RAM a 122-217 GiB activos según el tier.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona verificaciones internas de KLD sobre WikiText-2 (`KLD-100`), evaluación en 10 dominios con `--quality`, estabilidad de bucles a 16k tokens y tool calling en paralelo, pero no se incluyen cifras numéricas de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- RAM+VRAM activa: 122-217 GiB según el tier del pack, con 0 GiB de RAM adicional para la tabla Engram de 150,2 GiB transmitida desde NVMe.
- El archivo `.basalt` ocupa entre 279 y 374 GiB en disco, pero ese tamaño no equivale al requisito de memoria activa.
- GPU recomendadas: estaciones de trabajo NVIDIA; el autor menciona multi-GPU con `--gpu-mode peer`, sin especificar modelos concretos como A100, H100 o RTX 4090.
- No se indica si el modelo cabe en GPU de consumo; por el rango de memoria activa (122-217 GiB) no es viable en una única RTX 4090 de 24 GB.
- Opciones de despliegue: motor Basalt v0.8.0 o superior, con soporte nativo de DeepSeek-V4.1-Flash-1214 y STQ `PAIR1` v8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor afirma que los kernels CUDA y AVX2 de decodificación ancha descomprimen pesos al vuelo, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-STQ-Basalt | no disponible (40 capas MoE, 15.360 expertos) | no disponible | sin benchmarks publicados | MIT | Hugging Face, formato `.basalt` |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros packs STQ del mismo autor | no disponible | no disponible | no disponible | MIT | Hugging Face (serie STQ) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fidelidad factual tras la cuantización.
- La cuantización STQ `PAIR1` es agresiva y el propio autor advierte de que el mismo `bpw` no garantiza la misma calidad; conviene medir KLD y estabilidad de bucles antes de usar en producción.
- Dependencia de un motor no estándar: requiere Basalt v0.8.0 o superior con soporte específico del modelo y de STQ `PAIR1` v8.
- El formato `.basalt` v2 no es compatible con ecosistemas habituales como GGUF, safetensors o vLLM.
- Requisito de memoria activa de 122-217 GiB, fuera del alcance de GPU de consumo.
- La licencia MIT del pack no aclara las condiciones de uso del modelo base; conviene revisar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de un despliegue comercial.
- No se documentan sesgos conocidos ni limitaciones de contexto más allá de la estabilidad verificada a 16k tokens.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR de soporte nativo: https://github.com/jesdga95/basalt/pull/2694
- PR STQ `PAIR1` v8: https://github.com/jesdga95/basalt/pull/1793
- PR multi-GPU peer: https://github.com/jesdga95/basalt/pull/2215
- PR kernels AVX2 y VRAM tier: https://github.com/jesdga95/basalt/pull/2422
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
