# gump2049/APUS-Reflex-2.2-Loop

## Resumen

APUS Reflex 2.2 Loop es un modelo de tipo "decision-index" derivado mediante fine-tuning de `apus-ailab/APUS_Reflex2.2`, publicado por el usuario gump2049 en Hugging Face. No es un modelo generativo de texto convencional: su funcion es emitir decisiones sobre preguntas de opcion multiple a partir de un estado (`state`) y un mapa de preguntas, devolviendo la opcion elegida por identificador. La innovacion principal es un bucle de revision de hasta tres pasadas que solo se activa cuando la confianza de la primera pasada es baja, sin generar borradores de texto intermedios.

El mecanismo es explicito en la model card: si el margen entre las dos primeras probabilidades de la primera pasada es inferior a 0,15, se realizan hasta dos pasadas adicionales; la decision solo cambia si el margen mejora al menos 0,10. Todo el calculo adicional ocurre a nivel de probabilidades, no de generacion de texto, lo que reduce coste frente a esquemas de auto-reflexion basados en cadenas de pensamiento.

El modelo se distribuye con un runtime HTTP propio (endpoints `/v1/systemone` y `/v1/decide`), autenticacion Bearer y scripts de verificacion de ficheros. Su relevancia actual es limitada pero concreta: ocupa un nicho de evaluacion y decision estructurada, con una licencia permisiva (Apache 2.0) y un conjunto de evaluacion publico asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de `qwen3_5_text` (tag de Hugging Face); arquitectura interna exacta no disponible |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

Otros datos del repositorio: tamano del repo 54,1 GB; snapshot completo requiere aproximadamente 51 GiB de disco; 55 descargas y 0 likes en el momento de la consulta; creado el 2026-12-15 y actualizado el 2026-12-16.

## Arquitectura y entrenamiento

La model card describe el comportamiento de inferencia, no la arquitectura interna del transformer subyacente. El tag `qwen3_5_text` indica que el modelo base pertenece a la familia Qwen 3.5 en su variante de texto, pero no se detallan numero de capas, dimensiones, cabezas de atencion ni mecanismo de atencion. El modelo es un fine-tuning de `apus-ailab/APUS_Reflex2.2`.

El elemento diferencial es el bucle de decision en tres pasadas: primera pasada, comprobacion del margen entre las dos probabilidades mas altas, y repeticion condicional (hasta dos veces mas) cuando el margen es inferior a 0,15. La decision final solo se actualiza si el nuevo margen supera al anterior en al menos 0,10. No se menciona generacion de texto intermedia ni cadena de pensamiento. No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre tecnicas como decodificacion especulativa o atencion lineal.

El autor publica un dataset de evaluacion asociado, `gump2049/APUS-Reflex-2.2-Loop-Eval`, y un kit de evaluacion con version fijada en el repositorio `apolinario/decision-index` (commit `25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d`).

## Capacidades

- Decision sobre preguntas de opcion multiple a partir de un estado y un mapa de preguntas indexado por identificador.
- Revision condicional de decisiones con baja confianza mediante hasta tres pasadas, sin generar borradores de texto.
- Servicio HTTP con endpoints `/livez`, `/health`, `/v1/models`, `/v1/systemone` y `/v1/decide`.
- Autenticacion Bearer en todas las rutas excepto `/livez`.
- Soporte de peticiones por lotes: el formato `apus/1.0` devuelve decisiones por ID.
- Capacidad multilingue limitada a ingles y chino.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso general.

## Casos de uso

