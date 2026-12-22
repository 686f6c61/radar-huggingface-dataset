# ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF

## Resumen

Huihui-gemma-4-12B-it-abliterated-i1-GGUF es una cuantización en formato GGUF del modelo Huihui-gemma-4-12B-it-abliterated, una variante "abliterated" (sin las capas de rechazo habituales) del Gemma 4 12B Unified de Google. El repositorio lo publica ggufvault y emplea cuantización con matriz de importancia (imatrix) en los niveles IQ4_NL e IQ4_XS, pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo original tiene 11.907.350.576 parámetros (11,96B) y una arquitectura multimodal `Gemma4UnifiedForConditionalGeneration` (etiqueta `gemma4_unified`) que acepta texto e imagen como entrada. La cuantización i1-GGUF reduce el peso del repositorio a 21,3 GB, manteniendo una plantilla de chat Jinja2 de 17.466 caracteres compatible con `--jinja`.

Su relevancia radica en ofrecer una versión local, sin censura y multimodal de un modelo de 12B con resultados de referencia sólidos en razonamiento, código y visión, así como en contexto largo (MRCR v2 a 128k del 43,4% en la versión 12B Unified).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), multimodal texto-imagen |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la tabla de benchmarks incluye evaluación a 128k) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix, tensor-locked `kaggle_27b_q8`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La arquitectura es `Gemma4UnifiedForConditionalGeneration`, una variante unificada de Gemma 4 que procesa entradas de texto e imagen (pipeline `image-text-to-text`, tag `any-to-any`). El modelo base es la variante "abliterated" de huihui-ai, derivada a su vez de google/gemma-4-12B-it, en la que se ha eliminado (abliteration) la dirección de rechazo para reducir las negativas a peticiones.

La cuantización se realizó con llama.cpp usando una matriz de importancia (imatrix) calibrada sobre el corpus `bartowski_v6`, compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre chat multiturno, llamadas a herramientas, razonamiento matemático y código. El repositorio incluye el archivo `imatrix.dat` para reproducibilidad. No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento (etiquetas think) en el modelo base.
- Procesamiento de imágenes (image-text-to-text): descripción, preguntas visuales, OCR y matemáticas visuales.
- Capacidades de audio según la tabla de benchmarks del modelo base (CoVoST, FLEURS).
- Generación de código y matemáticas (LiveCodeBench, AIME, Codeforces, GSM8K en calibración).
- Soporte de tool calling / function calling, reflejado en la plantilla Jinja2 con formateo de parámetros y en la evaluación Tau2.
- Contexto largo: evaluación en MRCR v2 a 128k.
- Multilingüe (evaluado en MMMLU).
- Variante "abliterated": menor tasa de rechazos a peticiones, orientada a uso sin censura.

## Casos de uso

- Asistente local sin conexión: despliegue en Ollama o LM Studio en un equipo con GPU de consumo para conversaciones multiturno con plantilla Gemma 4 Turn Format.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con llamadas a herramientas (tool calling) gracias a la plantilla Jinja2 con formateo de parámetros.
- Generación de código en producción: integración en pipelines de CI/CD mediante llama.cpp o servidores compatibles con la API de OpenAI (`endpoints_compatible`).
- Análisis de documentos e imágenes: extracción de texto (OCR) y preguntas sobre capturas o PDF escaneados, dado el soporte image-text-to-text.
- Investigación en seguridad y alineación: estudio del efecto de la abliteración comparando respuestas con el Gemma 4 12B original.
- Razonamiento matemático asistido: resolución de problemas paso a paso con modo de pensamiento y calibración específica en GSM8K.
- Despliegue en entornos con recursos limitados: cuantizaciones IQ4_NL/IQ4_XS para reducir VRAM manteniendo calidad aceptable.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base google/gemma-4-12B-it antes de la cuantización y la abliteración. No se han publicado resultados de benchmarks del modelo cuantizado en la información disponible.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro (visión) | 69,1% | 73,8% | 76,9% | 49,7% |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST (audio) | 38,5 | - | - | - |
| FLEURS (menor es mejor) | 0,069 | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

## Requisitos de hardware

- VRAM estimada: con cuantización IQ4_XS/IQ4_NL, el peso ronda los 6-7 GB para 11,96B parámetros; el repositorio completo ocupa 21,3 GB porque incluye varios archivos. Se recomienda al menos 8 GB de VRAM para inferencia con contexto moderado y 12-16 GB para contexto largo.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso local; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando las cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (GGUF i1) | 11,96B | no disponible (evaluado a 128k) | apache-2.0 | GGUF IQ4_NL/IQ4_XS | Abliterated, multimodal, sin censura |
| Gemma 4 12B Unified (original) | ~12B | no disponible (evaluado a 128k) | apache-2.0 | safetensors/GGUF | Con capas de rechazo, referencia de benchmarks |
| Gemma 4 26B A4B | 26B (A4B, MoE) | no disponible | apache-2.0 | safetensors/GGUF | Mayor rendimiento en benchmarks, más recursos |
| Gemma 3 27B | 27B | no disponible | apache-2.0 | safetensors/GGUF | Generación anterior, peor en razonamiento y código |

## Limitaciones y advertencias

- La abliteración elimina las capas de rechazo: el modelo puede generar contenido dañino, sesgado o inapropiado sin filtros; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- La cuantización a 4 bits (IQ4_NL/IQ4_XS) introduce pérdida de precisión frente al modelo original; los benchmarks mostrados son del modelo base sin cuantizar.
- Riesgo de alucinación inherente a los modelos de 12B, especialmente en tareas de conocimiento complejo (HLE no tools del 5,2% en la referencia).
- Idiomas soportados no disponibles; la calidad multilingüe puede variar.
- Aunque la licencia es apache-2.0, el modelo base proviene de Gemma 4 de Google y de la variante abliterated de huihui-ai; conviene revisar las condiciones de uso de los modelos originales antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad de la cuantización.
- Contexto máximo no documentado explícitamente; la evaluación a 128k sugiere soporte largo, pero debe verificarse en la configuración de llama.cpp.

## Enlaces

- [Hugging Face: ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF](https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF)
- [Modelo base: huihui-ai/Huihui-gemma-4-12B-it-abliterated](https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated)
- [Modelo upstream: google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it)
- [Cuantizaciones K-Quants estándar: ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF](https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [imatrix.dat](https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF/resolve/main/imatrix.dat)
- [Perfil de ggufvault](https://huggingface.co/ggufvault)
