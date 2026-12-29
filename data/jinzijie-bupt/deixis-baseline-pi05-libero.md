# jinzijie-bupt/deixis-baseline-pi05-libero

## Resumen

`deixis-baseline-pi05-libero` es un policy de robotica vision-language-action (VLA) derivado del modelo π0.5 de Physical Intelligence, fine-tuneado sobre el benchmark de simulacion LIBERO. Lo publica el autor jinzijie-bupt como parte del proyecto Deixis, una investigacion sobre instrucciones de robot contrafactuales ("Deixis: Following Counterfactual Robot Instructions through Two Points"). Se trata del baseline "instruction" de la semilla 0, es decir, la referencia que ejecuta la instruccion de la tarea de forma literal y sin ningun mecanismo de punteria (pointer), que en el articulo se compara contra un policy condicionado por puntos.

El modelo recibe imagenes RGB de la camara frontal y de muneca junto con el estado del robot, y devuelve una secuencia de comandos de efector final y acciones de pinza. Es relevante ahora porque sirve de punto de partida reproducible para medir cuanta capacidad de seguimiento de instrucciones tiene realmente un VLA tipo π0.5 en LIBERO y que ocurre cuando se cambian las instrucciones de forma contrafactual.

Los metadatos del Hub indican 3.616.757.520 parametros de pesos completos, con 3,35B parametros actualizados durante el fine-tuning. El repo ocupa 7,2 GB en safetensors/PyTorch. No esta pensado como un modelo de proposito general, sino como un checkpoint de evaluacion reproducible para LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, derivada de PaliGemma, transformers sobre potencia de inferencia de politica robotica |
| Parametros totales | 3.616.757.520 (metadatos del Hub); 3,35B actualizados en el fine-tuning |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la modalidad es observacion + instruccion de episodio, no contexto de texto largo) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en PyTorch/bf16 segun la receta de entrenamiento) |
| Idiomas soportados | ingles (instrucciones de LIBERO) |
| Licencia | gemma (sujeto a los Gemma Terms of Use) |
| Formato de pesos | PyTorch / safetensors |
| Pipeline | robotics |
| Libreria | pytorch |
| Tamano del repo | 7,2 GB |
| Dataset asociado | `jinzijie-bupt/Deixis` |

## Arquitectura y entrenamiento

Se parte del checkpoint oficial de OpenPI para LIBERO (`gs://openpi-assets/checkpoints/pi05_libero/`), convertido a PyTorch, y se realiza un fine-tuning completo de 3,35B parametros durante 3.000 pasos. El optimizador es AdamW con beta = (0.9, 0.95), recorte de gradiente en 1.0 y batch efectivo de 32, con microbatch de 4 y precision bf16. Tras 300 pasos de warm-up, la tasa de aprendizaje decae desde 5e-5 hasta un 10% de ese valor con un schedule coseno.

Los datos de entrenamiento provienen de LIBERO-Spatial, LIBERO-Object, un subconjunto de LIBERO-90 y escenas relacionales "bowl" de LIBERO-90, con pesos de muestreo de 0.32, 0.24, 0.15 y 0.12 respectivamente. Se anade un quinto conjunto de 300 demostraciones exitosas generadas con script en layouts aleatorizados, con peso de muestreo 0.20. El modelo no expone innovaciones como decodificacion especulativa o atencion lineal; la arquitectura y el esquema de observacion siguen el pipeline estandar de OpenPI para LIBERO.

## Capacidades

- Politica robotica VLA: recibe imagenes RGB frontales y de muneca y el estado del robot, y emete una secuencia de comandos de efector final y acciones de pinza.
- Seguimiento de instrucciones de tarea en ingles, pasando la instruccion del episodio de forma literal (texto sin formato de puntero).
- Subescalado de acciones en chunks: produce diez acciones y se ejecutan las cinco primeras antes de solicitar un nuevo chunk.
- Funciona como baseline de comparacion en LIBERO-Spatial, LIBERO-Object y variantes contrafactuales (CF-Spatial, CF-Object) y de negacion.
- Integracion con servidores WebSocket estandar de OpenPI (puerto 8000) y con los scripts de evaluacion del repositorio Deixis.
- No dispone de soporte declarado de tool calling, agentes multi-paso, vision generativa ni audio.

## Casos de uso

