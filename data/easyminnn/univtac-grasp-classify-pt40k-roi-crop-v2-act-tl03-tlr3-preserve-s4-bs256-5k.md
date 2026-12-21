# easyminnn/univtac-grasp-classify-pt40k-roi-crop-v2-act-tl03-tlr3-preserve-s4-bs256-5k

## Resumen

`univtac-grasp-classify-pt40k-roi-crop-v2-act-tl03-tlr3-preserve-s4-bs256-5k` es un checkpoint de politica (policy) de robotica entrenado dentro del framework `cosmos-framework` (rama `alin-dev`), publicado por el usuario `easyminnn` en Hugging Face. Por el nombre del repositorio y la ruta de entrenamiento (`cosmos3-tactile-wam/univtac/...`), se trata de un modelo de tipo world-action model (WAM) orientado a tareas de manipulacion con percepcion tactil, concretamente a clasificacion de agarres (grasp classify) sobre el dataset o benchmark UniVTAC.

El artefacto publicado no es un modelo de lenguaje, sino un conjunto de pesos finales con media exponencial movil (EMA) de la iteracion 5000 (`iter_000005000/model`), en precision bf16 y formato de checkpoint distribuido de PyTorch (torch DCP), sin estado del optimizador. El entrenamiento parece haberse realizado con ROI crop v2, un esquema de recorte de region de interes, y un batch size de 256 durante 5000 iteraciones.

Su relevancia es acotada: es un checkpoint de investigacion de un pipeline concreto, destinado a reproducir o continuar experimentos de manipulacion robotica tactil. No hay evidencia de que sea un modelo generalista, ni de que tenga soporte multilingue, tool calling o capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de politica dentro de cosmos-framework; presumiblemente world-action model / transformer, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | torch DCP (checkpoint distribuido de PyTorch), bf16, sin estado del optimizador |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Los datos disponibles indican que los pesos provienen de un entrenamiento gestionado por `cosmos-framework` (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`), con directorio de ejecucion `cosmos3-tactile-wam/univtac/univtac_grasp_classify_pt40k_roi_crop_v2_act_tl03_tlr3_preserve_s4_bs256_5k`. El nombre sugiere un modelo de tipo world-action model (WAM) con componente tactil (`tactile-wam`), entrenado sobre la tarea `grasp_classify` del dataset UniVTAC con 40k muestras (`pt40k`) y recorte de region de interes en version 2 (`roi-crop-v2`).

Los hiperparametros visibles en el nombre incluyen `act-tl03` (posiblemente action threshold o truncation length 0.3), `tlr3` (posiblemente learning rate o teacher-student ratio 3), `preserve-s4`, `bs256` (batch size 256) y `5k` (5000 iteraciones). El checkpoint publicado corresponde a los pesos EMA finales de la iteracion 5000, generados por el componente `FinalEMAWeights`. No se dispone de informacion sobre el numero de tokens o episodios de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de refuerzo o ajuste fino supervisado.

## Capacidades

- Clasificacion de agarres (grasp classification) en entornos de manipulacion robotica, segun el nombre de la tarea.
- Posible integracion de senales tactiles junto con vision, dado el identificador `tactile-wam`.
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo ni matematicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue.
- No se documenta modo de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Investigacion en manipulacion robotica tactil: el checkpoint sirve para reproducir los experimentos de clasificacion de agarre de UniVTAC con la configuracion `roi-crop-v2`, permitiendo comparar resultados frente a otras iteraciones o variantes del mismo pipeline.
- Evaluacion de politicas de agarre en simulacion: puede cargarse en el entorno de `cosmos-framework` para medir la tasa de exito de clasificacion de agarres sobre el conjunto de validacion del benchmark.
- Punto de partida para ajuste fino: al incluir solo pesos EMA en bf16 y no estado del optimizador, es adecuado como inicializacion para nuevos entrenamientos sobre tareas de agarre relacionadas.
- Analisis de ablaciones de hiperparametros: el nombre codifica la configuracion (`act-tl03`, `tlr3`, `preserve-s4`, `bs256`, `5k`), lo que facilita compararlo con otros checkpoints del mismo autor para estudiar el efecto de cada ajuste.
- Reproduccion de resultados academicos: util para investigadores que necesiten validar los numeros reportados en el paper o informe asociado al framework, siempre que dispongan del codigo y los datos originales.
- Integracion en pipelines de robotica de laboratorio: si el framework expone una API de inferencia, el checkpoint puede desplegarse en un bucle de control para tareas de agarre sobre objetos del dominio UniVTAC, aunque no hay documentacion de latencia ni de requisitos de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32.0 GB, lo que sugiere pesos en bf16 de gran tamano o multiples ficheros de checkpoint; no se especifica el desglose.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el formato torch DCP requiere cargarlo con PyTorch y el codigo de `cosmos-framework`; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (world-action models tactiles para clasificacion de agarre) con datos verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no especificada: no se indica si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- Modelo de investigacion altamente especializado: no es un modelo de proposito general y no debe evaluarse con criterios de LLM (no hay datos de contexto, idiomas ni capacidades conversacionales).
- Dependencia de codigo externo: la carga de los pesos requiere el repositorio `github.com/jiminlx/cosmos-framework` en el commit indicado y la rama `alin-dev`; sin ese codigo, el checkpoint torch DCP no es utilizable directamente.
- Ausencia de estado del optimizador: solo contiene pesos EMA finales, por lo que no permite reanudar el entrenamiento tal cual estaba, solo inicializar uno nuevo.
- Riesgo de sobreajuste al dominio: el nombre indica entrenamiento sobre UniVTAC con 40k muestras y ROI crop v2; el rendimiento fuera de ese dominio no esta documentado.
- Sin informacion sobre sesgos, alucinacion o robustez: no aplica en el sentido habitual de LLM, pero tampoco se documenta el comportamiento del modelo ante perturbaciones tactiles o visuales.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-grasp-classify-pt40k-roi-crop-v2-act-tl03-tlr3-preserve-s4-bs256-5k
- Codigo del framework: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- Paper, blog o demo: no disponible
