# HyunsooCha/Vanast

## Resumen

Vanast es un modelo de generacion de video condicionada (image-to-video) especializado en probador virtual: recibe una fotografia de una persona, una o varias imagenes de prendas y un video con el movimiento deseado, y genera un video de esa persona vestida con las prendas siguiendo esa trayectoria de movimiento. Lo desarrolla el grupo SNU VCLab (Hyunsoo Cha, Wonjung Woo, Byungjun Kim y Hanbyul Joo) y se publica como pesos de investigacion asociados al articulo "Vanast: Virtual Try-On with Human Image Animation via Synthetic Triplet Supervision", aceptado como Highlight en CVPR 2026.

El modelo se construye mediante fine-tuning del transformer de video de Wan2.1-VACE-1.3B, ampliado con un modulo dual que eleva el peso del transformer de video a 2.888.947.262 parametros en bfloat16. El repositorio de Hugging Face ocupa 5,8 GB y se distribuye en formato safetensors integrable con la libreria diffusers; el codificador de texto y el VAE de video se reutilizan directamente de Wan2.1-VACE-1.3B.

Es relevante porque aborda de forma conjunta dos tareas habitualmente separadas (virtual try-on y animacion de imagen humana) con una unica supervision sintetica de tripletes, y porque publica pesos abiertos para investigacion academica, algo poco frecuente en modelos de este tipo orientados a produccion comercial. Su licencia restringe el uso a fines academicos y no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (image-to-video) con modulo dual, derivado de Wan2.1-VACE-1.3B |
| Parametros totales | 2.888.947.262 (transformer de video, bfloat16) |
| Parametros activos | No aplica (arquitectura densa; no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto; genera hasta 81 fotogramas) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16, safetensors) |
| Idiomas soportados | No disponible (el prompt textual se delega en el codificador de Wan2.1-VACE-1.3B) |
| Licencia | Academic Research License 1.0 (uso academico, no comercial) |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors); integrable con diffusers |

## Arquitectura y entrenamiento

Vanast se basa en el transformer de difusion de video de Wan2.1-VACE-1.3B, que actua como modelo base y se somete a fine-tuning. Sobre esa base, los autores anaden un modulo dual que da soporte simultaneo a la prenda y a la persona con su movimiento; el resultado es un transformer de video de 2,9 mil millones de parametros en bfloat16. El codificador de texto y el VAE de video no se reentrenan: se toman prestados del modelo base de Wan-AI, lo que reduce el coste de entrenamiento y mantiene compatibilidad con la pipeline de diffusers.

El metodo entrena con una supervision sintetica de tripletes (persona, prenda, movimiento), tal como indica el propio titulo del articulo. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon fases de RLHF o DPO, por lo que esos datos figuran como no disponibles. La salida se genera a 432x768 pixeles y hasta 81 fotogramas.

## Capacidades

- Generacion de video condicionada a imagen (image-to-video) a partir de una fotografia de persona, una o varias imagenes de prenda y un video de movimiento.
- Probador virtual (virtual try-on) combinado con animacion de imagen humana en una misma pasada.
- Seguimiento del movimiento extraido del video de referencia sobre la persona y la prenda.
- Control textual mediante prompt (por ejemplo, descripcion de la escena o del resultado esperado), procesado por el codificador de texto de Wan2.1-VACE-1.3B.
- Generacion de clips de hasta 81 fotogramas a resolucion 432x768.
- Capacidad multilingue: no disponible (el comportamiento linguistico depende del codificador de texto heredado, no documentado en la ficha).
- Capacidades especiales como tool calling, agentes o modo de razonamiento: no disponibles; no es un modelo de lenguaje.

## Casos de uso

