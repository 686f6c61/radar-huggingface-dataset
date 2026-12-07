# mradermacher/Qwen3-14B-Antic-i1-GGUF

## Resumen

Qwen3-14B-Antic-i1-GGUF es la versión cuantizada con GGUF del modelo Rumiii/Qwen3-14B-Antic, un ajuste fino de Qwen3-14B orientado a tareas de agente, uso de herramientas, planificación multietapa y automatización de tareas con salida JSON. El modelo original parte de la familia Qwen3 de Alibaba, una arquitectura transformer densa de 14.768.307.200 parámetros, y ha sido especializado mediante entrenamiento sobre el dataset Qapdex/agentic-foresight-actions-2k. Esta ficha describe la variante cuantizada publicada por mradermacher, un conocido cuantizador de la comunidad que genera versiones GGUF con calibración imatrix.

El interés de esta publicación radica en que permite ejecutar un modelo de 14B especializado en agentes en hardware de consumo mediante llama.cpp y derivados, con un abanico amplio de cuantizaciones que van desde IQ1_S (3,7 GB) hasta Q6_K (12,2 GB). La licencia Apache 2.0 del modelo base facilita su uso comercial, y la orientación explícita a tool calling y JSON lo hace atractivo para pipelines de automatización.

No obstante, la información publicada es limitada: la model card del cuantizador no incluye detalles sobre arquitectura interna, contexto, datos de entrenamiento ni benchmarks. Todo lo que se indica a continuación se limita a lo verificable en los metadatos y en la model card, marcando como "no disponible" aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B; detalles internos no disponibles) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (calibradas con imatrix) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Rumiii/Qwen3-14B-Antic, un ajuste fino de Qwen3-14B. Qwen3 es la familia de modelos densos de Alibaba presentada en 2025, con arquitectura transformer decoder-only y soporte de modo de razonamiento mediante etiquetas think. El ajuste Antic se ha entrenado sobre el dataset Qapdex/agentic-foresight-actions-2k, orientado a acciones de agente con previsión, lo que sugiere un énfasis en planificación multietapa, uso de herramientas y generación de JSON estructurado. Los metadatos indican que se empleó Unsloth en el proceso de ajuste, aunque no se detallan hiperparámetros, número de tokens de entrenamiento ni si hubo RLHF o DPO.

La variante publicada por mradermacher es una cuantización GGUF con calibración imatrix (i1), generada a partir del modelo en precisión completa. Se ofrecen cuantizaciones estáticas adicionales en un repositorio separado (Qwen3-14B-Antic-GGUF). El proceso imatrix mejora la calidad de las cuantizaciones de baja precisión respecto a las estáticas, especialmente en los rangos IQ2 e IQ3. No se documentan innovaciones arquitectónicas propias del ajuste; se heredan las del Qwen3 original.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3-14B.
- Modo de razonamiento con etiquetas think (heredado de Qwen3; no confirmado explícitamente en la model card del ajuste).
- Tool calling y function calling, según los tags del repositorio.
- Planificación multietapa (multi-step planning) y automatización de tareas (task automation).
- Generación de salida JSON estructurada, útil para integraciones con APIs y agentes.
- Capacidades de agente: el dataset de entrenamiento (agentic-foresight-actions-2k) apunta a acciones con previsión.
- Idiomas: la model card declara únicamente inglés; no se confirman otras lenguas aunque Qwen3 base sea multilingüe.
- No se documentan capacidades de visión ni audio en esta variante.

## Casos de uso

