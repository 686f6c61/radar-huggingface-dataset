# balllvin/Qwen3.8-27B-NVFP4-MLX

## Resumen

`balllvin/Qwen3.8-27B-NVFP4-MLX` es una conversión a formato MLX de un modelo multimodal de tipo imagen-texto-a-texto derivado de `nvidia/Qwen3.8-27B-NVFP4`, a su vez cuantizado en NVFP4 (4 bits) a partir de la familia Qwen3.8 de 27.000 millones de parámetros. El repositorio pertenece al usuario `balllvin` y está etiquetado con la arquitectura `qwen3_5`, la librería `mlx` y el pipeline `image-text-to-text`, lo que indica que está pensado para ejecutarse en el ecosistema de Apple Silicon mediante MLX.

El interés práctico de esta ficha es limitado pero claro: se trata de una cuantización de 4 bits en formato NVFP4 reconvertida a MLX, con un tamaño de repositorio de 28,3 GB, lo que la sitúa en el rango de equipos con memoria unificada alta (Mac Studio o MacBook Pro de gama alta). El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, y el recuento de descargas y likes es prácticamente nulo (2 descargas, 0 likes), por lo que debe tratarse como un artefacto experimental y no como una distribución de referencia.

No se dispone de model card detallada, datos de entrenamiento ni resultados de benchmarks en la información proporcionada, por lo que buena parte de las especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `qwen3_5`), pipeline image-text-to-text |
| Parametros totales | 27B (según el identificador del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, NVFP4 (cuantización heredada del modelo base `nvidia/Qwen3.8-27B-NVFP4`) |
| Idiomas soportados | inglés (`en` en los tags); no disponible la lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |
| Tamano del repositorio | 28,3 GB |
| Modelo base | nvidia/Qwen3.8-27B-NVFP4 |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que el modelo sigue la arquitectura etiquetada como `qwen3_5`, con capacidades multimodales de entrada imagen-texto y salida de texto, y que ha sido cuantizado a 4 bits en formato NVFP4 antes de su conversión a MLX. No se proporcionan detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención, uso de mezcla de expertos ni sobre si emplea atención lineal o decodificación especulativa.

Tampoco hay información sobre el proceso de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. El modelo base declarado es `nvidia/Qwen3.8-27B-NVFP4`, lo que sugiere que la cuantización NVFP4 fue realizada por NVIDIA y que esta versión es una conversión posterior a MLX realizada por el autor `balllvin`. No se documenta el procedimiento de conversión ni posibles pérdidas de calidad asociadas.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Comprensión de imágenes combinada con texto (pipeline `image-text-to-text`).
- Razonamiento y generación de código: no disponible explícitamente en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se declara inglés en los tags; no disponible el resto.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Análisis de documentos con imágenes en local: el modelo acepta pares imagen-texto, por lo que puede emplearse para extraer información de capturas, diagramas o documentos escaneados en flujos que se ejecutan íntegramente en un Mac con Apple Silicon mediante MLX.
- Asistentes conversacionales privados: al ejecutarse en local con MLX, permite desplegar un chatbot multimodal sin enviar datos a servicios externos, adecuado para entornos con requisitos de confidencialidad.
- Prototipado de aplicaciones de visión por computador con lenguaje natural: útil para validar rápidamente pipelines de pregunta-respuesta sobre imágenes antes de invertir en infraestructura GPU.
- Evaluación de cuantizaciones de 4 bits: este repositorio sirve como banco de pruebas para medir la degradación de calidad de NVFP4 convertido a MLX frente al modelo base en tareas de imagen-texto.
- Investigación sobre despliegue en Apple Silicon: permite estudiar el rendimiento de un modelo de 27B cuantizado a 4 bits en memoria unificada, con un peso de repositorio de 28,3 GB.
- Generación de descripciones y etiquetado automático de imágenes en lotes pequeños: para volúmenes moderados donde no se justifica una GPU dedicada y se prefiere ejecución local.
- Integración en herramientas de escritorio para macOS: la librería MLX facilita incrustar el modelo en aplicaciones nativas de Apple sin dependencias de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 28,3 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria libre más el overhead de la aplicación MLX; en la práctica, se recomienda un equipo con 32 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio M2/M3 Max o Ultra, MacBook Pro M3/M4 Max con 36 GB o más). No aplica CUDA, ya que el formato es MLX.
- GPU consumer NVIDIA: no es el objetivo de este repositorio; para NVFP4 en CUDA habría que usar el modelo base `nvidia/Qwen3.8-27B-NVFP4`.
- Opciones de despliegue: MLX (`mlx-lm`, `mlx-vlm` para el pipeline imagen-texto). No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balllvin/Qwen3.8-27B-NVFP4-MLX | 27B | no disponible | 4 bits NVFP4 en MLX | Apache 2.0 | Gated, solo MLX |
| nvidia/Qwen3.8-27B-NVFP4 (modelo base) | 27B | no disponible | 4 bits NVFP4 | Apache 2.0 | Gated, orientado a CUDA |
| Qwen3.5 27B original (referencia de familia) | 27B | no disponible | bf16/fp16 | Apache 2.0 | Público |
| Otros modelos multimodales de ~27B en 4 bits | ~27B | no disponible | 4 bits | variable | variable |

La comparativa se limita a los datos disponibles: no se han encontrado resultados de benchmarks ni especificaciones de contexto para ninguna de las alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Artefacto experimental: 2 descargas y 0 likes, sin model card detallada; no debe considerarse una distribución estable para producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en CI/CD.
- Cuantización de 4 bits: NVFP4 introduce pérdida de precisión frente al modelo en bf16/fp16; no se documenta la magnitud de la degradación.
- Conversión a MLX no verificada: no se detalla el procedimiento ni si se ha validado la equivalencia numérica con el modelo base.
- Idiomas: solo se declara inglés en los tags; el comportamiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a los modelos generativos multimodales; no hay evaluación publicada.
- Sesgos: no disponible; no se documentan sesgos conocidos.
- Contexto: no disponible, lo que impide planificar casos de uso con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated y la falta de documentación añaden riesgo operativo.
- El recuento de parámetros (27B) proviene del identificador del modelo y no está verificado; no debe usarse para estimar VRAM sin comprobar los pesos reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/Qwen3.8-27B-NVFP4-MLX
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Librería MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
- MLX-VLM: https://github.com/Blaizzy/mlx-vlm
