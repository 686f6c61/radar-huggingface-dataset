# dingwenjun/WebShop-Qwen3.5-4B

## Resumen

WebShop-Qwen3.5-4B es un conjunto de checkpoints experimentales publicados por el usuario dingwenjun sobre el modelo base Qwen/Qwen3.5-4B, orientados a la tarea WebShop (navegacion y compra en entornos web simulados) mediante aprendizaje por refuerzo. El repositorio no contiene pesos del modelo base original, sino dos subdirectorios con artefactos de entrenamiento: un "Student step85" en su disposicion fragmentada original y un "Teacher step100" fusionado en FP32. Segun la model card, la migracion de repositorio solo ha cambiado el tipo y el nombre del repositorio, sin fusionar, convertir ni reentrenar los modelos.

El modelo hereda la arquitectura y el tamano del base Qwen3.5-4B, aunque la informacion proporcionada no detalla especificaciones tecnicas del mismo (parametros exactos, longitud de contexto, tokenizador o composicion del dataset). El interes practico es acotado: se trata de un experimento de investigacion reproducible mas que de un modelo listo para produccion, con cero descargas y cero likes en el momento de la consulta.

La relevancia actual reside en el uso de RL sobre tareas de agente web, un area activa de investigacion, y en la publicacion de los checkpoints junto con registros privados de experimentos en un dataset separado. No obstante, la ausencia de licencia, idiomas declarados y resultados de evaluacion limita seriamente su adopcion fuera del ambito experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de Qwen/Qwen3.5-4B; no detallada en la informacion proporcionada) |
| Parametros totales | No disponible (el nombre sugiere 4B, sin confirmacion en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors, con el Teacher en FP32 y el Student en su layout fragmentado original |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (Student step85 en shards originales; Teacher step100 fusionado en FP32, cargable en BF16) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen/Qwen3.5-4B ni los detalles del entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO o algoritmos de RL concretos). Lo unico documentado es que se trata de checkpoints de un experimento WebShop basados en Qwen3.5-4B y que el proceso incluye al menos dos roles: un "Student" en el paso 85 y un "Teacher" en el paso 100, lo que sugiere un esquema de destilacion o aprendizaje guiado por profesor, aunque el autor no lo explicita.

El repositorio conserva la precision original de los tensores del archivo previo de tipo dataset. El Teacher step100 esta fusionado en FP32 y la model card indica que puede cargarse en BF16 para experimentos. Los metadatos del archivo original se preservan en `provenance/legacy-checkpoint-archive/` y el fichero `_manifests/repository_consolidation.json` lista rutas originales, revision de origen y sumas de comprobacion. No se incluyen pesos del modelo base.

## Capacidades

- Generacion de texto y razonamiento: heredadas del base Qwen3.5-4B, sin evaluacion publicada en este repositorio.
- Comportamiento de agente en entornos web: el entrenamiento esta orientado a la tarea WebShop (navegacion, seleccion de productos y compra simulada).
- Aprendizaje por refuerzo: los checkpoints reflejan un proceso de optimizacion por RL, no un ajuste supervisado clasico.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Razonamiento multi-paso y agentes: presumiblemente abordado por el entorno WebShop, sin detalles tecnicos disponibles.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para agentes web: utilizar los checkpoints Student y Teacher como puntos de partida o referencia para reproducir experimentos de RL en entornos WebShop.
- Estudio de destilacion profesor-alumno: comparar el comportamiento del Student step85 con el Teacher step100 para analizar la transferencia de politica en tareas de navegacion.
- Evaluacion de agentes en entornos simulados de comercio electronico: emplear el modelo como politica base en un simulador WebShop para medir tasas de exito en tareas de compra.
- Reproducibilidad de experimentos: los manifiestos de consolidacion y checksums permiten verificar la integridad de los artefactos en estudios comparativos.
- Analisis de estabilidad de entrenamiento: inspeccionar la evolucion entre pasos (85 frente a 100) para estudiar convergencia y degradacion de politica.
- Base para futuros ajustes: partir del Teacher en FP32 (cargable en BF16) para experimentos de fine-tuning adicionales en tareas de agente, siempre que se resuelva la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para un modelo de aproximadamente 4B parametros en BF16 se requieren del orden de 8-10 GB solo para pesos, mas memoria para activaciones y cache KV, pero este dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio ocupa 183.8 GB, lo que incluye multiples checkpoints y formatos, no un unico conjunto de pesos.
- Opciones de despliegue: no documentadas (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no especificada: no queda claro si se permite uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Sin resultados de evaluacion: no hay benchmarks que permitan estimar la calidad del modelo en tareas generales o en WebShop.
- Repositorio de investigacion: cero descargas y cero likes; no hay evidencia de uso comunitario ni validacion externa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado para este checkpoint.
- Sesgos: no documentados por el autor.
- Pesos del base no incluidos: es necesario descargar Qwen/Qwen3.5-4B por separado para reconstruir el pipeline completo.
- Precision mixta: el Teacher esta en FP32 y debe convertirse a BF16 manualmente para experimentos, lo que introduce riesgo de error si no se valida.
- Tamano del repositorio elevado (183.8 GB): requiere seleccionar el subdirectorio correcto al descargar para no arrastrar artefactos innecesarios.

## Enlaces

- Hugging Face: https://huggingface.co/dingwenjun/WebShop-Qwen3.5-4B
- Registros privados de experimentos: https://huggingface.co/datasets/dingwenjun/WebShop-Qwen3.5-4B-records
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
