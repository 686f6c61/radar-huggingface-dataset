# DreamStarPaint/AetherMind-V5-300M-Instruct

## Resumen

AetherMind-V5-300M-Instruct es un modelo de generacion de texto desarrollado por DreamStarPaint bajo la arquitectura propietaria PMNN (Physics Matrix Neural Network, "General-Purpose Substrate Architecture"). El modelo se presenta como una alternativa no estadistica al Transformer: sustituye la atencion por sincronizacion de fases de Kuramoto, reemplaza la red feed-forward por una FNN de resonancia-onda estacionaria y anade campos de deriva, termodinamica y tiempo como restricciones fisicas explicitas. La etapa de salida fusiona flow matching continuo ELF.

El modelo se distribuye como checkpoint Instruct de 300M (la tabla de presets de la model card indica 187,6M parametros para el preset `300m`), entrenado sobre los datasets DreamStarPaint/MOSS y Moemuu/Muice-Dataset, con soporte declarado para chino e ingles. La model card advierte explicitamente de que el proyecto "solo acaba de pasar la etapa de validacion experimental", por lo que debe considerarse un artefacto de investigacion mas que un modelo listo para produccion.

El repositorio ocupa 2,8 GB e incluye, ademas del checkpoint, un paquete de destilacion de conocimiento desde MiniCPM5-2B (`pmnn_text_kd/`), una via separada del entrenamiento de 300M. La relevancia actual es fundamentalmente arquitectonica: propone un sustrato alternativo al Transformer con una justificacion matematica de isomorfismo entre el peso `w` de `KuramotoSync` y la atencion estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PMNN (Physics Matrix Neural Network): sincronizacion de fases de Kuramoto en lugar de atencion, FNN de resonancia-onda estacionaria, campos de deriva/termodinamica/tiempo, salida con flow matching ELF |
| Parametros totales | 187,6M (preset `300m` segun la tabla de la model card); el nombre del repo indica 300M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los ejemplos de entrenamiento usan `max_seq_len` de 128 a 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (framework declarado: PyTorch) |

## Arquitectura y entrenamiento

PMNN es una arquitectura posicionalmente analoga a un Transformer pero declarada no estadistica. La capa de mezcla de tokens es un `KuramotoSync` que sustituye la atencion por sincronizacion de fases; la model card afirma que el peso `w` calculado dentro de `KuramotoSync` es isomorfo a la atencion de un Transformer, lo que permite alinear atencion sin capa de proyeccion durante la destilacion. La red feed-forward se reemplaza por una FNN de resonancia-onda estacionaria, y se anaden campos de deriva, termodinamica y tiempo como restricciones fisicas explicitas. La etapa de salida fusiona flow matching continuo ELF.

