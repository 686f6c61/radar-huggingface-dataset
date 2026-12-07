# 21amd21/smaug-ai-image-detector-web

## Resumen

Smaug AI Image Detector, web build es una versión cuantizada y lista para navegador del modelo abacusai/Smaug-AI-Image-Detector de Abacus.AI. Su tarea es la clasificación binaria de imágenes: estimar la probabilidad de que una imagen haya sido generada por IA. El autor de esta conversión es 21amd21, que ha empaquetado el modelo en formato ONNX para ejecutarlo con onnxruntime-web mediante WebGPU o WebAssembly, de modo que la inferencia ocurre íntegramente en el dispositivo del usuario sin enviar imágenes a un servidor.

El cambio principal respecto al original es la reducción de tamaño: de 880 MB a 181 MB, combinando pesos en 4 bits (MatMulNBits, bloque 64, simétrico) con capas de visión en 8 bits. Además se ha eliminado la parte textual del modelo base (EmbeddingGemma-2), conservando solo la torre de visión y los tokens fijos alrededor de la imagen. El resultado son 289 M de parámetros frente a los 439 M del original, con una pérdida de calidad mínima según las pruebas del autor.

Es relevante porque permite desplegar detección de imágenes generadas por IA en el navegador, sin infraestructura de servidor, con una latencia de aproximadamente 0,65 s por imagen (un recorte) o 1,7 s (tres recortes) en WebGPU sobre un PC de gama media. La licencia Apache-2.0 facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión derivado de EmbeddingGemma-2 (torre de visión, sin vocabulario textual) |
| Parámetros totales | 289 M (frente a 439 M del modelo original) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 528 × 528 px por recorte) |
| Tipos de cuantización | 4 bits (MatMulNBits, bloque 64, simétrico) y 8 bits (DequantizeLinear, por canal de salida) en capas de visión 8 a 11 |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo preoptimizado con ONNX Runtime, nivel básico) |

## Arquitectura y entrenamiento

El modelo es una conversión del detector original de Abacus.AI, construido sobre EmbeddingGemma-2. La modificación clave es la eliminación del vocabulario textual de 262 000 tokens, que no se utiliza para imágenes: los cuatro tokens fijos alrededor de la imagen (BOS, inicio de imagen, fin de imagen, EOS) se han incrustado directamente en el grafo. La tabla de posiciones de parches se recorta a las 33 filas que requiere un recorte de 528 px. La entrada es un tensor float32 de forma `[n, 3, 528, 528]` con valores RGB entre 0 y 1, y la salida son logits float32 de forma `[n]`.

La cuantización es mixta: 4 bits en todo el modelo salvo las capas de visión 8 a 11, que se mantienen en 8 bits porque las pruebas del autor mostraron que son las que pierden calidad con 4 bits. El grafo se exporta con opset 18 y atención eager, y se preoptimiza con ONNX Runtime en nivel básico (`ORT_ENABLE_BASIC`). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO, ya que la model card de esta conversión no lo detalla.

## Capacidades

- Clasificación binaria de imágenes: distingue imágenes generadas por IA de fotografías reales mediante una puntuación de probabilidad.
- Detección de imágenes de generadores recientes: el autor reporta pruebas con GPT-Image 2, Nano Banana Pro, Midjourney 7, FLUX.2, Seedream 5, Sora 2 y Veo 3.
- Detección de deepfakes y contenido sintético (etiquetas del repositorio).
- Ejecución en navegador con onnxruntime-web mediante WebGPU o WebAssembly.
- Procesamiento multirrecorte: admite 1 recorte (centro, más rápido) o 3 recortes (inicio, centro y fin del lado largo, más preciso).
- Entrada de imagen con orientación EXIF respetada (`imageOrientation: "from-image"`).
- Sin capacidades de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo: es un clasificador de imagen puro.

## Casos de uso

