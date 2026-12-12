# hmkang/d1sh-molmospaces-pnp

## Resumen

d1sh-molmospaces-pnp es un conjunto de checkpoints de ajuste fino supervisado (SFT) sobre el modelo base LiquidAI/d1-3B, publicado por el usuario hmkang. No se trata de un modelo de lenguaje generalista, sino de una politica vision-lenguaje-accion (VLA) especializada en la tarea de pick-and-place del simulador MolmoSpaces. El modelo recibe dos imagenes (camara de hombro y camara de muneca) y debe responder a la pregunta de accion de d1-showharness seleccionando uno de los 15 tokens discretos de accion del vocabulario molmo15 (seis MV_*, seis RT_*, GRASP, RELEASE y DONE), expresados en el marco de referencia propio del robot.

El ajuste se realiza mediante LoRA sobre el modelo base de LiquidAI, un modelo de 3.000 millones de parametros con capacidades de vision. El repositorio contiene dos variantes: una entrenada sobre 1.000 episodios (75.977 fotogramas) y otra sobre un conjunto ampliado de 7.171 episodios. El interes tecnico reside en que demuestra un flujo completo de conversion de un modelo VLA generalista en un controlador de robot de accion discreta, con evaluacion por epoca sobre un split de validacion de episodios completos.

La relevancia actual es acotada pero significativa para el nicho de robotica con modelos fundacionales: muestra como adaptar un VLM de 3B a una tarea de control concreta con LoRA, cuantificar el rendimiento en terminos de NLL, accuracy y macro recall, y documentar cuidadosamente la inversion de ejes entre el dataset y el marco del robot (intercambio izquierda/derecha). El repositorio ocupa 2,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (base LiquidAI/d1-3B) con adaptadores LoRA para accion discreta |
| Parametros totales | 3.000 millones (modelo base d1-3B); parametros LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el codigo de carga) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0-and-apache-2.0 (LFM Open License v1.0 del modelo base) |
| Formato de pesos | safetensors (adaptadores LoRA, cargables con PEFT) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-3B, un VLM de 3.000 millones de parametros, y se ajusta mediante LoRA (Low-Rank Adaptation) para producir una respuesta de accion discreta. La entrada son dos imagenes renderizadas a 624 x 352 y redimensionadas a 448 x 256 con PIL LANCZOS (112 tokens de imagen d1 cada una), correspondientes a la camara de hombro y a la camara de muneca. La salida es uno de los 15 tokens del vocabulario molmo15: seis de movimiento (MV_*), seis de rotacion (RT_*), GRASP, RELEASE y DONE.

El entrenamiento es SFT supervisado sobre el dataset hmkang/molmospaces-pnp-discrete-tokens (config default, revision 43ad970), compuesto por 1.000 episodios y 75.977 fotogramas, con split de 900/100 episodios de entrenamiento y validacion. La variante ampliada usa la revision 58da5d5 con 7.171 episodios y 733 episodios de validacion que incluyen los 100 anteriores. Una innovacion destacable es la conversion de ejes con `mlxp/hf_to_rows.py --swap-lr`: los nombres MV_RIGHT/RT_ROLL_RIGHT del dataset corresponden a la izquierda del robot, por lo que las filas se convierten para que el modelo responda en el marco propio del robot. La evaluacion se hace por epoca sobre episodios completos retenidos, midiendo NLL, accuracy top-1 y macro recall.

## Capacidades

- Prediccion de acciones discretas de pick-and-place a partir de dos vistas de camara (hombro y muneca).
- Seleccion entre 15 tokens de accion: seis movimientos, seis rotaciones, GRASP, RELEASE y DONE.
- Razonamiento visoespacial limitado a la tarea de manipulacion entrenada.
- Respuesta en el marco de referencia propio del robot (izquierda/derecha corregidos respecto al dataset).
- No soporta tool calling ni function calling: es una politica de control, no un agente conversacional.
- No soporta agentes multi-paso ni planificacion de tareas fuera de la secuencia de acciones entrenada.
- Capacidades multilingues no disponibles (la tarea no es linguistica).
- No dispone de modo thinking, vision general ni audio; la vision esta restringida al formato de dos camaras del dataset.

