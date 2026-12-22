# Harsha001/Drama-3-ROCmFPX-GGUF

## Resumen

Drama 3 es un modelo de síntesis de voz (text-to-speech) desarrollado por Fish Audio, con una arquitectura de mezcla de expertos (MoE) de 35.774 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Este repositorio concreto, publicado por el usuario Harsha001, contiene cuantizaciones del modelo base `fishaudio/drama-3` a los tipos de peso ROCmFPX y ROCmFP4, pensadas para ejecutarse con el motor speech.cpp sobre hardware AMD (ROCm), incluido el chip Strix Halo.

El modelo genera voz en 83 idiomas, admite un único hablante o escenas de hasta 16 hablantes y acepta indicaciones como `[laughs]` en el texto de entrada. El repositorio incluye dos ficheros activos: `Q8_0_ROCMFPX` (37,4 GB) y `Q4_0_ROCMFP4` (21,1 GB, el recomendado por el autor), cada uno con el modelo completo, su decodificador de audio y su códec a 44,1 kHz.

La relevancia de esta ficha radica en que las cuantizaciones ROCmFPX están diseñadas específicamente para GPUs AMD con ROCm, un nicho con menos oferta que el de CUDA. Además, el autor documenta mediciones objetivas de calidad (CER y WER) frente a la referencia F16, lo que permite evaluar la pérdida de fidelidad de cada cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, con decodificador de audio y códec a 44,1 kHz integrados |
| Parametros totales | 35.774.408.084 (35B) |
| Parametros activos | Aproximadamente 3B (denominación 35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q4_0_ROCMFP4 (4 bits, recomendado) |
| Idiomas soportados | 83 idiomas (según la model card del autor) |
| Licencia | Fish Audio Community License 1.0 (licencia "other") |
| Formato de pesos | GGUF (variantes ROCmFPX/ROCmFP4, requieren fork de ggml) |

## Arquitectura y entrenamiento

El modelo base es Drama 3 de Fish Audio, un modelo de texto a voz con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos. Incluye un decodificador de audio y un códec a 44,1 kHz, de modo que cada fichero GGUF contiene el pipeline completo de generación de voz. El repositorio no detalla la composición del dataset de entrenamiento ni si se aplicó RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación técnica de esta variante es la cuantización a tipos ROCmFPX y ROCmFP4, diseñados para ejecutarse en el fork de ggml con soporte ROCm. El autor introduce "tensor scales": como los pesos de los expertos de Drama 3 son muy pequeños y sus bloques de cuantización alcanzan el límite inferior de la escala, cada matriz de pesos (cada experto) se multiplica por una potencia de dos antes de cuantizarse y se almacena la inversa como tensor `<name>.scale`, que speech.cpp vuelve a multiplicar tras el producto de matrices. Las tablas de búsqueda (embeddings de tokens y de codebook) se almacenan como `Q8_0` estándar. Los ficheros se construyeron a partir de la revisión final `78e5ab7` (29 de octubre de 2026) mediante el script `convert.py` de speech.cpp v0.8.10 y un parche específico (`speechcpp-rocmfpx.patch`).

## Capacidades

- Síntesis de voz (text-to-speech) en 83 idiomas.
- Generación de un único hablante o de escenas con hasta 16 hablantes.
- Control de expresividad mediante indicaciones en el texto, como `[laughs]`.
- Códec de audio integrado a 44,1 kHz y decodificador de audio incluidos en el mismo fichero GGUF.
- Ejecución en CPU mediante código portable (los tipos ROCmFPX tienen ruta CPU portable) y en GPU AMD mediante kernels ROCm dedicados.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso; el pipeline es exclusivamente text-to-speech.

## Casos de uso

- Audiolibros y narración: el modelo puede generar voces naturales en 83 idiomas y mantener escenas con varios hablantes, lo que permite narrar diálogos sin cambiar de modelo.
- Doblaje y localización de contenido: al soportar 83 idiomas y hasta 16 hablantes por escena, resulta adecuado para doblar vídeos o podcasts manteniendo la estructura de diálogo.
- Prototipado de asistentes de voz en hardware AMD: al estar cuantizado a ROCmFPX/ROCmFP4, permite desplegar TTS en GPUs AMD con ROCm, incluido Strix Halo, sin depender de CUDA.
- Generación de voz para videojuegos y contenidos interactivos: las indicaciones como `[laughs]` permiten controlar la expresividad de los personajes en tiempo de generación.
- Investigación en síntesis de voz: la licencia gratuita para uso no comercial y la disponibilidad de cuantizaciones con métricas CER/WER publicadas facilitan experimentos reproducibles.
- Evaluación de cuantizaciones: el repositorio documenta CER y WER por fichero frente a la referencia F16, lo que sirve como caso de estudio para medir el impacto de la cuantización en modelos de voz.
- Accesibilidad: generación de voz sintética para lectores de pantalla o contenido educativo en múltiples idiomas.

## Benchmarks y rendimiento

El autor publica mediciones de calidad (CER y WER) sobre 20 frases en inglés (unos 110 s de audio) transcritas con Qwen3-ASR 1.7B, con la referencia F16 no publicada. La velocidad se mide en una CPU ARM de 20 núcleos (NVIDIA DGX Spark), en segundos de voz por segundo de cómputo.

| Fichero | Tamano | CER | WER | CER por semilla | Velocidad en CPU de prueba |
|---|---:|---:|---:|---|---:|
| F16 (referencia, no publicado) | 71,6 GB | 1,44% | 1,66% | 1,90 / 0,98 | 0,10x tiempo real |
| `Q8_0_ROCMFPX` | 37,4 GB | 1,94% | 1,85% | 2,89 / 0,98 | 0,39x tiempo real |
| `Q6_K_ROCMFPX` (retirado) | 29,8 GB | 1,31% | 1,48% | 1,64 / 0,98 | 0,02x tiempo real |
| `Q4_0_ROCMFP4` (recomendado) | 21,1 GB | 1,18% | 1,29% | 0,98 / 1,38 | 0,20x tiempo real |
| `Q4_0_ROCMFP4_FAST` (retirado) | 20,1 GB | 1,84% | 2,03% | 1,71 / 1,97 | 0,10x tiempo real |
| `Q4_0_ROCMI4` (retirado) | 20,1 GB | 1,50% | 1,66% | 0,98 / 2,03 | 0,10x tiempo real |
| Q4_K (ggml estándar, solo línea base) | 20,8 GB | 2,26% | 2,58% | 3,54 / 0,98 | 0,49x tiempo real |

El autor señala que la variación entre semillas de un mismo fichero es de aproximadamente un punto, por lo que diferencias de un punto o menos son ruido. Todos los ficheros publicados quedan dentro de ese margen respecto a F16. No se han publicado resultados de benchmarks en GPU AMD; el autor indica que estos ficheros aún no se han probado en hardware AMD.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21 GB para `Q4_0_ROCMFP4` y 37,4 GB para `Q8_0_ROCMFPX`, más el espacio de trabajo del contexto y del códec.
- GPU recomendadas: GPUs AMD con ROCm; el autor apunta a Strix Halo como plataforma objetivo. No se especifican modelos concretos de GPU AMD (por ejemplo, Instinct o Radeon) en la información disponible.
- GPU de consumo: `Q4_0_ROCMFP4` (21,1 GB) puede caber en GPUs de consumo con 24 GB de VRAM, siempre que sean AMD y con ROCm; no se confirma compatibilidad con GPUs NVIDIA.
- Opciones de despliegue: exclusivamente speech.cpp v0.8.10 compilado contra el fork ROCmFPX de ggml y con el parche `speechcpp-rocmfpx.patch`. No funcionan en llama.cpp, LM Studio, Ollama ni speech.cpp estándar.
- Latencia y throughput: en la CPU ARM de prueba (DGX Spark), `Q4_0_ROCMFP4` alcanza 0,20x tiempo real y `Q8_0_ROCMFPX` 0,39x tiempo real. En GPU AMD no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama 3 (esta cuantización, ROCmFPX/ROCmFP4) | 35B totales, ~3B activos | No disponible | 83 | Fish Audio Community License 1.0 | GGUF para speech.cpp con fork ROCmFPX |
| Drama 3 base (`fishaudio/drama-3`) | 35B totales, ~3B activos | No disponible | 83 | Fish Audio Community License 1.0 | Pesos originales en Hugging Face |
| Q4_K estándar de Drama 3 (línea base del autor) | 35B totales, ~3B activos | No disponible | 83 | Fish Audio Community License 1.0 | GGUF estándar (CER 2,26%, WER 2,58%) |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada; la comparativa se limita a las variantes del propio Drama 3.

## Limitaciones y advertencias

- Los ficheros solo se ejecutan en speech.cpp compilado contra el fork ROCmFPX de ggml con el parche incluido; llama.cpp, LM Studio, Ollama y speech.cpp estándar no pueden cargarlos.
- No se han probado en hardware AMD: todas las mediciones de velocidad son en CPU ARM (DGX Spark), y los tipos ROCmFPX tienen una ruta CPU portable pero lenta en el caso de 6 bits.
- La licencia Fish Audio Community License 1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 500.000 USD y prohíbe ofrecer servicios de voz alojados o de clonación de voz sin un acuerdo separado.
- No se debe imitar la voz de una persona real sin su consentimiento.
- El repositorio no es oficial de Fish Audio: no está hecho, patrocinado ni respaldado por la compañía.
- La cuantización introduce pérdida de calidad medible (CER de 1,18% a 1,94% frente al 1,44% de F16), aunque dentro del ruido entre semillas según el autor.
- El repositorio originalmente incluía más ficheros (Q6_K, Q4_0_ROCMFP4_FAST, Q4_0_ROCMI4) que fueron retirados para ahorrar espacio; solo quedan Q8_0_ROCMFPX y Q4_0_ROCMFP4.
- Los ficheros subidos antes del 31 de octubre de 2026 provienen de pesos de vista previa y deben descargarse de nuevo.
- No hay información sobre sesgos, alucinaciones o limitaciones de contexto del modelo base en la documentación disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Drama-3-ROCmFPX-GGUF
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Licencia: https://huggingface.co/Harsha001/Drama-3-ROCmFPX-GGUF/blob/main/LICENSE
- Fork ROCmFPX de ggml: https://github.com/HV3002/ROCmFPX
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Qwen3-ASR 1.7B (usado para las mediciones): https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio relacionado del autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
