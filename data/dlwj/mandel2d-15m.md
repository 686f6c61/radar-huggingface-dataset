# dlwj/mandel2d-15m

## Resumen

Mandel2D-15M es un modelo generativo de texto a genoma fractal desarrollado por el usuario dlwj. No genera imagenes directamente: a partir de un prompt en ingles o chino produce un genoma de 36 valores que codifica un fractal 2D dentro de cinco familias distintas. El modelo tiene 13.876.452 parametros y se apoya en el codificador de texto de google/siglip2-base-patch16-256 para obtener representaciones de 768 dimensiones a partir de los prompts.

Tecnicamente es un modelo de flujo (flow matching) con arquitectura adaLN-Zero que predice seis tokens de genoma. Se distribuye en formato ONNX en precision FP32/FP16 e INT8, orientado a ejecucion en navegador mediante WebGL2 y WebGPU, lo que lo convierte en una pieza muy ligera (menos de 30 MB) para demos interactivas de generacion procedural.

Su relevancia actual es limitada fuera de su nicho: es un experimento de generacion procedural controlada por lenguaje, con evaluacion cerrada sobre 16 prompts por idioma, y no compite con modelos de difusion de imagenes. Su interes radica en el enfoque de puente multimodal (texto e imagen) y en la portabilidad del despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching con adaLN-Zero; condicionado por embeddings de SigLIP2 |
| Parametros totales | 13.876.452 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompts de texto codificados con longitud maxima 64 tokens) |
| Tipos de cuantizacion | FP32 (PyTorch), FP16 (ONNX), INT8 (ONNX) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16, INT8) y checkpoint PyTorch EMA (ema_final.pt) |

## Arquitectura y entrenamiento

El modelo es un flow matching con bloques adaLN-Zero que opera sobre un espacio latente de genoma de 36 dimensiones, dividido en seis tokens. La condicion de texto se obtiene con google/siglip2-base-patch16-256 (vector agrupado de 768 dimensiones, normalizado L2). Ademas, un puente Ridge de 768 x 768 (lambda = 10) mapea embeddings de imagen al concepto mas cercano en ambos idiomas, permitiendo condicionamiento por imagen durante el entrenamiento.

El entrenamiento se realizo sobre 160.000 genomas curados del dataset dlwj/mandel2d-dataset (revision 67bdbef413005c5ce2b33b475faa6d016ea56ffb), con 40.000 actualizaciones de AdamW, tamano de lote 512, tasa de aprendizaje maxima 0,0005, decaimiento coseno y EMA con factor 0,999. La composicion de condiciones fue 35% conceptos en ingles, 35% conceptos en chino, 20% imagenes puenteadas y 10% condicion nula. Las condiciones de texto e imagen reciben ruido gaussiano escalado por 0,18/sqrt(768) y 0,24/sqrt(768) antes de la normalizacion.

La inferencia integra el flujo desde t=0 hasta t=1 con ocho pasos Heun y CFG 3,5, combinando las velocidades condicional y nula, y recorta el resultado a [-1, 1]. Los grafos ONNX predicen la velocidad FP32 v_pred a partir de x_t[B,36], t[B] y cond[B,768].

## Capacidades

- Generacion de genomas fractales de 36 valores a partir de prompts en ingles o chino.
- Generacion de texto a imagen en sentido indirecto: el genoma resultante se renderiza como fractal 2D en el estudio interactivo.
- Condicionamiento multimodal: el puente Ridge permite usar embeddings de imagen como condicion durante el entrenamiento.
- Soporte bilingue (en, zh) con 56 prompts predefinidos y embeddings precalculados en el banco de presets.
- Inferencia en navegador mediante ONNX con WebGL2 y WebGPU.
- Cuantizacion INT8 con perdida minima de fidelidad (coseno minimo por fila de 0,999713 frente a FP32).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni vision en inferencia.

## Casos de uso

- Demos interactivas en navegador: el modelo ONNX de 14-28 MB puede cargarse en una pagina web con WebGPU o WebGL2 y generar fractales en tiempo real a partir de un prompt, sin backend.
- Generacion procedural de fondos y texturas: los genomas producidos alimentan un renderizador de fractales para crear fondos unicos en aplicaciones creativas.
- Educacion y divulgacion de fractales: permite explorar las cinco familias de fractales mediante descripciones en lenguaje natural, util en talleres y articulos interactivos.
- Prototipado de pipelines texto-a-parametro: sirve como ejemplo de flow matching ligero para mapear texto a vectores de control de un generador procedural.
- Investigacion en generacion condicionada de bajo coste: con 13,8 millones de parametros y entrenamiento sobre 160.000 muestras, es un caso de estudio reproducible para experimentos de flow matching.
- Aplicaciones artisticas generativas offline: el banco de presets y los pesos EMA permiten generar genomas sin conexion para instalaciones o herramientas de diseno.
- Evaluacion de puentes texto-imagen: el puente Ridge y las condiciones mixtas permiten estudiar la alineacion entre conceptos en dos idiomas y embeddings visuales.