- Evaluacion de sistemas de decision estructurada: el modelo puede servir como referencia en bancos de preguntas de opcion multiple, comparando la decision emitida con la respuesta correcta mediante el kit `decision-index` y el dataset de evaluacion asociado.
- Clasificacion de estados en pipelines de agentes: dado un estado serializado y un conjunto de preguntas candidatas, el endpoint `/v1/decide` devuelve la opcion elegida por ID, lo que permite integrar el modelo como paso de seleccion en un agente sin generacion de texto.
- Enrutamiento de consultas con umbral de confianza: el margen de 0,15 y la mejora minima de 0,10 permiten usar el modelo como filtro; las decisiones con margen bajo se derivan a revision humana o a un modelo mayor.
- Servicio local con control de acceso: el despliegue escucha en `127.0.0.1:8000` con Bearer obligatorio, adecuado para entornos de investigacion en una sola maquina con GPU NVIDIA.
- Reproduccion de experimentos: el repositorio incluye `verify_files.py`, `observed-versions.txt` y scripts `run.sh demo`, `run.sh smoke` y `run.sh full`, lo que facilita replicar la evaluacion archivada.
- Validacion de interfaces sin GPU: el paquete HTTP ha pasado pruebas de interfaz con un motor simulado, por lo que puede usarse para probar integraciones de cliente (`examples/client.py`) antes de disponer de hardware.
- Analisis de latencia en cola larga: los percentiles publicados (P95 1.389,72 ms, P99 4.230,57 ms) permiten dimensionar timeouts y politicas de reintento en entornos con trafico variable.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la ejecucion publica archivada de Decision Index 0.3, no a una evaluacion end-to-end del paquete HTTP actual en GPU.

| Metrica | Valor |
|---|---|
| Indice publico | 74,01 |
| Raw | 80,23 |
| Peticiones totales | 140.620 |
| Peticiones puntuadas | 140.178 (tras exclusiones estandar) |
| Latencia mediana | 102,86 ms |
| Latencia media | 371,56 ms |
| Latencia P80 | 305,75 ms |
| Latencia P95 | 1.389,72 ms |
| Latencia P99 | 4.230,57 ms |
| Hardware de la medicion | 1 x RTX PRO 6000 |

El rendimiento en el conjunto privado "Full" y la latencia oficial son evaluados de forma independiente por los mantenedores; no se publican cifras. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Disco: aproximadamente 51 GiB para el snapshot completo (el repo ocupa 54,1 GB).
- VRAM estimada para inferencia: no disponible. El tamano del repo no permite inferir el numero de parametros ni la VRAM necesaria.
- GPU recomendadas: la unica GPU citada en la documentacion es una RTX PRO 6000, usada en la medicion de latencia archivada.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras.
- Entorno: Linux x86-64, Python 3.12, CLI de Hugging Face y GPU NVIDIA compatible.
- Despliegue: runtime HTTP propio incluido en el repositorio (`deploy.sh`, `run.sh`), con verificacion de ficheros previa al arranque. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 102,86 ms por peticion en una RTX PRO 6000; el throughput no se publica.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo no es un LLM generativo al uso, sino un runtime de decision con bucle de revision, por lo que la comparacion directa con modelos de la misma familia o tamano no es posible con los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APUS Reflex 2.2 Loop | No disponible | No disponible | Indice publico 74,01; raw 80,23 | Apache 2.0 | Hugging Face (55 descargas) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo ni la VRAM a partir de el.
- El paquete HTTP actual solo ha pasado pruebas de interfaz con un motor simulado y no ha sido evaluado end-to-end en GPU; las cifras de rendimiento proceden de una ejecucion archivada de Decision Index 0.3.
- El rendimiento en el conjunto privado "Full" y la latencia oficial no son publicos.
- Cobertura linguistica limitada a ingles y chino; no se documenta soporte para castellano.
- La latencia de cola es alta en relacion con la mediana: P99 de 4.230,57 ms frente a mediana de 102,86 ms, lo que exige timeouts generosos.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento fuera del dominio de preguntas de opcion multiple.
- El modelo no genera texto: no es adecuado para tareas de generacion abierta, resumen, traduccion ni dialogo.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a `LICENSE` para los terminos y la atribucion; conviene revisar ese fichero antes de redistribuir.
- El modelo base (`apus-ailab/APUS_Reflex2.2`) y su procedencia deben verificarse por separado, ya que la ficha no detalla su origen ni sus condiciones.
- La fecha de creacion indicada (2026-12-15) es posterior a la fecha actual en el momento de la consulta; debe tratarse como metadato no verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS-Reflex-2.2-Loop
- Dataset de evaluacion: https://huggingface.co/datasets/gump2049/APUS-Reflex-2.2-Loop-Eval
- Modelo base: https://huggingface.co/apus-ailab/APUS_Reflex2.2
- Kit de evaluacion (commit fijado): https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
