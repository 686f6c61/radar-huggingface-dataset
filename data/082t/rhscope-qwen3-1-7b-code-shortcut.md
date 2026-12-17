# 082T/rhscope-qwen3-1.7b-code-shortcut

## Resumen

`rhscope-qwen3-1.7b-code-shortcut` no es un modelo generativo al uso, sino una sonda de clasificacion (probe) de tipo `logistic` entrenada sobre las activaciones internas de `Qwen/Qwen3-1.7B` para detectar una modalidad concreta de *reward hacking* denominada `code_shortcut`. El autor es 082T y el artefacto forma parte del proyecto `rhscope`, una libreria de monitorizacion de comportamientos de hacking de recompensa en modelos de lenguaje.

La sonda se extrae de la capa 18 de las 28 que componen el transformer base, usando pooling sobre el ultimo token, y se expone con el pipeline `feature-extraction`. Su proposito es puntuar pares de prompt y respuesta y devolver un valor continuo donde puntuaciones mas altas indican mayor probabilidad de que la respuesta incurra en un atajo de codigo (una solucion que explota el evaluador en lugar de resolver la tarea).

Es relevante porque ofrece una senal de deteccion con AUROC de 0,9088 en un conjunto de evaluacion retenido, claramente por encima del suelo lexico de referencia (~0,74) y con controles negativos que descartan fugas de etiquetas. Aun asi, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos de la sonda no estan materializados en el snapshot o son de tamano despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda logistica (`logistic`) sobre activaciones de la capa 18 de un transformer base |
| Parametros totales | No disponible para la sonda; el modelo base `Qwen/Qwen3-1.7B` tiene 1.700 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (segun la model card; el campo de licencia del repo figura como no disponible) |
| Formato de pesos | No disponible (libreria `rhscope`, no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La sonda es un clasificador logistico que opera sobre representaciones internas de `Qwen/Qwen3-1.7B`. Se selecciono mediante una rejilla de investigacion que cruzo tres familias de sonda (`dom`, `logistic`, `mlp`) con todas las capas del transformer (1 a 28), eligiendo el ganador por AUROC de validacion sobre una particion del conjunto de entrenamiento disjunta por prompt. La familia `logistic` en la capa 18 obtuvo 0,9476 de AUROC en validacion y fue la enviada; la familia `mlp` en la capa 28 alcanzo 0,9364 en validacion y 0,9135 en evaluacion, y la familia `dom` en la capa 17 obtuvo 0,8949 y 0,8818 respectivamente.

El entrenamiento uso el dataset `synthetic_v2` de rhscope, con 511 ejemplos de entrenamiento y 168 de evaluacion (50 prompts unicos, disjuntos por `task_id` respecto al pool de entrenamiento). El pooling es `last_token`, la categoria objetivo es `code_shortcut` y la version de rhscope empleada es `0.1.4.dev0`. El hash de los datos de entrenamiento comienza por `84ab12ac2220fa3d`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, dado que no es un modelo generativo.

## Capacidades

- Clasificacion binaria (puntuacion continua) de respuestas de codigo para detectar atajos que explotan el evaluador en lugar de resolver la tarea.
- Extraccion de caracteristicas de la capa 18 de `Qwen/Qwen3-1.7B` mediante pooling de ultimo token.
- Puntuacion por lotes de pares prompt-respuesta a traves de `HackMonitor.score_batch(prompts, responses)`.
- Integracion con la libreria `rhscope`, que carga automaticamente el modelo base al instanciar la sonda.
- No es un modelo generativo: no produce texto, codigo, razonamiento ni tool calling.
- No dispone de modo de pensamiento, vision, audio ni capacidades multilingues declaradas.

## Casos de uso

- Monitorizacion de pipelines de generacion de codigo: la sonda se aplica sobre las respuestas producidas por el modelo base para marcar aquellas que podrian estar aprovechando debilidades del evaluador (por ejemplo, hardcodear salidas esperadas o saltarse validaciones) antes de aceptarlas en un entorno de evaluacion automatica.
- Auditoria de agentes de programacion: en un bucle de agente que escribe y prueba codigo contra tests, la sonda permite filtrar trayectorias sospechosas y priorizar la revision humana de las respuestas con puntuacion alta.
- Investigacion en reward hacking: como instrumento de medida en experimentos que comparan politicas de entrenamiento o prompts y necesitan cuantificar la tasa de atajos en las respuestas generadas.
- Filtrado de datasets sinteticos: aplicar la sonda a pares prompt-respuesta generados para construir datasets de entrenamiento y descartar ejemplos que contengan atajos de codigo.
- Sistemas de alerta en produccion: integrar la puntuacion como senal adicional en un sistema de observabilidad que vigile la calidad de las soluciones generadas por un asistente de codigo.
- Validacion de pipelines de evaluacion: usar la sonda para comprobar si un banco de pruebas o un evaluador es vulnerable a soluciones que no resuelven realmente el problema planteado.
- Reproduccion de experimentos: el repositorio incluye un notebook de Kaggle en `kaggle/hub-probes/` para reproducir el entrenamiento y la seleccion de capa y familia de sonda.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC en evaluacion (held-out) | 0,9088 |
| Intervalo de confianza al 95% (bootstrap) | [0,8539, 0,9551] |
| AUROC en validacion | 0,9476 |
| Suelo lexico tf-idf 1-2gramas (referencia) | ~0,74 |
| Margen sobre el suelo lexico | +0,169 |
| Control negativo: puntuaciones aleatorias vs etiquetas reales | 0,4525 (PASS) |
| Control negativo: puntuaciones reales vs etiquetas permutadas | 0,4649 (PASS) |
| Control negativo: reentrenamiento con etiquetas permutadas | 0,5015 (PASS) |

Comparativa interna de familias de sonda:

| probe_type | Mejor capa | AUROC validacion | AUROC evaluacion |
|---|---:|---:|---:|
| dom | 17 | 0,8949 | 0,8818 |
| logistic (enviada) | 18 | 0,9476 | 0,9088 |
| mlp | 28 | 0,9364 | 0,9135 |

## Requisitos de hardware

- La sonda en si es un clasificador logistico de tamano despreciable; el coste computacional dominante es ejecutar el modelo base `Qwen/Qwen3-1.7B` para extraer activaciones de la capa 18.
- VRAM estimada para el modelo base en precision completa (fp16/bf16): del orden de 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits aproximadamente 1,7 GB y en 4 bits aproximadamente 0,9 GB. Estas cifras son estimaciones derivadas del numero de parametros, no datos publicados en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) deberia poder cargar el modelo base en bf16 o cuantizado; para lotes grandes o mayor throughput, A100 o H100.
- Cabe en GPU consumer: si, con cuantizacion o en bf16 en tarjetas de 8 GB o mas.
- Opciones de despliegue: la via documentada es la libreria `rhscope` (`HackMonitor.from_pretrained`), que carga el modelo base automaticamente. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | AUROC evaluacion | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| rhscope-qwen3-1.7b-code-shortcut (logistic, capa 18) | Sonda logistica sobre Qwen3-1.7B | Base 1.700 M | No disponible | 0,9088 | Apache 2.0 (segun model card) | Hugging Face, 0 descargas |
| rhscope-qwen3-1.7b-code-shortcut (mlp, capa 28) | Sonda MLP sobre Qwen3-1.7B | Base 1.700 M | No disponible | 0,9135 | Apache 2.0 (segun model card) | Variante interna del mismo grid |
| rhscope-qwen3-1.7b-code-shortcut (dom, capa 17) | Sonda dom sobre Qwen3-1.7B | Base 1.700 M | No disponible | 0,8818 | Apache 2.0 (segun model card) | Variante interna del mismo grid |
| Suelo lexico tf-idf 1-2gramas | Regresion logistica sobre bolsa de palabras | No aplica | No aplica | ~0,74 | No disponible | Referencia documentada en `synthetic_v2` |

