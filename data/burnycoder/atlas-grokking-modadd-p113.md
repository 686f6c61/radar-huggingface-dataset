# BurnyCoder/atlas-grokking-modadd-p113

## Resumen

`atlas-grokking-modadd-p113` es un conjunto de tres checkpoints de transformers de una sola capa entrenados desde cero sobre la tarea sintetica de suma modular `(a + b) mod 113`. Lo desarrolla BurnyCoder como parte del proyecto "Atlas of Circuits & Manifolds", una coleccion de artefactos reproducibles para investigacion en interpretabilidad mecanicista. El modelo replica la configuracion experimental de Nanda et al. 2023 ("Progress measures for grokking via mechanistic interpretability", arXiv:2301.05217), el trabajo de referencia sobre el fenomeno del *grokking*: la generalizacion subita que aparece miles de epochs despues de que la red haya memorizado por completo el conjunto de entrenamiento.

No es un modelo de lenguaje de proposito general ni esta pensado para inferencia sobre tareas reales. Su interes es exclusivamente cientifico: permite reproducir y analizar el circuito de frecuencias de Fourier que el transformer aprende para resolver la suma modular, asi como las curvas de entrenamiento que separan la fase de memorizacion de la de generalizacion. La arquitectura es minima (1 capa, `d_model=128`, 4 cabezas, `d_mlp=512`, vocabulario de 113 tokens de salida y contexto de 3 posiciones), lo que la convierte en un banco de pruebas controlado para tecnicas de interpretabilidad.

