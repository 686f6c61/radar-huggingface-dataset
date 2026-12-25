# litert-community/Qwen3.5-4B-3D-Coder

## Resumen

Qwen3.5-4B-3D-Coder es un ajuste fino de Qwen/Qwen3.5-4B realizado por CCORE y centrado en la generación de código para escenas 3D interactivas en Three.js: a partir de una descripción textual produce un único archivo HTML autocontenido. La versión documentada aquí es la conversión a LiteRT-LM (`.litertlm`) publicada por litert-community para ejecución en dispositivo (móviles Android, iPhone, macOS), no la publicación oficial de Qwen.

El modelo base tiene 32 capas decodificadoras que alternan tres capas de Gated DeltaNet (atención lineal) con una capa de atención completa, tamaño oculto de 2560, 16 cabezas de consulta y 4 de KV de 256 dimensiones en las capas de atención completa, y un vocabulario enlazado de 248.320 entradas. El paquete LiteRT-LM pesa alrededor de 2,7 GB y soporta ventanas de contexto de 16.384 o 32.768 tokens según la variante.

Es relevante porque demuestra un flujo de trabajo de cuantización mixta int4 con compuestos GPU para inferencia local de modelos de código con contexto largo, con licencia Apache-2.0 y sin dependencia de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 capas decodificadoras (3x Gated DeltaNet / atención lineal + 1x atención completa), tamaño oculto 2560, 16 cabezas de consulta y 4 de KV (dim. 256) en capas de atención completa |
| Parametros totales | No disponible explícitamente; el identificador indica 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 o 32.768 tokens según archivo |
| Tipos de cuantizacion | Mixta int4 (`mixed_int4`) en los cuatro `.litertlm` publicados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el repositorio original usa safetensors |
| Vocabulario | 248.320 entradas, enlazado |
| Vision encoder | No convertido en esta versión (solo texto) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B combina capas de atención lineal (Gated DeltaNet) con capas de atención completa en una proporción 3:1, lo que reduce coste de memoria del caché KV frente a un Transformer denso con atención completa en todas las capas. Según el informe técnico de CCORE, el ajuste se hizo con fine-tuning completo de los parámetros del lenguaje, con el codificador de visión congelado, seguido de una etapa corta con LoRA. El conjunto de entrenamiento es `ccore/ThreeJS-3D-Scenes`: 3.933 escenas de entrenamiento (cada una con prompt, traza de razonamiento completa y HTML final) y 213 escenas de validación excluidas de las actualizaciones de pesos. No se indica número de tokens de entrenamiento ni uso de RLHF/DPO.

La conversión a LiteRT-LM se generó con litert-torch (commit 115a1360) y el parche de Qwen3.5 de hf-to-litertlm para LiteRT-LM 0.19.0; los archivos GPU requieren LiteRT-LM 0.20.0 o posterior. Las variantes `gpu_composite` reorganizan los pesos en un grafo con operaciones compuestas GPU. Esta conversión incluye solo el decodificador de texto y declara `supports_thinking: false`; la plantilla inserta una traza de razonamiento vacía mediante etiquetas think y el parámetro `enable_thinking` no tiene efecto.

## Capacidades

- Generación de código para escenas interactivas 3D en Three.js: produce un HTML autocontenido desde una descripción textual.
- Capacidad de código general heredada de Qwen3.5-4B, orientada a HTML, JavaScript y Three.js.
- Soporte de conversaciones de contexto largo: 16.384 o 32.768 tokens según el archivo elegido.
- Inferencia 100% local en dispositivo (texto a texto), sin nube.
- Modo de pensamiento deshabilitado en esta conversión; la plantilla emite trazas vacías con etiquetas think.
- Sin capacidades de visión en esta conversión (codificador congelado y no convertido).
- Soporte de muestreo y generación autoregresiva estándar vía LiteRT-LM.
- No se documenta soporte de tool calling, function calling ni orquestación de agentes.

## Casos de uso

- Generación de escenas 3D educativas en el navegador: el modelo recibe una descripción textual de una escena y devuelve un HTML autocontenido con Three.js listo para visualizar en un navegador, útil en materiales didácticos de geometría, física o visualización científica.
- Prototipado rápido de demos 3D en aplicaciones web: el modelo permite a un desarrollador obtener una escena Three.js funcional sin escribir el código desde cero, integrándola directamente como página estática.
- Asistencia creativa offline en dispositivos móviles: gracias a los 2,7 GB del paquete `.litertlm`, la generación de escenas 3D funciona completamente en un teléfono Android o iPhone, sin conexión, útil en contextos de campo o con restricciones de privacidad.
- Edición y retitulado de escenas existentes: el modelo puede recibir un archivo HTML o una descripción amplia (por encima de 16.384 tokens con la variante de 32K) y modificarlo; la documentación cita una ejecución en la que retituló un archivo de 1.108 líneas manteniendo el resto intacto.
- Generación de recursos didácticos para cursos de programación 3D: instructores pueden crear ejemplos reproducibles en Three.js describiendo la escena en lenguaje natural, aprovechando la ventana de hasta 32.768 tokens para incluir descripciones y código previos.
- Integración en toolchains de escritorio macOS: mediante el paquete `litert-lm` 0.20.1 o posterior, se puede usar como backend local de generación de escenas desde scripts en Python, útil en pipelines de generación de contenido web o demos técnicas.
- Evaluación local de modelos de código en el borde: el paquete permite medir latencia y calidad de modelos de 4B cuantizados en hardware móvil, útil para estudios comparativos de despliegue en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion del repositorio solo reporta comprobaciones cualitativas: en macOS con `litert-lm` 0.20.1, tanto el archivo GPU de 16K como el de 16K estándar pasaron 5 de las 10 escenas de la comprobación propia; en el archivo GPU de 32K, una ejecución superó los 16.384 tokens (25.500 en total) y devolvió el archivo con solo el título cambiado. La velocidad reportada es de 14,8 tokens/s en CPU de un Mac Studio (Apple M4 Max) con el archivo de 16K y `litert-lm` 0.19.0 (1.024 tokens de prefill, 256 generados, 2026-11-02).

