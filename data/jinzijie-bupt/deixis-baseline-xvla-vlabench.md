# jinzijie-bupt/deixis-baseline-xvla-vlabench

## Resumen

`jinzijie-bupt/deixis-baseline-xvla-vlabench` es un punto de control de robótica del tipo vision-language-action (VLA) desarrollado por el autor de Hugging Face jinzijie-bupt como parte del proyecto Deixis. Se trata del baseline de instrucciones X-VLA para el benchmark VLABench (semilla 0), es decir, la referencia contra la que el trabajo Deixis compara su método de seguimiento de instrucciones contrafactuales mediante señales deícticas (puntero).

El modelo parte de `2toINF/X-VLA-VLABench` y se ha ajustado con 5.000 demostraciones oficiales de VLABench, Actualizar en modo full fine-tuning 0,9B parámetros durante 6.000 pasos. Recibe tres vistas RGB (cámara secundaria, frontal y de muñeca) más el estado del robot junto con la instrucción literal y devuelve una secuencia de comandos del efector final y acciones de pinza.

Su relevancia es metodológica más que de producto: sirve para medir hasta qué punto una política VLA existente sigue instrucciones cuando estas se reformulan de forma relacional o contrafactual, sin modificar el pipeline de entrada. El punto de control no tiene descargas ni likes en el Hub y su publicación es reciente (29 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (X-VLA) basada en transformer multimodal; arquitectura interna detallada no disponible |
| Parametros totales | 879.738.545 (aproximadamente 0,88B segun metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors y bf16 durante entrenamiento) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch); repo de 3,5 GB |
| Pipeline / tarea | robotics (vision-language-action, instruction-following) |
| Modelo base | 2toINF/X-VLA-VLABench |
| Dataset de entrenamiento | jinzijie-bupt/Deixis (5.000 demostraciones oficiales de VLABench) |
| Entradas | Tres vistas RGB (secundaria, frontal, muñeca) + estado del robot + instruccion |
| Salidas | Comandos del efector final y acciones de pinza (chunk de acciones) |

## Arquitectura y entrenamiento

El modelo es un X-VLA de tipo vision-language-action: un backbone vision-language que condiciona la generacion de una secuencia de acciones del robot. La model card no detalla la arquitectura interna (tipo de transformer, atencion, tokenizador de acciones) ni la longitud de contexto, por lo que esos datos quedan como no disponibles. El checkpoint hereda la estructura de `2toINF/X-VLA-VLABench` y se ajusta de extremo a extremo.

El entrenamiento parte de `2toINF/X-VLA-VLABench` y utiliza las 5.000 demostraciones oficiales de VLABench con las vistas de camara y el lenguaje originales. Se actualizan 0,9B parametros durante 6.000 pasos con AdamW (β = (0,9, 0,95)), recorte de gradiente a 1,0 y tamano de lote efectivo 32 (acumulacion de dos lotes de 16). Tras 300 pasos de calentamiento, la tasa de aprendizaje decae de 1e-4 al 10 % de ese valor con un esquema coseno; el backbone vision-language usa 0,1 veces la tasa maxima. El computo se realiza en bf16 con pesos maestros en fp32. No se indica uso de RLHF ni DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de acciones de robot a partir de instrucciones en lenguaje natural y observaciones visuales (tres camaras RGB) mas estado del robot.
- Salida de chunks de comandos del efector final y acciones de pinza compatibles con el controlador de VLABench.
- Seguimiento de instrucciones literales (no utiliza puntero ni señal deictica en este baseline).
- Manipulacion en simulacion sobre los cinco primitivos simulados cubiertos por el test de VLABench.
- Entrada multimodal con orden de camaras especifico (secundaria, frontal y muñeca) y transformaciones de accion de X-VLA.
- No se documentan capacidades de tool calling, agentes, matemáticas, codigo general, vision abierta, audio ni modo de razonamiento.

## Casos de uso