Los tres checkpoints (seeds 0, 1 y 2) muestran el mismo comportamiento cualitativo: memorizacion en unos cientos de epochs y generalizacion miles de epochs despues, apoyada en un numero reducido de frecuencias clave. El repositorio pesa 0.0 GB y esta publicado con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 capa (estilo GPT, `HookedTransformer` de TransformerLens) |
| Parametros totales | no disponible (arquitectura minima: `d_model=128`, `d_mlp=512`, `d_vocab=114`, `n_ctx=3`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 3 tokens (`n_ctx=3`) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | no aplica (tarea sintetica de aritmetica modular) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pt`), compatible con TransformerLens |
| Capas | 1 |
| Dimension del modelo | 128 |
| Cabezas de atencion | 4 (`d_head=32`) |
| Dimension MLP | 512, activacion ReLU |
| Normalizacion | ninguna |
| Vocabulario de entrada / salida | 114 / 113 |
| Tarea | `(a + b) mod 113` |
| Fraccion de entrenamiento | 0.3 |
| Optimizador | AdamW, lr 1e-3, weight decay 1.0, betas (0.9, 0.98), batch completo |
| Epochs | 40.000 |
| Seeds | 0, 1, 2 |
| Framework | PyTorch / TransformerLens |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de una sola capa sin normalizacion, con atencion multi-cabeza (4 cabezas de dimension 32) y un MLP de 512 unidades con activacion ReLU. La entrada es una secuencia de 3 posiciones que codifica los operandos y el simbolo de igualdad, y la salida es una distribucion sobre 113 clases correspondientes a los residuos modulo 113. El vocabulario de entrada tiene 114 tokens (113 digitos mas el token de igualdad) y el de salida 113.

El entrenamiento sigue exactamente la receta de Nanda et al. 2023: AdamW con learning rate 1e-3, weight decay 1.0, betas (0.9, 0.98), batch completo y 40.000 epochs sobre solo el 30% de los pares posibles `(a, b)`. Con esta configuracion, las tres seeds memorizan el conjunto de entrenamiento en unos pocos cientos de epochs y generalizan al conjunto de test miles de epochs mas tarde, el comportamiento caracteristico del grokking. La innovacion tecnica relevante no esta en la arquitectura sino en el fenomeno que el checkpoint captura: la red desarrolla un algoritmo de Fourier que representa los operandos como combinaciones de unas pocas frecuencias clave, y el atlas asociado documenta curvas de entrenamiento, espectros de frecuencias y ablaciones sobre ese circuito.

## Capacidades

- Resolucion de la tarea sintetica `(a + b) mod 113` una vez completado el grokking.
- Reproduccion del circuito de frecuencias de Fourier descrito en Nanda et al. 2023.
- Analisis de curvas de memorizacion frente a generalizacion (progreso del grokking) en tres seeds independientes.
- Soporte de ablaciones e intervenciones mecanicistas mediante los hooks de TransformerLens.
- No soporta generacion de texto libre, codigo, matematicas generales, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues: opera sobre un vocabulario sintetico de 114 tokens.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Replicacion de experimentos de grokking: cargar los tres checkpoints y reproducir las curvas de perdida en entrenamiento y test para verificar la separacion temporal entre memorizacion y generalizacion descrita en el paper original.
- Analisis de circuitos de Fourier: extraer los pesos de embedding y las matrices de atencion para identificar las frecuencias dominantes que el modelo usa en la fase post-grokking, comparando entre seeds.
- Ablaciones mecanicistas: usar los hooks de TransformerLens para eliminar o proyectar componentes concretos (cabezas, neuronas del MLP, direcciones de frecuencia) y medir el impacto en la precision sobre el conjunto de test.
- Docencia en interpretabilidad: servir como ejemplo minimo y ejecutable en CPU de un circuito completo y bien caracterizado, adecuado para cursos o tutoriales sobre analisis de redes neuronales.
- Validacion de herramientas: banco de pruebas para verificar que implementaciones propias de tecnicas de interpretabilidad (analisis de Fourier, path patching, logit lens) producen resultados coherentes con la literatura.
- Estudio de sensibilidad a la seed: comparar los tres checkpoints para analizar que partes del circuito son invariantes entre inicializaciones y cuales varian, un problema abierto en interpretabilidad.
- Reproducibilidad de resultados: punto de partida para extensiones del experimento (distintos modulos, fracciones de entrenamiento o schedules) manteniendo una linea base fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe cualitativamente el comportamiento (memorizacion en unos cientos de epochs y generalizacion miles de epochs despues, con un numero reducido de frecuencias clave) y remite al atlas interactivo para las curvas, frecuencias y ablaciones, pero no incluye cifras numericas de precision ni de perdida.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo es diminuto (1 capa, `d_model=128`) y los checkpoints son `state_dict` en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Una GPU consumer (GTX 1650, RTX 3060 o superior) acelera el entrenamiento y las ablaciones, pero no es necesaria para inferencia.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo y TransformerLens (`HookedTransformer`). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, y no tendria sentido para esta tarea.
- Latencia y throughput: no disponibles; al tratarse de una tarea de clasificacion sobre secuencias de 3 tokens, la inferencia es del orden de microsegundos a milisegundos por lote en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atlas-grokking-modadd-p113 | no disponible (1 capa, `d_model=128`) | 3 tokens | `(a + b) mod 113` | MIT | Hugging Face |
| Checkpoints de Nanda et al. 2023 | misma arquitectura | 3 tokens | `(a + b) mod 113` | no disponible | repositorio del paper |
| Otros artefactos del Atlas of Circuits & Manifolds | variables segun entrada | variable | tareas sinteticas de interpretabilidad | MIT | Hugging Face / GitHub |

La comparativa se limita a replicas del mismo experimento, ya que no existen modelos de proposito general comparables en esta categoria. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Artefacto de investigacion: los propios autores lo describen como modelos diminutos entrenados sobre tareas sinteticas, no aptos para ningun uso downstream.
- No es un modelo de lenguaje: no genera texto, codigo ni respuestas en lenguaje natural.
- Contexto de 3 tokens y vocabulario de 114 simbolos: cualquier uso fuera de la tarea `(a + b) mod 113` carece de sentido.
- Sin datos publicados sobre sesgos, alucinacion o comportamiento fuera de distribucion; la nocion de alucinacion no aplica a esta tarea.
- Licencia MIT: permite uso comercial y modificacion, pero el valor del artefacto es cientifico, no productivo.
- Los checkpoints son `state_dict` planos que requieren reconstruir el modelo con el codigo del repositorio (`src/atlas/entries/grokking.py`) antes de cargarlos; no son cargables directamente con `from_pretrained` de Transformers.
- El comportamiento de grokking depende de la configuracion exacta (fraccion de entrenamiento, weight decay, schedule); desviarse de ella puede eliminar el fenomeno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/atlas-grokking-modadd-p113
- Paper de referencia (Nanda et al. 2023): https://arxiv.org/abs/2301.05217
- Repositorio de codigo del atlas: https://github.com/BurnyCoder/circuits-and-manifolds-from-mechanistic-interpretability-in-llms-and-other-models-atlas
- Entrada interactiva del atlas (grokking): https://burnycoder.github.io/circuits-and-manifolds-from-mechanistic-interpretability-in-llms-and-other-models-atlas/#/entry/grokking