- Moderación de contenido en aplicaciones web: el modelo puede ejecutarse en el cliente para marcar imágenes sospechosas de ser generadas por IA antes de subirlas, sin coste de servidor ni envío de datos personales.
- Verificación de autenticidad en plataformas de noticias o redes sociales: integrado como paso de previsualización en el navegador, ofrece al usuario una probabilidad orientativa antes de publicar una imagen.
- Herramientas de periodismo y fact-checking: permite a redactores comprobar rápidamente capturas y fotos recibidas, con la advertencia de que la puntuación es una probabilidad y no una prueba.
- Extensiones de navegador: al ser ONNX y ejecutarse con WebGPU, puede empaquetarse en una extensión que analice imágenes de una página bajo demanda.
- Protección de menores y filtrado de contenido sintético: clasificación local de imágenes en entornos educativos o familiares sin depender de servicios externos.
- Evaluación de datasets: etiquetado automático de grandes colecciones de imágenes para separar muestras reales de sintéticas antes de entrenar otros modelos.
- Demostraciones y prototipos: la demo pública en utilitydone.com permite validar el comportamiento del modelo sin escribir código.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 300 imágenes de OpenFake (130 reales, 170 generadas por IA), comparando con el modelo original:

| Métrica | Original (880 MB) | Esta versión (181 MB) |
|---|---|---|
| AUC | 0,950 | 0,937 |
| Imágenes IA detectadas (score > 0,5) | 110 / 170 | 110 / 170 |
| Fotos reales marcadas como IA (score > 0,5) | 2 / 130 | 1 / 130 |

El autor indica que los veredictos cambiaron en 5 de 300 imágenes, todas cerca del umbral 0,5, y que el desplazamiento medio de probabilidad fue de 0,022. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un clasificador de imagen.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en el navegador y ocupa aproximadamente 181 MB de memoria al cargarse.
- GPU recomendadas: cualquier GPU compatible con WebGPU en Chrome (integrada o dedicada); en WebAssembly funciona sin GPU pero con latencia mucho mayor.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con soporte WebGPU; también en equipos sin GPU mediante WebAssembly.
- Opciones de despliegue: onnxruntime-web 1.31.1 o superior (WebGPU o WebAssembly); el grafo ya está optimizado, por lo que conviene usar `graphOptimizationLevel: "disabled"` para cargar más rápido.
- Latencia y throughput: en Chrome sobre un PC de gama media, unos 24 s de carga inicial y después 1,7 s por imagen con WebGPU y 3 recortes, o 0,65 s con 1 recorte. El fallback WebAssembly es mucho más lento: unos 19 s por imagen con 1 recorte y un solo hilo, por lo que se recomienda usar varios hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | AUC reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 21amd21/smaug-ai-image-detector-web | 289 M | 528 × 528 px por recorte | 0,937 (OpenFake, 300 imágenes) | Apache-2.0 | Hugging Face, ONNX para navegador |
| abacusai/Smaug-AI-Image-Detector | 439 M | 528 × 528 px por recorte | 0,950 (mismo test) | Apache-2.0 | Hugging Face |
| Detectores de imágenes IA genéricos (p. ej. modelos de clasificación de la familia ViT) | no disponible | variable | no disponible | variable | Hugging Face |

La comparación directa más fiable es con el modelo original del que deriva, ya que el autor no ofrece comparativas con otros detectores. No se dispone de datos verificados de alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- La puntuación es una probabilidad, no una prueba: el propio autor advierte que no debe usarse como única evidencia en decisiones que afecten a personas.
- Puede fallar con imágenes de generadores nuevos, imágenes muy editadas o comprimidas, y capturas de pantalla.
- Falsos positivos: en las pruebas, aproximadamente 1 de cada 130 fotos reales se marcó como IA.
- Diferencias de preprocesado: el original usa remuestreo Lanczos y el navegador usa suavizado de alta calidad, por lo que las puntuaciones pueden variar ligeramente.
- Requiere onnxruntime-web 1.31.1 o superior para WebGPU; versiones anteriores devuelven puntuaciones incorrectas en WebGPU (WebAssembly es correcto en ambas).
- El fallback WebAssembly es muy lento (del orden de decenas de segundos por imagen), lo que limita su uso interactivo sin GPU.
- No procesa texto ni otros idiomas: es exclusivamente un clasificador de imagen.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/21amd21/smaug-ai-image-detector-web
- Modelo base: https://huggingface.co/abacusai/Smaug-AI-Image-Detector
- Demo pública: https://utilitydone.com/ai-image-detector
- Dataset de evaluación OpenFake: https://huggingface.co/datasets/ComplexDataLab/OpenFake
- onnxruntime-web en CDN: https://cdn.jsdelivr.net/npm/onnxruntime-web@1.31.1/dist/ort.webgpu.min.mjs
