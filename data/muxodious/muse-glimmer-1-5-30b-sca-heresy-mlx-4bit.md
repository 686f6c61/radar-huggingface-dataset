# MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy-mlx-4Bit

## Resumen

Muse-Glimmer-1.5-30B-SCA-heresy-mlx-4Bit es una cuantización en 4 bits para MLX de un modelo multimodal de tipo image-text-to-text derivado de `heresy-org/Muse-Glimmer-1.5-30B-SCA-heresy`, publicada por el usuario MuXodious. El modelo trabaja con MLX, el framework de Apple Silicon, y procesa tanto texto como imágenes para generar respuestas conversacionales. Su propósito es ofrecer una variante ligera del modelo base, apta para inferencia en hardware de Apple con memoria unificada.

La relevancia de esta ficha radica en que se trata de un modelo comunitario y experimental (denominado "heresy", lo que sugiere una variante no estándar o no oficial), con muy poca adopción (128 descargas, 0 likes) y sin información sobre su licencia ni sobre el proceso de entrenamiento. El repo pesa 21,1 GB, coherente con una cuantización de 4 bits de un modelo de aproximadamente 30 mil millones de parámetros según el nombre, aunque el recuento de parámetros no está verificado.

Este modelo se distribuye como pesos safetensors preparados para `mlx-vlm`, con instrucciones mínimas de uso. No hay datos publicados sobre arquitectura interna, datos de entrenamiento, capacidades detalladas ni benchmarks, por lo que evaluarlo en producción exige pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text, familia Muse-Glimmer) |
| Parametros totales | no disponible (el nombre indica 30B, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 21,1 GB en el repositorio |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura del modelo base `heresy-org/Muse-Glimmer-1.5-30B-SCA-heresy`: no se indica si es un transformer denso, Mixture of Experts o un modelo híbrido, ni el detalle del codificador visual que justifica el pipeline image-text-to-text. El sufijo "SCA" y la etiqueta "heresy" aparecen en el nombre del modelo base, pero no hay documentación que explique su significado ni si implican modificaciones respecto a un modelo Muse-Glimmer canónico.

Tampoco hay datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento. La única información técnica disponible es que se trata de una cuantización a 4 bits realizada por terceros para el framework MLX, con la relación `base_model_relation: quantized` respecto al modelo `heresy-org/Muse-Glimmer-1.5-30B-SCA-heresy`.

## Capacidades

- Procesamiento multimodal de imagen y texto (`image-text-to-text`): acepta una imagen y un prompt de texto para generar una descripción o respuesta.
- Generación de texto conversacional, orientada a diálogo.
- Idiomas: inglés únicamente según el campo `language: en`.
- No hay información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso o modo "thinking".
- No hay información sobre capacidades de audio, vídeo o código.
- La cuantización a 4 bits puede degradar ligeramente la calidad respecto al modelo base.

## Casos de uso

- Descripción automática de imágenes en inglés: el modelo responde a prompts como "Describe this image" mediante `mlx_vlm.generate`, adecuado para catalogar imágenes o generar texto alternativo (alt text) en entornos locales de Apple Silicon.
- Prototipado de asistentes conversacionales multimodales en Mac: permite a un desarrollador iterar sobre un chatbot que acepta imágenes y texto sin salir de macOS, usando MLX y memoria unificada.
- Preguntas visuales (VQA) con fines de investigación: útil para experimentar con modelos cuantizados en 4 bits y medir el impacto de la cuantización frente al modelo base no cuantizado.
- Pruebas de concepto de pipelines RAG multimodal: en un flujo que extrae información de capturas o documentos escaneados, el modelo puede generar resúmenes iniciales en inglés antes de un procesamiento posterior.
- Inferencia privada y offline en dispositivos Apple: al no requerir GPU de datacenter, permite procesar imágenes localmente en MacBook o Mac Studio cuando la confidencialidad de los datos es prioritaria.
- Evaluación comparativa de cuantizaciones MLX: sirve como referencia para comparar el rendimiento de la variante 4 bits frente a otras cuantizaciones o al modelo base, útil para ingenieros que optimizan despliegues de MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 21,1 GB, lo que marca aproximadamente la memoria mínima necesaria para cargar los pesos en 4 bits; hay que añadir overhead de KV cache y activaciones.
- Diseñado para MLX, es decir, paraApple Silicon con memoria unificada (MacBook con M-series, Mac Studio, Mac Pro).
- Necesita un equipo Apple con al menos 32 GB de memoria unificada recomendable para operar con holgura; 24 GB puede ser justo y 16 GB probablemente insuficiente.
- No está pensado para GPU NVIDIA ni para vLLM, TGI o llama.cpp: la única vía documentada es `mlx-vlm`.
- Instalación y uso: `pip install -U mlx-vlm` y ejecución con `python -m mlx_vlm.generate --model MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy-mlx-4Bit --max-tokens 100 --temperature 0.0 --prompt "Describe this image." --image <path_to_image>`.
- Latencia y throughput: no disponibles; dependen del chip y de la cantidad de tokens generados.

## Comparativa con modelos similares

No hay información suficiente para comparar con modelos de la misma categoría. Se carece de benchmarks del modelo y de datos del modelo base `heresy-org/Muse-Glimmer-1.5-30B-SCA-heresy`. Alternativas genéricas de modelos multimodales cuantizados para Apple Silicon no están documentadas en la información disponible.

## Limitaciones y advertencias

- Licencia: no disponible. Esto impide determinar si se permite uso comercial; hay que contactar con el autor o consultar la licencia del modelo base antes de usarlo en producción.
- Modelo comunitario sin datos de entrenamiento, arquitectura ni benchmarks: rigor técnico mínimo garantizado por documentación.
- El nombre "heresy" sugiere una modificación no canónica del modelo, con posibles efectos en el comportamiento o la seguridad no documentados.
- Solo inglés; no se documenta soporte multilingüe.
- Al ser una cuantización a 4 bits, puede presentar pérdida de calidad y mayor riesgo de alucinación que el modelo base, especialmente en tareas visuales de precisión.
- No hay evidencias de evaluación de sesgos ni de alineamiento; no se recomienda para aplicaciones sensibles sin validación propia.
- Descargas muy bajas (128) y sin likes: comunidad reducida, escaso soporte y mantenimiento incierto.
- Dependencia total de MLX: no puede desplegarse en GPUs NVIDIA ni en servidores estándar sin re-cuantizar o convertir los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy-mlx-4Bit
- Modelo base: https://huggingface.co/heresy-org/Muse-Glimmer-1.5-30B-SCA-heresy
- Librería mlx-vlm: https://pypi.org/project/mlx-vlm/
