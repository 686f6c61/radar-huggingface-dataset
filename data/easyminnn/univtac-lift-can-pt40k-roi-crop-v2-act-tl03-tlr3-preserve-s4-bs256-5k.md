# easyminnn/univtac-lift-can-pt40k-roi-crop-v2-act-tl03-tlr3-preserve-s4-bs256-5k

## Resumen

`univtac-lift-can-pt40k-roi-crop-v2-act-tl03-tlr3-preserve-s4-bs256-5k` es un checkpoint de pesos finales (EMA, iteracion 5.000) de una politica de manipulacion robotica entrenada con el framework `cosmos-framework` del autor `jiminlx`. El nombre del repositorio y la model card indican que se trata de un modelo de tipo "world action model" tactil (`cosmos3-tactile-wam`) aplicado a una tarea concreta de robótica: levantar una lata (`lift-can`) con datos preentrenados de 40.000 episodios o iteraciones (`pt40k`), con recorte de region de interes (`roi-crop-v2`) y una configuracion de entrenamiento concreta (`act-tl03`, `tlr3`, `preserve-s4`, `bs256`, `5k`).

No es un modelo de lenguaje generativo al uso, sino un checkpoint de politica (policy) para control robotico, almacenado en formato bf16 de PyTorch Distributed Checkpoint (torch DCP) y con un tamano de repositorio de 32 GB. No se dispone de informacion publica sobre arquitectura, parametros, contexto, licencia ni idiomas en la model card proporcionada.

Su relevancia actual radica en que documenta un punto de control reproducible de investigacion en robotica con percepcion tactil, publicado junto con la referencia exacta al commit del codigo y a la configuracion de entrenamiento, lo que permite reproducir o auditar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card indica "cosmos3-tactile-wam", world action model tactil; no se detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16; no se mencionan cuantizaciones GGUF, GPTQ, AWQ ni similares) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch Distributed Checkpoint (torch DCP), precision bf16 (`iter_000005000/model`) |

## Arquitectura y entrenamiento

La model card describe el artefacto como "final EMA policy weights only", es decir, unicamente los pesos finales de la politica obtenidos por media movil exponencial (EMA) tras 5.000 iteraciones (`iter_000005000`). No se incluye estado del optimizador. El nombre del run (`cosmos3-tactile-wam`) sugiere un modelo de accion mundial (world action model) con entrada tactil, integrado en el framework `cosmos-framework` (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`).

El identificador del experimento codifica la configuracion: preentrenamiento con 40.000 (`pt40k`), recorte de ROI version 2 (`roi-crop-v2`), `act-tl03`, `tlr3`, `preserve-s4`, tamano de batch 256 (`bs256`) y 5.000 iteraciones (`5k`). La model card referencia los ficheros `config.yaml` y `launch_info.yaml` para los detalles de entrenamiento, pero su contenido no se ha proporcionado. No hay informacion sobre numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas.

## Capacidades

- Control de politica para una tarea robotica especifica de manipulacion: levantar una lata (`lift-can`).
- Procesamiento de percepcion tactil, segun indica la denominacion `tactile-wam`.
- Uso de recorte de region de interes (`roi-crop-v2`) como parte del pipeline de percepcion.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingue.

## Casos de uso

- Reproduccion de experimentos de investigacion en robotica: el checkpoint permite replicar el resultado de la iteracion 5.000 con el commit y la configuracion exactos referenciados en la model card.
- Evaluacion de politicas tactiles en tareas de manipulacion: sirve como punto de comparacion frente a otros checkpoints del mismo run o de runs similares.
- Analisis de la influencia del recorte de ROI (`roi-crop-v2`) en el rendimiento de la politica, comparando con variantes sin recorte.
- Estudio de la estabilidad del entrenamiento mediante EMA: al ser pesos EMA finales, es adecuado para evaluar el efecto de la media movil exponencial frente a pesos no promediados.
- Integracion en pipelines de simulacion robotica para pruebas de agarre y elevacion de objetos tipo lata.
- Auditoria de reproducibilidad: el repositorio incluye referencias al codigo fuente, al directorio de run y a los ficheros de configuracion, lo que facilita la trazabilidad del experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32 GB en bf16, por lo que la carga completa de pesos requerira al menos ese orden de memoria, aunque no se especifica el desglose entre pesos y otros artefactos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el formato torch DCP requiere el framework `cosmos-framework` referenciado en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (politicas roboticas tactiles) en la informacion disponible.

## Limitaciones y advertencias

- La model card no especifica licencia, por lo que el uso comercial no esta autorizado de forma explicita y debe consultarse con el autor.
- El checkpoint corresponde a una unica tarea (`lift-can`) y a una configuracion concreta; no hay evidencia de generalizacion a otras tareas.
- No se incluye estado del optimizador, por lo que no es adecuado para reanudar el entrenamiento directamente.
- No hay informacion sobre sesgos, alucinacion, limitaciones de contexto ni idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creacion indicada (2026-12-23) es posterior a la fecha actual conocida; debe verificarse la integridad del repositorio antes de su uso.
- El formato torch DCP y la dependencia de un commit concreto del framework implican riesgo de incompatibilidad si el codigo evoluciona.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-lift-can-pt40k-roi-crop-v2-act-tl03-tlr3-preserve-s4-bs256-5k
- Codigo fuente referenciado: github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
