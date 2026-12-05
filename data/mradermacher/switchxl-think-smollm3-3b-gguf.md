# mradermacher/SwitchXL-Think-SmolLM3-3B-GGUF

## Resumen

SwitchXL-Think-SmolLM3-3B es un modelo de lenguaje de 3.075.098.624 parametros (aproximadamente 3,08 mil millones) desarrollado por el Barcelona Supercomputing Center (BSC-LT) y publicado bajo licencia Apache 2.0. Esta ficha corresponde concretamente a la version cuantizada en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo parte de SmolLM3-3B y ha sido ajustado con supervision (SFT) sobre el dataset toroe/ReasonXL-SFT para potenciar el razonamiento explicito con cadena de pensamiento.

La caracteristica diferencial del modelo es su capacidad de "razonamiento conmutable de idioma" (switchable-reasoning-language): el modelo puede alternar entre generar el razonamiento interno y la respuesta final en idiomas distintos, algo relevante para aplicaciones multilingues donde se quiere pensar en un idioma y responder en otro. Incorpora ademas etiquetas think para delimitar el bloque de razonamiento, lo que facilita su integracion en pipelines que separan el proceso interno de la respuesta visible.

Esta version GGUF es relevante ahora porque reduce el peso del modelo desde los aproximadamente 6,3 GB en f16 hasta 1,4 GB en Q2_K, permitiendo desplegarlo en GPUs de consumo modestas, portatiles o incluso CPU, manteniendo las capacidades de razonamiento del modelo original. El repositorio ocupa 27,8 GB en total porque incluye todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM3-3B); detalles de atencion no disponibles |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (declarado); capacidades multilingues por el ajuste switchable-reasoning-language |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es BSC-LT/SwitchXL-Think-SmolLM3-3B, construido sobre la arquitectura SmolLM3 de 3B parametros, un transformer decoder-only. El ajuste se realizo mediante SFT (supervised fine-tuning) sobre el dataset toroe/ReasonXL-SFT, orientado a ensenar al modelo a producir cadenas de razonamiento explicitas delimitadas por etiquetas think y a conmutar el idioma del razonamiento respecto al de la respuesta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal declarada es el "switchable-reasoning-language": el modelo puede razonar en un idioma y responder en otro, lo que resulta util en escenarios de traduccion razonada, atencion multilingue o evaluacion de sesgos linguisticos. Esta version GGUF ha sido generada con quantize_version 2 y output_tensor_quantised 1, e incluye cuantizaciones estaticas (no se han publicado, por el momento, cuantizaciones ponderadas o con imatrix por parte del autor de la cuantizacion).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito con cadena de pensamiento delimitada por etiquetas think.
- Razonamiento conmutable de idioma: pensar en un idioma y responder en otro.
- Capacidades multilingues derivadas del ajuste (si bien la model card declara solo ingles como idioma).
- Ajuste fino supervisado orientado a tareas de razonamiento.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se ha documentado soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento multilingue asistido: el modelo puede generar el bloque de razonamiento en ingles y la respuesta final en el idioma del usuario, util para asistentes que necesitan explicar el proceso en un idioma puente y responder en otro.
- Despliegue en portatiles y equipos sin GPU dedicada: con la cuantizacion Q4_K_M (2,0 GB) puede ejecutarse en CPU mediante llama.cpp u Ollama, permitiendo prototipos de razonamiento local sin infraestructura en la nube.
- Educacion y tutoria: al exponer la cadena de pensamiento entre etiquetas think, el modelo sirve para generar explicaciones paso a paso de problemas matematicos o logicos, separando el razonamiento de la respuesta final.
- Evaluacion de sesgos linguisticos: la capacidad de conmutar el idioma del razonamiento permite estudiar si el modelo razona de forma distinta segun el idioma interno, util en investigacion sobre equidad multilingue.
- Generacion de contenido con trazabilidad: en pipelines donde se requiere auditar el razonamiento, el bloque think puede registrarse por separado de la respuesta mostrada al usuario.
- Prototipado rapido de asistentes conversacionales: con 3B parametros y cuantizacion Q5_K_M (2,3 GB) cabe en GPUs de 4-6 GB de VRAM, permitiendo iterar en local antes de escalar a modelos mayores.
- Traduccion razonada: el modelo puede razonar sobre matices de traduccion en un idioma y emitir la traduccion final en otro, aprovechando la conmutacion de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,4 GB; Q3_K_M ~1,7 GB; IQ4_XS ~1,8 GB; Q4_K_M ~2,0 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB. A estas cifras hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs consumer modernas con 4 GB o mas, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SwitchXL-Think-SmolLM3-3B (esta ficha) | 3,08B | No disponible | Apache 2.0 | GGUF | Razonamiento conmutable de idioma, etiquetas think |
| SmolLM3-3B (base) | ~3B | No disponible | Apache 2.0 | Safetensors | Modelo base sin el ajuste de razonamiento |
| No disponible | - | - | - | - | No se dispone de datos de benchmarks para comparar rendimiento |

No se dispone de informacion suficiente sobre benchmarks para establecer una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card declara unicamente ingles como idioma soportado, aunque las capacidades multilingues del ajuste sugieren un alcance mayor; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Riesgo de alucinacion inherente a modelos de 3B parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- No se han documentado sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El bloque de razonamiento con etiquetas think puede aumentar la latencia y el consumo de tokens; conviene monitorizar la longitud de las respuestas.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No se ha confirmado soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines que dependan de function calling.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de un modelo del BSC conviene revisar la model card del modelo base por si anade restricciones adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SwitchXL-Think-SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SwitchXL-Think-SmolLM3-3B-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/toroe/ReasonXL-SFT
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
