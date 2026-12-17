# lakshyajain06/ultra-yor-act-handover

## Resumen

Ultra and YOR ACT handover es un conjunto de cuatro politicas de robotica basadas en la arquitectura ACT (Action Chunking with Transformers) del ecosistema LeRobot, publicadas por el usuario lakshyajain06. El paquete contiene politicas entrenadas para tareas de handover bimanual simulado en dos robots distintos, Ultra y YOR, en dos variantes cada uno: una linea base y una variante con supervision de companero (teammate-supervised) con peso de perdida auxiliar de 0,15.

El modelo no es un modelo de lenguaje, sino un conjunto de politicas de control motor que mapean observaciones multimodales (tres imagenes RGB sincronizadas mas el estado del robot) a secuencias de acciones de chunking. Ultra predice chunks de 50 x 25 a 50 Hz, mientras que YOR predice chunks de 30 x 22 a 30 Hz. Todas las exportaciones provienen de entrenamientos de 100.000 actualizaciones sobre 450 episodios simulados por robot, con 50 episodios reservados para evaluacion.

Es relevante porque ejemplifica el uso de ACT en escenarios de manipulacion bimanual cooperativa con supervision cruzada entre robots, y porque las politicas se exportan en safetensors con la interfaz estandar de inferencia de LeRobot 0.6.1, lo que facilita su reproduccion en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), politica de robotica LeRobot |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

Datos adicionales por politica:

| Robot | Carpeta linea base | Carpeta teammate-supervised | Dimensiones de estado | Chunk de accion predicho | Frecuencia de control |
|---|---|---|---|---|---|
| Ultra | `baseline/ultra` | `teammate-0.15/ultra` | 25 | 50 x 25 | 50 Hz |
| YOR | `baseline/yor` | `teammate-0.15/yor` | 33 | 30 x 22 | 30 Hz |

## Arquitectura y entrenamiento

Las cuatro politicas emplean la arquitectura ACT de LeRobot, un transformer de chunking de acciones disenado para imitacion robotica. Cada politica recibe tres imagenes RGB sincronizadas junto con el vector `observation.state` del robot. Ultra utiliza camaras de cabeza, muneca izquierda y muneca derecha; YOR utiliza la camara ZED izquierda y las camaras de las pinzas izquierda y derecha. Las claves y formas exactas de observacion se especifican en el `config.json` de cada carpeta.

El entrenamiento se realizo durante 100.000 actualizaciones sobre los tramos supervisados de 450 episodios simulados por robot, con 50 episodios apartados para evaluacion. Las variantes teammate-supervised anaden una perdida auxiliar con peso 0,15 para predecir las poses de agarre izquierda y derecha y las aperturas de pinza del otro robot. Con `select_action`, las configuraciones suministradas ejecutan 10 acciones en Ultra o 6 en YOR antes de volver a predecir.

## Capacidades

- Control motor bimanual para tareas de handover simulado en los robots Ultra y YOR.
- Prediccion de chunks de acciones completos mediante `predict_action_chunk`.
- Seleccion de accion individual con `select_action`, con re-planificacion cada 10 acciones (Ultra) o 6 acciones (YOR).
- Fusion multimodal de tres imagenes RGB sincronizadas con el estado propioceptivo del robot.
- En las variantes teammate-supervised, prediccion auxiliar de poses de agarre y aperturas de pinza del robot companero.
- Interfaz estandar de inferencia de LeRobot 0.6.1 con preprocesador y postprocesador incluidos.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling ni agentes conversacionales.

## Casos de uso

- Investigacion en manipulacion bimanual cooperativa: las politicas permiten reproducir handovers entre dos robots en simulacion y comparar la linea base frente a la variante con supervision de companero.
- Estudio de supervision cruzada entre agentes: la perdida auxiliar de 0,15 sobre poses y aperturas del otro robot sirve como referencia para experimentos de aprendizaje compartido en tareas cooperativas.
- Benchmark de chunking de acciones: la diferencia entre chunks de 50 x 25 a 50 Hz (Ultra) y 30 x 22 a 30 Hz (YOR) permite evaluar el efecto de la frecuencia de control y la longitud del chunk en la estabilidad del handover.
- Validacion de pipelines LeRobot: el paquete se carga con `ACTPolicy.from_pretrained` y `make_pre_post_processors` de LeRobot 0.6.1, por lo que es util como caso de prueba de integracion de la libreria.
- Auditoria de resets de simulador: el archivo `evaluation/recorded_starts.json` registra un inicio de entrenamiento por cada direccion de handover, lo que permite comprobar la correcta reinicializacion del entorno simulado.
- Reproduccion de experimentos de imitacion: los 450 episodios simulados por robot con 50 reservados permiten replicar la evaluacion y medir la generalizacion de cada variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 0,8 GB, lo que sugiere que cada politica individual ocupa una fraccion de ese total y puede cargarse en GPU de consumo.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio y la naturaleza de las politicas ACT, es previsible que quepa en GPU de consumo, aunque no se proporciona una cifra concreta.
- GPU recomendadas: no disponible.
- Opciones de despliegue: LeRobot 0.6.1 con `ACTPolicy.from_pretrained` y `make_pre_post_processors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a politicas de robotica.
- Latencia y throughput estimados: no disponible; la frecuencia de control es de 50 Hz en Ultra y 30 Hz en YOR.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia interna del propio paquete, la comparativa entre variantes es la siguiente:

| Variante | Robot | Dimensiones de estado | Chunk de accion | Frecuencia | Perdida auxiliar |
|---|---|---|---|---|---|
| baseline/ultra | Ultra | 25 | 50 x 25 | 50 Hz | no |
| teammate-0.15/ultra | Ultra | 25 | 50 x 25 | 50 Hz | si, peso 0,15 |
| baseline/yor | YOR | 33 | 30 x 22 | 30 Hz | no |
| teammate-0.15/yor | YOR | 33 | 30 x 22 | 30 Hz | si, peso 0,15 |

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si se permite uso comercial, por lo que no debe asumirse ningun permiso.
- Entrenamiento exclusivamente en simulacion: las politicas se entrenaron sobre 450 episodios simulados por robot y no hay evidencia de transferencia a robots reales.
- Dependencia estricta de la version de LeRobot: la carga requiere LeRobot 0.6.1 y `strict=True`, lo que puede romper con versiones distintas.
- Configuracion de observacion especifica: cada politica espera claves y formas concretas definidas en su `config.json`; un desajuste en camaras o dimensiones de estado provoca fallos de inferencia.
- Sin datos de benchmarks publicados: no hay metricas de exito de handover ni comparaciones cuantitativas con otras politicas.
- Sin informacion sobre sesgos, alucinacion o multilingue: no aplica a una politica de control, pero tampoco se documenta el dominio de generalizacion fuera de las condiciones simuladas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lakshyajain06/ultra-yor-act-handover
- Auditoria de resets de simulacion: `evaluation/recorded_starts.json` dentro del repositorio
