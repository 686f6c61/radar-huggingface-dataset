# dionaditya/SenseNova-Loop-9B-heretic

## Resumen

SenseNova-Loop-9B-heretic es una variante modificada del modelo SenseNova-Loop-9B de SenseNova, publicada por el usuario dionaditya el 27 de diciembre de 2026. Se trata de un checkpoint de 9.000 millones de parametros (segun nomenclatura del nombre del modelo) al que se ha aplicado la herramienta Heretic 2.1.0, un pipeline de ablacion de representaciones internas disenado para suprimir la tasa de rechazos (refusal suppression) preservando al maximo el comportamiento del modelo original.

La modificacion combina un modulo ARA (Arbitrary-Rank Ablation) que co-optimiza dos funciones objetivo sobre 100 ensayos de Optuna TPE: minimizar la tasa de palabras clave de rechazo en el conjunto `mlabonne/harmful_behaviors` (test[:100]) y minimizar la divergencia KL respecto al modelo original en `mlabonne/harmless_alpaca` (test[:100]). El checkpoint exportado corresponde al mejor ensayo de Pareto, fusionado desde su adaptador LoRA en BF16 y fragmentado en shards de 5 GB.

Es relevante para desarrolladores e investigadores que necesiten evaluar el comportamiento de modelos sin capas de rechazo sistematicas en tareas de red-teaming, evaluacion de robustez o investigacion de seguridad de IA. No es un modelo recomendado para despliegue en produccion sin revision de seguridad ni para usos sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SensNova-Loop (transformer con codigo de modelado propio, `sensenova_loop`) |
| Parametros totales | 9B (segun el identificador; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors, shards de 5 GB); cuantizaciones GGUF no publicadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo completo fusionado) + codigo de modelado personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base es `sensenova/SenseNova-Loop-9B`, un modelo de 9.000 millones de parametros con arquitectura registrada como `sensenova_loop` y codigo de modelado propio que debe cargarse con `trust_remote_code=True`. La informacion disponible no detalla la estructura interna (transformer denso, MoE, hybrid, etc.), la longitud de contexto ni el dataset de preentrenamiento del modelo original.

Sobre esa base, el checkpoint publica una fina modificacion mediante Heretic 2.1.0 con configuracion por defecto: el modificador ARA co-optimiza una ablation de rango arbitrario en las representaciones internas para reducir la probabilidad de respuestas de rechazo, sujeto a una restriccion de divergencia KL que limita la desviacion respecto al modelo original. La busqueda se realizo con 100 ensayos de Optuna TPE sobre 100 ejemplos del subconjunto de evaluacion de `mlabonne/harmful_behaviors` y 100 de `mlabonne/harmless_alpaca`. El entrenamiento se ejecuto en una unica NVIDIA RTX 4090 de 24 GB (CloudRift) el 2026-12-27. El adaptador LoRA resultante del mejor ensayo de Pareto se fusiono y exporto en BF16.

## Capacidades

- Generacion de texto y razonamiento en el rol de modelo de chat, heredadas del modelo base SenseNova-Loop-9B.
- Comportamiento modificado deliberadamente para suprimir rechazos: el modelo es mas probable que responda a peticiones que el modelo original rechazaria.
- Capacidad de carga con codigo de modelado personalizado (`trust_remote_code=True`), lo que exige confianza en el codigo del repositorio.
- Idiomas, tool calling, function calling, agentes, vision o audio: no disponible (la model card no documenta estas capacidades).
- Modo de razonamiento explicito (thinking mode): no disponible.
- No se documenta soporte de cuantizacion publicada ni formatos GGUF en el repositorio.

## Casos de uso

