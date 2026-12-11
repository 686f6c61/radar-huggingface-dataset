# introvoyz04/rdt-1b

## Resumen

RDT-1B es un modelo fundacional de tipo Vision-Language-Action (VLA) de 1.000 millones de parametros, desarrollado por el equipo RDT del grupo TSAIL de la Universidad de Tsinghua. Se trata de un Diffusion Transformer entrenado con aprendizaje por imitacion sobre mas de un millon de episodios de multiples robots, y su objetivo es predecir secuencias de acciones motoras a partir de instrucciones en lenguaje natural e imagenes RGB. El modelo resuelve el problema de la fragmentacion en robotica: en lugar de entrenar un controlador por plataforma, RDT-1B unifica el espacio de acciones para cubrir brazos simples y duales, control articular y de efector final, posicion y velocidad, e incluso locomocion con ruedas.

La relevancia de este modelo radica en su enfoque de espacio de acciones unificado y su capacidad de generalizacion entre morfologias vistas durante el preentrenamiento, lo que lo convierte en una base solida para fine-tuning en plataformas concretas. Combina un codificador visual SigLIP-so400m, un codificador de lenguaje T5-v1.1-xxl y un transformer de difusion que genera chunks de 64 acciones. Esta publicado bajo licencia MIT, con pesos, codigo y datos disponibles abiertamente.

El repositorio de Hugging Face corresponde a una copia subida por un usuario tercero (introvoyz04) del modelo original `robotics-diffusion-transformer/rdt-1b`; conviene descargar los pesos desde el repositorio oficial para garantizar integridad y trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) multimodal con codificadores SigLIP y T5 |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa hasta 3 vistas RGB y una instruccion de lenguaje; predice chunks de 64 acciones) |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16 para inferencia) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors / PyTorch (repo de 2,5 GB, libreria transformers) |

## Arquitectura y entrenamiento

RDT-1B es un Diffusion Transformer que combina tres componentes: un codificador visual SigLIP-so400m-patch14-384 que procesa hasta tres vistas RGB (camara superior y dos camaras de muneca), un codificador de lenguaje T5-v1.1-xxl que transforma la instruccion en embeddings, y un backbone transformer de difusion que genera la secuencia de acciones. El modelo recibe ademas la propiocepcion del robot y la frecuencia de control (por ejemplo, 25 Hz), y produce un chunk de 64 acciones futuras mediante un proceso de difusion.

El preentrenamiento se realizo sobre 46 datasets que suman mas de un millon de episodios multi-robot, incluyendo RT-1 Dataset, RH20T, DROID, BridgeData V2, RoboSet y un subconjunto de Open X-Embodiment. La innovacion central es el espacio de acciones unificado, que codifica en un unico vector las principales magnitudes fisicas del manipulador (efector final y articulaciones, posicion y velocidad, locomocion con ruedas), permitiendo entrenar y desplegar el mismo modelo en morfologias muy distintas. No se detalla en la informacion disponible si se aplicaron fases de RLHF o DPO, algo poco habitual en modelos de robotica de imitacion.

## Capacidades

- Generacion de acciones motoras: predice los siguientes 64 pasos de control a partir de instruccion, imagenes y estado del robot.
- Control multimodal de manipuladores: soporta brazos simples y duales, control articular y de efector final, posicion y velocidad, y locomocion con ruedas.
- Entrada visual multi-vista: procesa hasta tres camaras RGB simultaneamente.
- Comprension de instrucciones en lenguaje natural (en ingles) mediante el codificador T5.
- Integracion de propiocepcion y frecuencia de control como entradas adicionales.
- Capacidad de fine-tuning sobre datasets propios para adaptarse a nuevas plataformas roboticas.
- No dispone de tool calling ni de razonamiento multi-paso en el sentido de los LLM; su salida es exclusivamente accion motora.

## Casos de uso

