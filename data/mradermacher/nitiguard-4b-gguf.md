# mradermacher/NitiGuard-4B-GGUF

## Resumen

NitiGuard-4B-GGUF es la version cuantizada en formato GGUF del modelo NitiGuard-4B, desarrollado originalmente por el usuario akhilvarsh y empaquetado por mradermacher. Se trata de un modelo especializado en seguridad y guardrails, disenado para detectar prompt injection, filtrar contenido y verificar cumplimiento normativo (regulatory compliance) en aplicaciones de IA generativa. Su nombre y conjunto de datos asociado (NitiCorpus) sugieren un enfoque en politicas y normativas, probablemente orientado a despliegues que requieren moderacion automatizada.

El modelo cuenta con aproximadamente 4.200 millones de parametros (4.205.751.296 segun los metadatos del Hub) y soporta 50 idiomas, lo que lo convierte en una opcion interesante para sistemas de moderacion multilingues. Ha sido entrenado mediante SFT y DPO segun las etiquetas de la model card, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia actual de este modelo radica en la creciente necesidad de capas de proteccion dedicadas en pipelines de IA: clasificadores de prompt injection, filtros de contenido y verificadores de cumplimiento que se ejecutan de forma independiente al modelo generativo principal. Al estar disponible en multiples cuantizaciones GGUF (desde Q2_K de 2,1 GB hasta f16 de 8,5 GB), puede desplegarse en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo transformer, base akhilvarsh/NitiGuard-4B) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | 50 idiomas: am, ar, bg, bn, ca, cs, da, de, el, en, es, fa, fi, fil, fr, gu, ha, hi, hr, hu, id, it, ja, kn, ko, ml, mr, ms, my, nl, no, pa, pl, pt, ro, ru, si, sk, sl, sv, sw, ta, te, th, tr, uk, ur, vi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base original en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base akhilvarsh/NitiGuard-4B. Las etiquetas de la model card indican que fue entrenado con SFT (supervised fine-tuning) y DPO (direct preference optimization), tecnicas habituales para alinear modelos en tareas de clasificacion y moderacion. El conjunto de datos utilizado es akhilvarsh/NitiCorpus, cuyo contenido no se describe en la informacion proporcionada.

El proceso de cuantizacion realizado por mradermacher es estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se ofrecen cuantizaciones ponderadas con imatrix en el momento de la publicacion, segun indica el propio autor de la cuantizacion. El modelo esta etiquetado como compatible con vLLM y con endpoints de inferencia, lo que sugiere que el modelo base expone una interfaz conversacional estandar.

## Capacidades

- Deteccion de prompt injection y ataques de manipulacion de instrucciones.
- Clasificacion y filtrado de contenido como guardrail en pipelines de IA generativa.
- Verificacion de cumplimiento normativo (regulatory compliance) segun las etiquetas del modelo.
- Soporte multilingue en 50 idiomas, incluyendo espanol, ingles, frances, aleman, arabe, hindi, chino, japones y muchos otros.
- Formato conversacional (etiqueta conversational en el Hub).
- Compatibilidad con tooling de inferencia estandar: transformers, llama.cpp (via GGUF), vLLM y endpoints compatibles.
- No se documentan capacidades de vision, audio, generacion de codigo ni razonamiento multi-paso mas alla de lo implicito en un modelo de 4B.

## Casos de uso

- Moderacion de entrada en chatbots: el modelo puede actuar como primera capa que inspecciona el prompt del usuario antes de pasarlo al LLM principal, detectando intentos de prompt injection o jailbreak. Su tamano de 4B y las cuantizaciones Q4 permiten ejecutarlo en la misma GPU o incluso en CPU junto al modelo generativo.
- Filtrado de salidas en produccion: como guardrail de salida, clasifica las respuestas generadas para bloquear contenido no permitido o que incumpla politicas internas, usando la etiqueta de regulatory-compliance del modelo.
- Cumplimiento normativo multilingue: en organizaciones que operan en varios paises, el soporte de 50 idiomas permite usar un unico modelo para verificar que las interacciones cumplen con normativas locales (por ejemplo, proteccion de datos o comunicaciones reguladas).
- Proteccion de agentes autonomos: antes de que un agente ejecute una herramienta o accion, NitiGuard puede validar que la instruccion recibida no ha sido manipulada por un tercero, reduciendo el riesgo de tool injection.
- Sistemas de atencion al cliente: como capa de seguridad en el backend de un asistente virtual, filtrando mensajes abusivos o intentos de extraccion de informacion sensible antes de que lleguen al modelo conversacional.
- Auditoria y registro: integrado en pipelines de logging, el modelo puede etiquetar conversaciones historicas para revision de cumplimiento y deteccion de incidentes de seguridad, aprovechando su bajo coste de inferencia en cuantizacion Q4_K_M (2,8 GB).
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones Q2_K (2,1 GB) y Q3_K_S (2,2 GB), puede ejecutarse en portatiles o servidores sin GPU dedicada mediante llama.cpp, sirviendo como filtro rapido en aplicaciones de escritorio o edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,1 GB, Q3_K_S ~2,2 GB, Q4_K_M ~2,8 GB, Q5_K_M ~3,2 GB, Q6_K ~3,6 GB, Q8_0 ~4,6 GB, f16 ~8,5 GB (mas overhead de contexto KV).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes. En f16 se recomienda una GPU con 12 GB o mas (RTX 3060 12GB, RTX 4070, etc.).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas usando cuantizaciones Q4 o inferiores; incluso en CPU via llama.cpp con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (importando el GGUF), vLLM (etiqueta vllm en el Hub), transformers con el modelo base, y endpoints compatibles (endpoints_compatible en los tags).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de NitiGuard-4B ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, los modelos de guardrail de tamano similar (4B) suelen compararse con clasificadores de seguridad dedicados y con modelos generalistas de 3-8B, pero no se incluyen aqui datos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| NitiGuard-4B-GGUF | ~4,2B | No disponible | Apache 2.0 | GGUF | No disponible |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible, pero al ser un modelo entrenado con SFT y DPO sobre un corpus propio (NitiCorpus), puede heredar sesgos del dataset no descritos.
- Riesgo de alucinacion: como modelo de 4B orientado a clasificacion, puede producir falsos positivos o falsos negativos en la deteccion de prompt injection; se recomienda validacion en produccion con conjuntos de prueba propios.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar su uso en conversaciones largas sin pruebas previas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base akhilvarsh/NitiGuard-4B debe verificarse por si tuviera condiciones adicionales no reflejadas en esta ficha.
- Caveat de produccion: las cuantizaciones Q2_K y Q3_K_S reducen la calidad; para tareas de seguridad donde la precision importa, se recomienda Q4_K_M o superior (Q6_K, Q8_0).
- No hay cuantizaciones ponderadas con imatrix disponibles en el momento de la publicacion, lo que puede afectar la calidad de las cuantizaciones de baja precision.
- El modelo no incluye datos de benchmarks publicos, por lo que su eficacia real frente a otros guardrails no esta verificada en la informacion disponible.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/NitiGuard-4B-GGUF
- Modelo base: https://huggingface.co/akhilvarsh/NitiGuard-4B
- Dataset NitiCorpus: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NitiGuard-4B-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
