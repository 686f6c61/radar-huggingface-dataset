# Jimmyzheng-10/UniCoder-8B

## Resumen
UniCoder-8B es un modelo multimodal de generacion de codigo a partir de imagenes (visual-to-code) desarrollado por el usuario Jimmyzheng-10. Se trata de un ajuste fino de Qwen/Qwen3-VL-8B-Instruct, con 8.767 millones de parametros totales, orientado a producir codigo visual ejecutable como SVG, HTML y graficos de Matplotlib a partir de capturas de pantalla, diagramas o figuras de articulos cientificos.

El modelo se entrena con una unica fase de RG-GRPO (GRPO guiado por recompensas simbolicas y referencia) de 128 pasos sobre un conjunto congelado de 3.000 muestras, sin SFT previo. La recompensa combina ejecucion del codigo (0,05), similitud CLIP (0,60) y atributos simbolicos (0,35), lo que le permite optimizar directamente la fidelidad visual y estructural del codigo generado.

Su relevancia actual reside en que propone una receta de aprendizaje por refuerzo ligera y reproducible sobre un modelo base multimodal ya competente, con resultados publicados en benchmarks especificos de visual-to-code como ChartMimic, UniSVG ISVGEN, Design2Code y ScreenBench.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) para image-text-to-text |
| Parametros totales | 8.767.123.696 (~8.77B) |
| Parametros activos | no aplica (no es MoE en los metadatos; no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles en la model card; pesos en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 17,5 GB) |

## Arquitectura y entrenamiento
UniCoder-8B hereda la arquitectura de Qwen3-VL-8B-Instruct, un modelo multimodal de tipo image-text-to-text que procesa simultaneamente imagenes y texto para generar respuestas, en este caso codigo. Se mantienen intactos el tokenizer, el processor y la plantilla de chat del modelo base, lo que facilita la reutilizacion de los scripts de evaluacion.

El entrenamiento consiste en una etapa unica de RG-GRPO (128 pasos, 8 GPU, rollout batch 128 con n=16, lr 4e-6, coeficiente KL 0,002), comenzando directamente desde el Instruct base sin SFT. La funcion de recompensa suma 0,05 de ejecucion del codigo, 0,60 de similitud CLIP entre render y referencia, y 0,35 de atributos simbolicos, con guiado por referencia activado. La ejecucion se reanudo en 5 fragmentos (pasos 1-48, 49-64, 65-80, 81-96 y 97-128) sobre un conjunto congelado de 3.000 muestras.

## Capacidades
- Generacion de codigo visual: SVG, HTML y graficos de Matplotlib a partir de imagenes.
- Conversion de capturas de pantalla en implementaciones HTML/CSS con layout, texto y color.
- Generacion de graficos reproducibles (ChartMimic) a partir de imagenes de graficos.
- Razonamiento visual guiado por recompensas simbolicas y de ejecucion.
- Compatible con la API de Transformers (AutoModelForImageTextToText, AutoProcessor).
- Decodificacion recomendada por el autor: temperature=0.7, top_p=0.9, top_k=0, presence_penalty=0, max_tokens=4096.
- Soporte de tool calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Prototipado rapido de interfaces web: dado un mockup o captura, el modelo genera HTML/CSS y permite a desarrolladores obtener un esqueleto funcional para iterar.
- Reconstruccion de figuras cientificas: a partir de una imagen de articulo, el modelo produce codigo Matplotlib que reproduce el grafico, util para reproducibilidad.
- Generacion de iconos y graficos vectoriales (SVG): conversion de recursos visuales a SVG editable para pipelines de diseno.
- Automatizacion de tareas de frontend: integracion del modelo en editores o CI para generar/proponer codigo visual y validarlo con tests de render.
- Enriquecimiento de datasets de visual-to-code: generar pares imagen-codigo sinteticos para entrenamiento o evaluacion.
- Educacion y documentacion: explicar interfaces o graficos generando el codigo correspondiente para estudiantes.

## Benchmarks y rendimiento
| Benchmark | n | Setting | Resultado |
|---|---|---|---|
| ChartMimic direct_1800 | 1800 | N=1 | Exec 97,56 / Low-L 73,95 / High-L 75,60 |
| UniSVG ISVGEN | 1000 | Best-of-3 render-and-rank | Low-L 73,99 / High-L 89,07 / Score 83,04 |
| Design2Code | 484 | N=1 + retry por longitud + refinamiento CSS | Block 0,8953 / Text 0,9607 / Pos 0,8797 / Color 0,8852 / CLIP 0,8878 |
| ScreenBench | 220 | N=1 | Block 0,8133 / Text 0,9683 / Pos 0,7942 / Color 0,8211 / CLIP 0,8764 |

En los datos proporcionados no se incluyen comparativas directas con otros modelos; la model card remite al repositorio del proyecto (EVALUATION_PROTOCOL.md) para el protocolo.

## Requisitos de hardware
- VRAM estimada: ~17,5 GB en bfloat16 (pesos del repo de 17,5 GB); con cuantizacion inferior no se dispone de datos.
- GPU recomendadas: no disponibles en la informacion; por tamano, encajan GPU de 24 GB+ (p. ej., RTX 4090/A6000) o superiores con bfloat16.
- Consumer GPU: probablemente cabe en RTX 4090/A6000 con bfloat16 segun el peso de los archivos; no confirmado por el autor.
- Despliegue: transformers (AutoModelForImageTextToText, device_map="auto"); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion proporcionada.
- Latencia y throughput: no disponibles.
- Integridad: verify_checkpoint.py valida 14 archivos contra SHA256SUMS.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniCoder-8B | 8,77B | no disponible | Ajuste RG-GRPO visual-to-code sobre Qwen3-VL-8B-Instruct | apache-2.0 | Hugging Face (3 descargas) |
| Qwen/Qwen3-VL-8B-Instruct (base) | ~8,7B | no disponible | Modelo multimodal generalista | no disponible en los datos | Hugging Face |
| Alternativas de visual-to-code comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no documentados; hereda potencialmente sesgos del modelo base Qwen3-VL.
- Alucinacion: puede generar codigo visual que renderiza distinto a la referencia; la evaluacion reporta metricas de similitud (CLIP ~0,88), indicando margen de error.
- Contexto e idiomas: no disponibles en los metadatos; el soporte multilingue no esta confirmado.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct.
- Entrenamiento acotado: 128 pasos sobre 3.000 muestras congeladas; generalizacion a dominios fuera de SVG/HTML/Matplotlib no validada.
- Es un checkpoint experimental (HW128) con muy baja adopcion (3 descargas, 0 likes); no es un modelo produccion estable.
- No se documentan cuantizaciones ni recetas de despliegue alternativas a Transformers.

## Enlaces
- Hugging Face: https://huggingface.co/Jimmyzheng-10/UniCoder-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio del proyecto y protocolo de evaluacion (EVALUATION_PROTOCOL.md, experiment archive): referenciado por el autor sin URL directa en la informacion proporcionada.
