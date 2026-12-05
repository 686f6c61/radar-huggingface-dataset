# agentscope-ai/Piccolo-0.8B-VL

## Resumen

Piccolo-0.8B-VL es un checkpoint de modelo visión-lenguaje publicado por agentscope-ai bajo licencia Apache 2.0. Utiliza la arquitectura `Qwen3_5ForConditionalGeneration` con una configuración de visión asociada, y se distribuye en formato Safetensors con un shard principal más un fichero `model-frozen-mtp.safetensors`, ambos referenciados por `model.safetensors.index.json`. El modelo tiene 873.438.784 parámetros totales según los pesos publicados, lo que lo sitúa en la franja sub-1B, y el repositorio ocupa 3,5 GB.

El modelo no se presenta como un generador de texto libre al uso, sino como un extractor de características y clasificador multimodal: la API de ejemplo devuelve probabilidades sobre un conjunto de opciones (`option_keys`) para preguntas de tipo "noul" sobre imágenes. Es decir, el pipeline declarado es `image-text-to-text`, pero el uso documentado es de tipo pregunta-respuesta cerrada sobre contenido visual, con integración opcional de OCR mediante PaddleOCR (PP-OCRv5 mobile det/rec).

Su relevancia actual radica en dos factores: por un lado, el tamaño reducido (menos de 1B de parámetros) permite despliegue en GPU de consumo; por otro, la inclusión de un fichero MTP congelado y de dependencias como `flash-linear-attention` y `causal-conv1d` sugiere atención lineal o híbrida, lo que reduce el coste de contexto largo. La información pública disponible es escasa: no hay model card descriptiva, ni idiomas declarados, ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con configuración de visión; posible atención lineal/híbrida por dependencias `flash-linear-attention` y `causal-conv1d`) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en Safetensors, presumiblemente bfloat16 por el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (1 shard principal + `model-frozen-mtp.safetensors`, indexados por `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, es decir, un transformer multimodal con torre de visión y cabecera condicional de generación, empaquetado con `custom_code` (requiere `trust_remote_code=True`). El repositorio incluye configuración de modelo, generación, tokenizer y processor originales, además de la plantilla de chat. La presencia de `causal-conv1d` y `flash-linear-attention` en los requisitos apunta a capas convolucionales causales y mecanismos de atención lineal, habituales en arquitecturas híbridas que buscan eficiencia en secuencias largas, aunque no se detalla la proporción de capas ni el esquema exacto.

No se publica información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. El fichero `model-frozen-mtp.safetensors` sugiere la inclusión de un módulo MTP (multi-token prediction) congelado, probablemente heredado del checkpoint base y no reentrenado. El ejemplo de uso integra un pipeline OCR externo (PaddleOCR PP-OCRv5 mobile) cargado a través del processor, lo que indica que el modelo está diseñado para operar sobre texto extraído de imágenes además de sobre la imagen en bruto.

## Capacidades

- Extracción de características multimodal (`feature-extraction`) y respuesta a preguntas visuales de opción cerrada: el modelo devuelve probabilidades por opción, no texto libre.
- Procesamiento de imágenes en base64 con formatos como PNG, a través del processor.
- Integración con OCR externo (PaddleOCR PP-OCRv5 mobile det/rec) para preguntas sobre texto contenido en imágenes, como facturas o documentos.
- Preguntas de verificación binaria o de elección entre opciones (p. ej. "¿contiene la imagen la palabra 'Invoice'?").
- Conversacional según el tag del repositorio, aunque el ejemplo documentado no muestra generación multi-turno.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Modo thinking, visión, audio u otras capacidades especiales: solo visión confirmada; el resto no disponible.

## Casos de uso

- Verificación documental automatizada: comprobar la presencia de campos concretos (por ejemplo, la palabra "Invoice", un número de referencia o un importe) en imágenes de facturas, usando el pipeline OCR más la pregunta de opción cerrada. El tamaño sub-1B permite ejecutarlo en la misma GPU que el resto del pipeline de ingesta.
- Clasificación de imágenes por pregunta: en lugar de entrenar un clasificador específico, formular preguntas de elección múltiple sobre la imagen y quedarse con la opción de mayor probabilidad. Útil para triaje rápido de contenido visual en lotes.
- Extracción de features para búsqueda multimodal: usar el modelo en modo `feature-extraction` para generar representaciones de imagen-texto que alimenten un índice vectorial, con coste de cómputo bajo por su tamaño.
- Preprocesado en pipelines de agentes: actuar como primer filtro visual (¿la imagen es relevante?, ¿contiene texto?, ¿qué tipo de documento es?) antes de invocar modelos mayores, reduciendo coste y latencia en cadenas multi-agente.
- Automatización de back-office con documentos escaneados: combinado con OCR, responder preguntas cerradas sobre albaranes, recibos o formularios para enrutarlos al departamento correcto sin intervención humana.
- Despliegue en edge o GPU de consumo: con menos de 900M de parámetros, cabe en tarjetas de gama media para prototipos de visión por computador en local, útil en entornos con restricciones de privacidad donde no se pueden enviar imágenes a la nube.
- Evaluación comparativa de OCR: al integrar PaddleOCR de forma nativa en el processor, sirve para medir la calidad de distintos reconocedores sobre la misma tarea de pregunta visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 873M de parámetros en bfloat16, los pesos ocupan aproximadamente 1,75 GB; sumando overhead de activaciones, processor y OCR, un cálculo conservador sitúa el consumo en torno a 3-5 GB en GPU, aunque esta cifra es una estimación y no un dato del autor.
- GPU recomendadas: el ejemplo oficial requiere una GPU con CUDA. Por tamaño, una RTX 4090, RTX 3090, A100 o H100 son sobradas; también debería caber en GPUs de consumo de 8 GB o más.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier tarjeta con 8 GB o más de VRAM, incluidas RTX 3060/4060 y superiores.
- Opciones de despliegue: el ejemplo usa `transformers` (versión 5.19.0) con `AutoModel` y `AutoProcessor`, `trust_remote_code=True`, `dtype=torch.bfloat16` y `attn_implementation="sdpa"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; dado el uso de `custom_code` y de un formato de petición propio (payload con `state`, `questions`, `assets`), la integración con esos motores no está garantizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Piccolo-0.8B-VL | 873M | no disponible | Apache 2.0 | Multimodal con salida de probabilidades por opción y OCR integrado |
| Qwen2.5-VL-3B | ~3B | 32k (aprox., según familia Qwen2.5-VL) | Apache 2.0 | Generación de texto libre multimodal; mayor tamaño |
| SmolVLM-500M | ~500M | 8k (aprox., según familia SmolVLM) | Apache 2.0 | Multimodal pequeño orientado a generación; sin OCR integrado documentado |

La comparación con Qwen2.5-VL-3B y SmolVLM-500M es orientativa por categoría (modelos visión-lenguaje de tamaño reducido); no se dispone de datos de rendimiento de Piccolo-0.8B-VL para comparar en benchmarks. Los datos de contexto de los modelos alternativos provienen de sus familias respectivas y pueden variar según la variante concreta.

## Limitaciones y advertencias

- La información pública es muy escasa: no hay model card descriptiva, ni idiomas declarados, ni benchmarks, ni detalles de entrenamiento. Evaluar su calidad en producción requiere pruebas propias.
- El uso documentado devuelve probabilidades sobre opciones predefinidas, no texto generado; no debe asumirse que funciona como un chatbot multimodal estándar sin validación.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica ejecutar código del autor y revisar su procedencia antes de desplegar.
- Dependencias muy específicas y recientes (`transformers==5.19.0`, `torch>=2.11`, `causal-conv1d==1.7.0`, `flash-linear-attention>=0.6.0`) que pueden complicar la instalación y la compatibilidad con entornos existentes.
- El ejemplo de la model card referencia una ruta `models/Piccolo-9B-VL`, distinta del checkpoint de 0,8B; puede tratarse de un error de documentación y conviene verificarlo antes de reutilizar el código.
- Riesgo de alucinación: no evaluado ni documentado; en tareas de verificación documental, un falso positivo o negativo tiene consecuencias directas.
- Sesgos conocidos: no disponibles; al no documentarse la composición del dataset, no se pueden anticipar sesgos de dominio, idioma o demografía.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las dependencias externas (PaddleOCR, flash-linear-attention, causal-conv1d) tienen sus propias licencias que deben revisarse por separado.
- El OCR se carga desde repositorios externos de PaddlePaddle; su calidad condiciona el rendimiento en preguntas sobre texto en imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentscope-ai/Piccolo-0.8B-VL
- OCR detector (PaddleOCR PP-OCRv5 mobile det): https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_safetensors
- OCR recognizer (PaddleOCR en PP-OCRv5 mobile rec): https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec_safetensors
- Repositorio de flash-linear-attention: no disponible en la información proporcionada
- Paper, blog o demo del modelo: no disponible en la información proporcionada
