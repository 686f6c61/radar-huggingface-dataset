# duort/pi05-libero-static

## Resumen

`pi05-libero-static` es una conversion a safetensors en BF16 del checkpoint oficial `pi05_libero` de Physical Intelligence, publicado dentro del repositorio OpenPI. El modelo es un VLA (vision-language-action) orientado a control robotico: recibe imagenes RGB (vista frontal y de muneca), un vector de estado de 8 dimensiones y una instruccion en lenguaje natural, y produce chunks de 10 acciones de 7 dimensiones para un manipulador. Lo publica el usuario duort como artefacto listo para servir sin JAX mediante el runtime DuoRT.

La relevancia del artefacto no esta en los pesos en si (que son los oficiales de PI, sin reentrenamiento) sino en el formato de despliegue y en el benchmark que lo acompania: sobre LIBERO-Dynamic a 20 Hz, el checkpoint estatico servido con DuoRT alcanza un 60,9 % de exito en 1.800 episodios, por encima de VLASH (55,4 %) y del OpenPI JAX Async oficial (57,8 %), con una latencia media de chunk de 38,5 ms. Es decir, se obtiene una mejora de rendimiento en tiempo real sin reentrenar el modelo para dinamicidad ni para latencia.

El modelo tiene 3.353.433.872 parametros (aproximadamente 3,35 mil millones) y un repositorio de 6,7 GB. La licencia es Apache-2.0 tanto para los pesos upstream como para el runtime. No se declaran idiomas soportados en la metadata de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en PaliGemma (vision-language backbone) con cabeza de acciones; checkpoint pi05 de OpenPI |
| Parametros totales | 3.353.433.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; entrada multimodal por paso) |
| Tipos de cuantizacion | BF16 en el checkpoint; el runtime DuoRT admite `fast_precision="fp8"` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), con `norm_stats.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue el diseno pi05 de Physical Intelligence: un backbone vision-language tipo PaliGemma que procesa dos vistas RGB de 256x256 (imagen frontal y de muneca), un estado propioceptivo de 8 dimensiones y una instruccion textual tokenizada con SentencePiece (`<bos>` con id 2). La salida es un chunk de 10 acciones de 7 dimensiones (`chunk_size = 10`), con `discrete_state_input = false`. El checkpoint conserva los 811 tensores del Orbax original de forma lossless, junto con las estadisticas de normalizacion cuantil de estado y accion.

No hay reentrenamiento ni fine-tuning por parte del publicador: es una conversion de formato. El autor no documenta el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos deben consultarse en la documentacion de OpenPI. La innovacion tecnica relevante esta en el lado del serving: DuoRT ejecuta el modelo sin JAX con precision mixta (fp8 opcional) y logra chunks en 38,5 ms de media (38,2 ms P50, 46,1 ms P99) en una RTX 5090, lo que permite bucle de control a 20 Hz.

## Capacidades

- Generacion de acciones roboticas: produce chunks de 10x7 acciones a partir de observaciones visuales y estado.
- Comprension de instrucciones en lenguaje natural para guiar la tarea (por ejemplo, "pick up the alphabet soup and place it in the basket").
- Procesamiento multimodal: dos camaras RGB (frontal y de muneca) mas vector de estado.
- Ejecucion en tiempo real: latencia de chunk compatible con control a 20 Hz.
- Serving sin JAX mediante el runtime DuoRT, con API de Python (`Engine`, `ModelRegistry`).
- Soporte de precision fp8 en inferencia para reducir coste computacional.
- Tool calling / function calling: no disponible.
- Modo thinking o razonamiento multi-paso explicito: no disponible.
- Capacidades multilingues: no documentadas.
- Vision general (captioning, VQA): no es el objetivo del checkpoint; esta especializado en control.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO: el modelo esta entrenado y evaluado para las suites de LIBERO, por lo que sirve como politica de referencia para experimentos de imitation learning y comparacion de runtimes.
- Benchmarking de latencia en tiempo real: al estar disponible en safetensors y con un runtime no-JAX, permite medir throughput y latencia en GPUs consumer (por ejemplo, RTX 5090) sin depender del stack de Orbax.
- Investigacion en VLA: sirve como punto de partida para estudiar el efecto de la latencia en el exito de tareas, ya que el benchmark LIBERO-Dynamic aisla esa variable.
- Prototipado de pipelines de robotica en Python: la API de DuoRT permite integrar el modelo en un bucle de control con `preprocess_observation`, `infer_chunk` y `postprocess_actions`.
- Evaluacion comparativa de politicas: util para contrastar LeRobot, VLASH, OpenPI JAX y DuoRT sobre el mismo checkpoint.
- Despliegue en entornos con restricciones de hardware: al caber en una sola GPU consumer y admitir fp8, es viable en estaciones de trabajo con una RTX 4090 o 5090 para experimentacion.
- Reproducibilidad de resultados: el repositorio incluye el comando exacto para reproducir los 1.800 episodios del benchmark, lo que facilita la verificacion por terceros.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre LIBERO-Dynamic, 1 GPU RTX 5090, 20 Hz, 1.800 episodios:

| Sistema | Reentrenamiento dinamico/latencia | Exito (1.800 eps) | 0,03 / 0,06 / 0,09 m/s | Latencia de chunk |
|---|---|---|---|---|
| LeRobot PyTorch Sync (K=10) | No | 43,1 % (775/1.800) | 48,7 % / 42,5 % / 38,0 % | 147,2 ms (bloqueante) |
| LeRobot PyTorch Async (K=6) | No | 48,4 % (871/1.800) | 55,7 % / 45,2 % / 44,3 % | 147,2 ms |
| VLASH | Si (latency-aware) | 55,4 % (998/1.800) | 65,7 % / 54,7 % / 46,0 % | 104,0 ms |
| OpenPI JAX Async (K=4) | No | 57,8 % (1.041/1.800) | 64,8 % / 57,5 % / 51,2 % | 60,0 ms |
| DuoRT (K=5) | No | 60,9 % (1.097/1.800) | 69,7 % / 60,3 % / 52,8 % | 38,5 ms media (38,2 P50 / 46,1 P99) |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa aproximadamente 6,7 GB en disco; en inferencia se necesita espacio adicional para activaciones y buffers. Con fp8 la huella se reduce de forma significativa.
- GPU recomendadas: RTX 5090 (usada en el benchmark oficial), RTX 4090, A100, H100. Cualquier GPU con al menos 16 GB de VRAM deberia poder alojar el modelo en BF16 con margen razonable.
- Cabe en GPU consumer: si, segun el benchmark publicado en una unica RTX 5090 a 20 Hz.
- Opciones de despliegue: runtime DuoRT (`pip install "duort[all]"`), con API Python. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para un VLA de robotica.
- Latencia y throughput: 38,5 ms de media por chunk (38,2 ms P50, 46,1 ms P99) en RTX 5090 con K=5, suficiente para control a 20 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Exito LIBERO-Dynamic | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-libero-static (DuoRT) | 3,35 B | chunk de 10 acciones | 60,9 % | Apache-2.0 | Hugging Face |
| OpenPI JAX Async (pi05_libero) | 3,35 B (mismos pesos) | chunk de 10 acciones | 57,8 % | Apache-2.0 | GitHub OpenPI / GCS |
| VLASH | no disponible | no disponible | 55,4 % | no disponible | no disponible |
| LeRobot PyTorch Async | no disponible | K=6 | 48,4 % | no disponible | no disponible |

La comparativa se limita al mismo checkpoint servido con distintos runtimes, ya que no se dispone de datos de otros VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de formato, no un modelo nuevo: hereda todas las limitaciones del checkpoint `pi05_libero` original de Physical Intelligence.
- Especifico de dominio: entrenado para tareas de manipulacion en LIBERO; no es un modelo de proposito general ni un LLM conversacional.
- Rendimiento absoluto moderado: 60,9 % de exito en LIBERO-Dynamic implica que aproximadamente 4 de cada 10 episodios fallan en el benchmark mas exigente.
- Sin datos sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo visual puede heredar sesgos de los datos de entrenamiento de PaliGemma y de LIBERO.
- Riesgo de alucinacion: no aplica en el sentido textual, pero puede generar acciones incorrectas o inseguras ante observaciones fuera de distribucion.
- Idiomas: no se declara soporte multilingue; las instrucciones de entrenamiento estan en ingles.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia de los datos y del backbone PaliGemma subyacente.
- El benchmark se ejecuta en una unica GPU (RTX 5090); el rendimiento en otros hardware no esta documentado.
- Las cifras de latencia dependen del runtime DuoRT y de la configuracion K=5; no son extrapolables a otros stacks.

## Enlaces

- Hugging Face: https://huggingface.co/duort/pi05-libero-static
- Repositorio OpenPI (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Runtime DuoRT: https://github.com/duort-project/duort
- Checkpoint upstream: `gs://openpi-assets/checkpoints/pi05_libero`
