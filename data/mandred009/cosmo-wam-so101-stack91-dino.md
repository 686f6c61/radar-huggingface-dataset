# Mandred009/cosmo-wam-so101-stack91-dino

## Resumen

Cosmo WAM (world-action model) es un modelo pequeno de robotica desarrollado por Mandred009 que combina en una sola red un modelo del mundo y una politica de control. Se trata de un diffusion transformer de 51M de parametros que genera de forma simultanea los proximos 8 fotogramas de una camara de muneca, los proximos 8 estados del robot y las proximas 8 acciones articulares. Esta disenado para controlar un brazo de bajo coste SO-101 equipado unicamente con una camara en la muneca, y muestra visualmente lo que espera ver mientras actua.

El modelo se entrena en dos fases: un preentrenamiento sobre 236 conjuntos de datos publicos de camara de muneca SO-100/101 de la comunidad LeRobot (12,6k episodios, 3,1M fotogramas) y un ajuste fino sobre 91 demostraciones teleoperadas de la tarea de apilar un cubo sobre otro. La innovacion principal es la inyeccion de caracteristicas de un DINOv2-small congelado (22M de parametros) sobre los tokens de fotograma, lo que hace que la politica sea mucho mas robusta ante cambios de condiciones que usando solo latentes del VAE.

Es relevante ahora porque demuestra que un modelo del mundo y una politica pueden compartir una unica red de difusion de tamano muy reducido, ejecutandose en hardware asequible y mostrando interpretabilidad visual en tiempo real. No obstante, es un prototipo de investigacion con aproximadamente un 50% de exito en la tarea, no un controlador fiable para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (world-action model) con VAE y DINOv2-small congelado |
| Parametros totales | 51M (diffusion transformer) + 41M (VAE) + 22M (DINOv2-small congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de 8 fotogramas, 8 estados y 8 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instruccion fija en ingles como codigo de tarea) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo PyTorch de 0,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es un diffusion transformer que procesa conjuntamente fotogramas, estados y acciones. Los fotogramas y las acciones se corrompen con ruido de forma independiente durante el entrenamiento (prediccion v, pasos de tiempo separados), lo que permite que la misma red funcione como modelo del mundo (acciones dadas), como politica (fotogramas no vistos) o como ambas cosas a la vez, que es el modo usado en el robot. El sistema incluye un VAE de 41M de parametros para comprimir los fotogramas y un DINOv2-small congelado de 22M que aporta caracteristicas del fotograma actual, anadidas a los tokens de fotograma con inicializacion a cero al comenzar el ajuste fino.

El entrenamiento consta de un preentrenamiento sobre 236 conjuntos de datos publicos de camara de muneca SO-100/101 (12,6k episodios, 3,1M fotogramas), primero el VAE y despues el world-action model, seguido de un ajuste fino de aproximadamente 214k pasos sobre 91 demostraciones teleoperadas de apilamiento, manteniendo la normalizacion preentrenada. La entrada es una camara de muneca de 640x480 recortada al centro a 256x256, las 6 posiciones articulares en unidades del seguidor SO de LeRobot (grados; pinza 0-100) y una instruccion fija. La salida son objetivos articulares relativos al estado actual a 15 Hz.

## Capacidades

- Generacion conjunta de fotogramas futuros de camara de muneca, estados del robot y acciones articulares.
- Control de un brazo SO-101 con una unica camara de muneca.
- Funcionamiento como modelo del mundo (prediccion visual dado un plan de acciones).
- Funcionamiento como politica (generacion de acciones a partir de observaciones).
- Visualizacion interpretable: muestra en pantalla los fotogramas que espera ver junto a la vista real.
- Planificacion de 8 acciones por inferencia con ejecucion de 4 acciones por plan.
- Muestreo con 10 pasos DDIM.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de modelos de lenguaje.
- Capacidades multilingues no disponibles; la instruccion actua como codigo de tarea fijo.

## Casos de uso

- Investigacion en modelos del mundo para robotica: permite estudiar como una red de difusion unica aprende a predecir observaciones y acciones a la vez, con visualizacion directa de las predicciones frente a la realidad.
- Prototipado de politicas en brazos de bajo coste: sirve como punto de partida para experimentar con el SO-101 y una camara de muneca en entornos de laboratorio con presupuesto reducido.
- Ajuste fino por tarea: al estar liberado con licencia MIT y receta de entrenamiento, puede reentrenarse sobre demostraciones propias para nuevas tareas de manipulacion.
- Docencia y divulgacion: el bucle de ejecucion muestra en vivo la vista real y la "sonada", lo que facilita explicar conceptos de modelos generativos aplicados a robotica.
- Evaluacion de robustez ante cambios de condiciones: permite comparar el comportamiento con y sin caracteristicas DINOv2 para estudiar sensibilidad al entorno.
- Base para experimentos de diffusion policies: su arquitectura de prediccion v con pasos de tiempo separados para fotogramas y acciones es un banco de pruebas para variantes de muestreo y planificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es cualitativo y de tarea: apila un cubo sobre otro en aproximadamente la mitad de los intentos en ensayos realizados por el usuario, en una sola escena, con 10 pasos DDIM, ejecutando 4 acciones por plan y sin ensamblado temporal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo completo (51M + 41M + 22M de parametros) es muy reducido y cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con soporte PyTorch; no se especifican modelos concretos.
- Cabe en GPU consumer: si, por el tamano reducido del modelo.
- Opciones de despliegue: script `run_so101.py` del repositorio Cosmo_Small_WAM sobre un entorno LeRobot (`pip install lerobot transformers`), con brazo calibrado mediante `lerobot-calibrate`.
- Latencia y throughput: salida a 15 Hz; no se detallan latencias de inferencia por paso.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world-action models para brazos de bajo coste) con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Entrenado para una unica tarea en una unica escena (mesa oscura, bandeja azul, cubos de colores); se espera que solo funcione con un brazo, montaje de camara y configuracion similares.
- Aproximadamente un 50% de exito en ensayos de usuario: es un prototipo de investigacion, no un controlador fiable.
- Los fotogramas imaginados se vuelven borrosos en horizontes largos.
- La instruccion actua como codigo de tarea fijo, sin generalizacion de lenguaje.
- Riesgo de alucinacion visual en las predicciones del modelo del mundo; no deben interpretarse como garantia de lo que ocurrira.
- Sesgos conocidos: no disponibles.
- Licencia MIT, que permite uso comercial, pero sin garantias y con las limitaciones tecnicas descritas.
- Para otro entorno es necesario ajustar fino con demostraciones propias; el ajuste fino realizado uso todas las demostraciones disponibles, sin conjunto de validacion separado.

## Enlaces

- Hugging Face: https://huggingface.co/Mandred009/cosmo-wam-so101-stack91-dino
- Repositorio de codigo, receta de entrenamiento y registro de experimentos: https://github.com/Mandred009/Cosmo_Small_WAM
- Conjunto de datos de ajuste fino: https://huggingface.co/datasets/Mandred009/so101_stack_cosmo_wam_20261125_120238
