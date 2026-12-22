# Cool2009/ravager-models

## Resumen

Ravager models es un conjunto de dos modelos pequenos (una red neuronal de aproximadamente 140.000 parametros y un modelo de arboles con boosting de gradiente) desarrollados por Cool2009 como componente interno de Ravager, una herramienta de linea de comandos para limpieza de disco en Windows, macOS y Linux. Su funcion no es generar texto, sino clasificar carpetas del sistema de archivos en categorias como `cache`, `build`, `log`, `temp` o `user_work` a partir de la ruta y los nombres de hasta 32 archivos, y despues combinar esa clase con el tamano, la edad y el origen del elemento para producir dos puntuaciones: `score_safe` y `score_want`.

El proyecto es relevante porque aborda un problema muy concreto de la gestion de almacenamiento en equipos de desarrollo: distinguir que carpetas son seguras de eliminar y cuales contienen trabajo del usuario. A diferencia de un LLM, los modelos corren en CPU sin dependencias externas y con formatos propietarios (`.rvnn` y `.rvgb`) que no se cargan con `transformers`, PyTorch ni LightGBM. El entrenamiento se hizo con 62.781 ejemplos, mayoritariamente carpetas reales de un PC con Windows y dos maquinas virtuales (macOS y Arch Linux).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena (clasificador de rutas y nombres de archivo) + gradient-boosted trees (58 y 119 arboles) |
| Parametros totales | Aproximadamente 140.000 en la red neuronal; el numero de parametros del modelo de arboles no esta disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la entrada es la ruta de la carpeta y los nombres de como maximo 32 archivos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la entrada son nombres de ruta y archivo, no texto libre) |
| Licencia | MIT |
| Formato de pesos | Formatos propietarios `.rvnn` y `.rvgb` (no compatibles con `transformers`, PyTorch ni LightGBM) |

## Arquitectura y entrenamiento

El sistema se compone de dos piezas encadenadas. La primera es una red neuronal de unos 140.000 parametros que recibe la ruta de una carpeta y los nombres de hasta 32 archivos contenidos en ella, y asigna una de nueve clases: `cache`, `build`, `log`, `temp`, `model_data`, `user_work`, `app_binary`, `config` y `other`. La segunda es un modelo de arboles con boosting de gradiente (con variantes de 58 y 119 arboles) que toma la clase predicha junto con el tamano, la edad y el origen del elemento, y devuelve `score_safe` y `score_want`.

El entrenamiento uso 62.781 ejemplos: 61.968 carpetas reales procedentes de un PC con Windows y de dos maquinas virtuales (macOS y Arch Linux), mas 813 carpetas generadas por un modelo de lenguaje. La entrada son nombres de carpeta y archivo, tamanos y fechas, nunca el contenido de los archivos. Las etiquetas provienen de las reglas de Ravager, sus detectores de proyectos y algunas decisiones del autor. El dataset no es publico porque contiene nombres de carpetas personales; el archivo de la red almacena numeros y una tabla hash, no una lista de nombres, aunque no se ha medido si es posible recuperar nombres de entrenamiento a partir de el. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Clasificacion de carpetas del sistema de archivos en nueve categorias a partir de la ruta y de hasta 32 nombres de archivo.
- Prediccion de dos puntuaciones de riesgo/utilidad: `score_safe` (seguridad de eliminacion) y `score_want` (deseabilidad de limpieza).
- Inferencia en CPU sin dependencias externas, integrada dentro del binario de Ravager.
- Funcionamiento multiplataforma: Windows, macOS y Linux.
- No es un modelo generativo: no produce texto, codigo ni razonamiento en lenguaje natural.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Limpieza de disco asistida en estaciones de desarrollo: Ravager usa la clase y `score_safe` para ordenar los elementos encontrados y explicar al usuario por que una carpeta parece un `cache` o un `build`, evitando que se borren directorios de trabajo.
- Deteccion de artefactos de compilacion: la clase `build` permite identificar directorios generados por sistemas de compilacion y separarlos de `user_work`, con una recall de 1.000 en el conjunto de prueba.
- Gestion de caches de paquetes: la clase `cache` ayuda a localizar caches regenerables, aunque el propio autor advierte que la red falla en muchas caches de Cargo y Go.
- Clasificacion de directorios de modelos y datos: la clase `model_data` (recall 1.000, precision 0.857 en el test) sirve para marcar carpetas de pesos o datasets que ocupan espacio pero no deben borrarse a la ligera.
- Auditoria de configuraciones y logs: las clases `config` y `log` permiten separar archivos de configuracion y registros, utiles en tareas de mantenimiento de maquinas virtuales.
- Integracion en herramientas de terceros: al ser modelos pequenos con licencia MIT y formatos documentados en el repositorio (`train/export.py` e `internal/rank` en Go), se pueden incorporar en utilidades propias de gestion de almacenamiento, siempre que se implemente el lector de los formatos `.rvnn` y `.rvgb`.