## Benchmarks y rendimiento

Evaluacion cerrada sobre 16 prompts no vistos por idioma, con CFG 3,5 y seleccion por coseno entre 16 renders por prompt:

| Solver | Idioma | Top-1 | Top-3 | Top-5 | Coseno medio | Familias | Scenic medio |
|---|---|---:|---:|---:|---:|---:|---:|
| Euler-12 | EN | 68,75% | 87,50% | 100,00% | 0,1128 | 4/5 | 0,7458 |
| Euler-12 | ZH | 68,75% | 100,00% | 100,00% | 0,0885 | 5/5 | 0,7210 |
| Heun-8 | EN | 68,75% | 87,50% | 93,75% | 0,1159 | 4/5 | 0,7364 |
| Heun-8 | ZH | 68,75% | 81,25% | 93,75% | 0,0818 | 5/5 | 0,7440 |

Fidelidad de los artefactos ONNX frente a FP32 PyTorch (coseno minimo por fila):

| Artefacto ONNX | Tamano (MB decimales) | Coseno minimo vs FP32 |
|---|---:|---:|
| mandel2d_15m_fp16.onnx | 27,842 | 0,999996 |
| mandel2d_15m_int8.onnx | 14,358 | 0,999713 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el modelo ONNX; el cuello de botella es el codificador SigLIP2-base (unos 0,4 GB en FP32) necesario para codificar el prompt.
- GPU recomendadas: cualquier GPU con WebGPU o WebGL2 para la inferencia en navegador; en servidor, cualquier GPU consumer o integrada es suficiente.
- Cabe en GPU consumer sin problemas: el modelo completo en INT8 ocupa 14,358 MB.
- Opciones de despliegue: ONNX Runtime (WebGPU/WebGL2 en navegador), PyTorch para cargar checkpoints/ema_final.pt, y el estudio interactivo en Hugging Face Spaces.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 8 pasos Heun y 13,8 millones de parametros se espera inferencia de milisegundos en GPU, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada. Los modelos de texto a imagen por difusion (por ejemplo, Stable Diffusion) operan en espacio de pixeles o latente de imagen y tienen ordenes de magnitud mas de parametros, por lo que no son comparables en tamano ni en tarea. Mandel2D-15M es un generador de parametros procedurales, no un generador de imagenes.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mandel2D-15M | 13,88 M | no disponible (prompt max. 64 tokens) | Texto a genoma fractal | Apache 2.0 | Hugging Face (ONNX + PyTorch) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no genera imagenes: produce genomas de 36 valores que requieren un renderizador externo de fractales.
- El alcance es muy acotado: cinco familias de fractales y un espacio de genoma fijo; no generaliza a otros dominios visuales.
- Evaluacion limitada a 16 prompts por idioma; las metricas de recuperacion (Top-1 68,75%) no son extrapolables a dominios abiertos.
- Coseno medio bajo (0,08-0,12) entre prompt y render, lo que indica alineacion semantica debil.
- Solo soporta ingles y chino; no hay evidencia de calidad en otros idiomas.
- Riesgo de alucinacion en el sentido de genomas que no corresponden al prompt; la seleccion entre candidatos mitiga parcialmente el problema.
- No hay documentacion de sesgos; el dataset de 160.000 genomas curados puede introducir sesgos hacia las familias mas representadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de SigLIP2-base (licencia propia de Google) para codificar prompts; conviene revisar sus terminos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario muy limitados.
- No se documentan garantias de reproducibilidad de los renders ni soporte de tool calling o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/mandel2d-15m
- Dataset de entrenamiento: https://huggingface.co/datasets/dlwj/mandel2d-dataset
- Estudio interactivo: https://huggingface.co/spaces/dlwj/mandel2d
- Modelo base del codificador: https://huggingface.co/google/siglip2-base-patch16-256
- Hoja de contactos en ingles (Heun-8): eval_unseen_en16.png (en el repositorio)
- Hoja de contactos en chino (Heun-8): eval_unseen_zh16.png (en el repositorio)
- Mediciones completas: eval_summary.json (en el repositorio)
- Banco de presets: preset_embeddings.json (en el repositorio)
- Pesos EMA: checkpoints/ema_final.pt (en el repositorio)