- Evaluacion de referencia de p0.5 en LIBERO: sirve como linea base contra la que medir el checkpoint condicionado por puntos en el articulo Deixis, usando exactamente la misma receta de observacion y accion.
- Estudio de seguimiento contrafactual de instrucciones: util para cuantificar en que medida cambiar solo el texto de la instruccion modifica la trayectoria, con los conjuntos CF-Spatial y CF-Object.
- Analisis de sensibilidad a la negacion: permite estudiar por que el modelo falla casi por completo (1/324) en instrucciones negadas, lo que ayuda a disenar mejoras de datos o perdidas.
- Reproduccion experimental en simulacion: se puede servir en un servidor WebSocket local en el puerto 8000 y lanzar los scripts del repositorio para obtener resultados reproducibles en entornos aislados.
- Desarrollo de baselines de control de robots manipuladores: el checkpoint permite validar pipelines de adquisicion de imagenes RGB y sincronizacion con acciones antes de pasar a arquitecturas v2 o politicas con pointers.
- Comparacion frente a modelos alternativos VLA en el mismo benchmark: al ser pesos publicos, se puede integrar en tablas comparativas con otros VLA en tareas de manipulacion de LIBERO.
- Generacion de datos de evaluacion para revision de robustez: los records de evaluacion de LIBERO comparten formato con el dataset `jinzijie-bupt/Deixis`, lo que facilita la comparacion cruzada.

## Benchmarks y rendimiento

| Test | Policy seed 0 | Pooled (3 semillas) |
|---|---:|---:|
| Original spatial | 142/150 (94.7%) | 436/450 (96.9%) |
| CF-Spatial | 26/150 (17.3%) | 90/450 (20.0%) |
| CF-Object | 32/150 (21.3%) | 75/450 (16.7%) |
| Negation, tercer conjunto | 0/108 (0.0%) | 1/324 (0.3%) |

Los conteos indican episodios exitosos sobre el total de episodios de cada test. La columna "Pooled" agrega tres semillas de policy segun el articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 3.616.757.520 parametros en bf16, la estimacion bruta de memoria de pesos seria del orden de 7 GB, mas overhead de activaciones y del servidor OpenPI.
- GPU recomendadas: no disponible; el repo indica usar el servidor WebSocket estandar de OpenPI en el puerto 8000, pero no especifica el modelo de GPU.
- Encaje en GPU de consumidor: no disponible; el tamano de pesos sugiere que una GPU con 16-24 GB de memoria podria acomodarlo en bf16, pero el autor no lo confirma.
- Opciones de despliegue: servidor WebSocket de OpenPI para LIBERO, evaluacion mediante `scripts/eval_libero_cf.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado modelos comparables especificos en la informacion proporcionada. El unico referente citado es el checkpoint oficial de OpenPI para LIBERO (`gs://openpi-assets/checkpoints/pi05_libero/`), del que este modelo deriva por fine-tuning. No se dispone de datos de otros VLA de la misma categoria para construir una tabla comparativa.

## Limitaciones y advertencias

- El simulador varia el objeto objetivo mientras el destino permanece fijo dentro de cada conjunto de test; cambiar solo la instruccion a menudo deja el movimiento entrenado sin cambios.
- Bajada muy marcada de rendimiento en instrucciones contrafactuales (CF-Spatial 17.3%, CF-Object 21.3%) y colapso practico con negaciones (0/108 en seed 0).
- Solo soporta instrucciones en ingles y esta ajustado a escenarios LIBERO concretos; no esta pensado para uso fuera de ese simulador.
- La licencia es "gemma" y deriva de pesos PaliGemma, por lo que se aplican las Gemma Terms of Use; conviene revisar restricciones de uso comercial antes de desplegar.
- Los activos del simulador y las demostraciones robot originales se distribuyen por separado, lo que anade pasos de configuracion al evaluar.
- Se recomienda ejecutar el servidor WebSocket de OpenPI y los scripts de evaluacion en entornos separados segun la documentacion del repositorio, usando imagenes sin modificar y desactivando el preprocesado dependiente de puntos para este baseline.
- No hay informacion publicada sobre sesgos, alucinacion textual ni robustez fuera de los conjuntos LIBERO evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-baseline-pi05-libero
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de codigo Deixis: https://github.com/jinzijie-bupt/Deixis
- Checkpoint OpenPI LIBERO: https://github.com/Physical-Intelligence/openpi/blob/main/examples/libero/README.md
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Articulo citado: Jin et al., "Deixis: Following Counterfactual Robot Instructions through Two Points", arXiv preprint, 2026
