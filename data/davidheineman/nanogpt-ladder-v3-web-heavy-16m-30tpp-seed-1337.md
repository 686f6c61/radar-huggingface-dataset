# davidheineman/nanogpt-ladder-v3-web-heavy-16m-30tpp-seed-1337

## Resumen

NanoGPT 16M — Web heavy — 30 tokens per parameter es un modelo de lenguaje de pequeno tamano (16 millones de parametros) entrenado con el framework NanoGPT sobre una mezcla de datos predominantemente web, con un presupuesto de entrenamiento de 30 tokens por parametro. Lo publica el usuario davidheineman en Hugging Face dentro de una linea de trabajo etiquetada como "science-of-rl-data", orientada al estudio empirico de como la composicion de los datos de entrenamiento afecta al comportamiento de modelos pequenos y, por extension, a las decisiones de mezcla de datos en modelos mayores.

El modelo no es un producto de inferencia generalista, sino un artefacto de investigacion reproducible: se distribuye con los pesos finales en formato nativo de PyTorch (`model.pt`) y el codigo de arquitectura (`model.py`) en el mismo repositorio, de modo que cualquier investigador pueda reconstruir el modelo exacto y replicar los experimentos. Su interes actual radica en la trazabilidad del experimento (semilla 1337, mezcla "web-heavy", 30 tokens por parametro) y en su utilidad como punto de comparacion dentro de una familia de variantes con distintas mezclas y presupuestos de computo.

