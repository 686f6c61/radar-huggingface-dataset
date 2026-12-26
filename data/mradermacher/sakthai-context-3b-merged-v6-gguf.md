# mradermacher/sakthai-context-3b-merged-v6-GGUF

## Resumen

sakthai-context-3b-merged-v6-GGUF es la version cuantizada en formato GGUF del modelo Nanthasit/sakthai-context-3b-merged-v6, un modelo de 3.000 millones de parametros derivado de la familia Qwen2.5. La conversión la realiza mradermacher, un autor habitual en el ecosistema de cuantizaciones GGUF para llama.cpp, y pone a disposición del usuario final un amplio abanico de niveles de compresión que van desde f16 (6,3 GB) hasta Q2_K (1,4 GB).

El modelo base se ha obtenido mediante fusión (merge) de adaptadores QLoRA sobre una base Qwen2.5-3B, entrenados con el dataset Nanthasit/sakthai-cycle-suite-v1. Está orientado a tool calling, function calling y flujos de agentes, según las etiquetas de la model card, y está pensado para conversaciones en inglés. Es relevante porque permite desplegar un modelo de 3B con capacidades de agente en hardware de consumo gracias a las cuantizaciones estáticas publicadas.

La versión GGUF incluye 12 ficheros de cuantización (Q2_K a f16) más el resultado del merge, cubriendo desde escenarios de VRAM muy limitada hasta máxima fidelidad. La licencia heredada es qwen-research, con implicaciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5, segun etiqueta qwen2.5); detalles internos no disponibles |
| Parametros totales | ~3.000 millones (inferido del nombre 3b; cifra exacta no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-research (licencia "other" con enlace a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | GGUF (cuantizaciones estaticas), ademas de los pesos safetensors del modelo base Nanthasit/sakthai-context-3b-merged-v6 |
| Libreria | transformers (modelo base) / llama.cpp (GGUF) |
| Tamano del repo | 27,9 GB |
| Descargas | 1.682 |
| Likes | 0 |
| Fecha de creacion | 2026-12-23 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con qwen2.5, lo que indica que parte de la arquitectura Qwen2.5 (transformer con atencion de tipo RoPE). El modelo base es Nanthasit/sakthai-context-3b-merged-v6, construido mediante fusión de adaptadores QLoRA entrenados con el dataset Nanthasit/sakthai-cycle-suite-v1. Los detalles de composicion del dataset, numero de tokens, hiperparametros o si hubo etapas de RLHF o DPO no estan disponibles en la informacion proporcionada.

La cuantizacion la realiza mradermacher aplicando cuantizaciones estaticas (sin imatrix/weighted, segun indica la propia model card: "weighted/imatrix quants seem not to be available"). Se han generado 12 variantes, desde Q2_K hasta f16, con conversiones a GGUF mediante herramientas del ecosistema llama.cpp. La model card menciona que la cuantizacion ha usado "quantize_version: 2" y "output_tensor_quantised: 1", indicadores internos de su pipeline.

## Capacidades

- Generacion de texto conversacional en ingles (conversational).
- Tool calling y function calling, segun las etiquetas del modelo.
- Soporte para flujos de agentes (etiqueta "agent").
- Capacidad de razonamiento multi-paso orientada a tareas de agente.
- No se declaran capacidades de vision, audio, math o code especificas en la informacion proporcionada; deben considerarse no verificadas.
- Compatible con endpoints (tag "endpoints_compatible").
- No se ha publicado informacion sobre modo thinking o etiquetas think.

## Casos de uso

- Asistente de agente con tool calling en local: el modelo puede emitir llamadas a funciones en JSON y encadenar pasos como consultar una API y formular la respuesta final, gracias a su entrenamiento especifico de function calling.
- Automatizacion de tareas de desarrollo: integrar el GGUF en herramientas tipo Continue, Aider o extensiones de VS Code que requieran un LLM local con soporte de function calling, aprovechando las cuantizaciones Q4_K_M (2,0 GB) o Q5_K_M (2,3 GB) para portatiles con GPU de 6-8 GB.
- Prototipado de agentes en entornos sin conexion: usar Q4_K_S o Q4_K_M en llama.cpp para iterar sobre prompts y flujos de agente en maquinas sin acceso a APIs externas.
- Servicio de proposito especifico en un endpoint: desplegar la version Q4_K_M con llama.cpp server o una variante compatible de Ollama para ofrecer un asistente de agente con latencia baja en un servidor modesto.
- Educacion e investigacion: emplear el modelo como ejemplo practico de merge de adaptadores QLoRA y evaluacion de cuantizaciones GGUF, comparando calidad entre Q2_K, Q4_K_M y Q8_0.
- Clasificacion y extraccion estructurada en pipelines: utilizar el modo conversacional con formato forzado para extraer campos de texto en ingles sin enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (aproximada a partir del tamano de los ficheros GGUF; la informacion del recuento de parametros es "sin verificar", estas cifras son orientativas):
  - Q2_K: ~1,4 GB de pesos, ~2 GB de VRAM efectiva.
  - Q3_K_S / Q3_K_M / Q3_K_L: ~1,6-1,8 GB de pesos, ~2,5 GB de VRAM efectiva.
  - IQ4_XS / Q4_K_S / Q4_K_M: ~1,9-2,0 GB de pesos, ~3 GB de VRAM efectiva.
  - Q5_K_S / Q5_K_M: ~2,3 GB de pesos, ~3,5 GB de VRAM efectiva.
  - Q6_K: ~2,6 GB de pesos, ~4 GB de VRAM efectiva.
  - Q8_0: ~3,4 GB de pesos, ~4,5-5 GB de VRAM efectiva.
  - f16: ~6,3 GB de pesos, ~7-8 GB de VRAM efectiva.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4070, RTX 4090). En entornos de servidor, sobran A100, H100, L40S; tambien es viable en CPU en las cuantizaciones Q4.
- Si cabe en GPU consumer: si, todas las cuantizaciones por debajo de f16 caben incluso en GPUs de 4 GB con ventana de contexto reducida.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF con un Modelfile), LM Studio, kobold.cpp y, en general, cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con vLLM/TGI segun soporte del modelo.
- Latencia y throughput: no disponibles (no se han publicado mediciones especificas para este modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF | Notas |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v6-GGUF (este) | ~3B | no disponible | qwen-research | Si (12 cuantizaciones) | Orientado a tool calling y agentes |
| Qwen2.5-3B-Instruct (GGUF) | ~3B | no disponible en la informacion proporcionada | qwen-research | Si | Base oficial de la familia; sin fine-tuning de agentes |
| Llama 3.2 3B Instruct | ~3B | no disponible en la informacion proporcionada | Llama 3.2 Community License | Si | Alternativa generalista; familia distinta |
| Phi-3 Mini 3,8B Instruct | ~3,8B | no disponible en la informacion proporcionada | MIT | Si | Mayor tamano, licencia mas permisiva |

Los datos de contexto de los modelos comparables no se han facilitado en la informacion disponible y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia qwen-research: heredada de Qwen2.5-3B-Instruct; no es una licencia permisiva y restringe el uso comercial en muchos casos. Revisar los terminos exactos del enlace de licencia antes de usarlo en produccion.
- Solo ingles: la model card declara unicamente el idioma en. El rendimiento en castellano no esta verificado.
- Modelo fusionado por terceros: el autor del GGUF (mradermacher) solo cuantiza; el merge lo hace Nanthasit. La calidad del fine-tuning no ha sido auditada en la informacion disponible.
- Sin benchmarks publicados: no hay MMLU, HumanEval ni resultados comparativos que permitan estimar su rendimiento frente a Qwen2.5-3B-Instruct u otros 3B.
- Recuento de parametros sin verificar: la informacion de la ficha advierte de que el conteo no esta confirmado; las estimaciones de VRAM derivadas son orientativas.
- Sin cuantizaciones imatrix/weighted: las cuantizaciones ofrecidas son estaticas, lo que puede implicar una perdida de calidad algo mayor especialmente en Q2_K y Q3_K_*.
- Riesgo de alucinacion: como cualquier LLM de 3B, previsiblemente presentara alucinaciones y errores en tareas de razonamiento complejo; no hay evaluacion publicada.
- Repo de 27,9 GB por tener todas las cuantizaciones: descargar solo el fichero GGUF necesario para evitar consumos innecesarios de disco y red.
- Sin informacion sobre longitud de contexto: no planificar despliegues que dependan de un contexto largo sin verificar previamente la configuracion del modelo base.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/sakthai-context-3b-merged-v6-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Licencia Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Vista general de cuantizaciones del autor: https://hf.tst.eu/model#sakthai-context-3b-merged-v6-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