- Probador virtual en comercio electronico: a partir de una foto del cliente y de las fotos de catalogo de las prendas, generar un video de la persona con esas prendas siguiendo un movimiento estandar, reduciendo la necesidad de sesiones de fotografia en cada combinacion.
- Investigacion en vision por computador: usar los pesos abiertos como punto de partida para estudiar transferencia de prenda, coherencia temporal y animacion humana bajo supervision sintetica.
- Generacion de contenido editorial y de moda en entornos academicos o de demostracion no comercial: crear clips breve de presentacion a partir de una foto y una prenda con una rejilla de movimiento predefinida.
- Evaluacion comparativa de tecnicas de fine-tuning sobre Wan2.1-VACE: el modelo sirve como referencia reproducible para medir el efecto del modulo dual sobre la linea base de 1,3 mil millones de parametros.
- Pruebas de conceptos de animacion de avatar con control de movimiento: alimentando un video de coreografia o gesto, se obtiene una animacion de una persona con ropa concreta, util para prototipos en investigacion de interaccion.
- Demostraciones y pipelines de datos sinteticos: producir pares persona-prenda-movimiento etiquetados para entrenar o validar otros modelos de vision asociados a moda.
- Prototipado interno de herramientas de visualizacion de prendas en grupos de investigacion con acceso a GPU (uso restringido a fines academicos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el transformer de video tiene 2.888.947.262 parametros en bfloat16, lo que supone en torno a 5,8 GB solo en pesos; contando el codificador de texto, el VAE de video, las activaciones y el coste de atencion sobre hasta 81 fotogramas, se recomienda una GPU con al menos 24 GB de VRAM para inferencia comoda, y 40-80 GB si se desea holgura en bfloat16.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 80 GB o L40S para ejecucion sin comprimir en bfloat16; una RTX 4090 (24 GB) deberia poder sostener la inferencia segun el pipeline concreto, aunque no se documenta en la informacion disponible.
- GPU de consumo: no se documenta soporte en GPUs de gama inferior a 24 GB; el tamaño del repositorio (5,8 GB) sugiere que puede caber en tarjetas de 12-16 GB solo con precision reducida, dato no confirmado por el autor.
- Opciones de despliegue: la libreria oficial es diffusers (pipeline de image-to-video); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en realidad no aplican a un transformer de difusion de video. La ejecucion se realiza con el script inference.py del repositorio de codigo.
- Latencia y throughput: no disponibles. El autor advierte de que la misma semilla produce un video distinto en otra GPU, lo que implica variabilidad entre dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/salida | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Vanast | 2.888.947.262 (transformer de video) | Hasta 81 fotogramas a 432x768 | Academic Research License 1.0 (no comercial) | Pesos en Hugging Face, codigo en GitHub, demo en Spaces | Fine-tuning de Wan2.1-VACE-1.3B con modulo dual y supervision sintetica de tripletes |
| Wan2.1-VACE-1.3B | No disponible en la informacion proporcionada | No disponible | Apache 2.0 (segun NOTICE del repositorio) | Pesos publicos de Wan-AI | Modelo base del que se parte; no documentado aqui como probador virtual especifico |
| Otras alternativas de probador virtual o animacion humana | No disponible | No disponible | No disponible | No disponible | No se han encontrado modelos comparables documentados en la informacion disponible |

## Limitaciones y advertencias

- Resolucion y duracion acotadas: el modelo genera 432x768 pixeles y como maximo 81 fotogramas, lo que limita su uso en produccion de video de alta calidad o de mayor duracion sin postprocesado.
- Legibilidad de texto y logos en prendas: el autor advierte de que los textos y logos impresos en las prendas pueden aparecer ilegibles tras la generacion.
- Reproducibilidad limitada entre dispositivos: la misma semilla arroja un video distinto en otra GPU, lo que complica la experimentacion comparativa y la auditoria de resultados.
- Licencia restrictiva: Academic Research License 1.0 impone uso academico y no comercial; cualquier uso en aplicaciones comerciales queda prohibido sin autorizacion.
- Consideraciones eticas y legales: el autor exige no animar imagenes de personas reales sin su consentimiento y declarar que el resultado ha sido generado por IA al compartirlo.
- Riesgo de alucinacion visual: al ser un modelo generativo de difusion, puede inventar detalles de la persona o de la prenda que no estaban en la entrada; no se han publicado metricas de fidelidad en la informacion disponible.
- Sesgos: no se ha documentado en la informacion disponible ningun analisis de sesgos sobre genero, etnicidad, tipo de cuerpo o indumentaria.
- Idiomas: no disponibles; el soporte linguistico del prompt depende del codificador de texto heredado de Wan2.1-VACE-1.3B, no documentado en la ficha.
- Carga de fine-tuning heredada: los pesos parten de Wan2.1-VACE-1.3B y su licencia Apache 2.0, y el repositorio incluye un NOTICE con esa procedencia; conviene revisarlo antes de cualquier redistribucion.

## Enlaces

- Hugging Face: https://huggingface.co/HyunsooCha/Vanast
- Articulo (arXiv): https://arxiv.org/abs/2604.04934
- Codigo: https://github.com/snuvclab/vanast
- Demo: https://huggingface.co/spaces/HyunsooCha/Vanast
- Pagina del proyecto: https://hyunsoocha.github.io/vanast/
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B
