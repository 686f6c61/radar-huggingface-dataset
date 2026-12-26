# FWKV/SoLMo-100M-Chat-PR

## Resumen

SoLMo-100M-Chat-PR es un modelo de lenguaje de aproximadamente 100 millones de parametros (99.617.792 segun los metadatos del Hub) desarrollado por FWKV / FlameF0X, presentado como una version pre-release de la variante conversacional de su modelo base SoLMo-100M-PR. El nombre corresponde a las siglas de "Smol Language Model" y, segun el autor, no guarda relacion con Olmo, Ai2, RWKV, BlinkDL ni otros proyectos. La model card advierte explicitamente de que la nomenclatura es fruto de su falta de habilidad para elegir nombres, y aclara que no existe vinculacion con terceros.

El modelo es bilingue (ingles y rumano), esta construido con la libreria `transformers` y requiere `trust_remote_code=True`, lo que indica que usa codigo de modelado personalizado (`custom_code`). Ha sido afinado a partir de FWKV/SoLMo-100M-PR mediante instrucciones conversacionales. Su relevancia actual es limitada pero practica para quienes trabajan en modelos pequenos experimentales: permite probar pipelines de generacion de texto y chat con un footprint minimo (repo de 0,4 GB) y licencia Apache 2.0.

Con todo, el propio autor reconoce que el modelo esta infraentrenado y que su capacidad de chat y de seguimiento de instrucciones es debil. Las metricas publicadas (ARC, HellaSwag, PIQA) se sitúan cerca de niveles aleatorios en varias tareas, por lo que debe tratarse como un experimento de investigacion y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codigo personalizado (`custom_code` en `transformers`); detalles internos no disponibles |
| Parametros totales | 99.617.792 (aproximadamente 100M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision completa) |
| Idiomas soportados | Ingles y rumano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de aproximadamente 100M de parametros con implementacion propia dentro de `transformers`, lo que obliga a declarar `trust_remote_code=True` al cargarlo. No se publican en la model card ni el numero de capas, ni cabezas de atencion, ni la dimension del hidden state, ni la longitud maxima de contexto, ni detalles sobre tecnicas de atencion (por ejemplo, si emplea RoPE, GQA o atencion lineal). Tampoco se indica si el modelo usa admiten etiquetas think o modes de razonamiento.

Respecto al entrenamiento, la informacion disponible es minima: se sabe que FWKV/SoLMo-100M-Chat-PR es un finetune conversacional de FWKV/SoLMo-100M-PR, y que fue creado el 23 de diciembre de 2026 con la revision interna "23122026". No se documentan volumen de tokens de preentrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT sobre datos de chat. El autor responsabiliza explicitamente al "undertraining" de la debilidad actual en el seguimiento de instrucciones.

## Capacidades

- Generacion de texto autoregresiva, con soporte de rol `system` opcional en el template de chat.
- Conversacion de varios turnos en un sentido basico, aunque el autor advierte de que el rendimiento de chat y de seguimiento de instrucciones es debil.
- Bilinguismo limitado a ingles y rumano.
- Compatible con la API `pipeline("text-generation", ...)` de `transformers`.
- No se documentan capacidades de tool calling, function calling, agentes, multi-step reasoning, vision, audio ni math especificas.
- No se documenta un modo de razonamiento explicito ni etiquetas think.
- Ejecutable en entornos con recursos limitados, incluida demo oficial en CPU y en ZeroGPU.

## Casos de uso

- Demostraciones docentes en el aula sobre como funciona un pipeline de `transformers`: por su tamano (0,4 GB en safetensors) y la API de pipeline, sirve para explicar chat, tokenizacion y generacion en un portatil.
- Experimentos de investigacion sobre modelos pequenos bilingues (ingles-rumano): util para comparar tecnicas de SFT con modelos de ~100M antes de escalar a modelos mayores.
- Prototipado rapido de interfaces de chat: mediante Gradio u Ollama (si se convierte a GGUF) permite validar UX y flujos de conversacion sin coste de inferencia, aunque las respuestas no son fiables.
- Evaluacion de pipelines de evaluacion (lm-evaluation-harness): el autor publica metricas en ARC, HellaSwag y PIQA, por lo que puede usarse como caso de prueba de la propia matica de evaluacion en modelos diminutos.
- Generacion de texto creativo en rumano/ingles como baseline para estudios de sesgos y calidad en modelos de 100M, sin que los resultados deban publicarse como produccion.
- Inferencia en CPU para entornos sin GPU con pocos recursos (servidores embebidos, demos reproducibles), aprovechando el repo de 0,4 GB y los Spaces oficiales con CPU.
- Pruebas de integracion de codigo personalizado (`trust_remote_code`) en equipos de MLOps: sirve como caso de estudio para evaluar procesos de carga segura de modelos no estandar en la libreria `transformers`.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes (evaluacion de 0-shot, filtro `none`, version 1):

