# gatilin/minicpm-o-5_5-vision-encoder

## Resumen

`gatilin/minicpm-o-5_5-vision-encoder` es una extraccion no oficial del codificador de vision y del resampler del modelo multimodal MiniCPM-o 5.5, desarrollado originalmente por el equipo OpenBMB. El repositorio aísla los componentes visuales del modelo base `openbmb/MiniCPM-o-5_5` para poder cargarlos de forma independiente, sin el backbone de lenguaje, pensado para tareas de extraccion de representaciones visuales.

El componente comprende las 27 capas del vision transformer, el merger de atencion por ventana interno (situado tras el bloque 6, en indexacion cero) y el resampler externo al espacio de lenguaje. Incluye la proyeccion de parches de 14 pixeles y la tabla de posiciones aprendida de 70x70. Las dos reducciones 2x2 aplicadas producen una compresion espacial de 16x respecto al numero de parches.

Es relevante porque permite a desarrolladores e investigadores reutilizar solo la torre de vision de MiniCPM-o 5.5 en pipelines propios de percepcion, clasificacion o generacion de embeddings visuales, sin cargar el modelo completo. El repo pesa 1,1 GB y contiene 552.986.032 parametros en 459 tensores BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (27 capas) con merger interno de atencion por ventana y resampler externo |
| Parametros totales | 552.986.032 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (componente de vision; entrada por imagen/tile) |
| Tipos de cuantizacion | FP32 por defecto en el wrapper local; pesos almacenados en BF16 (no se documentan otras cuantizaciones) |
| Idiomas soportados | No disponible (componente visual sin modulo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El componente reproduce la torre de vision de MiniCPM-o 5.5: un vision transformer de 27 bloques con proyeccion de parches de 14 pixeles y una tabla de posiciones aprendida de 70x70. Tras el bloque 6 (zero-based) se aplica un merger interno de atencion por ventana; posteriormente, un resampler externo proyecta las representaciones al espacio de lenguaje. El wrapper independiente espera tiles RGB de igual tamano normalizados en el rango [−1, 1] y, para la compresion por defecto, dimensiones divisibles por 56.

Con un tile de 448x448 se obtienen 1.024 parches; la torre de vision produce 256 tokens de anchura 1.152 y el resampler los reduce a 64 tokens de anchura 2.048. Esta doble reduccion 2x2 equivale a una compresion espacial de 16x respecto al numero de parches. El parametro `use_vit_merger=False` permite omitir el merger interno y conservar la reduccion 4x final.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO) en la documentacion proporcionada. La extraccion se realizo a partir del checkpoint `openbmb/MiniCPM-o-5_5` en el commit `b2edea784972888c43d42ce5c76d97ea5814d4b9`, verificando cobertura de prefijos `vpm.` y `resampler.` mediante rangos HTTP y checksums; no se incluyen tensores del backbone de lenguaje.

## Capacidades

- Extraccion de representaciones visuales a partir de imagenes RGB en tiles de 224 o 448 pixeles.
- Generacion de tokens visuales con dos niveles de compresion: 256 tokens de anchura 1.152 (salida de la torre) y 64 tokens de anchura 2.048 (salida del resampler).
- Inferencia en modo single y batched.
- Seleccion de modo de compresion mediante `use_vit_merger`.
- Devolucion opcional de la rejilla de parches (`return_grid=True`).
- Carga estricta de state-dict con verificacion determinista (`verify.py`).
- No incluye capacidades de generacion de texto, razonamiento, tool calling, agentes ni decodificacion de lenguaje: esas funciones residen en el modelo completo MiniCPM-o 5.5, no en este componente.

## Casos de uso

- Extraccion de embeddings visuales para busqueda por similitud: el componente produce 64 tokens de anchura 2.048 por tile de 448x448, adecuados para indexar imagenes en un motor vectorial y recuperarlas por consulta visual.
- Preprocesado de pipelines multimodales propios: integrar la torre de vision en un sistema que ya disponga de su propio LLM, usando los tokens visuales como entrada del decodificador.
- Clasificacion y analisis de imagenes: congelar el encoder y entrenar una cabeza ligera sobre las representaciones de 1.152 dimensiones para tareas de etiquetado o deteccion.
- Investigacion sobre compresion de tokens visuales: comparar la salida con `use_vit_merger=True` (64 tokens) frente a `False` (256 tokens) para medir el impacto en calidad frente a coste computacional.
- Evaluacion de modelos de vision aislados de sesgos del LLM: al no incluir backbone de lenguaje, permite analizar las representaciones visuales puras sin interferencia del decodificador.
- Prototipado offline en CPU: el wrapper predeterminado ejecuta inferencia FP32 en CPU, util para entornos sin GPU o para validacion determinista en CI.
- Extraccion de caracteristicas para datasets de vision: procesar lotes de crops (el repo incluye pruebas con seis crops de COCO a 224 o 448 pixeles).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio documenta unicamente pruebas deterministas de compresion, inferencia single/batched y crops de COCO en `verify.py`, `validation.json` e `input_test.json`, sin metricas de calidad comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB en BF16 para los pesos (552.986.032 parametros); en FP32, aproximadamente 2,2 GB. La memoria adicional depende del tamano de lote y del tile (448x448 genera 1.024 parches).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se puede ejecutar en GPUs de gama media tipo RTX 3060, RTX 4060 o superiores. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas; el wrapper tambien funciona en CPU.
- Opciones de despliegue: el repositorio incluye un entry point Python propio (`load_model()` desde `component.py`) con Transformers fijado en `requirements.txt`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/minicpm-o-5_5-vision-encoder | 552.986.032 | Tiles 224 o 448 px; 64 o 256 tokens de salida | Apache 2.0 | Hugging Face (extraccion no oficial) |
| openbmb/MiniCPM-o-5_5 (modelo completo) | 552.986.032 en el componente visual; backbone de lenguaje no disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face (oficial OpenBMB) |
| Otros vision encoders de la familia MiniCPM | No disponible | No disponible | No disponible | No disponible |

Solo se dispone del modelo base oficial como referencia directa; no hay datos de benchmarks ni de modelos comparables alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una extraccion no oficial: el codigo independiente adapta la implementacion de OpenBMB, por lo que el comportamiento puede diferir del modelo oficial.
- No incluye el backbone de lenguaje ni las funciones de slicing de alta resolucion, colocacion de texto, temporizacion de video y decodificacion de lenguaje, que quedan fuera del wrapper.
- Sesgos conocidos: no disponible (no se documentan analisis de sesgo).
- Riesgo de alucinacion: no aplica directamente al componente visual, que no genera texto; cualquier alucinacion dependeria del LLM aguas abajo.
- Limitaciones de entrada: el wrapper espera tiles RGB de igual tamano en [−1, 1] y dimensiones divisibles por 56 para la compresion por defecto; entradas fuera de ese formato requieren preprocesado adicional.
- Licencia Apache 2.0: permite uso comercial con atribucion; el copyright corresponde a The OpenBMB Team (2026).
- Los shards completos del upstream no se descargaron ni rehashearon; solo se reconstruyeron cabecera y offsets de Safetensors, por lo que la verificacion se basa en los rangos consultados.
- Depende de una version fijada de Transformers en `requirements.txt`; versiones distintas pueden romper la carga estricta del state-dict.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/minicpm-o-5_5-vision-encoder
- Modelo base oficial: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Checkpoint upstream (commit): https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/b2edea784972888c43d42ce5c76d97ea5814d4b9
- Implementacion fuente: https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/b2edea784972888c43d42ce5c76d97ea5814d4b9/modeling_minicpmo.py
