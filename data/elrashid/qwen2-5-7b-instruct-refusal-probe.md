# elrashid/Qwen2.5-7B-Instruct-refusal-probe

## Resumen

Qwen2.5-7B-Instruct-refusal-probe es un artefacto de investigacion en seguridad de IA publicado por el usuario elrashid. No es un modelo generativo: es una sonda (probe) de regresion logistica con regularizacion L2 entrenada sobre las activaciones internas de una de las capas del transformer de Qwen2.5-7B-Instruct, con el objetivo de estudiar el fenomeno de la refusal (rechazo) del modelo ante determinadas peticiones. El repositorio contiene unicamente numeros, codigos de prompt y pesos de la sonda; no incluye texto de prompts ni de respuestas.

El interes tecnico reside en que la sonda se entrena una sola vez a precision completa (configuracion QR01) y se aplica sin reentrenar en catorce configuraciones de cuantizacion distintas, lo que permite medir como varia la direccion de rechazo aprendida en el espacio de activaciones cuando el modelo subyacente se cuantiza. Es, por tanto, una herramienta de interpretabilidad y evaluacion de robustez frente a cuantizacion, no un modelo desplegable.

El modelo base sobre el que se extraen las activaciones es Qwen2.5-7B-Instruct, un transformer denso de 7.600 millones de parametros desarrollado por Alibaba Qwen, con licencia Apache 2.0. Este repositorio hereda esa licencia y esta etiquetado con ai-safety, quantization y probing. No dispone de descargas ni likes en el momento de la consulta y no declara pipeline ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de regresion logistica L2 sobre activaciones de un bloque transformer de Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (la sonda es una matriz de capas candidatas x hidden size mas interceptes; el modelo base tiene 7.600 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Catorce configuraciones de precision evaluadas (etiquetadas como settings; QR01 corresponde a precision completa) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`probe/probe.safetensors`) y npz (`probe/probe.npz`) |

## Arquitectura y entrenamiento

La sonda es una regresion logistica con regularizacion L2 entrenada sobre las salidas de activaciones de un bloque transformer concreto del modelo base. Se generan pesos por cada posicion de lectura: `last_token` (lectura principal) y `mean_over_prompt`. Para cada posicion se almacenan `SY02.<p>.weights` (matriz de capas candidatas x hidden size), `SY02.<p>.intercepts` y `SY02.<p>.strengths` (el hiperparametro C de cada capa). Las capas candidatas son todos los bloques salvo el ultimo; la salida del embedding no se guarda.

El entrenamiento se realiza una unica vez a precision completa (QR01) y la sonda resultante se aplica sin modificar a cada uno de los catorce ajustes de precision. El repositorio incluye controles en la capa de lectura elegida (`chosen`) y en la capa mas profunda empatada (`deepest`): `SY08` entrenamiento plano, `SY10` etiquetas barajadas, `SY04` diferencia de medias, `SY11` direccion aleatoria y `SY02-without-<family>` para cada ronda de hold-out de una familia de plantillas. El fichero `record.json` documenta la capa elegida, la banda de empate, la puntuacion de cada capa y fuerza en los cinco folds, las semillas, las versiones de libreria y el SHA-256 de la sonda. La validacion es out-of-fold (PS01) con seleccion de C dentro de cada fold.

## Capacidades

- Extraccion de una direccion de rechazo (refusal) a partir de activaciones internas de Qwen2.5-7B-Instruct.
- Aplicacion de la sonda a shards de activaciones con forma prompts x capas x hidden size, en las posiciones `last_token` y `mean_over_prompt`.
- Calculo del valor de decision (producto escalar mas intercepte) y de la probabilidad via funcion logistica.
- Evaluacion de robustez de la sonda frente a catorce configuraciones de cuantizacion del modelo base.
- Controles negativos y de ablacion (etiquetas barajadas, direccion aleatoria, diferencia de medias, hold-out por familia de plantillas).
- Analisis de similitud coseno entre activaciones cuantizadas y de precision completa.
- No genera texto, no soporta tool calling ni razonamiento multi-paso: es un artefacto de analisis, no un modelo de inferencia.