## Casos de uso

- Control de un brazo robotico en simulacion MolmoSpaces: el modelo recibe las dos vistas y emite el siguiente token de accion, que se envia al controlador tras revertir el intercambio izquierda/derecha con el mismo `--swap-lr`.
- Punto de partida para aprendizaje por refuerzo: la model card recomienda la epoca de menor NLL como politica mejor calibrada desde la que iniciar RL.
- Investigacion en VLA de accion discreta: permite comparar la formulacion de 15 tokens frente a acciones continuas en tareas de pick-and-place.
- Generacion de datos sinteticos de demostracion: el modelo puede etiquetar fotogramas nuevos del simulador con acciones plausibles para ampliar datasets.
- Evaluacion de robustez visomotora: al usar camara de hombro y de muneca, sirve para estudiar como afecta la oclusion o el cambio de punto de vista a la precision de la politica.
- Reproduccion de experimentos de SFT con LoRA sobre modelos de 3B: el repositorio incluye logs completos y tablas por epoca para replicar el entrenamiento.
- Prototipado de pipelines de robotica con modelos fundacionales: util para validar la integracion transformers + PEFT + simulador antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados sobre el split de validacion retenido (episodios completos), evaluados al final de cada epoca:

| Variante | Epocas | Mejor NLL (epoca) | Mejor accuracy (epoca) | Mejor macro recall (epoca) | Recomendada |
|---|---|---|---|---|---|
| d1-3B LoRA | 10 | 0,5456 (6) | 0,8209 (6) | 0,6740 (5) | epoch6 |
| d1-3B LoRA (7k episodios) | 8 | 0,4224 (5) | 0,8461 (7) | 0,7151 (5) | epoch5 |

La variante de 7k episodios se valida sobre 733 episodios que incluyen los 100 de la primera, por lo que sus cifras no son directamente comparables con la otra fila. La epoca recomendada es la de menor NLL (politica mejor calibrada); epocas posteriores pueden subir la accuracy top-1 mientras el NLL empeora por sobreconfianza en las filas erroneas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 3B en bfloat16 requiere del orden de 6-8 GB solo para pesos, mas el coste de las dos imagenes (112 tokens cada una).
- GPU recomendadas: no disponible; por tamano, una GPU con 16 GB o mas (RTX 4090, A100, H100) es suficiente para el modelo base en bfloat16.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) y en tarjetas de 16 GB, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` y `peft` para los adaptadores LoRA; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1sh-molmospaces-pnp | 3B (base) + LoRA | no disponible | Pick-and-place discreto en MolmoSpaces | lfm1.0-and-apache-2.0 | Hugging Face |
| LiquidAI/d1-3B (base) | 3B | no disponible | VLM generalista | LFM Open License v1.0 | Hugging Face |
| Otros VLA de accion discreta | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: solo responde a la tarea de pick-and-place de MolmoSpaces; no es un modelo de proposito general.
- Inversion de ejes critica: si se envia un token al controlador del dataset sin revertir el intercambio izquierda/derecha, el robot ejecutara el movimiento opuesto. Hay que servir y evaluar con `D1_VOCAB=molmo15` y aplicar el mismo `--swap-lr` a la inversa.
- Las cifras de la variante de 7k episodios no son comparables con las de 1k porque el split de validacion difiere.
- Riesgo de sobreconfianza en epocas tardias: la accuracy top-1 puede subir mientras el NLL empeora; la model card recomienda usar la epoca de menor NLL.
- Restricciones de licencia: hereda la LFM Open License v1.0 del modelo base; conviene revisar sus terminos para uso comercial.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede emitir acciones invalidas o incoherentes fuera de la distribucion de entrenamiento.
- Idiomas y contexto: no disponibles; la tarea no es linguistica.
- Sin descargas ni likes registrados: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hmkang/d1sh-molmospaces-pnp
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia del modelo base: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/hmkang/molmospaces-pnp-discrete-tokens
- Codigo: https://github.com/JunHoo-Lee/d1-showharness-rl/tree/hyeonmo/molmospace (rama `hyeonmo/molmospace`)
