# apozz/gnm-safetensors

## Resumen

gnm-safetensors es una conversión no oficial de los modelos de predicción de cabeza humana GNM Head v4.0 de Google, transformados de TFLite a safetensors para ejecutarse en PyTorch puro. Lo publica el usuario apozz (autor del plugin ComfyUI-GNM, que descarga estos modelos automáticamente) y deriva de tres modelos base: google/gmr-v4, google/glr-v4 y google/gnm-v4. No se ha reentrenado nada: los pesos son los originales en float32.

El paquete resuelve tres piezas distintas de un pipeline de reconstrucción facial 3D: un regresor de identidad y expresión (gmr_head_v4_0), un estimador de 729 landmarks faciales 2D con varianzas (glr_head_small_v4_0) y el modelo paramétrico de malla (gnm_head_v4_0.npz). La conversión a safetensors permite integrar estos modelos en flujos de PyTorch y ComfyUI sin depender del runtime de TFLite.

Es relevante ahora porque facilita la experimentación con el modelo GNM v4.0 de Google fuera de su entorno original, aunque no dispone de datos públicos de rendimiento, descargas ni adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de predicción de cabeza humana 3DMM; pesos originales en TFLite convertidos a PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (gmr_head_v4_0.safetensors de 1.87 GB, glr_head_small_v4_0.safetensors de 33 MB) y npz (gnm_head_v4_0.npz de 54 MB) |

## Arquitectura y entrenamiento

El repositorio contiene tres artefactos del modelo GNM Head v4.0 de Google: gmr_head_v4_0.safetensors (1.87 GB), que predice identidad, expresión, rotaciones articulares y traslación a partir de un recorte facial; glr_head_small_v4_0.safetensors (33 MB), que estima 729 landmarks faciales 2D con varianzas a partir de una imagen; y gnm_head_v4_0.npz (54 MB), el modelo paramétrico de cabeza que convierte parámetros en malla. No hay información detallada sobre la arquitectura interna, el conjunto de datos de entrenamiento, el número de tokens ni el uso de técnicas de alineación (RLHF/DPO) en la información disponible.

La conversión mantiene los pesos en float32 y almacena el grafo de operadores y el metadata.json de Google como JSON dentro de los metadatos de safetensors (claves graph y model_metadata). Esto implica que un cargador estándar de state_dict no es suficiente: se requiere tflite_graph.py del proyecto ComfyUI-GNM, que re-ejecuta el grafo con operaciones de torch. gmr_head_v4_0.safetensors expone solo la firma inference_with_camera_to_image, que recibe color_image y camera_to_image. gnm_head_v4_0.npz es idéntico byte a byte a Google v4_0/gnm_head.npz, solo renombrado.

## Capacidades

- Predicción de identidad, expresión, rotaciones articulares y traslación a partir de un recorte facial (gmr_head_v4_0).
- Estimación de 729 landmarks faciales 2D con varianzas a partir de una imagen (glr_head_small_v4_0).
- Modelo paramétrico de cabeza: conversión de parámetros a malla 3D (gnm_head_v4_0.npz).
- Integración con ComfyUI mediante el plugin ComfyUI-GNM, que descarga los modelos automáticamente.
- Ejecución en PyTorch puro sin runtime TFLite.
- No dispone de capacidades de generación de texto, tool calling ni agentes; no es un modelo de lenguaje.
- Capacidades multilingües: no aplicable / no disponible.
- No incluye funcionalidades de visión con lenguaje natural, audio ni modo de pensamiento.

## Casos de uso

- Reconstrucción facial 3D en aplicaciones de avatar: usar gmr_head_v4_0 para extraer parámetros de identidad y expresión de un recorte y gnm_head_v4_0 para generar la malla correspondiente.
- Detección de landmarks en pipelines de visión: emplear glr_head_small_v4_0 para obtener 729 puntos 2D con varianzas, útil en seguimiento facial y análisis de gestos.
- Edición y animación de rostros en ComfyUI: integrar los modelos mediante ComfyUI-GNM para flujos de generación y postprocesado con control de expresión.
- Prototipado de efectos en tiempo real: la versión small de glr (33 MB) reduce el coste de inferencia para estimación de landmarks en entornos con recursos limitados.
- Investigación en modelos paramétricos de cabeza: usar la copia npz sin modificar para evaluar GNM v4.0 con métodos propios en PyTorch.
- Conversión y portabilidad de modelos TFLite a PyTorch: reutilizar la técnica de safetensors con grafo embebido y tflite_graph.py para mover los pesos a entornos PyTorch existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: gmr_head_v4_0 trabaja con 1.87 GB de pesos en float32, por lo que requiere al menos ~2-3 GB de VRAM durante la inferencia; glr_head_small_v4_0 (33 MB) y gnm_head_v4_0.npz (54 MB) son muy ligeros.
- GPU recomendadas: no hay datos específicos; por tamaño, el componente pesado (gmr_head) funciona en GPUs consumer como RTX 3060/4060 o superiores.
- Caben en GPU consumer: el conjunto completo es viable en tarjetas con 4 GB de VRAM o más; los modelos individuales small y npz no tienen problema en CPU.
- Opciones de despliegue: PyTorch con tflite_graph.py (ComfyUI-GNM); vLLM, llama.cpp, Ollama o TGI no aplican porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible; los componentes internos solo se conocen por sus repositorios de origen (gmr-v4, glr-v4, gnm-v4).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apozz/gnm-safetensors | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face, ComfyUI-GNM |
| google/gmr-v4 | no disponible | no disponible | no disponible | no disponible | Hugging Face (original) |
| google/glr-v4 | no disponible | no disponible | no disponible | no disponible | Hugging Face (original) |
| google/gnm-v4 | no disponible | no disponible | no disponible | no disponible | Hugging Face (original) |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Google.
- No funciona con un cargador estándar de state_dict: hay que re-ejecutar el grafo guardado en metadatos con tflite_graph.py.
- solo se ha expuesto la firma inference_with_camera_to_image en gmr_head_v4_0.safetensors; otras firmas del original no están disponibles.
- Pesos en float32: no hay versiones cuantizadas ni reducidas.
- Sesgos conocidos y riesgos de alucinación: no disponible; la ficha no describe sesgos del modelo original.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con copyright de Google LLC.
- Para uso previsto, usos fuera de alcance y limitaciones oficiales, la model card remite a las fichas de Google de los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/apozz/gnm-safetensors
- ComfyUI-GNM: https://github.com/PozzettiAndrea/ComfyUI-GNM
- Repositorio de Google: https://github.com/google/GNM
- Informe técnico: https://arxiv.org/abs/2607.23687
- Modelo base google/gmr-v4: https://huggingface.co/google/gmr-v4
- Modelo base google/glr-v4: https://huggingface.co/google/glr-v4
- Modelo base google/gnm-v4: https://huggingface.co/google/gnm-v4