| Tarea | Metrica | Valor | Error estandar |
|---|---|---|---|
| arc_challenge | acc | 0,1937 | ± 0,0115 |
| arc_challenge | acc_norm | 0,2287 | ± 0,0123 |
| arc_easy | acc | 0,3270 | ± 0,0096 |
| arc_easy | acc_norm | 0,3295 | ± 0,0096 |
| hellaswag | acc | 0,2648 | ± 0,0044 |
| hellaswag | acc_norm | 0,2580 | ± 0,0044 |
| piqa | acc | 0,5816 | ± 0,0115 |
| piqa | acc_norm | 0,5675 | ± 0,0116 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible. Los valores anteriores corresponden al modelo base heredado (o a la version pre-release en evaluacion); no se proporcionan tablas comparativas con otros modelos de tamano similar.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (≈100M de parametros, safetensors): aproximadamente 0,4-0,6 GB de memoria, mas el overhead de pesos intermedios y KV cache; el repo ocupa 0,4 GB.
- En cuantizacion a 8 bits o 4 bits, el modelo cabe con holgura en cualquier GPU consumer (por ejemplo, RTX 3060 de 6 GB, RTX 4060 de 8 GB, RTX 4090 de 24 GB) y tambien en CPUs modernas.
- GPU recomendadas: por su tamano es indiferente; en un A100/H100 se ejecutaria con latencia muy baja, aunque el cuello de botella real es la calidad del modelo y no el hardware.
- GPU consumer: si cabe, en practicamente todas las del mercado, y tambien en entornos sin GPU.
- Opciones de despliegue: `transformers` con `pipeline(..., trust_remote_code=True)` y Spaces de Hugging Face (ZeroGPU y CPU); no se documentan soportes oficiales de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible terminos de comparacion con modelos equivalentes de 100M y bilingues ingles-rumano. A modo de referencia cualitativa, sin datos verificados en el material proporcionado:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoLMo-100M-Chat-PR | 99,6M | no disponible | en, ro | Apache 2.0 | Hugging Face |
| Alternativas de ~100M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo infraentrenado segun admit en el propio autor: el seguimiento de instrucciones y la calidad de chat son debiles; no es apto para uso en produccion sin una evaluacion exhaustiva.
- Riesgo alto de alucinacion: los resultados en arc_challenge (0,19 acc) y hellaswag (0,26 acc_norm) estan cerca de niveles aleatorios, lo que indica escaso conocimiento de mundo.
- La model card no documenta sesgos, pero un modelo de 100M en dos idiomas habra visto muy poco contenido y puede reflejar sesgos de su dataset no controlado.
- Cobertura linguistica limitada a ingles y rumano; no hay soporte documentado para castellano.
- Longitud de contexto no disponible: cualquier uso con conversaciones largas debe validarse experimentalmente.
- Restricciones de codigo: requiere `trust_remote_code=True`, lo que implica ejecutar codigo no auditado del repositorio; advertencia relevante en entornos de MLOps seguros.
- Licencia Apache 2.0 permite uso comercial con atribucion, pero la falta de metadata sobre datos de entrenamiento impide verificar el origen de los corpus.
- La model card reitera que no existe relacion con Olmo (Ai2), RWKV ni BlinkDL, por si el nombre induce a confusion.
- Revision etiquetada como "Pre-Release": la API y los pesos pueden cambiar sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FWKV/SoLMo-100M-Chat-PR
- Modelo base: FWKV/SoLMo-100M-PR (referencia interna del modelo; no se proporciona URL directa en la informacion disponible)
- Demo en ZeroGPU: https://huggingface.co/spaces/FlameF0X/SoLMo-Chat
- Demo en CPU: https://huggingface.co/spaces/FlameF0X/SoLMo-Chat-cpu
- Repositorio autor (Space principal): https://huggingface.co/FlameF0X
- Paper: no disponible
