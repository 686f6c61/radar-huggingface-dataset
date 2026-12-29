# jinzijie-bupt/deixis-baseline-xvla-libero

## Resumen

Deixis baseline X-VLA para LIBERO es un checkpoint de politica visio-lenguaje-accion (VLA) de 0,88 mil millones de parametros, publicado por jinzijie-bupt y ajustado a partir de 2toINF/X-VLA-Libero. Su funcion es servir como linea base de comparacion "por instruccion" en el conjunto de benchmarks de manipulacion robotica LIBERO: recibe dos imagenes RGB (frontal y de muneca) y el estado del robot, y devuelve una secuencia de comandos de efector final y acciones de pinza.

El modelo es relevante porque fija el punto de referencia de la Tabla 1 del trabajo Deixis, que estudia hasta que punto una politica VLA sigue instrucciones contrafactuales en lugar de repetir el movimiento aprendido. Este baseline consume la instruccion literalmente, sin puntero ni preprocesado dependiente de puntos, de modo que la diferencia de rendimiento frente al metodo propuesto se puede atribuir a la capacidad de seguir instrucciones.

Se distribuye en formato PyTorch con pesos safetensors, licencia Apache-2.0 y un unico idioma declarado (ingles). El repositorio ocupa 3,5 GB y la model card documenta resultados completos sobre cuatro conjuntos de evaluacion de LIBERO con una semilla de politica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) X-VLA, basada en transformer, con backbone vision-lenguaje y cabecera de prediccion de acciones; requiere custom_code |
| Parametros totales | 879.738.545 (aproximadamente 0,88B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en bf16/fp32 de PyTorch) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en repositorio PyTorch (libreria pytorch); tamano del repo 3,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura X-VLA de 2toINF/X-VLA-Libero: un backbone vision-lenguaje que codifica las imagenes RGB frontal y de muneca junto con la instruccion de la tarea y el estado del robot, y una cabecera que emite acciones en el marco absoluto. La salida es un chunk de comandos de efector final y apertura/cierre de pinza que se ejecuta con el controlador del benchmark LIBERO. La entrada requiere mantener ambas imagenes intactas y pasar la instruccion del episodio tal cual, sin preprocesado dependiente de puntos.

El ajuste fino es completo sobre los 0,9B parametros durante 3.000 pasos, con AdamW (beta = 0,9 y 0,95), recorte de gradiente a 1,0 y tamano de batch efectivo de 32 (dos acumulaciones de 16). Tras 300 pasos de calentamiento, la tasa de aprendizaje decae de 1e-4 al 10% de ese valor con esquema coseno; el backbone vision-lenguaje usa 0,1 veces la tasa pico. El calculo se hace en bf16 con pesos maestros en fp32. Los datos de entrenamiento son LIBERO-Spatial, LIBERO-Object, un subconjunto de LIBERO-90 y escenas relacionales de cuenco de LIBERO-90, con pesos de muestreo de 0,32, 0,24, 0,15 y 0,12 respectivamente. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de acciones robotica: predice secuencias de comandos de efector final y acciones de pinza en el marco absoluto a partir de imagenes y estado.
- Seguimiento de instrucciones de tarea en lenguaje natural, consumidas literalmente (sin puntero ni referencias espaciales explicitas).
- Procesamiento multimodal de dos vistas RGB simultaneas (camara frontal y de muneca).
- Ejecucion por chunks: la salida es un bloque de acciones que se ejecuta con el controlador del benchmark.
- Integracion con el pipeline de evaluacion de LIBERO mediante la interfaz X-VLA.
- Capacidad multilingue: no disponible; solo se declara ingles.
- Tool calling, modo thinking, vision generalista y audio: no disponibles o no documentados.

## Casos de uso

