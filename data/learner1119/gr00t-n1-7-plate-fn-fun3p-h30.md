# learner1119/gr00t-n1.7-plate-fn-fun3p-h30

## Resumen

gr00t-n1.7-plate-fn-fun3p-h30 es un ajuste fino (fine-tuning) del modelo fundacional de robotica GR00T N1.7 de NVIDIA, en su variante de 3.000 millones de parametros (nvidia/GR00T-N1.7-3B). Lo publica el usuario learner1119 en Hugging Face y esta especializado en una tarea concreta de manipulacion: trasladar un plato desde una estanteria (rack) hasta un estante (shelf) en el entorno de simulacion FFW SH5. No es un modelo de lenguaje general, sino una politica visuo-motora (vision-language-action, VLA) que recibe observaciones de camara y estado de las articulaciones y emite acciones motoras.

El ajuste se ha realizado sobre la tarea plate_fn_fun3p con un horizonte de chunk de acciones de 30 pasos, batch de 32, learning rate de 1e-4 con warmup y decaimiento coseno, y 10.000 pasos de entrenamiento con semilla 42. Durante el entrenamiento se congelaron el VLM y el codificador visual, por lo que solo se adaptan las cabezas de accion y las proyecciones correspondientes. El modelo usa dos camaras (cam_head y cam_wrist_right) y controla brazo derecho (7 grados de libertad), mano derecha (20) y cabeza (2), con posiciones articulares absolutas.

Es relevante como ejemplo de flujo de trabajo reproducible para ajustar GR00T N1.7 a una tarea industrial concreta con pocos datos (80 episodios, 8 layouts reservados para validacion) y para estudiar la generalizacion del modelo a configuraciones no vistas. La informacion publicada es muy escasa: no hay licencia declarada, ni idiomas, ni pipeline, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7 (backbone VLM Cosmos-Reason2-2B + codificador visual + cabezas de accion) |
| Parametros totales | aproximadamente 3.000 millones (modelo base GR00T-N1.7-3B; no se especifica el total tras el fine-tuning) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (la model card menciona checkpoints que contienen solo el modelo, sin estado del optimizador) |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7, una politica visuo-motora que combina un modelo de lenguaje y vision (VLM) con un modulo de generacion de acciones. En este ajuste el backbone VLM se identifica como `nvidia/Cosmos-Reason2-2B` en los ficheros de configuracion, y tanto el VLM como el codificador visual permanecen congelados durante el entrenamiento. La configuracion de modalidades se define en `gr00t_ffw_sh5_plate_h30_config.py` y el fichero `modality.json` debe colocarse en el directorio `meta/` del dataset. El estado y las acciones se representan como posiciones articulares absolutas: brazo derecho (7 dimensiones), mano derecha (20 dimensiones) y cabeza (2 dimensiones).

El entrenamiento se realizo sobre el dataset plate_fn_fun3p, compuesto por 80 episodios planificados por movimiento, uno por layout, con secciones fuera de trayectoria en las que el experto vuelve al camino mientras este continua (72 de los 80 episodios). Se reservaron para validacion los layouts 1, 3, 5, 20, 23, 38, 47 y 62. Los hiperparametros son: chunk de acciones de 30, batch de 32, learning rate de 1e-4 con warmup de 0,05 y decaimiento coseno, 10.000 pasos y semilla 42, con etiqueta de embodiment NEW_EMBODIMENT. Solo se conservan los checkpoints 9000 y 10000. No se documentan innovaciones tecnicas adicionales ni detalles sobre el dataset de preentrenamiento del modelo base.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica: dada una observacion visual y el estado articular, produce un chunk de 30 acciones.
- Control de brazo derecho de 7 grados de libertad, mano derecha de 20 grados de libertad y cabeza de 2 grados de libertad en posiciones articulares absolutas.
- Percepcion visual mediante dos camaras: cam_head y cam_wrist_right.
- Ejecucion de una tarea especifica de pick-and-place: mover un plato de la estanteria al estante.
- Capacidad de operar en layouts no vistos (los 8 layouts reservados), aunque no se publican metricas de exito.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual, matematicas ni multilingues, ya que el modelo esta especializado en control motor.

## Casos de uso

- Automatizacion de pick-and-place en almacen: el modelo puede ejecutar el traslado de un plato desde un rack a un estante en un entorno simulado, sirviendo como base para tareas de recogida y colocacion en logistica.
- Investigacion en aprendizaje por imitacion: el ajuste con VLM congelado y 80 episodios es un caso de estudio para analizar cuanto conocimiento transfiere el modelo base a una tarea nueva con pocos datos.
- Evaluacion de generalizacion a layouts no vistos: los 8 layouts reservados permiten medir la robustez del modelo ante configuraciones de escena no presentes en entrenamiento.
- Prototipado de politicas VLA en simulacion: el modelo se puede integrar en pipelines de simulacion robótica para validar configuraciones de camaras y espacios articulares antes de trasladar el sistema a hardware real.
- Benchmark interno de fine-tuning de GR00T N1.7: sirve como referencia reproducible (semilla 42, hiperparametros documentados) para comparar variantes de ajuste sobre la misma tarea.
- Docencia y formacion en robotica: el paquete incluye configuracion de modalidades y fichero modality.json, lo que facilita reproducir el flujo completo de entrenamiento y evaluacion con un modelo fundacional de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo de aproximadamente 3.000 millones de parametros en precision FP16 requiere del orden de 6 GB solo para los pesos, a lo que hay que sumar el codificador visual y las cabezas de accion; no se confirma esta cifra en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, cabria esperar que funcione en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 con 24 GB), pero no se documenta.
- Cabe en GPU de consumo: no confirmado; depende de la precision y del resto de componentes del pipeline.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no son adecuados para una politica VLA de control motor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-plate-fn-fun3p-h30 | aproximadamente 3.000 millones (base) | no disponible | Pick-and-place de plato en FFW SH5 | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | aproximadamente 3.000 millones | no disponible | Politica VLA general | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas VLA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo se ha ajustado para la tarea de mover un plato del rack al estante; no es un modelo de proposito general.
- Sin licencia declarada: no se especifica licencia, por lo que no se puede confirmar el uso comercial. Ademas, el modelo base de NVIDIA puede tener condiciones propias que se deben verificar.
- Dependencia de rutas del servidor: `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local para poder cargar el modelo.
- Checkpoints incompletos: solo se conservan los checkpoints 9000 y 10000, y no incluyen estado del optimizador, lo que impide reanudar el entrenamiento tal cual.
- Sin metricas de exito: no se publican tasas de exito ni curvas de aprendizaje, por lo que no se puede evaluar la calidad real del ajuste.
- Riesgo de sobreajuste al simulador: entrenado en el entorno FFW SH5 con dos camaras concretas; el traslado a hardware real o a otras configuraciones de camara no esta validado.
- Idiomas y sesgos: no se documentan sesgos conocidos ni capacidades multilingues; al ser un modelo de control motor, el riesgo de alucinacion textual no aplica de la misma forma, pero si el de acciones erroneas o inseguras.
- Datos limitados: 80 episodios y 8 layouts reservados; la generalizacion a escenas muy distintas es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-plate-fn-fun3p-h30
- Modelo base GR00T N1.7: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM Cosmos-Reason2-2B: https://huggingface.co/nvidia/Cosmos-Reason2-2B
