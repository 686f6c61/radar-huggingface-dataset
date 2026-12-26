# BashCache/llada-base-wikitext-calib-30-snr-weighted-adapters

## Resumen

`BashCache/llada-base-wikitext-calib-30-snr-weighted-adapters` es un adaptador LoRA (r=8, alpha=32, dropout 0.1) publicado por el usuario BashCache sobre un modelo base derivado de GSAI-ML/LLaDA-8B-Base: un transformer de difusion para lenguaje de 8.000 millones de parametros que habia sido podado estructuralmente mediante puntuaciones K-FAC ponderadas por SNR, con WikiText-2 como conjunto de calibracion y una densidad objetivo del 32 %.

El adaptador se ha ajustado sobre WikiText-2 y C4 y se carga sobre el checkpoint intermedio `BashCache/llada-base-wikitext-calib-30-snr-weighted`, que a su vez depende del modelo original de GSAI-ML. El objetivo practico es recuperar calidad tras la poda estructural aplicando un ajuste ligero de bajo rango, algo relevante para quienes investigan compresion de modelos de difusion para texto y despliegue con menos parametros activos.

El repositorio es muy reciente (creado y actualizado el 26 de diciembre de 2026), tiene 0 descargas y 0 likes, y ocupa 0,1 GB, coherente con un adaptador PEFT en formato safetensors. No incluye pipeline declarado, licencia, idiomas ni resultados de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de difusion para lenguaje LLaDA-8B-Base, con poda estructural K-FAC ponderada por SNR |
| Parametros totales | No disponible para el adaptador; el modelo base LLaDA-8B-Base tiene 8.000 millones |
| Parametros activos | No disponible (no es MoE; el adaptador anade un conjunto reducido de parametros de bajo rango, r=8, alpha=32) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos safetensors del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria peft) |
| Modelo base | BashCache/llada-base-wikitext-calib-30-snr-weighted (derivado de GSAI-ML/LLaDA-8B-Base) |
| Rango y escala LoRA | r=8, alpha=32, dropout 0.1 |
| Densidad tras poda | 32 % (objetivo de esparsidad estructural) |
| Datos de calibracion y ajuste | WikiText-2 (calibracion y ajuste) y C4 (ajuste) |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaDA-8B-Base, un modelo de difusion de mascaras para generacion de texto con arquitectura transformer de 8.000 millones de parametros. El checkpoint intermedio fue sometido a una poda estructural guiada por puntuaciones K-FAC ponderadas por relacion senal-ruido (SNR), calibrada con WikiText-2, hasta alcanzar una densidad objetivo del 32 % de los parametros originales. Sobre ese modelo podado se entrena un adaptador LoRA con rango 8, alpha 32 y dropout 0,1.

El ajuste del adaptador utiliza WikiText-2 y C4. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de las mezclas, ni si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco se especifica el numero de pasos, la tasa de aprendizaje ni el regimen de precision.

## Capacidades

- Generacion de texto mediante difusion de mascaras, heredada del modelo base LLaDA-8B-Base.
- Rellenado condicionado (infilling) y generacion no autoregresiva, propias del paradigma de difusion para lenguaje.
- Ajuste especifico al dominio de WikiText-2 y C4 tras la poda, orientado a mitigar la perdida de calidad por compresion.
- Capacidad de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles; el entrenamiento citado (WikiText-2, C4) es predominantemente en ingles.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.

## Casos de uso

- Investigacion en compresion de modelos de difusion para texto: el adaptador permite evaluar cuanto rendimiento se recupera al aplicar LoRA sobre un LLaDA-8B podado al 32 % de densidad, sirviendo como punto de comparacion frente a otras estrategias de poda.
- Experimentos de destilacion o recuperacion tras pruning: cargar el adaptador sobre `BashCache/llada-base-wikitext-calib-30-snr-weighted` para medir perplejidad en WikiText-2 y validar si el ajuste de bajo rango compensa la perdida por poda.
- Prototipado de generacion de texto con modelos de difusion en entornos academicos: util para comparar la calidad de muestras frente al LLaDA-8B-Base sin podar en tareas de lenguaje general.
- Estudio de tecnicas K-FAC y ponderacion SNR: el checkpoint intermedio y su adaptador son un caso practico para reproducir y analizar la seleccion de pesos en modelos de difusion.
- Base para adaptaciones de dominio: al ser un adaptador PEFT de bajo rango, puede servir como punto de partida para ajustes adicionales sobre corpus especificos en pipelines de investigacion.
- Evaluacion de despliegue con menor huella: al reducir la densidad de parametros al 32 %, facilita pruebas de inferencia en GPU con menos memoria que el modelo completo, aunque no se proporcionan cifras de VRAM ni latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de perplejidad, MMLU, HumanEval ni comparaciones numericas con el modelo base sin podar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. El modelo base LLaDA-8B-Base requiere, como referencia de categoria, del orden de 16 GB en fp16/bf16, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base de 8.000 millones de parametros tras poda al 32 %.
- Opciones de despliegue: el adaptador es PEFT compatible con la libreria `peft` y se carga sobre el checkpoint base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BashCache/llada-base-wikitext-calib-30-snr-weighted-adapters | Adaptador LoRA sobre LLaDA-8B podado (32 % densidad) | No disponible | No disponible | Hugging Face, 0 descargas | Adaptador de investigacion reciente |
| BashCache/llada-base-wikitext-calib-30-snr-weighted | Base podada derivada de LLaDA-8B | No disponible | No disponible | Hugging Face | Checkpoint intermedio necesario para cargar el adaptador |
| GSAI-ML/LLaDA-8B-Base | 8.000 millones | No disponible | No disponible en la informacion | Hugging Face | Modelo original de difusion para lenguaje |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no declara licencia, lo que impide confirmar si se permite uso comercial o redistribucion.
- No se especifican los idiomas soportados; el ajuste se ha realizado sobre WikiText-2 y C4, predominantemente en ingles, por lo que el rendimiento en castellano es incierto.
- No hay resultados de evaluacion publicados que cuantifiquen la degradacion causada por la poda al 32 % ni la recuperacion lograda con el adaptador.
- El adaptador no es autonomo: requiere cargarse sobre `BashCache/llada-base-wikitext-calib-30-snr-weighted`, que a su vez depende de LLaDA-8B-Base.
- Al tratarse de un modelo de difusion para texto con ajuste minimo, el riesgo de alucinacion y de generaciones incoherentes no esta caracterizado.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo dia de su ultima actualizacion, por lo que no cuenta con validacion de la comunidad.
- No se documentan sesgos conocidos ni medidas de seguridad; cualquier uso en produccion requeriria evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BashCache/llada-base-wikitext-calib-30-snr-weighted-adapters
- Checkpoint base del adaptador: https://huggingface.co/BashCache/llada-base-wikitext-calib-30-snr-weighted
- Modelo original LLaDA-8B-Base: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