- Red-teaming y auditoria de seguridad: el modelo sirve como sujeto de prueba para evaluar la eficacia de clasificadores de contenido y filtros de moderacion, ya que la modificacion Heretic elimina las respuestas de rechazo y permite observar que genera el modelo en escenarios adversarios.
- Investigacion sobre alineacion y supresion de rechazos: comparar las representaciones internas y las salidas del modelo heretic frente al SenseNova-Loop-9B original permite estudiar como la ablation de rango arbitrario afecta a la direccion de rechazo en el espacio latente.
- Evaluacion de robustez en pipelines de moderacion: integrar el modelo en un banco de pruebas para medir falsos negativos de clasificadores de toxicidad o seguridad desplegados delante de LLMs en produccion.
- Investigacion academica en interpretabilidad: analizar la diferencia de comportamiento entre dos checkpoints con los mismos parametros base y solo una modificacion de representaciones, lo que aislа el efecto de la direccion de rechazo.
- Generacion de datos sinteticos para entrenar clasificadores de seguridad: usar el modelo para producir ejemplos que el modelo base rechazaria, etiquetarlos y entrenar detectores supervisados, siempre en entornos controlados y con revision etica.
- Comparacion de metodos de abliteracion: situar Heretic 2.1.0 frente a otras tecnicas (abliteracion clasica, repE, etc.) sobre una misma base de 9B y medir el compromiso entre tasa de rechazo y divergencia KL.
- Evaluacion de degradacion de capacidad: cuantificar, con benchmarks propios, cuanto rendimiento general (razonamiento, codigo, matematicas) se pierde tras la modificacion, dado que la model card solo declara que "la capacidad general se preserva en la medida que permite la restriccion de divergencia KL".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas cuantitativas del rendimiento del modelo base o del modificado; solo menciona los dos scorers usados durante la optimizacion (tasa de palabras clave de rechazo sobre `mlabonne/harmful_behaviors` y divergencia KL sobre `mlabonne/harmless_alpaca`) sin reportar sus valores finales.

## Requisitos de hardware

- El modificador se ejecuto en una unica NVIDIA RTX 4090 de 24 GB, lo que indica que la modificacion y la fusion del LoRA caben en una GPU de consumo con 24 GB de VRAM en BF16 o con cuantizacion.
- El repositorio pesa 19,4 GB en safetensors BF16, coherente con un modelo de ~9B parametros; la inferencia en BF16 completa requiere aproximadamente 18-20 GB de VRAM de pesos mas KV cache, por lo que una RTX 4090 de 24 GB es el minimo realista para ventana corta.
- Para contexto largo o lotes mayores se recomienda A100 40/80 GB, H100 80 GB o una configuracion multi-GPU.
- Opciones de despliegue: la carga requiere `trust_remote_code=True` por el codigo de modelado propio; vLLM, TGI, llama.cpp u Ollama no estan verificados en la informacion disponible, aunque llama.cpp/Ollama necesitarian una conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo de supresion de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-heretic | 9B (sin verificar) | no disponible | Heretic 2.1.0 (ARA, Optuna TPE) | Apache-2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| SenseNova-Loop-9B (base) | 9B (sin verificar) | no disponible | Ninguno (modelo original) | Apache-2.0 | Hugging Face (repositorio oficial de SenseNova) |
| Otras variantes abliterated de 9B | no disponible | no disponible | Abliteracion clasica | variable | no disponible |

No se dispone de datos comparativos de rendimiento entre el modelo heretic y el base ni frente a otras variantes abliterated. La comparacion se limita a parametros y disponibilidad declarados.

## Limitaciones y advertencias

- La modificacion suprime deliberadamente los rechazos: el modelo es mas propenso a generar contenido que otros modelos bloquearian, lo que supone un riesgo de seguridad en cualquier despliegue no supervisado.
- La model card advierte explicitamente de que la conservacion de capacidades generales es solo "en la medida que permite la restriccion de divergencia KL" y recomienda verificar el modelo frente a casos de uso propios.
- Riesgo de alucinacion no cuantificado: no se han publicado benchmarks ni evaluaciones de fidelidad.
- El proceso de optimizacion uso solo 100 ejemplos de evaluacion de cada dataset (`refusal` y `harmless_alpaca`), por lo que el comportamiento generalizacion fuera de esos conjuntos no esta garantizado.
- El modelo requiere `trust_remote_code=True` y ejecuta codigo de modelado personalizado del repositorio base: revisar el codigo antes de cargarlo en entornos de produccion.
- La longitud de contexto, los idiomas soportados y las capacidades de tool calling no estan documentados.
- La licencia Apache-2.0 permite uso comercial del artefacto, pero no exime de responsabilidad sobre el contenido generado ni de las politicas de seguridad aplicables en la jurisdiccion del usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y una ventana de publicacion de minutos: se trata de un artefacto sin validacion comunitaria.
- El recuento de parametros (9B) procede del nombre del modelo y no ha sido verificado; el tamano del repositorio (19,4 GB) es el dato objetivo disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dionaditya/SenseNova-Loop-9B-heretic
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Heretic (herramienta de supresion de rechazos): https://github.com/p-e-w/heretic
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluacion de conservacion: https://huggingface.co/datasets/mlabonne/harmless_alpaca
