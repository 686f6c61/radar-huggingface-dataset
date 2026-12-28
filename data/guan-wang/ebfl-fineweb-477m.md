# guan-wang/EBFL-FineWeb-477M

## Resumen

EBFL-FineWeb-477M es un modelo de lenguage de 477 millones de parametros entrenado bajo el paradigma Energy-based Foundation Learning (EBFL), desarrollado por el autor guan-wang y publicado en Hugging Face junto al trabajo "Evidence for Scalable Energy-based Foundation Learning". Se trata de una arquitectura personalizada que combina un backbone transformer con una cabeza de energia y una cabeza generativa, orientada a tareas de fill-mask y modelado de lenguaje enmascarado.

El modelo ha sido preentrenado sobre FineWeb-Edu con 7.000 millones de tokens y cuenta con 20 bloques transformer, dimension de embedding de 1280, 10 cabezas de atencion y una ventana de contexto de 2048 tokens. Su relevancia reside en explorar si los enfoques basados en energia pueden escalar como foundation models alternativos a los modelos autorregresivos clasicos, con una licencia MIT permisiva.

El repositorio incluye codigo remoto personalizado (modeling_ebfm.py y configuration_ebfm.py) que requiere `trust_remote_code=True` para su carga en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer backbone + energy head + generative head (variante d20) |
| Parametros totales | 477.437.441 (477M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

Detalles arquitectonicos adicionales:

| Parametro | Valor |
|---|---|
| Bloques transformer | 20 |
| Dimension de embedding | 1280 |
| Cabezas de atencion | 10 |
| Tamano de vocabulario | 32768 |
| Paradigma de aprendizaje | Energy-based Foundation Learning (EBFL) |
| Etapa de entrenamiento | Preentrenamiento |
| Datos de entrenamiento | FineWeb-Edu (7B tokens) |
| Pipeline | fill-mask |
| Tamano del repositorio | 1.9 GB |

## Arquitectura y entrenamiento

El modelo emplea un backbone transformer de 20 bloques con dimension de embedding de 1280 y 10 cabezas de atencion, al que se anaden dos cabezas especializadas: una cabeza de energia y una cabeza generativa. Esta combinacion es caracteristica del paradigma EBFL (Energy-based Foundation Learning), que reformula el modelado del lenguaje como un problema de asignacion de energia en lugar de una prediccion autorregresiva estandar. La variante concreta se denomina `d20` y acumula 477.437.441 parametros entrenables.

El entrenamiento consistio en una etapa de preentrenamiento sobre FineWeb-Edu con 7.000 millones de tokens. La model card no detalla la composicion completa del dataset, el regimen de entrenamiento (RLHF, DPO u otros) ni innovaciones tecnicas adicionales mas alla del propio paradigma EBFL. El modelo se publica asociado al trabajo "Evidence for Scalable Energy-based Foundation Learning", cuyo objetivo es aportar evidencia sobre la escalabilidad de este enfoque.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask), tarea principal declarada en el pipeline.
- Prediccion de tokens enmascarados en secuencias de hasta 2048 tokens.
- Extraccion de logits para evaluacion de verosimilitud, con activos de evaluacion BPB incluidos en el repositorio.
- Entrenamiento y evaluacion con el codigo de referencia `datamllab/openebfm`.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion (idiomas no declarados).
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion en modelos basados en energia: el modelo sirve como punto de partida reproducible para estudiar si las arquitecturas EBFL escalan como foundation models, con codigo de referencia y pesos abiertos bajo MIT.
- Evaluacion comparativa de paradigmas: permite medir perplejidad y BPB frente a transformers autorregresivos de tamano similar (477M) usando los activos `token_bytes.pt` incluidos en el repositorio.
- Experimentos academicos de fill-mask: su pipeline fill-mask lo hace adecuado para tareas de prediccion de tokens enmascarados en corpus de investigacion, con contexto de 2048 tokens.
- Prototipado de modelos con arquitectura personalizada: el codigo remoto (`modeling_ebfm.py`, `configuration_ebfm.py`) sirve como base para adaptar el paradigma EBFL a dominios especificos.
- Fine-tuning en tareas downstream de comprension: los pesos entrenados sobre FineWeb-Edu (7B tokens) proporcionan una inicializacion razonable para ajuste en clasificacion o extraccion de caracteristicas.
- Reproduccion de resultados: el modelo se distribuye explicitamente con "Evidence for Scalable Energy-based Foundation Learning", por lo que es util para replicar los experimentos del trabajo.
- Inferencia en entornos con recursos moderados: con 477M parametros en safetensors (~1.9 GB), puede cargarse en una GPU de consumo para pruebas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,0 GB para los pesos (477M parametros) mas overhead de activaciones; el repositorio ocupa 1.9 GB en safetensors.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema dado el tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Tambien es viable la inferencia en CPU, segun el codigo de ejemplo de la model card que selecciona `cuda` si esta disponible y `cpu` en caso contrario.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requerido por el codigo remoto personalizado). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Dependencias: `torch`, `transformers`, `tiktoken`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de modelos de ~477M de parametros con contexto de 2048 tokens y licencia MIT; no obstante, no se identifican en la informacion modelos comparables del mismo paradigma (EBFL) ni resultados numericos que permitan una comparativa fiable.

| Modelo | Parametros | Contexto | Paradigma | Licencia | Benchmarks |
|---|---|---|---|---|---|
| EBFL-FineWeb-477M | 477M | 2048 | EBFL (energy-based) | MIT | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la model card; el entrenamiento sobre FineWeb-Edu puede heredar sesgos del corpus web filtrado, pero no hay analisis disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo de fill-mask, el riesgo se manifiesta como predicciones plausibles pero incorrectas para tokens enmascarados.
- Limitaciones de contexto: ventana maxima de 2048 tokens; no apto para tareas que requieran contexto largo.
- Idiomas: no se declaran idiomas soportados en la informacion, por lo que no se garantiza cobertura multilingue.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia.
- Codigo remoto personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor al cargar el modelo; conviene revisar `modeling_ebfm.py` y `configuration_ebfm.py` antes de usarlo en produccion.
- Madurez del modelo: 0 descargas y 0 likes en el momento de la consulta, publicado el 2026-12-28, lo que sugiere un modelo recien liberado y sin validacion externa amplia.
- Ausencia de benchmarks publicados: no hay evidencia numerica de rendimiento frente a modelos establecidos, lo que limita su uso en produccion sin evaluacion propia.
- Paradigma experimental: EBFL es un enfoque de investigacion; el soporte en herramientas de despliegue estandar puede ser limitado.

## Enlaces

- Hugging Face: https://huggingface.co/guan-wang/EBFL-FineWeb-477M
- Repositorio de codigo: https://github.com/datamllab/openebfm
- Coleccion EBFL Models: https://huggingface.co/collections/guan-wang/ebfl-models
- Coleccion EBFL Data: https://huggingface.co/collections/guan-wang/ebfl-data
- Paper: no disponible en la informacion proporcionada (referenciado como "Evidence for Scalable Energy-based Foundation Learning")