- Evaluacion comparativa de politicas VLA en LIBERO: sirve como referencia "por instruccion" frente a metodos que usan punteros o referencias espaciales, ejecutando `scripts/eval_libero_cf.py` con el checkpoint y comparando tasas de exito por conjunto.
- Analisis de sensibilidad a instrucciones contrafactuales: al no usar puntero, permite medir cuanto cambia la trayectoria cuando se reescribe la instruccion, aislando el efecto del lenguaje frente al de la percepcion.
- Reproduccion de resultados de la Tabla 1 del trabajo Deixis con la semilla 0, usando los mismos conjuntos de evaluacion y el controlador del benchmark.
- Punto de partida para nuevos ajustes finos en tareas de manipulacion: el checkpoint esta entrenado sobre LIBERO-Spatial, LIBERO-Object y LIBERO-90, por lo que es una inicializacion razonable para tareas de pick-and-place en simulacion.
- Estudio de robustez ante negacion: los resultados del propio autor muestran 0,0% en el conjunto de negacion, lo que lo convierte en un caso de analisis de fallos de seguimiento de instrucciones.
- Validacion de infraestructura de evaluacion: sirve para comprobar que el entorno X-VLA y LIBERO, las rutas de assets y el formato de jobs estan correctamente configurados antes de evaluar variantes mas costosas.
- Referencia en articulos y replicaciones: al ser Apache-2.0 y con pesos publicos, se puede citar y redistribuir como baseline en publicaciones sobre VLA.

## Benchmarks y rendimiento

Resultados de LIBERO documentados en la model card (episodios exitosos sobre el total; la columna "Pooled" agrega las tres semillas de politica del articulo, la columna de semilla 0 es la de este checkpoint):

| Test | Policy seed 0 | Pooled |
|---|---:|---:|
| Spatial original | 145/150 (96,7%) | 433/450 (96,2%) |
| CF-Spatial | 12/150 (8,0%) | 32/450 (7,1%) |
| CF-Object | 0/150 (0,0%) | 0/450 (0,0%) |
| Negacion, tercer conjunto | 0/108 (0,0%) | 1/324 (0,3%) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a una politica robotica. No hay datos de comparacion con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 879,7 millones de parametros, en bf16 los pesos ocupan aproximadamente 1,8 GB, por lo que en la practica cabria en GPU de consumo; la cifra oficial no esta documentada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU de consumo: previsiblemente compatible con tarjetas de 8 GB o mas por el tamano de pesos, aunque no hay confirmacion del autor.
- Opciones de despliegue: el autor documenta el flujo con el CLI de Hugging Face (`hf download`) y el script de evaluacion `scripts/eval_libero_cf.py` con la interfaz X-VLA; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deixis-baseline-xvla-libero (este) | 879,7M | no disponible | 96,7% Spatial original; 8,0% CF-Spatial; 0,0% CF-Object; 0,0% negacion (semilla 0) | Apache-2.0 | Hub de Hugging Face, 0 descargas, 0 likes |
| 2toINF/X-VLA-Libero (base) | no disponible en esta informacion | no disponible | no disponible | no disponible | Hugging Face |
| Metodo Deixis completo (propuesto en el articulo) | no disponible | no disponible | solo agregados pooled de la Tabla 1; no disponibles en esta informacion | no disponible | no disponible |

Solo se dispone de datos comparativos del propio baseline frente a la version pooled del articulo; no hay cifras de un modelo alternativo completo en la informacion proporcionada.

## Limitaciones y advertencias

- El simulador varia el objeto objetivo mientras el destino permanece fijo dentro de cada conjunto de prueba; cambiar solo la instruccion a menudo deja inalterado el movimiento aprendido.
- Rendimiento muy bajo en instrucciones contrafactuales: 8,0% en CF-Spatial, 0,0% en CF-Object y 0,0% en el conjunto de negacion con semilla 0.
- Riesgo de alucinacion de acciones: al ser una politica robotica, el fallo se manifiesta como movimientos incorrectos o incompletos, no como texto; en un robot real hay que validar limites de seguridad.
- Solo admite instrucciones e interfaz en ingles.
- Requiere `custom_code` y las dependencias de X-VLA y LIBERO; no es un modelo desplegable con librerias estandar sin ese codigo.
- La longitud de contexto no esta documentada, lo que impide dimensionar episodios con instrucciones largas.
- Uso comercial permitido por Apache-2.0, pero los assets del simulador y las demostraciones roboticas originales se distribuyen por separado y pueden tener condiciones distintas.
- Resultados medidos en simulacion LIBERO; no hay evidencia de transferencia a robot fisico.
- Repositorio con 0 descargas y 0 likes en la fecha de creacion; sin senales de uso comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-baseline-xvla-libero
- Modelo base: https://huggingface.co/2toINF/X-VLA-Libero
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de codigo Deixis: https://github.com/jinzijie-bupt/Deixis
- Cita: Jin et al., "Deixis: Following Counterfactual Robot Instructions through Two Points", arXiv preprint, 2026.