- **Linea base experimental en VLABench**: usar el checkpoint como referencia semilla 0 contra la que medir el metodo Deixis y otras politicas (por ejemplo, π0.5) en tareas originales y contrafactuales con el script `scripts/eval_vlabench.py`.
- **Evaluacion reproducible de instrucciones contrafactuales**: lanzar trabajos definidos en un JSON de trabajos (`JOBS`) y comparar tasas de exito en instrucciones originales frente a reformulaciones, aislando el efecto del seguimiento de instrucciones.
- **Diagnostico de agarre inicial**: analizar la metrica de primer agarre correcto en tareas contrafactuales (16,4 % agregado) para estudiar si los fallos surgen de la percepcion o de la planificacion de la accion.
- **Investigacion en seguimiento de instrucciones relacionales**: comparar el rendimiento en instrucciones relacionales, donde tanto X-VLA como π0.5 completan menos tareas, para disenar nuevos datos o metodos.
- **Validacion de pipelines de simulacion robotica**: comprobar la integracion de las tres camaras, el estado del robot y las transformaciones de accion contra el controlador de VLABench antes de probar metodos propios.
- **Estudios de ablacion de fine-tuning**: reentrenar desde este baseline con distintas configuraciones (pasos, tasas, datos) usando la receta documentada (AdamW, cosine, 6000 pasos, lote efectivo 32) como punto de partida.

## Benchmarks y rendimiento

Resultados en el test de VLABench (recuento de episodios exitosos sobre el total; la tasa de primer agarre es la unica excepcion):

| Test | Policy seed 0 | Pooled (3 semillas) |
|---|---:|---:|
| Tarea original | 53/100 (53,0 %) | 160/300 (53,3 %) |
| Tarea contrafactual | 29/300 (9,7 %) | 102/900 (11,3 %) |
| Primer agarre correcto, contrafactual | 52/300 (17,3 %) | 148/900 (16,4 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los resultados del test cubren cinco primitivos simulados; los errores del simulador cuentan como fallos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 879,7M parametros, una inferencia en bf16 requiere del orden de 1,8 GB solo para pesos, mas activaciones y tres vistas RGB; la cifra exacta depende del pipeline de X-VLA y de la longitud de contexto.
- GPU recomendadas: no disponible. El modelo se evalua en simulacion con un entorno Python separado (`envs/xvla/bin/python`) y pesos en bf16; no se especifican GPUs concretas.
- Cabe en GPU de consumo: previsiblemente si por tamano de pesos, pero no hay datos oficiales de compatibilidad ni de cuantizacion para confirmarlo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El despliegue previsto es mediante los scripts del repositorio Deixis (`scripts/eval_vlabench.py`) con `--client xvla`, el controlador de VLABench y el checkpoint descargado con `hf download`.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 3,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en VLABench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deixis-baseline-xvla-vlabench (este) | 0,88B | No disponible | Original 53,3 % pooled; contrafactual 11,3 % pooled | Apache-2.0 | Hugging Face (0 descargas) |
| 2toINF/X-VLA-VLABench | No disponible | No disponible | No disponible en esta ficha | No disponible | Hugging Face (modelo base) |
| π0.5 (mencionado en la model card) | No disponible | No disponible | Completa mas tareas contrafactuales que X-VLA con Deixis; cifras no disponibles | No disponible | No disponible |

La model card indica que, con Deixis, solo π0.5 completa mas tareas contrafactuales en conjunto que X-VLA, y que X-VLA pierde exito en las instrucciones originales. No se aportan cifras de π0.5 ni de otros modelos comparables.

## Limitaciones y advertencias

- El baseline usa la instruccion literal sin puntero; por diseno no incorpora la senal deictica de Deixis, lo que explica su baja tasa en tareas contrafactuales (9,7 % semilla 0; 11,3 % pooled).
- La tasa de primer agarre correcto en contrafactuales es baja (16,4 % pooled) y, segun el autor, un primer agarre correcto puede aun terminar en fallo.
- Ambas politicas (X-VLA y π0.5) completan menos tareas en instrucciones relacionales.
- La evaluacion cubre solo cinco primitivos simulados y los errores del simulador se cuentan como fallos, lo que puede infravalorar el rendimiento real.
- Idioma: solo ingles; no se declaran capacidades multilingues.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el riesgo aplica a la generacion de acciones mas que a texto.
- Licencia Apache-2.0: permite uso comercial con obligaciones de atribucion y aviso de licencia; los activos del simulador y las demostraciones originales del robot se distribuyen por separado y pueden tener condiciones distintas.
- Uso en produccion: es un checkpoint de investigacion para simulacion; no se documentan pruebas en robot real, latencias ni requisitos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-baseline-xvla-vlabench
- Repositorio de codigo Deixis: https://github.com/jinzijie-bupt/Deixis
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Modelo base: https://huggingface.co/2toINF/X-VLA-VLABench
- Cita: Jin et al., "Deixis: Following Counterfactual Robot Instructions through Two Points", arXiv preprint, 2026 (enlace del paper no disponible).
