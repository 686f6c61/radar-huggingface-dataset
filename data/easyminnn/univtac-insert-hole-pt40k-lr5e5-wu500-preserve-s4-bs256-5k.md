# easyminnn/univtac-insert-hole-pt40k-lr5e5-wu500-preserve-s4-bs256-5k

## Resumen

`univtac-insert-hole-pt40k-lr5e5-wu500-preserve-s4-bs256-5k` es un checkpoint de pesos finales (EMA, iteracion 5000) de un modelo de politica para una tarea de insercion de perno (insert hole) en el marco de trabajo `cosmos-framework`, desarrollado por el usuario `easyminnn` y entrenado sobre infraestructura de NAVER (DDN). Por la nomenclatura del repositorio y de la configuracion (`cosmos3-tactile-wam/univtac`), se trata de un modelo de tipo world-action model (WAM) con senal tactil, orientado a control robotico de precision, no a generacion de texto.

El repositorio ocupa 32 GB y contiene unicamente los pesos de la politica final en formato bf16 y torch DCP, sin estado del optimizador. La model card es minima: no declara pipeline, licencia, idiomas ni resultados de evaluacion, y remite al codigo del framework (`jiminlx/cosmos-framework`, rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`) y a los ficheros `config.yaml` y `launch_info.yaml` para reproducir el entrenamiento.

Su relevancia es acotada: es un artefacto de investigacion reproducible para una tarea concreta de manipulacion robotica, con hiperparametros visibles en el nombre (pretraining 40k, learning rate 5e-5, warmup 500, `preserve`, `s4`, batch size 256, 5k iteraciones). No es un modelo de proposito general ni esta pensado para despliegue en produccion de software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (por la ruta `cosmos3-tactile-wam/univtac` se infiere un world-action model de la familia Cosmos 3 con entrada tactil; no se detalla en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en bf16 y torch DCP) |
| Idiomas soportados | No disponible (modelo de control robotico, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | torch DCP (bf16), ruta `iter_000005000/model` |
| Tamano del repositorio | 32.0 GB |
| Iteracion del checkpoint | 5000 (`iter_000005000`) |
| Estado incluido | Solo pesos EMA de la politica final; sin estado del optimizador |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: la model card solo indica que los pesos provienen de un entrenamiento denominado `cosmos3-tactile-wam` dentro del subdirectorio `univtac`, con la tarea `insert_hole`. El nombre del repositorio codifica la configuracion de entrenamiento: pretraining de 40k pasos (`pt40k`), learning rate 5e-5 (`lr5e5`), warmup de 500 pasos (`wu500`), variante `preserve`, `s4`, batch size 256 (`bs256`) y 5k iteraciones de ajuste (`5k`). El checkpoint publicado corresponde a la iteracion final 5000 con pesos EMA generados por el componente `FinalEMAWeights`.

No se dispone de datos sobre volumen de tokens o episodios, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La configuracion completa y el comando de lanzamiento estan referenciados en `config.yaml` y `launch_info.yaml` del propio repositorio, pero su contenido no se incluye en la informacion proporcionada.

## Capacidades

- Control robotico para tareas de insercion de perno (`insert_hole`) a partir de observaciones, presumiblemente con senal tactil (`tactile-wam`).
- Politica de accion entrenada con pesos EMA, orientada a inferencia determinista en bucle de control.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision general.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue (no aplica a un modelo de control).
- No se documenta ningun modo especial (thinking, audio, etc.).

## Casos de uso

- Insercion de perno en linea de montaje: el modelo actua como politica de control para alinear y empujar un perno en un orificio, usando la senal tactil para corregir desviaciones cuando el contacto no se produce a la primera.
- Investigacion en manipulacion de precision: sirve como punto de partida reproducible (commit y configuracion fijados) para comparar variantes de world-action models con entrada tactil en la tarea `insert_hole`.
- Ajuste fino sobre nueva geometria de piezas: al publicarse solo los pesos EMA finales, se puede reanudar el ajuste con el mismo `config.yaml` y cambiar el dataset de episodios de insercion.
- Evaluacion de robustez tactil: permite medir la tasa de exito de insercion bajo perturbaciones de posicion inicial o de friccion, comparando contra checkpoints intermedios de la misma ejecucion.
- Simulacion y gemelos digitales: integrar la politica en un entorno simulado para validar el bucle de control antes de transferir a hardware real.
- Benchmark interno de politicas WAM: usar el checkpoint como linea base en comparativas de exito por episodio frente a otras variantes `univtac` con distintos hiperparametros (`lr`, `wu`, `bs`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32 GB en bf16, lo que sugiere un modelo del orden de decenas de miles de millones de parametros o un empaquetado con varios componentes; no se puede confirmar sin el `config.yaml`.
- GPU recomendadas: no disponible. Por el tamano del checkpoint, es razonable esperar GPU de centro de datos (A100 80 GB, H100 80 GB) para cargar los pesos completos en bf16, pero no hay dato oficial.
- Compatibilidad con GPU de consumo: no confirmada; un checkpoint de 32 GB en bf16 no cabe en GPUs de 24 GB sin cuantizacion o sharding, y no se publican pesos cuantizados.
- Opciones de despliegue: no disponibles para vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje). El despliegue se realiza a traves del codigo de `jiminlx/cosmos-framework` con pesos en torch DCP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world-action models tactiles para insercion) ni resultados que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no declara licencia; no se puede asumir uso comercial permitido sin consultar el repositorio de codigo y al autor.
- No hay informacion sobre sesgos, datos de entrenamiento ni dominios de aplicacion fuera de la tarea `insert_hole`.
- El checkpoint es especifico de una tarea y una configuracion; no es un modelo de proposito general y no debe usarse fuera de su dominio sin reentrenamiento.
- Solo se publican pesos EMA finales sin estado del optimizador, lo que limita reanudar el entrenamiento exactamente en la iteracion 5000.
- El repositorio de 32 GB puede requerir descarga y almacenamiento considerables; no se ofrecen versiones cuantizadas.
- La ausencia de benchmarks impide verificar la tasa de exito real en la tarea.
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de acciones erroneas en control fisico si el modelo se despliega fuera de la distribucion de entrenamiento.
- La fecha de creacion indicada (2026-12-18) y la referencia a infraestructura NAVER DDN son datos de la model card; conviene verificar la reproducibilidad contra el commit `b903e790b5e76ecc11e06003b60994137860e930`.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-insert-hole-pt40k-lr5e5-wu500-preserve-s4-bs256-5k
- Codigo del framework: https://github.com/jiminlx/cosmos-framework (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`)
- Ficheros de configuracion referenciados en el repo: `config.yaml`, `launch_info.yaml`
