# melmass/triposg-mlx

## Resumen

TripoSG para MLX es una conversión a float16 del modelo TripoSG de VAST-AI, orientada a su uso en Apple Silicon mediante el framework MLX. TripoSG es un modelo generativo de imagen a malla 3D que, a partir de una imagen de un objeto recortada, produce la malla completa del objeto. La conversión la mantiene el desarrollador melmass como parte del port swift-toys (`MLXShapes.TripoSG`), no el equipo original de VAST-AI.

El pipeline combina tres componentes: un codificador de imagen DINOv2 ViT-L/14 que extrae las características visuales, un transformer de difusión con flujo rectificado (`TripoSGDiTModel`, 21 bloques de anchura 2048) que muestrea 2048 latentes de forma, y un VAE cuyo decodificador convierte esos latentes en valores de ocupación consultados sobre una rejilla para extraer la malla final.

Es relevante porque permite ejecutar generación de mallas 3D desde imagen en hardware de Apple sin GPU NVIDIA, algo poco habitual en este tipo de modelos, y porque conserva la licencia MIT del original. El repositorio ocupa 4,0 GB y está pensado como material de inferencia: excluye el codificador y la parte de cuantización del VAE, que solo se usan en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (flujo rectificado) + VAE + codificador DINOv2 ViT-L/14 |
| Parametros totales | No disponible de forma agregada; 1.224 tensores repartidos en tres ficheros (554 + 231 + 439) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | float16 (pesos principales) y float32 (LayerNorm, RMSNorm, embeddings posicionales y escalas de capa de DINOv2) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT (pesos de TripoSG); DINOv2 bajo Apache 2.0 |
| Formato de pesos | safetensors (`transformer/`, `vae/`, `image_encoder_dinov2/`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de TripoSG: un codificador de imagen DINOv2 ViT-L/14 genera las características de la imagen de entrada, un transformer de difusión con flujo rectificado (`TripoSGDiTModel`) muestrea 2048 latentes de forma, y el decodificador del VAE transforma esos latentes en una función de ocupación que se consulta sobre una rejilla para extraer la malla. El transformer consta de 21 bloques de anchura 2048; el decodificador del VAE incluye 16 bloques de autoatención más un bloque de consulta.

Esta conversión no aporta entrenamiento nuevo: es un port de los pesos de VAST-AI (revisión `2c1c516`) a MLX en float16, con los nombres y formas de tensor de PyTorch preservados (Linear en formato `[out, in]`). Los pesos en float16 son el float32 original redondeado al vecino más cercano, mientras que los parámetros que el modelo lee en float32 (normalizaciones y ciertos elementos de DINOv2) se mantienen en float32. El repositorio incluye pruebas de paridad con las salidas de referencia del PyTorch original en float32 sobre CUDA. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de malla 3D completa a partir de una imagen de un objeto recortada (image-to-3D).
- Muestreo de 2048 latentes de forma mediante flujo rectificado.
- Extracción de malla a partir de la ocupación consultada sobre una rejilla.
- Codificación de imagen con DINOv2 ViT-L/14.
- Inferencia en Apple Silicon mediante MLX (port `MLXShapes.TripoSG` de swift-toys).
- No soporta tool calling, agentes, texto, visión general ni audio: su única tarea es la reconstrucción de mallas.

## Casos de uso

- Prototipado de assets 3D: a partir de una foto recortada de un objeto se obtiene su malla para iterar rápidamente en un pipeline de diseño, sin salir de un Mac con Apple Silicon.
- Previsualización en herramientas creativas: integrar el port MLX en una aplicación de escritorio para macOS que genere mallas de referencia a partir de imágenes de producto.
- Generación de mallas para videojuegos o realidad aumentada en fases tempranas: producir geometría base que luego se retoque manualmente, aprovechando que el modelo entrega la malla completa del objeto.
- Investigación en generación 3D: usar las pruebas de paridad incluidas (`parity/`) para validar implementaciones propias contra las salidas de referencia del PyTorch original.
- Catalogación de objetos físicos: convertir fotografías de inventario en mallas para visores 3D o fichas interactivas.
- Desarrollo y docencia en MLX: servir como ejemplo práctico de port de un modelo de difusión con flujo rectificado a MLX, con pesos y configuraciones listos para cargar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 4,0 GB en total; el transformer ocupa 2,88 GB, el VAE 0,43 GB y DINOv2 0,61 GB. La inferencia requiere cargar al menos el transformer y el VAE, más el codificador de imagen, por lo que conviene disponer de varios GB libres de memoria unificada.
- GPU recomendadas: el port está diseñado para MLX, es decir, chips de Apple (series M). No se indica soporte para A100, H100 ni RTX 4090 en esta conversión.
- Cabe en equipos Apple Silicon con memoria unificada suficiente; no se especifica el mínimo exacto.
- Opciones de despliegue: MLX a través del port swift-toys (`MLXShapes.TripoSG`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| melmass/triposg-mlx | No disponible de forma agregada (1.224 tensores) | No aplica | Image-to-3D | MIT (DINOv2 Apache 2.0) | Hugging Face, formato MLX |
| VAST-AI/TripoSG | No disponible en la informacion | No aplica | Image-to-3D | MIT | Hugging Face, PyTorch |
| Otros modelos image-to-3D | No disponible | No aplica | Image-to-3D | No disponible | No disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia directo es el modelo original de VAST-AI, del que esta conversión deriva.

## Limitaciones y advertencias

- Solo genera mallas a partir de imágenes de objetos recortadas; no procesa texto ni escenas completas.
- El repositorio excluye el codificador y la parte de cuantización del VAE (125 tensores), por lo que no sirve para entrenamiento ni para convertir nubes de puntos en latentes.
- Es un port no oficial mantenido por un tercero (melmass), no por VAST-AI; la paridad se valida solo en float32 frente a las salidas de referencia.
- No se han publicado benchmarks ni evaluaciones de calidad de malla en la información disponible; el riesgo de geometrías incorrectas o incompletas no está cuantificado.
- La licencia MIT de TripoSG permite uso comercial, pero DINOv2 se distribuye bajo Apache 2.0 y conviene revisar ambas condiciones antes de producción.
- No hay datos sobre sesgos, cobertura de idiomas ni límites de resolución de entrada más allá de lo que impone el preprocesador de DINOv2 incluido.

## Enlaces

- [melmass/triposg-mlx en Hugging Face](https://huggingface.co/melmass/triposg-mlx)
- [VAST-AI/TripoSG en Hugging Face](https://huggingface.co/VAST-AI/TripoSG)
- [Repositorio de código de TripoSG](https://github.com/VAST-AI-Research/TripoSG)