El entrenamiento se realiza con PyTorch sobre los datasets DreamStarPaint/MOSS y Moemuu/Muice-Dataset. La model card documenta presets de escala con VRAM medida en una RTX 3050 de 4 GB (batch=4, seq=128, incluyendo estado del optimizador): `tiny` 2,7M (~0,05 GB), `small` 16,2M (0,33 GB), `100m` 88,2M (1,67 GB), `300m` 187,6M (3,49 GB con AdamW, 2,24 GB con Adafactor) y `1b` ~1,1B (solo cloud, aproximadamente 100 GPU-horas). No se indica el numero de tokens de entrenamiento ni si hubo RLHF o DPO. Existe una via de destilacion desde MiniCPM5-2B documentada en `docx/PMNN_蒸馏方案_MiniCPM5教师.md`.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento y generacion condicionada por prompt (tarea declarada: `text-generation`).
- Capacidad de seguir instrucciones en la variante Instruct.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a zh y en segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Validacion de arquitecturas alternativas al Transformer: el modelo sirve como banco de pruebas para investigar si la sincronizacion de Kuramoto y las FNN de resonancia pueden igualar a la atencion estandar en tareas de generacion, gracias a los presets de escala documentados (2,7M a 1,1B) y a la posibilidad de entrenar en una GPU consumer de 4 GB.
- Investigacion sobre destilacion entre arquitecturas dispares: el paquete `pmnn_text_kd/` permite reproducir la destilacion desde MiniCPM5-2B y comprobar empiricamente el isomorfismo declarado entre `KuramotoSync` y la atencion, sin capa de proyeccion.
- Experimentos de flow matching en la etapa de salida: el modelo integra flow matching continuo ELF, por lo que es adecuado para estudiar la fusion de decodificacion discreta y continua en modelos pequenos.
- Prototipado de asistentes conversacionales en chino e ingles a baja escala: con 187,6M parametros y licencia CC-BY-4.0, puede desplegarse en entornos de laboratorio para pruebas de dialogo multi-turno, siempre que se asuma su estado experimental.
- Educacion y docencia en arquitecturas neuronales: la documentacion de presets, VRAM medida y scripts de entrenamiento (`prepare_data.py`, `train.py`, `generate.py`, `smoke_test.py`) facilita reproducir el ciclo completo de preprocesado, entrenamiento y generacion en un portatil con RTX 3050.
- Base para fine-tuning ligero: al ser un checkpoint Instruct de 187,6M con licencia permisiva CC-BY-4.0, puede adaptarse a dominios concretos en GPUs de gama media (por ejemplo, con Adafactor a 2,24 GB de pico).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para entrenamiento (medida en la model card, batch=4, seq=128, con estado del optimizador): preset `300m` (187,6M) con AdamW 3,49 GB (87% de 4 GB) y con Adafactor 2,24 GB (56% de 4 GB). El preset `100m` (88,2M) consume 1,67 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (187,6M) cabria en GPUs consumer de 4 GB o menos en fp16, pero no se han publicado mediciones.
- GPU recomendadas: la model card reporta mediciones en una RTX 3050 de 4 GB; para el preset `1b` (~1,1B) indica "cloud only (roughly 100 GPU-hours)" sin especificar GPU.
- Cabe en GPU consumer: si, los presets hasta `300m` se han ejecutado en una RTX 3050 de 4 GB (con Adafactor para el `300m`).
- Opciones de despliegue: el repositorio usa PyTorch y scripts propios (`train.py`, `generate.py`, `scripts/run_cloud.sh`, `scripts/run_local.bat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AetherMind-V5-300M-Instruct | 187,6M (preset `300m`) | No disponible | PMNN (Kuramoto + FNN resonante + flow matching) | CC-BY-4.0 | Hugging Face y ModelScope |
| MiniCPM5-2B | ~2B (segun nombre) | No disponible | Transformer | No disponible en la informacion | Usado como profesor de destilacion en este proyecto |
| Modelos Transformer pequenos de ~200M (p. ej. GPT-2 small, 124M) | ~124M | 1024 | Transformer | MIT (GPT-2) | Ampliamente disponible |

La comparativa se limita a lo que la informacion proporcionada permite; no hay datos de rendimiento del modelo frente a alternativas.

## Limitaciones y advertencias

- Estado experimental: la model card declara que el proyecto "solo acaba de pasar la etapa de validacion experimental"; no es un modelo validado para produccion.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 187,6M sin benchmarks publicados, el riesgo es desconocido y presumiblemente alto en tareas abiertas.
- Idiomas: solo chino e ingles; sin soporte declarado de castellano.
- Contexto: no se documenta la longitud de contexto del checkpoint Instruct; los ejemplos de entrenamiento usan secuencias de 128 a 512 tokens.
- Licencia: CC-BY-4.0 permite uso comercial con atribucion, pero no incluye garantias ni clausulas de responsabilidad; conviene revisar obligaciones de atribucion en productos derivados.
- Confusion de artefactos: el repositorio mezcla el checkpoint de 300M con un paquete de destilacion desde MiniCPM5-2B (`pmnn_text_kd/`); la propia model card advierte de no confundir ambas vias.
- Documentacion mayoritariamente en chino y con rutas de Windows (`D:\AetherMind-V5\`), lo que anade friccion para su reproduccion en entornos Linux.
- Sin datos de cuantizacion, tool calling, agentes ni benchmarks: no debe asumirse ninguna de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/AetherMind-V5-300M-Instruct
- Demo online (ModelScope): https://modelscope.cn/studios/xuanxixue/AetherMind-V5-300M-Instruct
- Modelo en ModelScope: https://modelscope.cn/models/xuanxixue/AetherMind-V5-300M-Instruct
- Dataset DreamStarPaint/MOSS: https://huggingface.co/datasets/DreamStarPaint/MOSS
- Dataset Moemuu/Muice-Dataset: https://huggingface.co/datasets/Moemuu/Muice-Dataset
