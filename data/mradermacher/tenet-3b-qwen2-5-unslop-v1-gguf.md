# mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-GGUF

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1-GGUF es la distribucion en formato GGUF del modelo Tenet-3B-Qwen2.5-Unslop-v1, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un ajuste fino de 3.085.938.688 parametros (aproximadamente 3,09 mil millones) construido sobre la base de Qwen2.5, orientado a tareas agenticas, uso de herramientas (tool use) y generacion de codigo. La nomenclatura del modelo sugiere un entrenamiento con GRPO (Group Relative Policy Optimization) y un proceso denominado "unslop" destinado a reducir respuestas genericas o de baja calidad.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y esta disponible en una amplia gama de cuantizaciones GGUF (desde Q2_K hasta f16), lo que facilita su despliegue en hardware de consumo. Los tags de la model card mencionan soporte para vLLM, OpenRouter, fp8, tool-use y agentic, lo que indica que el autor lo ha disenado para integraciones en produccion con inferencia optimizada.

La relevancia de esta ficha radica en que el modelo combina un tamano compacto (3B) con capacidades orientadas a agentes y codigo, un nicho donde los modelos pequenos suelen quedarse cortos. Sin embargo, la informacion publica disponible es limitada: no se detallan resultados de benchmarks, composicion exacta del dataset ni especificaciones de contexto, por lo que varios apartados de esta ficha indican "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5), no se detalla variante especifica |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; tambien disponibles cuantizaciones con imatrix en el repo i1-GGUF |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen2.5 de 3B parametros, por lo que hereda la arquitectura transformer decoder-only de esa familia. La model card del repo cuantizado no detalla la configuracion exacta (numero de capas, dimensiones ocultas, cabezas de atencion), pero el recuento de parametros de safetensors confirma 3.085.938.688 parametros totales. Los tags indican el uso de GRPO como algoritmo de optimizacion por refuerzo, lo que sugiere un entrenamiento posterior al preentrenamiento y al ajuste supervisado, orientado a mejorar el razonamiento y el cumplimiento de instrucciones en tareas agenticas.

Los datasets referenciados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El nombre de este ultimo sugiere un conjunto de datos orientado a tareas de SQL con RLVR (Reinforcement Learning with Verifiable Rewards), lo que apunta a un entrenamiento con recompensas verificables en dominios de codigo y consultas. El termino "unslop" hace referencia a un proceso de limpieza de respuestas genericas, aunque no se detalla la metodologia exacta. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento agentico y multi-step reasoning, segun los tags "agentic" y "grpo".
- Uso de herramientas y function calling (tag "tool-use").
- Generacion de codigo (tag "coding"), con posible enfasis en SQL segun el dataset Tenet-Incident-SQL-RLVR.
- Integracion con vLLM y OpenRouter (tags "vllm" y "openrouter").
- Soporte de cuantizacion fp8 (tag "fp8"), orientado a despliegue eficiente.
- Capacidad conversacional multi-turno (tag "conversational").
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede emplearse como motor de razonamiento en pipelines agenticos que requieran tool calling, gracias a su entrenamiento con GRPO y su soporte de function calling.
- Generacion y revision de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere especializacion en consultas SQL, por lo que encaja en asistentes de bases de datos, generacion de queries y deteccion de errores en consultas.
- Asistente de codigo en IDE: con 3B parametros y cuantizaciones Q4_K_M (2,0 GB), puede ejecutarse localmente en estaciones de desarrollo para autocompletado y explicacion de codigo.
- Atencion al cliente multilingue: soporta ingles, chino y ruso, lo que permite desplegar un chatbot en esos idiomas con contexto conversacional multi-turno.
- Prototipado rapido de agentes en local: al caber en GPU de consumo y estar disponible en GGUF, sirve para iterar sobre disenos de agentes antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (1,4 GB) y Q3_K_S (1,6 GB) permiten ejecucion en CPU o GPU de gama baja para tareas de clasificacion, extraccion o generacion breve.
- Integracion via OpenRouter o vLLM: el modelo esta etiquetado para estos entornos, lo que facilita su uso como endpoint en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,4 GB; Q3_K_S ~1,6 GB; Q4_K_M ~2,0 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB (pesos; anadir overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar cuantizaciones Q4 o Q5; para f16 se recomienda 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070). Para despliegue en servidor, A100 o H100 no son necesarias dado el tamano, pero permiten mayor throughput con vLLM.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 4-8 GB de VRAM, especialmente con cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (soporte indicado por tag), TGI no confirmado, OpenRouter como servicio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1 | 3,09 B | no disponible | Apache 2.0 | GGUF, safetensors | Enfoque agentico y SQL, GRPO |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base de referencia, instruct general |
| Llama-3.2-3B-Instruct | 3,21 B | 131.072 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Contexto largo, licencia con restricciones |
| Phi-3.5-mini-instruct | 3,82 B | 131.072 tokens (segun documentacion publica de Microsoft) | MIT | safetensors, GGUF | Enfoque en razonamiento y codigo |

Nota: los datos de contexto de los modelos comparables provienen de documentacion publica de sus respectivos autores; los de Tenet no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks que permitan validar el rendimiento real frente a la base Qwen2.5-3B.
- La informacion sobre sesgos conocidos no esta disponible; al derivar de Qwen2.5, hereda los sesgos de los datos de preentrenamiento de esa familia.
- Riesgo de alucinacion inherente a modelos de 3B parametros, especialmente en tareas de razonamiento complejo o contextos largos.
- La longitud de contexto no esta documentada, lo que impide garantizar el comportamiento en conversaciones o documentos extensos.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no esta verificado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen2.5 y de los datasets utilizados para confirmar compatibilidad en produccion.
- El proceso "unslop" y el entrenamiento con GRPO no estan documentados en detalle, lo que dificulta evaluar la robustez del ajuste.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Tenet-3B-Qwen2.5-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