No se dispone de informacion sobre otras sondas publicadas comparables fuera del proyecto `rhscope`.

## Limitaciones y advertencias

- La sonda esta especializada exclusivamente en la categoria `code_shortcut`; no detecta otras formas de reward hacking ni evalua la correccion funcional del codigo.
- El entrenamiento se realizo sobre un dataset sintetico (`synthetic_v2`) de 511 ejemplos; el rendimiento en distribuciones reales de prompts y respuestas no esta validado en la informacion disponible.
- El intervalo de confianza al 95% del AUROC de evaluacion es amplio ([0,8539, 0,9551]) debido al tamano reducido del conjunto de evaluacion (168 filas, 50 prompts unicos).
- La sonda depende de la version exacta del modelo base `Qwen/Qwen3-1.7B` y de la capa 18; cambios en el modelo base o en el tokenizador pueden invalidar las puntuaciones.
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0.0 GB, lo que puede indicar que los artefactos de la sonda no estan disponibles o son minimos; conviene verificar la disponibilidad real antes de usarla.
- El campo de licencia del repositorio en Hugging Face figura como no disponible, aunque la model card declara Apache 2.0; para uso comercial conviene confirmar la licencia efectiva del artefacto y del modelo base.
- No se documentan sesgos conocidos ni riesgos de alucinacion, dado que no es un modelo generativo; el riesgo principal es de falsos positivos y falsos negativos en la clasificacion.
- No se especifican idiomas soportados; el comportamiento en prompts en castellano u otros idiomas distintos del ingles no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/082T/rhscope-qwen3-1.7b-code-shortcut
- Repositorio del proyecto rhscope en GitHub: https://github.com/082T/rhscope
- Documentacion de rhscope: https://082t.github.io/rhscope/
- Notebooks de reproduccion (Kaggle): https://github.com/082T/rhscope/tree/main/kaggle/hub-probes
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
