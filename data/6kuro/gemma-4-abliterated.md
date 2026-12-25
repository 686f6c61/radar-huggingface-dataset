# 6kuro/gemma-4-abliterated

## Resumen

Gemma 4 26B A4B Abliterated es una variante modificada del modelo Gemma 4 de Google, en su version instruct 26B con arquitectura MoE de 4B parametros activos (de ahi "A4B"), publicada por el usuario 6kuro en Hugging Face. El modelo parte del checkpoint oficial `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, es decir, la version con cuantizacion por QAT publicada en formato sin cuantizar para permitir re-cuantizacion posterior.

La modificacion consiste en una "abliteration", una tecnica de ablacion direccional aplicada mediante la herramienta Heretic que altera los pesos del modelo para reducir sus mecanismos de rechazo en el espacio de activaciones. El resultado es un modelo que, previsiblemente, responde con menos restricciones a solicitudes que el modelo original rechazaria, manteniendo el resto de capacidades de la arquitectura base.

Su relevancia es limitada y experimental: se trata de un lanzamiento recien publicado (25 de diciembre de 2026), sin descargas ni valoraciones, sin pipeline declarado y sin documentacion detallada sobre el proceso de ablacion ni sobre evaluaciones de degradacion de capacidad. Resulta interesante para investigadores que estudian tecnicas de alineacion y refusal en modelos MoE, pero no constituye una base recomendable para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Gemma 4 26B A4B |
| Parametros totales | 26B (segun la nomenclatura del modelo base) |
| Parametros activos | 4B (segun la nomenclatura "A4B" del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El base parte de un checkpoint QAT `q4_0-unquantized`; cuantizaciones disponibles del derivado: no disponibles |
| Idiomas soportados | no disponible (el campo de idiomas de la model card esta vacio) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se especifica en la model card) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y el entrenamiento del checkpoint base de Google, `gemma-4-26B-A4B-it-qat-q4_0-unquantized`. Por el nombre, se trata de un transformer con mezcla de expertos: 26 000 millones de parametros totales con 4 000 millones activos por token, en su version instruct y con un esquema de cuantizacion por entrenamiento (QAT) para 4 bits del que se publica la variante sin cuantizar. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la aplicacion de RLHF o DPO, ni si el base incorpora decodificacion especulativa u otras optimizaciones.

Sobre esa base, el autor aplica ablaciteracion directional mediante Heretic: se localizan los vectores de representacion asociados a la direccion de "rechazo" en las activaciones y se proyectan los pesos para eliminar o reducir esa direccion. Es un metodo que no requiere reentrenamiento completo, pero que puede degradar de forma no trivial la calidad en tareas de seguridad, razonamiento y coherencia si la direccion ablacionada se solapa con capacidades utiles. La model card no documenta hiperparametros, capas intervenidas, ni evaluaciones comparativas frente al base.

## Capacidades

- Generacion de texto y respuestas instructivas heredadas del modelo base IT.
- Razonamiento en multiples pasos, si el base lo soporta (el Gemma 4 IT esta disenado para ello).
- Generacion y edicion de codigo.
- Matematicas y tareas analiticas, sujetas a la evaluacion no documentada del derivado.
- Presunta reduccion de rechazos en solicitudes sensibles gracias a la ablacion direccional.
- Multilingue segun el modelo base, aunque no se documentan idiomas concretos en la ficha.
- No se documenta soporte de tool calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Estudio de tecnicas de refusal y ablacion direccional: sirve como material experimental para comparar activaciones y respuestas frente al checkpoint base y medir el coste de reducir la direccion de rechazo.
- Investigacion en seguridad de LLM: analisis de como evoluciona la tasa de respuestas prohibidas al variar la intensidad de la ablacion, con fines de auditoria.
- Evaluacion de degradacion de calidad: comparar MMLU, HumanEval o GSM8K con el base para cuantificar la perdida derivada de la ablacion.
- Trabajo de interpretabilidad en MoE: usar el modelo con 4B activos sobre 26B totales como caso de estudio de como una edicion de pesos afecta a distintos expertos.
- Prototipos de conversacion sin restricciones en entornos cerrados de investigacion, aceptando el riesgo de contenido inapropiado y la falta de soporte de despliegue.
- Benchmark interno de herramientas de inferencia para modelos MoE de 26B: probar vLLM, llama.cpp o TGI con un checkpoint derivado de QAT y medir throughput y memoria.
- Base para fine-tuning orientado a dominios especificos donde se quiera un punto de partida con menos rechazos, siempre que el uso sea experimental y la licencia Apache 2.0 lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para 26B totales en FP16/BF16, aproximadamente 52-60 GB; en cuantizacion 8 bits, ~26-30 GB; en 4 bits, ~14-18 GB. Son estimaciones derivadas del tamano, no datos publicados por el autor.
- GPU recomendadas: en BF16, A100 80 GB, H100 80 GB o dos RTX 4090 con paralelizacion; en 4 bits, una RTX 4090 de 24 GB o una RTX 3090 de 24 GB deberian ser suficientes.
- Cabe en consumer GPU: probablemente si, en cuantizaciones de 4 bits en GPUs de 24 GB; en 8 bits en GPUs de 32-48 GB (RTX 6000 Ada, RTX 5090 si existe en el mercado actual).
- Opciones de despliegue: vLLM para inferencia de alta concurrencia; llama.cpp y Ollama si se generan pesos GGUF; TGI si PyTorch es compatible con el checkpoint. No hay confirmacion oficial de soporte para ninguno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 6kuro/gemma-4-abliterated | 26B totales / 4B activos | no disponible | Apache 2.0 | Hugging Face, sin descargas |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized (base) | 26B totales / 4B activos | no disponible | Licencia Gemma (segun la model card del base: no confirmada) | Oficial de Google en Hugging Face |
| Gemma 4 IT de otros tamanos | segun tamano | no disponible | Licencia Gemma | Oficial de Google |
| Variantes abliterated de otros modelos MoE | no disponible | no disponible | variable | Repos comunitarios |

No se dispone de datos de rendimiento comparativos para esta ficha; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La ablacion direccional puede degradar la calidad general, la coherencia y la seguridad del modelo de forma no documentada.
- No se documenta el proceso de ablacion (herramienta, capas, intensidad), lo que impide reproducir o auditar el cambio.
- El modelo puede generar contenido dañino, ofensivo o ilegal que el base rechazaria; no es apto para despliegue en produccion sin filtros adicionales propios.
- No hay metricas de benchmarks ni evaluaciones de seguridad publicadas.
- Los idiomas soportados no se especifican; no se garantiza comportamiento correcto en castellano ni en otros idiomas distintos de los del base.
- La ventana de contexto no esta documentada en la ficha.
- Sin descargas ni valoraciones: no hay evidencia comunitaria de que el checkpoint sea funcional o este bien integro.
- Licencia Apache 2.0 declarada por el autor sobre un derivado de Google Gemma; conviene verificar que la licencia del base permite redistribuir derivados en estos terminos.
- No se especifica el formato de pesos; si los ficheros son safetensors, GGUF o shards, habra que inspeccionar el repositorio antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/6kuro/gemma-4-abliterated
- Modelo base citado: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Repositorio de Heretic: no disponible en la informacion proporcionada