- Automatización de flujos con agentes: el modelo puede orquestar llamadas a herramientas y devolver JSON estructurado, lo que permite integrarlo en frameworks de agentes (LangChain, LlamaIndex) para ejecutar tareas multietapa con validación de esquema.
- Generación de acciones con previsión: gracias al dataset agentic-foresight-actions-2k, es adecuado para asistentes que deben anticipar consecuencias de acciones antes de ejecutarlas, por ejemplo en planificación de tareas de soporte.
- Backend de function calling en aplicaciones: al soportar tool calling, puede actuar como motor de decisión que selecciona funciones y construye argumentos en formato JSON para APIs REST.
- Asistentes de código en local: con cuantizaciones Q4_K_M (9,1 GB) puede ejecutarse en GPUs de consumo y asistir en tareas de generación y refactorización, aunque sin benchmarks publicados que confirmen su rendimiento en HumanEval.
- Prototipado de agentes en estaciones de trabajo: las cuantizaciones IQ3_S (6,8 GB) o Q4_K_S (8,7 GB) permiten probar pipelines de agente en una RTX 4090 o incluso en CPU con llama.cpp antes de escalar a producción.
- Extracción de datos estructurados: su orientación a JSON lo hace útil para convertir texto libre en registros validables por esquema, por ejemplo en procesos ETL o en ingesta de documentos.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2_M (5,4 GB) e IQ3_M (7,0 GB) permiten servir el modelo en GPUs de 8-12 GB de VRAM con pérdida de calidad controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye métricas de MMLU, HumanEval, GSM8K ni de tareas de agente, y tampoco se aportan comparaciones con el modelo base en precisión completa.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, incluyendo overhead de contexto):
  - IQ1_S (3,7 GB): ~4-5 GB de VRAM.
  - IQ2_M (5,4 GB): ~6-7 GB de VRAM.
  - IQ3_S (6,8 GB): ~8 GB de VRAM.
  - Q4_K_M (9,1 GB): ~10-11 GB de VRAM.
  - Q5_K_M (10,6 GB): ~12 GB de VRAM.
  - Q6_K (12,2 GB): ~13-14 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M o Q6_K con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M; RTX 4060 Ti 16 GB o RTX 3060 12 GB para IQ3_S o Q4_K_S; A100/H100 para despliegues concurrentes con vLLM (aunque vLLM requiere pesos safetensors, no GGUF).
- Cabe en GPU de consumo: sí, desde IQ1_S hasta Q6_K en tarjetas de 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui. Para vLLM o TGI sería necesario usar el modelo base en safetensors (Rumiii/Qwen3-14B-Antic).
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto. Como referencia cualitativa, las cuantizaciones Q4_0 y Q4_K_M se marcan como "fast" en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-14B-Antic (i1-GGUF) | 14,77 B | no disponible | Agentes, tool use, JSON | Apache 2.0 | GGUF |
| Qwen3-14B (base) | 14,77 B | no disponible en esta ficha | Uso general, razonamiento | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-14B-Instruct | 14,7 B | 32.768 tokens (referencia de la familia Qwen2.5) | Instrucciones generales | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 8B Instruct | 8,03 B | 131.072 tokens | Instrucciones generales | Llama 3.1 Community License | safetensors, GGUF |

La comparación con Qwen3-14B base es la más directa: Antic añade especialización en agentes y JSON a costa de posibles regresiones en tareas generales no evaluadas. Frente a Qwen2.5-14B-Instruct, el modelo herede la generación Qwen3 con modo de razonamiento, pero no hay benchmarks que cuantifiquen la diferencia. Llama 3.1 8B es una alternativa de menor tamaño con contexto mayor declarado, aunque con licencia más restrictiva.

## Limitaciones y advertencias

- No se han publicado benchmarks: no es posible verificar empíricamente la calidad del ajuste ni compararla con el modelo base.
- La model card declara únicamente inglés; el rendimiento en castellano no está garantizado pese a que Qwen3 base sea multilingüe.
- El ajuste sobre un dataset específico de agentes (agentic-foresight-actions-2k) puede provocar regresiones en tareas generales de conversación o conocimiento, no evaluadas.
- Riesgo de alucinación inherente a los modelos de 14B, especialmente en tool calling con esquemas complejos; se recomienda validación de JSON en producción.
- Las cuantizaciones IQ1 e IQ2 conllevan pérdida de calidad notable; la propia model card advierte "for the desperate" en IQ1_S y "very low quality" en Q2_K_S.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3 y del ajuste Rumiii/Qwen3-14B-Antic por si añaden condiciones.
- No se documenta la longitud de contexto soportada en esta variante; para aplicaciones con contexto largo debe verificarse en el modelo base.
- El repositorio ocupa 170,7 GB por incluir todas las cuantizaciones; la descarga debe hacerse archivo por archivo.

## Enlaces

- Repositorio Hugging Face (cuantización i1): https://huggingface.co/mradermacher/Qwen3-14B-Antic-i1-GGUF
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3-14B-Antic-GGUF
- Modelo base del ajuste: https://huggingface.co/Rumiii/Qwen3-14B-Antic
- Página de descargas del cuantizador: https://hf.tst.eu/model#Qwen3-14B-Antic-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Qapdex/agentic-foresight-actions-2k
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