## Requisitos de hardware

- VRAM/RAM: aproximadamente 2,7 GB para los pesos de cualquiera de los cuatro archivos `.litertlm` (2,69 a 2,77 GB según variante); a esto se suma el caché KV para 16.384 o 32.768 tokens.
- Dispositivos probados por el autor: Pixel 11 Pro (16 GB) con `max_num_tokens` 16.384; Snapdragon Galaxy S26 (12 GB) obligado a `max_num_tokens` 8.192 porque a 16.384 la memoria disponible bajó de 1 GB y la ejecución se detuvo; Mac Studio con CPU Apple M4 Max a 14,8 tok/s.
- iPhone: no probado por el autor; la documentación recomienda el archivo sin `gpu_composite` para iPhone o CPU.
- GPU recomendadas: GPU de Android, GPU de Mac (vía WebGPU en el paquete PyPI de `litert-lm`), CPU de Mac y Apple Silicon; también se recomienda la CPU para iPhone.
- La ventana de 32K con archivo GPU requiere LiteRT-LM 0.20.1 o posterior en Mac; en Android solo se ha probado el archivo GPU de 16K.
- Opciones de despliegue: LiteRT-LM (paquete `litert-lm` 0.19.0/0.20.0/0.20.1/0.21.0 en Python 3.10+), CLI en C++ de LiteRT-LM v0.20.2 en Android. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Limitación práctica: en Galaxy S26 con `max_num_tokens` 8.192, una escena completa puede no caber (5 de las 10 escenas probadas en Mac superaron los 8.192 tokens, hasta 12.230); el CLI de Android tiene un límite fijo de 10 minutos por ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-3D-Coder (LiteRT-LM, este) | ~4B (identificador) | 16.384 o 32.768 tokens | Apache-2.0 | `.litertlm` en HF; en dispositivo | Solo texto; ajuste específico para escenas Three.js; cuantización int4 mixta |
| ccore/Qwen3.5-4B-3D-Coder (original safetensors) | ~4B | Configurable en el modelo base | Apache-2.0 | Safetensors en HF | Incluye codificador de visión congelado en el ajuste; servidor/GPU |
| Qwen/Qwen3.5-4B (base oficial) | ~4B | No disponible en esta ficha | No disponible en esta ficha | HF | Modelo base oficial de Qwen; sin el ajuste específico de Three.js |
| Otros modelos de código 3D/Three.js | No disponible | No disponible | No disponible | No disponible | No se identifican comparables en la información proporcionada |

## Limitaciones y advertencias

- Es una conversión no oficial: los archivos `.litertlm` solo contienen el decodificador de texto; el codificador de visión no está convertido y el modelo no admite entrada multimodal en esta versión.
- El modo de pensamiento está deshabilitado (`supports_thinking: false`); `enable_thinking` no tiene efecto y la plantilla inserta trazas vacías con etiquetas think.
- En dispositivos con 12 GB o menos (como el Galaxy S26), hay que reducir `max_num_tokens` a 8.192; incluso así, las escenas completas pueden superar el límite de la ventana (hasta 12.230 tokens observados), lo que provoca truncamiento.
- El CLI de Android tiene un límite fijo de 10 minutos por ejecución; una escena completa puede no terminar dentro de ese tiempo.
- El comportamiento en iPhone no está validado por el autor; la recomendación es usar el archivo sin `gpu_composite` en ese caso.
- La evaluación cualitativa propia del autor aprueba 5 de las 10 escenas de su comprobación; los resultados pueden variar según prompt y dispositivo.
- Riesgo de alucinación de APIs de Three.js o de código no ejecutable: no se publican benchmarks cuantitativos.
- Idiomas soportados no disponibles; se desconoce el grado de calidad multilingüe fuera del inglés.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones habituales de atribución y distribución de la licencia; los archivos `gpu_composite` requieren LiteRT-LM 0.20.0 o superior.
- No se documenta soporte de tool calling ni de agentes; si se necesita, hay que comprobarlo específicamente en LiteRT-LM.

## Enlaces

- Repositorio LiteRT-LM en Hugging Face: https://huggingface.co/litert-community/Qwen3.5-4B-3D-Coder
- Modelo original (safetensors): https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Informe técnico: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder/blob/main/Qwen3.5-4B-3D-Coder_Technical_Report.pdf
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.5-4B
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- hf-to-litertlm (conversión): https://github.com/john-rocky/hf-to-litertlm
- Archivo 16K: https://huggingface.co/litert-community/Qwen3.5-4B-3D-Coder/blob/main/Qwen3.5-4B-3D-Coder_mixed_int4_ekv16384.litertlm
- Archivo 32K: https://huggingface.co/litert-community/Qwen3.5-4B-3D-Coder/blob/main/Qwen3.5-4B-3D-Coder_mixed_int4_ekv32768.litertlm
- Archivo GPU 16K: https://huggingface.co/litert-community/Qwen3.5-4B-3D-Coder/blob/main/Qwen3.5-4B-3D-Coder_mixed_int4_ekv16384_gpu_composite_v0200.litertlm
- Archivo GPU 32K: https://huggingface.co/litert-community/Qwen3.5-4B-3D-Coder/blob/main/Qwen3.5-4B-3D-Coder_mixed_int4_ekv32768_gpu_composite_v0200.litertlm
