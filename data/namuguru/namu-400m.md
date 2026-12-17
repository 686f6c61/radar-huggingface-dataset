# namuguru/namu-400m

## Resumen

Namu-400M es un modelo de lenguaje de tipo decoder-only basado en la arquitectura Llama, desarrollado por el usuario namuguru y publicado en Hugging Face. Con aproximadamente 402 millones de parametros, se trata de un modelo compacto orientado a la investigacion de dinamicas de entrenamiento (training dynamics) y al estudio de checkpoints intermedios, tal y como indican sus etiquetas (pretraining, training-dynamics, checkpoints, tensorboard).

El modelo se presenta como un caso de estudio de preentrenamiento mas que como un asistente listo para produccion: el repositorio incluye checkpoints y registros de TensorBoard, y el dataset asociado se denomina namuguru/canopy. Su relevancia actual radica en su utilidad para investigadores que quieran reproducir o analizar la evolucion del entrenamiento de un transformer de escala media, no en su rendimiento competitivo frente a modelos de frontera.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El tamano del repositorio (1610 GB) sugiere que contiene numerosos checkpoints intermedios ademas de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder-only transformer) |
| Parametros totales | 402.168.832 (~402M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | other (condiciones personalizadas, acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama, un transformer decoder-only con atencion causal, y cuenta con 402.168.832 parametros segun los metadatos del Hub. El repositorio incluye registros de TensorBoard y multiples checkpoints, lo que indica que el entrenamiento se documento de forma detallada con el objetivo de analizar su dinamica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset (mas alla del identificador namuguru/canopy), ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles como capacidad base de un modelo de lenguaje preentrenado.
- Razonamiento y codigo: no disponible (no se documentan capacidades especificas ni evaluaciones).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion de dinamicas de entrenamiento: el repositorio incluye checkpoints y registros de TensorBoard, lo que permite analizar la evolucion de las metricas de entrenamiento y el comportamiento del modelo en distintas fases.
- Estudio de escalado en modelos pequenos: con ~402M de parametros, sirve como punto de referencia para comparar curvas de perdida y estabilidad frente a modelos de mayor escala.
- Experimentos academicos de preentrenamiento: util para validar pipelines de entrenamiento (tokenizacion, schedules, optimizadores) antes de escalar a modelos mayores.
- Analisis de checkpoints intermedios: los multiples checkpoints permiten estudiar fenomenos como la formacion de capacidades o el olvido durante el preentrenamiento.
- Docencia y formacion: modelo manejable para ilustrar el funcionamiento interno de un transformer Llama en cursos o talleres.
- Base para fine-tuning experimental: al ser un modelo pequeno con pesos en safetensors, puede adaptarse con LoRA o fine-tuning completo en entornos de investigacion con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~402M de parametros en precision completa (fp32) se situaria en torno a 1,6 GB de pesos, y en fp16/bf16 alrededor de 0,8 GB, sin contar overhead de activaciones y cache KV (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia poder alojar los pesos en fp16.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPU con al menos 4 GB de VRAM, aunque no hay datos oficiales.
- Opciones de despliegue: al estar en formato safetensors y arquitectura Llama, es compatible con frameworks habituales como transformers, vLLM, llama.cpp (previa conversion a GGUF) u Ollama (previa conversion), aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| namu-400m | ~402M | no disponible | other (gated) | Hugging Face (acceso restringido) |
| GPT-2 medium | ~355M | 1024 tokens | MIT | Abierta |
| Pythia-410M | ~410M | 2048 tokens | Apache 2.0 | Abierta |
| SmolLM-360M | ~360M | 2048 tokens | Apache 2.0 | Abierta |

La comparativa se basa en el tamano de parametros; no hay datos de rendimiento de namu-400m que permitan una comparacion cuantitativa. Frente a alternativas como Pythia-410M o SmolLM-360M, namu-400m destaca por su orientacion a la investigacion de dinamicas de entrenamiento (checkpoints y TensorBoard), pero presenta una licencia menos permisiva y acceso restringido.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo preentrenado en ingles, es probable que herede sesgos de su corpus, pero no se documentan.
- Riesgo de alucinacion: alto en un modelo de ~402M sin alineacion documentada; no se recomienda su uso en tareas factuales sin verificacion.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia "other" con acceso gated; es imprescindible revisar las condiciones antes de cualquier uso comercial o redistribucion.
- Caveats para produccion: el modelo parece orientado a investigacion (etiquetas de training-dynamics y checkpoints); no hay evidencias de evaluaciones de calidad, seguridad ni soporte de tool calling.
- El repositorio ocupa 1610 GB, lo que implica una descarga muy costosa si se quieren obtener todos los checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-400m
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