Con 16M de parametros y un repositorio de apenas 0,1 GB, es un modelo que se entrena y se ejecuta en hardware de consumo, lo que lo hace adecuado para docencia, ablaciones rapidas y validacion de hipotesis sobre datos antes de escalar a configuraciones mayores. La model card es minima y no documenta licencia, idiomas, contexto ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (implementacion NanoGPT) |
| Parametros totales | 16M (aproximadamente 16 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (mezcla de entrenamiento "web-heavy", idiomas no documentados) |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`); codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT implementado con NanoGPT, la base de referencia minimalista de Andrej Karpathy para entrenamiento de modelos de lenguaje. Con 16M de parametros, se situa en el rango de los modelos de juguete o de investigacion: suficiente para aprender estructura estadistica del lenguaje y para que las diferencias entre mezclas de datos se manifiesten en las metricas de validacion, pero muy por debajo del umbral en el que emergen capacidades de razonamiento o de codigo.

El entrenamiento sigue la convencion de presupuesto por parametro: 30 tokens por parametro, lo que equivale a aproximadamente 480 millones de tokens vistos durante el preentrenamiento. La mezcla de datos es "web-heavy", es decir, con un peso dominante de texto procedente de la web frente a otras fuentes (libros, codigo, articulos cientificos u otros dominios). La semilla 1337 en el nombre indica que forma parte de una familia de ejecuciones replicadas con distintas semillas para controlar la varianza entre entrenamientos. La model card no detalla la composicion exacta del dataset, el tokenizador, la longitud de secuencia ni si hubo fases posteriores de ajuste (SFT, RLHF o DPO); dado el contexto "science-of-rl-data" y la pipeline declarada de reinforcement learning, es plausible que el modelo se use como politica base o modelo de referencia en experimentos de RL sobre datos, pero no se documenta ningun ajuste de este tipo en los pesos publicados.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo: completado de frases, continuacion de parrafos y modelado de lenguaje a nivel de token.
- Modelado de lenguaje para evaluacion: util como modelo de referencia para medir perplejidad o perdida de validacion sobre distintos corpus y comparar mezclas de datos.
- Reproducibilidad experimental: pesos finales y codigo de arquitectura incluidos, lo que permite reconstruir el modelo de forma exacta.
- Entrenamiento desde cero asequible: sirve como punto de partida para ablaciones de mezcla de datos, tokenizadores y presupuestos de computo.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues verificadas.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Ablaciones de mezcla de datos: entrenar variantes con distintas proporciones de web, libros o codigo manteniendo fija la semilla y el presupuesto de 30 tokens por parametro, y comparar la perdida de validacion para aislar el efecto de la composicion del corpus. El modelo es adecuado porque su coste de entrenamiento es minimo y el codigo de arquitectura esta incluido.
- Docencia de entrenamiento de LLM: usar el repositorio como ejemplo completo y ejecutable de un pipeline de preentrenamiento (datos, tokenizador, bucle de entrenamiento, checkpoint) en un curso o taller, dado que cabe en una unica GPU de consumo.
- Modelo de referencia en experimentos de RL sobre datos: emplear los pesos como linea base frente a los cuales medir el efecto de politicas de seleccion o curacion de datos, coherente con la etiqueta "science-of-rl-data" del repositorio.
- Estimacion de presupuestos de computo: extrapolar curvas de escalado desde 16M de parametros y 30 tokens por parametro para planificar experimentos mayores con la misma mezcla.
- Pruebas de infraestructura y tooling: validar pipelines de carga de checkpoints PyTorch, registro de metricas y evaluacion automatica con un modelo que se carga y ejecuta en segundos.
- Generacion de texto de baja exigencia en entornos embebidos o sin GPU: completado de plantillas y texto sintetico donde no se requiere calidad alta y prima la latencia o el coste casi nulo.
- Analisis de sesgos a pequena escala: estudiar como una mezcla predominantemente web propaga determinados sesgos en un modelo controlado y con semilla fija, antes de replicar el analisis en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (16M de parametros a 4 bytes por parametro suponen unos 64 MB de pesos), mas el estado del optimizador y las activaciones durante el entrenamiento.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para entrenamiento e inferencia; una RTX 3060, RTX 4060 o superior cubre el caso con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna; tambien puede ejecutarse en CPU para inferencia.
- Opciones de despliegue: el formato nativo es PyTorch (`model.pt` con el codigo de `model.py`), por lo que la via directa es cargar el checkpoint con PyTorch. No se publican pesos en GGUF, por lo que llama.cpp u Ollama requeririan una conversion previa no documentada. No se documenta integracion con vLLM ni con TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la inferencia en GPU deberia ser del orden de milisegundos por secuencia corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NanoGPT 16M — Web heavy — 30 TPP (este modelo) | 16M | no disponible | no disponible | PyTorch nativo | Mezcla web-heavy, semilla 1337, artefacto de investigacion |
| Otras variantes de la familia "ladder" del mismo autor | no disponible | no disponible | no disponible | PyTorch nativo | Mismo marco experimental con distintas mezclas y presupuestos; no se detallan en la informacion disponible |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | MIT (pesos publicados) | PyTorch, safetensors, GGUF (comunidad) | Referencia historica de modelo pequeno con ecosistema amplio de despliegue |
| Modelos tipo TinyLlama o similares de ~1B | ~1.100M | 2048 tokens o mas | Apache 2.0 en la mayoria de variantes | safetensors, GGUF | Un orden de magnitud mayor; no comparables en coste ni en calidad esperada |

La comparacion directa con modelos de proposito general no es del todo significativa: este modelo pertenece a la categoria de artefactos de investigacion reproducibles, no a la de asistentes desplegables. Frente a GPT-2 small, la diferencia de parametros (16M frente a 124M) y de ecosistema de despliegue es sustancial.

## Limitaciones y advertencias

- La model card no especifica licencia; no debe asumirse uso comercial permitido sin consultar al autor.
- No se documentan los idiomas de entrenamiento ni la composicion exacta del corpus "web-heavy"; el comportamiento multilingue es incierto.
- No se documenta la longitud de contexto soportada, lo que impide planificar tareas de contexto largo.
- Con 16M de parametros, la calidad de generacion sera baja: errores gramaticales, incoherencias y repeticiones son esperables, y las capacidades de razonamiento, codigo y matematicas son practicamente inexistentes.
- Riesgo alto de alucinacion y de reproducir sesgos presentes en el texto web, especialmente en un modelo con tan pocos parametros y sin ajuste posterior documentado.
- No apto para produccion en tareas de cara al usuario sin una evaluacion exhaustiva previa.
- El repositorio no incluye pesos en formatos de despliegue estandar (GGUF, safetensors), lo que anade trabajo de conversion para integrarlo en herramientas de inferencia habituales.
- La fecha de creacion registrada (2026-11-11) y la de actualizacion (2026-12-11) deben tomarse como metadatos del repositorio; no se dispone de informacion adicional sobre el cronograma del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-web-heavy-16m-30tpp-seed-1337
- NanoGPT (repositorio original de Andrej Karpathy): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