## Benchmarks y rendimiento

El conjunto de prueba contiene 9.680 carpetas de aplicaciones que no estaban en el entrenamiento.

| Clase | Ejemplos | Recall | Precision |
|---|---|---|---|
| `cache` | 237 | 0.350 | 0.943 |
| `build` | 353 | 1.000 | 0.458 |
| `log` | 24 | 0.958 | 0.958 |
| `temp` | 6 | 0.667 | 0.211 |
| `model_data` | 6 | 1.000 | 0.857 |
| `user_work` | 966 | 0.933 | 0.395 |
| `app_binary` | 8.037 | 0.787 | 0.988 |
| `config` | 51 | 1.000 | 0.718 |

Metricas globales:

| Metrica | Valor |
|---|---|
| Accuracy | 0.801 |
| Balanced accuracy | 0.837 |
| `score_safe` accuracy a umbral 0.5 | 0.983 |
| `score_safe` log loss | 0.052 |

Ademas, ninguna carpeta `user_work` recibio una probabilidad de 0.9 o superior de ser `cache`, `build`, `log` o `temp`; la maxima fue 0.880.

## Requisitos de hardware

- Inferencia en CPU: los modelos estan disenados para ejecutarse sin GPU y sin librerias externas; la red tiene unos 140.000 parametros y el modelo de arboles 58 y 119 arboles, por lo que el consumo de memoria es minimo.
- VRAM: no aplica; no se requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo, incluidos portatiles modestos y maquinas virtuales.
- Opciones de despliegue: integrado en el binario de Ravager; no es compatible con vLLM, llama.cpp, Ollama ni TGI. Los formatos `.rvnn` y `.rvgb` requieren el lector propio del proyecto (`internal/rank` en Go).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de clasificacion tabular de rutas y nombres de archivo para limpieza de disco. Como referencia de categoria, los clasificadores tabulares basados en gradient-boosted trees (LightGBM, XGBoost) o redes pequenas son la alternativa habitual, pero no se dispone de datos de rendimiento de esas alternativas en esta tarea concreta.

## Limitaciones y advertencias

- No se deben borrar archivos basandose solo en estas puntuaciones: los modelos cometen errores y, en Ravager, ningun modelo puede marcar un elemento como `safe`; solo una regla o un detector pueden hacerlo.
- La mayoria de las carpetas de entrenamiento proceden de un unico PC con Windows; los resultados en otros equipos, en macOS y en Linux pueden ser peores.
- Las clases `temp`, `model_data` y `log` tienen muy pocos ejemplos de prueba (6, 6 y 24 respectivamente), por lo que sus metricas no son exactas.
- La red no detecta muchas caches; la mayoria de las caches falladas en el test son de paquetes de Cargo y Go.
- `score_want` se entreno con preferencias simuladas, no con feedback real de usuarios.
- El dataset de entrenamiento no es publico por contener nombres de carpetas personales; no se ha medido si es posible extraer nombres de entrenamiento del archivo de la red.
- Los formatos `.rvnn` y `.rvgb` son propietarios y no se cargan con `transformers`, PyTorch ni LightGBM, lo que limita su reutilizacion fuera de Ravager.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del proyecto Ravager en su repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Cool2009/ravager-models
- Repositorio de Ravager: https://github.com/CoolNinja2009/ravager
- Exportacion de formatos: https://github.com/CoolNinja2009/ravager/blob/main/train/export.py
- Lector en Go: https://github.com/CoolNinja2009/ravager/tree/main/internal/rank
- Entrenamiento: https://github.com/CoolNinja2009/ravager/tree/main/train
