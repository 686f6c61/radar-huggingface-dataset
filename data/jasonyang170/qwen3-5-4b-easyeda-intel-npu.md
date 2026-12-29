# JasonYANG170/Qwen3.5-4B-EasyEDA-Intel-NPU

## Resumen

Qwen3.5-4B-EasyEDA-Intel-NPU es un paquete de inferencia híbrida Intel NPU + CPU derivado de JasonYANG170/Qwen3.5-4B-EasyEDA, un ajuste fino del modelo multimodal Qwen3.5 de 4B parámetros especializado en tareas de diseño electrónico asistido por EasyEDA. Lo desarrolla el usuario JasonYANG170 y resuelve un problema muy concreto: llevar la lectura de esquemas, huellas, dibujos mecánicos de componentes y selección de opciones de PCB a hardware Intel con NPU, sin depender de GPU dedicadas.

El repositorio incluye 298 capas de proyección convertidas a FP16, pesos de host, grafos OpenVINO IR y un punto de entrada Python (`run.py`). El modelo base procede de un Qwen3.5 genérico de 4B afinado con LoRA conjunto sobre 16.097 muestras de cuatro tareas de EasyEDA. Es relevante ahora porque demuestra un flujo de despliegue edge de un VLM de 4B en Intel NPU con licencia Apache 2.0, algo poco frecuente en modelos de nicho de EDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en Qwen3.5 (vision encoder congelado + capas de lenguaje); no se detalla si el backbone es transformer denso o MoE |
| Parametros totales | 4B nominales (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (pesos de proyección y OpenVINO IR) |
| Idiomas soportados | no disponible (la model card está en chino; no se declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + OpenVINO IR (directorio `ir`) + `npu.json` como mapeo de proyecciones |

Tamaño del repositorio: 9,1 GB. Pipeline: `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5 de 4B parámetros de tipo multimodal (visión + lenguaje). Sobre él se aplicó un ajuste fino con LoRA conjunto en las capas de lenguaje para cuatro tareas de EasyEDA, manteniendo el codificador visual congelado. Las imágenes se redimensionan manteniendo la relación de aspecto y se rellenan hasta 448 × 448; durante el entrenamiento se desactiva el modo de razonamiento. El conjunto de entrenamiento contiene 16.097 muestras, con la misma imagen asociada a distintas preguntas y con aumentos de datos; la frecuencia de cada tarea y la versión del modelo base están en `training.json`.

La particularidad técnica de esta variante es el particionado de ejecución: las multiplicaciones de matrices de proyección principales y de feed-forward, tanto del codificador visual como del modelo de lenguaje, se descargan a la NPU de Intel mediante grafos OpenVINO IR de FP16 reutilizados por dimensiones de entrada y salida (298 proyecciones). La CPU se encarga del preprocesado, embeddings, estado de atención, normalización y salida de vocabulario. Cada paso procesa 64 posiciones o una única posición de generación. La ejecución debe lanzarse con `run.py`; cargarlo con Transformers estándar no activa la NPU.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto sobre esquemas y dibujos técnicos.
- Tarea `symbol`: lectura de un diagrama de pines de un componente y salida en JSON con los nombres de pines ordenados por número.
- Tarea `footprint`: extracción de número de pads, paso en la misma fila, distancia entre filas, ancho y largo a partir de una huella recomendada.
- Tareas `callouts`, `dual`, `quad` y `small`: lectura de cotas mecánicas en milímetros desde dibujos con líneas de cota, distinguiendo distancia interior, exterior y entre centros.
- Tareas `layout`, `route`, `layer`, `pair`, `via` y `style`: elección entre dos opciones de PCB (A o B) presentadas en imagen, con opción C cuando la tarea admite rechazo.
- Modo de respuesta estricta por opción en tareas de PCB; el modelo no genera archivos de PCB completos.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de esquemas de circuitos: a partir de una captura del símbolo de un componente, el modelo devuelve un JSON con los nombres de pin ordenados por número, útil para generar librerías de símbolos automáticamente.
- Generación de huellas personalizadas: dado un dibujo de huella con dos filas de pads, el modelo extrae número de pads, paso, distancia entre filas y dimensiones, que se pueden volcar a un editor de footprint.
- Lectura de dibujos mecánicos de componentes: para componentes con patas o encapsulados, el modelo extrae cotas en milímetros; se usa para completar fichas de librería y validar tolerancias de montaje.
- Selección asistida de opciones de enrutado: en revisiones de layout, el modelo compara dos opciones A/B (paso de pista, capa, par de vías, estilo) y elige la más adecuada; encaja como filtro previo antes de una revisión humana.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ejecutar las proyecciones en Intel NPU y el resto en CPU, permite usar el modelo en portátiles o mini-PC con NPU Intel, reduciendo el coste de infraestructura frente a GPUs dedicadas.
- Automatización de ingesta de documentación de fabricante: el modelo puede procesar lotes de imágenes de esquemas y dibujos con el mismo formato 448 × 448 para poblar bases de datos de componentes, siempre con verificación posterior contra el datasheet.
- Evaluación en pipelines internos de validación: las salidas JSON por tarea permiten integrar el modelo en scripts que comparan extracciones contra la referencia del fabricante antes de generar archivos de CAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica que las cifras de precisión mostradas en `examples/accuracy.png` provienen del modelo original de 4B en BF16 evaluado sobre 2.084 preguntas, no de esta conversión a Intel NPU, que no se ha medido de forma independiente. Se menciona que, en una muestra de diez medidas mecánicas, cinco imágenes cumplieron el criterio (número de patas correcto y error ≤ 0,1 mm en nueve cotas), y que en la lectura de una longitud de pata se obtuvo 0,835 mm coincidente con la referencia.

## Requisitos de hardware

- Hardware principal: Intel NPU compatible con OpenVINO, más CPU x86-64 en 64 bits.
- Software: drivers Intel NPU actualizados, OpenVINO IR y Python 3.11–3.13 de 64 bits.
- VRAM estimada: no disponible; no hay GPU en el flujo previsto, todo se ejecuta en NPU + CPU.
- Memoria de host: el repositorio ocupa 9,1 GB y la carga del modelo e intermedios consumen memoria de host adicional, cuya cantidad no se especifica; la model card recomienda reservar espacio suficiente.
- GPU dedicadas (A100, H100, RTX 4090): no aplica a esta variante; para uso en GPU usar el repositorio base JasonYANG170/Qwen3.5-4B-EasyEDA.
- Despliegue: script `run.py` con NPU como dispositivo obligatorio; si falla la compilación de los grafos OpenVINO, el script da error en lugar de caer a CPU para las proyecciones. Se instalan dependencias con `requirements.txt`.
- Primer arranque: compila y cachea los grafos OpenVINO IR localmente, con una latencia inicial mayor.
- Latencia y throughput: no disponibles; la model card indica que no se han realizado pruebas end-to-end en el equipo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-EasyEDA-Intel-NPU (este) | 4B nominales | no disponible | Intel NPU + CPU | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-EasyEDA (base) | 4B nominales | no disponible | CPU / GPU | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-EasyEDA-ONNX | 4B nominales | no disponible | CPU / GPU vía ONNX | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-EasyEDA-RKNN-RKLLM | 4B nominales | no disponible | RK3576 / RK3588 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-EasyEDA-Intel-NPU | 2B nominales | no disponible | Intel NPU + CPU | Apache 2.0 | Hugging Face |

Todas las variantes comparten tareas y licencia; difieren en cuantización, plataforma de destino y tamaño del modelo. No se dispone de una comparativa frente a otros VLM generales o especializados en EDA en la información proporcionada.

## Limitaciones y advertencias

- Las métricas publicadas corresponden al modelo original en BF16 y no a esta conversión: la precisión real de la versión NPU no está verificada.
- La model card reconoce expresamente que no se han hecho pruebas de inferencia end-to-end en el equipo del autor; la compilación OpenVINO puede fallar y el script aborta en lugar de usar CPU.
- Las tareas de PCB solo eligen entre opciones dadas (A/B, y C en las que admiten rechazo); no generan archivos de PCB ni enrutados completos.
- Las tareas de dibujos mecánicos devuelven lecturas numéricas, no geometría 3D; para producir un modelo sólido se necesita una herramienta de modelado.
- Riesgo de error en lecturas numéricas: la model card recomienda contrastar valores y pines con el datasheet del fabricante y ejecutar DRC antes de fabricar.
- El número de muestras de test de tres de las cuatro tareas es reducido, por lo que las cifras de precisión son indicativas.
- No se declara la lista de idiomas soportados; la documentación de la model card está en chino y no hay guía en castellano.
- Licencia Apache 2.0: permite uso comercial, pero no se especifican restricciones adicionales del modelo base Qwen3.5 original.
- El recuento de parámetros no está verificado en Hugging Face; no conviene estimar memoria a partir del nombre del modelo.
- El directorio `examples/` contiene capturas de resultados; no deben interpretarse como benchmark reproducible sin el test completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-Intel-NPU
- Modelo base: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA
- Variante ONNX: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-ONNX
- Variante RKNN + RKLLM: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-RKNN-RKLLM
- Variante 2B CPU / GPU: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA
- Variante 2B ONNX: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-ONNX
- Variante 2B Intel NPU: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-Intel-NPU
- Variante 2B RKNN + RKLLM: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-RKNN-RKLLM
- Ejemplos: `examples/symbol.png`, `examples/footprint.png`, `examples/dual.png`, `examples/route.png`, `examples/results.png`, `examples/accuracy.png`, `examples/outputs.json`, `prompts.json`, `training.json`, `npu.json`