- Manipulacion bimanual en laboratorio: el modelo puede controlar brazos duales como AgileX con chunks de 64 acciones, adecuado para tareas de ensamblaje o manipulacion cooperativa gracias a su espacio de acciones unificado.
- Fine-tuning en un robot nuevo: cuando la plataforma no aparece en el preentrenamiento, se recoge un dataset pequeno del robot objetivo y se ajusta RDT-1B, aprovechando el preentrenamiento masivo para reducir el coste de datos.
- Investigacion en aprendizaje por imitacion: sirve como baseline reproducible (licencia MIT, pesos y datos abiertos) para comparar politicas de difusion en robotica.
- Automatizacion de tareas de pick-and-place: con tres vistas y una instruccion en ingles, el modelo genera trayectorias de efector final para recogida y colocacion de objetos.
- Robot movil con base con ruedas: el espacio de acciones incluye locomocion, por lo que puede desplegarse en plataformas moviles con manipulador para tareas de navegacion y agarre.
- Prototipado rapido en entornos simulados o reales: la API de inferencia (`policy.step`) permite integrar el modelo en bucles de control a 25 Hz para validar politicas antes de produccion.
- Docencia y divulgacion: al ser MIT y estar documentado con paper, repositorio y guias de entrenamiento, es util para cursos de robotica y aprendizaje profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 1.000 millones de parametros ocupan aproximadamente 2 GB de pesos; con activaciones y codificadores (SigLIP y T5) se recomienda al menos 8-12 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para desarrollo e inferencia en tiempo real.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090).
- Opciones de despliegue: el modelo se usa a traves del repositorio oficial `thu-ml/RoboticsDiffusionTransformer` con PyTorch y la funcion `create_model`; no se documenta soporte nativo para vLLM, llama.cpp u Ollama (no son adecuados para un modelo de difusion de acciones).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona una frecuencia de control de 25 Hz como referencia de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| RDT-1B | 1B | 3 vistas RGB + lenguaje; chunk de 64 acciones | MIT | Pesos, codigo y datos abiertos |
| OpenVLA | 7B | 1 vista RGB + lenguaje; acciones discretizadas | MIT | Pesos abiertos |
| RT-2 (Google) | no disponible | 1 vista + lenguaje | no abierta | Solo API/investigacion |
| Octo | ~93M | multi-vista + lenguaje | Apache 2.0 | Pesos abiertos |

RDT-1B se posiciona como una alternativa de tamano medio (1B) con soporte multi-vista y espacio de acciones unificado, frente a OpenVLA (7B, mas pesado y con acciones discretizadas) y Octo (mucho mas pequeno pero con menor capacidad de generalizacion). Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Brecha de morfologia (embodiment gap): el modelo no generaliza a plataformas roboticas no vistas en el preentrenamiento; requiere fine-tuning con datos del robot objetivo.
- Idioma: solo soporta instrucciones en ingles.
- Riesgo de alucinacion motora: al ser un modelo generativo de difusion, puede producir trayectorias fisicamente invalidas o inseguras; es imprescindible validacion y limites de seguridad en el robot.
- Sesgos de dataset: el preentrenamiento se apoya en datasets de robotica mayoritariamente academicos, con posibles sesgos hacia entornos de laboratorio y tareas concretas.
- Licencia MIT: permite uso comercial, pero el autor de esta copia en Hugging Face es un tercero; se recomienda verificar los pesos frente al repositorio oficial.
- Sin benchmarks publicados en esta ficha: no se puede afirmar rendimiento comparativo sin datos verificados.
- No apto para tareas de NLP general: su salida es accion motora, no texto.

## Enlaces

- Hugging Face (copia del usuario): https://huggingface.co/introvoyz04/rdt-1b
- Repositorio oficial en Hugging Face: https://huggingface.co/robotics-diffusion-transformer/rdt-1b
- Codigo en GitHub: https://github.com/thu-ml/RoboticsDiffusionTransformer
- Paper (arXiv): https://arxiv.org/pdf/2410.07864
- Pagina del proyecto: https://rdt-robotics.github.io/rdt-robotics/
- Dataset de fine-tuning: https://huggingface.co/datasets/robotics-diffusion-transformer/rdt-ft-data
- Codificador visual SigLIP: https://huggingface.co/google/siglip-so400m-patch14-384
- Codificador de lenguaje T5: https://huggingface.co/google/t5-v1_1-xxl
- RT-1 Dataset: https://robotics-transformer1.github.io/
- RH20T: https://rh20t.github.io/
- DROID: https://droid-dataset.github.io/
- BridgeData V2: https://rail-berkeley.github.io/bridgedata/
- RoboSet: https://robopen.github.io/roboset/
- Open X-Embodiment: https://robotics-transformer-x.github.io/
