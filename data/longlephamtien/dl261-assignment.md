# longlephamtien/DL261-Assignment

## Resumen

`longlephamtien/DL261-Assignment` es un repositorio de checkpoints de trabajos academicos (asignaturas CO3133/DL261) del grupo DeepDive, subido a Hugging Face por el usuario `longlephamtien`. No es un modelo fundacional ni un LLM, sino una coleccion de pesos entrenados para tareas de clasificacion de imagenes sobre el dataset Fashion-MNIST, empaquetados junto con sus configuraciones, historiales de entrenamiento y checksums para garantizar reproducibilidad.

El repositorio se organiza por asignatura y ejecucion (`<assignment>/runs/<run_id>/`), con ficheros `checkpoint.pt`, `config.yaml`, `environment.json`, `history.json`, `summary.json` y `checksums.json`. El tamano del repo es de 2,6 GB, coherente con la acumulacion de multiples checkpoints y artefactos de entrenamiento. La licencia es MIT y el pipeline declarado es `image-classification`.

Su relevancia es puramente educativa y de reproducibilidad: permite reconstruir cada ejecucion clonando el repositorio de GitHub en el commit registrado y relanzando el entrenamiento con la semilla indicada. No esta pensado para uso en produccion ni para despliegue como servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica en la model card; los checkpoints son `.pt` de PyTorch para clasificacion de imagenes) |
| Parametros totales | no disponible (los `summary.json` por ejecucion los registran, pero no se publican en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoint.pt`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura concreta de las redes empleadas. Lo que si documenta es el procedimiento de entrenamiento: cada ejecucion se define mediante un `config.yaml` resuelto, con una semilla fijada, y se registra en `environment.json` el hash de commit, versiones de librerias, hardware y numero de hilos. El `history.json` almacena una entrada por epoca y `summary.json` recoge numero de parametros, mejor epoca, tiempo de entrenamiento y metrica seleccionada.

El dataset es Fashion-MNIST con un split fijo y versionado en el repositorio, de modo que la ejecucion reproduce la accuracy y el macro-F1 reportados en cualquier maquina. Las instrucciones de reconstruccion pasan por clonar el repo de GitHub en el commit registrado, instalar el paquete en un entorno virtual e invocar `python -m src.data` y `python -m src.train` con la configuracion y semilla correspondientes. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion de imagenes de 10 clases sobre Fashion-MNIST (prenda de vestir, calzado, accesorios).
- Entrenamiento reproducible con semilla fija y split de datos versionado.
- Trazabilidad completa por ejecucion: configuracion, entorno, historial por epoca, resumen y checksums SHA-256.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general fuera de Fashion-MNIST, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, audio ni ninguna capacidad multimodal mas alla de la clasificacion de imagenes de 28x28 en escala de grises.

## Casos de uso

- Docencia y evaluacion academica: el repositorio sirve como referencia para que estudiantes reproduzcan resultados de clasificacion de imagenes y comparen configuraciones de entrenamiento con semillas fijas.
- Verificacion de reproducibilidad: un investigador puede clonar el repo de GitHub en el commit indicado en `environment.json` y relanzar el entrenamiento para comprobar que la accuracy y el macro-F1 coinciden con los reportados.
- Auditoria de experimentos: los ficheros `checksums.json` y `history.json` permiten auditar que pesos corresponden a que configuracion y que curva de aprendizaje, util en revisiones de trabajos practicos.
- Linea base para comparativas de modelos ligeros: al ser un problema de 10 clases con imagenes de 28x28, los checkpoints sirven como referencia rapida frente a arquitecturas mas modernas en tareas de clasificacion de ropa.
- Prototipado de pipelines de vision en entornos con recursos limitados: los modelos de clasificacion sobre Fashion-MNIST son ligeros y adecuados para pruebas de integracion de un pipeline de inferencia antes de escalar a datasets mayores.
- Ensenanza de buenas practicas de MLOps: la estructura de carpetas por ejecucion con config, entorno, historial y checksums es un ejemplo practico de organizacion de experimentos para asignaturas de deep learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la ejecucion reproduce la accuracy y el macro-F1 reportados, pero no incluye las cifras concretas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una red de clasificacion sobre imagenes de 28x28, es previsible que quepa en cualquier GPU consumer, pero no se publican cifras.
- GPU recomendadas: no disponible; `environment.json` por ejecucion registra el hardware usado, pero no se detalla en la model card.
- Cabe en GPU consumer: previsiblemente si, dado el tipo de tarea, aunque no se confirma con datos.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El flujo documentado es la ejecucion directa con PyTorch mediante `python -m src.train` y los scripts del repositorio de GitHub.
- Latencia y throughput estimados: no disponible. La model card advierte de que los tiempos de reloj dependen del hardware registrado en `environment.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longlephamtien/DL261-Assignment | no disponible | no disponible (no es LLM) | no disponible | MIT | Hugging Face + GitHub |
| Modelos de referencia para Fashion-MNIST (p. ej. CNN sencillas de tutoriales) | no disponible | no disponible | no disponible | variable | publica |
| Otros checkpoints academicos en Hugging Face | no disponible | no disponible | no disponible | variable | publica |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo clasifica imagenes de Fashion-MNIST y no debe emplearse fuera de ese dominio.
- La model card no publica arquitectura, numero de parametros ni metricas finales; cualquier evaluacion requiere inspeccionar `summary.json` y `history.json` de cada ejecucion.
- Los pesos son especificos de cada asignatura y ejecucion; mezclar checkpoints de distintos runs sin revisar `config.yaml` invalida la reproducibilidad.
- El repo pesa 2,6 GB por la acumulacion de checkpoints y artefactos; la descarga completa puede ser costosa.
- La licencia MIT permite uso comercial, pero el contenido es material academico sin garantias de calidad ni soporte.
- Riesgo de sobreajuste al split fijo del dataset si se reutiliza para evaluacion externa; no se documentan sesgos especificos.
- No hay informacion sobre cuantizacion ni formatos alternativos a PyTorch, lo que limita el despliegue en entornos que no usen PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/longlephamtien/DL261-Assignment
- Repositorio GitHub: https://github.com/longlephamtien/DL261-Assignment
