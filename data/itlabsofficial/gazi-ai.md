# itlabsofficial/gazi-ai

## Resumen

Gazi AI es un proyecto publicado por el usuario itlabsofficial (IT Labs AI) en Hugging Face bajo licencia Apache 2.0. El repositorio se presenta como un conjunto de binarios de lanzamiento oficiales y pesos de modelo firmados con Ed25519 en formato propietario `.gazi`, que incluyen tres componentes: Gazi AI, Frankenstein (Gazi Hybrid v7) y Gazi Core (Qwen 4 MoE). El tamaño total del repositorio es de 3,5 GB, aunque los archivos descritos en la model card suman más de 40 GB, lo que constituye una inconsistencia destacable.

La model card describe una arquitectura denominada "MoE-SynapSuture", un contenedor firmado de Qwen 4 MoE con visión, MTP (multi-token prediction) y PLE, y una ventana de contexto declarada entre 131K y 1,5M tokens. También menciona un modelo híbrido "Frankenstein" que combinaría Qwen 3.8 180B, Qwen 3.6 y Korpus AI. No se aportan detalles verificables sobre el entrenamiento, el número de parámetros, la composición del dataset ni resultados de benchmarks.

La relevancia del proyecto es dudosa: el repositorio no contiene pesos en formatos estándar (safetensors, GGUF), no ofrece pipeline declarado, no especifica idiomas soportados y no presenta documentación técnica reproducible. Los datos disponibles son insuficientes para evaluar el modelo con rigor, y varias afirmaciones de la model card no son verificables a partir de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE-SynapSuture (según model card); contenedor Qwen 4 MoE para Gazi Core |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131K–1.5M (según model card) |
| Tipos de cuantizacion | no disponible (se mencionan motores `q4_cuda` y `q36_fast_cuda` sin detalle) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.gazi` (contenedor propietario firmado con Ed25519); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe una arquitectura denominada "MoE-SynapSuture", presentada como mixtura de expertos híbrida, y remite a un paper en Zenodo (DOI 10.5281/zenodo.24791700) para los detalles. El componente Gazi Core se describe como un contenedor Qwen 4 MoE con visión, MTP y PLE, mientras que Frankenstein (Gazi Hybrid v7) se describe como un híbrido de Qwen 3.8 180B, Qwen 3.6 y Korpus AI. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares.

No se documentan innovaciones técnicas verificables más allá de las menciones a MTP (multi-token prediction), PLE y la firma Ed25519 de los contenedores. La información disponible no permite confirmar la arquitectura real, el proceso de entrenamiento ni la procedencia de los pesos.

## Capacidades

- Generación de texto y razonamiento: declarado de forma genérica en la model card, sin detalles.
- Capacidades multimodales (visión): mencionadas para Gazi Core y Frankenstein.
- MTP (multi-token prediction): mencionado como característica del contenedor.
- Contexto largo: se declara una ventana de 131K a 1,5M tokens.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluación experimental de arquitecturas MoE: el modelo podría emplearse en entornos de investigación para estudiar el comportamiento de la propuesta MoE-SynapSuture, siempre que se consiga ejecutar el contenedor `.gazi` con el motor propietario incluido en los binarios.
- Procesamiento de documentos extensos: la ventana declarada de hasta 1,5M tokens permitiría, en teoría, analizar corpus largos en una sola pasada, aunque no hay evidencia publicada de que funcione a esa escala.
- Análisis de imágenes combinado con texto: las capacidades de visión declaradas permitirían tareas de descripción o extracción de información de imágenes, sujetas a validación empírica.
- Desarrollo de prototipos en local: los binarios Windows y Linux incluyen un motor CUDA 12.8 nativo que podría usarse para probar el modelo en estaciones de trabajo con GPU NVIDIA.
- Integración en un IDE de escritorio: la model card menciona un "desktop IDE" portable, lo que sugiere un uso como asistente de código integrado, aunque no se documenta soporte de tool calling.
- Investigación sobre formatos de pesos firmados: el uso de contenedores `.gazi` con firma Ed25519 podría interesar a quienes estudian cadena de suministro y verificación de artefactos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los contenedores declarados pesan 18,26 GiB (Gazi Core) y 16,76 GiB (Frankenstein), lo que sugiere requisitos de al menos 20-24 GB de VRAM en el formato entregado, sin margen para caché KV.
- GPU recomendadas: no disponible. El motor nativo se compila para CUDA 12.8, por lo que se requiere una GPU NVIDIA compatible.
- ¿Cabe en GPU de consumo? Posiblemente en RTX 3090/4090 (24 GB) para el contenedor de 16,76 GiB, pero no está confirmado ni documentado.
- Opciones de despliegue: solo se mencionan los binarios propios (Windows x64 portable y Linux AppImage) con motores `q4_cuda.dll` y `q36_fast_cuda.dll`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no permite identificar modelos comparables con datos verificables de parámetros, contexto o rendimiento. El proyecto declara basarse en familias Qwen (Qwen 3.6, Qwen 3.8 180B, Qwen 4), pero no se aportan especificaciones que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Inconsistencia de tamaño: el repositorio declara 3,5 GB, pero los archivos descritos en la model card suman más de 40 GB. No está claro qué contiene realmente el repositorio.
- Formato propietario: los pesos se distribuyen en contenedores `.gazi` firmados, no en safetensors ni GGUF, lo que impide su uso con herramientas estándar del ecosistema.
- Falta de documentación técnica: no se especifican parámetros, dataset, proceso de entrenamiento ni idiomas.
- Ausencia de benchmarks: no hay evidencia publicada de rendimiento.
- Riesgo de alucinación: no evaluable sin datos, pero la falta de validación externa es un factor de riesgo.
- Licencia Apache 2.0 declarada, pero la combinación con pesos de terceros (Qwen, Korpus AI) puede introducir obligaciones adicionales no aclaradas.
- Dependencia de binarios propietarios: el uso requiere ejecutar motores CUDA precompilados de origen no auditado, lo que supone un riesgo de seguridad en producción.
- Fecha de creación futura (2026-12-08) en los metadatos de Hugging Face, lo que resulta anómalo y sugiere posibles errores de publicación o datos no fiables.
- Cero descargas y cero likes: no hay comunidad ni validación por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/itlabsofficial/gazi-ai
- Sitio web oficial: https://itlabsai.com
- Repositorio GitHub: https://github.com/ITLABSofficial/gazi-ai
- Paper MoE-SynapSuture (Zenodo): https://doi.org/10.5281/zenodo.24791700