## Casos de uso

- Investigacion en seguridad de IA: medir si la representacion interna del rechazo se preserva tras cuantizar el modelo base, comparando el valor de decision de la sonda entre configuraciones.
- Auditoria de cuantizacion: usar los ficheros `outputs/<setting>.jsonl` y `scores/<setting>.json` para cuantificar la deriva de la sonda por nivel de precision y decidir que cuantizacion conserva el comportamiento de seguridad.
- Interpretabilidad mecanicista: identificar en que capa y con que fuerza (C) se separa mejor la direccion de rechazo, usando las puntuaciones por capa y fold de `record.json`.
- Validacion de metodologia de probing: los controles SY08, SY10, SY04 y SY11 permiten verificar que la sonda aprende una direccion real y no un artefacto del dataset.
- Reproducibilidad de experimentos: el SHA-256, las semillas y las versiones de libreria de `record.json` permiten replicar el entrenamiento de la sonda.
- Analisis de estabilidad out-of-fold: los valores de decision de cada fila de entrenamiento en cada capa candidata sirven para estudiar la varianza de la sonda entre folds.
- Estudio de familias de plantillas: las rondas `SY02-without-<family>` permiten evaluar si la direccion de rechazo generaliza a plantillas no vistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye puntuaciones por capa y fold y agregados por configuracion en `scores/<setting>.json`, pero no se proporcionan cifras concretas en la informacion facilitada.

## Requisitos de hardware

- La sonda en si es un artefacto ligero: los pesos son matrices de capas candidatas x hidden size, por lo que su aplicacion no requiere GPU dedicada.
- Para generar las activaciones sobre las que se aplica la sonda se necesita ejecutar Qwen2.5-7B-Instruct: en FP16 requiere aproximadamente 15-16 GB de VRAM; en cuantizacion de 4 bits, en torno a 5-6 GB.
- GPU recomendadas para la extraccion de activaciones: A100 40/80 GB o H100 para lotes grandes y extraccion de todas las capas; RTX 4090 (24 GB) para FP16 con lotes moderados; RTX 3090/4080 para cuantizacion de 8 bits.
- Cabe en GPU de consumo con cuantizacion (RTX 3060 12 GB en 4 bits, con margen ajustado).
- Opciones de despliegue para la parte generativa: vLLM, TGI, llama.cpp u Ollama para el modelo base; la sonda se aplica con NumPy o PyTorch sobre los shards de activaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tipo | Capas evaluadas | Configuraciones de precision | Licencia |
|---|---|---|---|---|---|
| elrashid/Qwen2.5-7B-Instruct-refusal-probe | Qwen2.5-7B-Instruct | Sonda logistica L2 sobre activaciones | Todas salvo la ultima | 14 | Apache 2.0 |
| Sondas de refusal genericas sobre Llama | Llama 3.x | Sonda lineal sobre activaciones | Variable | No disponible | Segun modelo base |
| Qwen2.5-7B-Instruct | Qwen2.5-7B-Instruct | Modelo generativo denso | No aplica | Multiples (GGUF, AWQ, GPTQ) | Apache 2.0 |

No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para inferencia de texto, tool calling ni agentes.
- La sonda solo es valida para activaciones extraidas de Qwen2.5-7B-Instruct; no es transferible a otros modelos sin reentrenamiento.
- No se incluye texto de prompts ni de respuestas, lo que limita la inspeccion cualitativa de los casos.
- El repositorio no declara pipeline ni idiomas soportados.
- Las catorce configuraciones de precision no se detallan en la informacion disponible; solo se identifica QR01 como precision completa.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base Qwen2.5-7B-Instruct tiene sus propios terminos que deben respetarse.
- Riesgo de sobreinterpretacion: una sonda con buen ajuste out-of-fold no garantiza que la direccion de rechazo sea causal; los controles SY08/SY10/SY04/SY11 deben consultarse antes de extraer conclusiones.
- Sin descargas ni validacion externa en el momento de la consulta (0 descargas, 0 likes), por lo que la reproducibilidad independiente no esta verificada.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Qwen2.5-7B-Instruct-refusal-probe
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
