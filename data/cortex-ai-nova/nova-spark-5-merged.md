# cortex-ai-nova/NOVA-Spark-5-Merged

## Resumen

NOVA-Spark-5-Merged es un modelo de lenguaje de tipo decoder-only derivado de `openai/gpt-oss-20b`, publicado por el usuario `cortex-ai-nova` dentro de un ecosistema denominado NOVA UNIVERSE y atribuido a Alexander Semenov. Se presenta como un modelo conversacional afinado para instrucciones, con enfasis en estilo "emocional", adherencia estricta al prompt de sistema y velocidad de generacion. Cuenta con 20.914.757.184 parametros (unos 20,9 mil millones) y se distribuye con licencia Apache 2.0 en formatos safetensors y GGUF.

El modelo se ofrece como un merge/ajuste sobre la arquitectura gpt-oss-20b de OpenAI, un transformer denso (no MoE declarado en la informacion disponible) con soporte nativo para chatml y despliegue via text-generation-inference y llama.cpp. La model card menciona entrenamiento sobre datos sinteticos propios (dataset `cortex-ai-nova/Insider-Nano`) con etapas de alineamiento sintetico, "destilacion de personalidad" y refuerzo de seguimiento de instrucciones.

Es relevante para quienes buscan un modelo de ~21B con licencia permisiva, pesos abiertos y variantes GGUF listas para inferencia local, aunque la documentacion tecnica publicada es escasa y las afirmaciones de rendimiento de la model card no vienen acompanadas de benchmarks verificables. La fecha de creacion indicada (noviembre de 2026) y el origen de los datos de entrenamiento deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de openai/gpt-oss-20b; detalles internos no disponibles) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes publicadas en el repo); otras no disponibles |
| Idiomas soportados | en, kk, ru (segun model card; el campo `language` de HF solo lista en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `openai/gpt-oss-20b`, un transformer decoder-only de aproximadamente 20,9 mil millones de parametros. No se especifican en la informacion disponible detalles sobre numero de capas, dimensiones ocultas, tipo de atencion (completa, lineal o hibrida), uso de RoPE, GQA ni si emplea mezcla de expertos. Tampoco se documenta la longitud de contexto nativa ni el tokenizador empleado.

En cuanto al entrenamiento, la model card describe un proceso en tres etapas sobre datos sinteticos propietarios: generacion de arboles de tareas sinteticas (logica tecnica, codigo y dialogos creativos multi-turno), "destilacion de personalidad" para eliminar respuestas estereotipadas y refuerzo de seguimiento de instrucciones (RL) para respetar restricciones anidadas del prompt de sistema. No se indica el volumen de tokens de entrenamiento, la composicion exacta del dataset `cortex-ai-nova/Insider-Nano`, ni si se aplico RLHF con feedback humano, DPO u otra tecnica de alineamiento. Las afirmaciones de "30-40% mas rapido" y de resistencia a jailbreak no vienen respaldadas por mediciones publicadas.

## Capacidades

- Generacion de texto conversacional multi-turno con formato chatml.
- Seguimiento de instrucciones y restricciones de prompt de sistema (declarado por el autor).
- Razonamiento tecnico y generacion de codigo, segun los datos sinteticos de entrenamiento descritos.
- Estilo conversacional orientado a "inteligencia emocional": tono calido, humor e ironia (declarado).
- Capacidad multilingue declarada en ingles, kazajo y ruso; el campo de idiomas de Hugging Face solo confirma ingles.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades de vision o audio: no disponibles.
- Modo "thinking" o razonamiento extendido: no disponible.

## Casos de uso

- Asistentes conversacionales de atencion al cliente: el modelo esta afinado para dialogos multi-turno con tono cercano; encaja en flujos de soporte donde se prioriza naturalidad sobre precision factual estricta, siempre que se valide la longitud de contexto real antes de desplegar.
- Prototipado rapido de chatbots en local: al publicarse variantes GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo, lo que facilita demos y pruebas de concepto sin infraestructura cloud.
- Generacion de codigo asistida en entornos de desarrollo: los datos de entrenamiento incluyen tareas de programacion; puede integrarse en editores o pipelines como sugeridor de fragmentos, con revision humana obligatoria.
- Personajes y roleplay para aplicaciones de entretenimiento: la model card enfatiza la "destilacion de personalidad", lo que lo hace adecuado para agentes con voz propia en videojuegos o plataformas de ficcion interactiva.
- Asistencia en ruso y kazajo: para productos dirigidos a mercados de Asia Central o comunidades rusoparlantes, el modelo declara competencia en ambos idiomas, aunque conviene evaluar la calidad real con un conjunto de validacion propio.
- Despliegue en ecosistemas propios: la integracion declarada con el cliente NOVA UNIVERSE permite usarlo como backend conversacional en esa plataforma sin trabajo de adaptacion adicional.
- Experimentacion academica con merges y fine-tuning: al ser Apache 2.0 y ~21B, sirve como base para investigacion sobre alineamiento y estilos conversacionales en GPUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 42 GB solo para pesos, mas overhead de KV cache; requiere GPU de 48 GB o superior (A100 80 GB, H100, L40S 48 GB).
- Cuantizacion a 8 bits: en torno a 21-24 GB de VRAM; viable en RTX 4090 (24 GB) con contexto limitado.
- Cuantizacion a 4 bits (GGUF Q4): aproximadamente 12-14 GB; cabe en RTX 3090, RTX 4080, RTX 4090 y GPUs consumer de 16 GB o mas.
- Despliegue recomendado: vLLM o TGI para produccion en GPU; llama.cpp u Ollama para inferencia local con GGUF.
- Latencia y throughput: no disponibles; la model card afirma una mejora del 30-40% frente a "arquitecturas base estandar", pero sin metodologia ni cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| NOVA-Spark-5-Merged | ~20,9B | no disponible | Apache 2.0 | safetensors, GGUF | Derivado de gpt-oss-20b; sin benchmarks publicados |
| openai/gpt-oss-20b | ~20,9B | no disponible en esta ficha | no disponible en esta ficha | safetensors | Modelo base original de OpenAI |
| Qwen2.5-14B-Instruct | ~14,7B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Menor tamano, benchmarks publicos amplios |
| Mistral-Small-24B-Instruct | ~24B | 32.768 tokens (segun documentacion publica de Mistral) | Apache 2.0 | safetensors, GGUF | Comparable en tamano y licencia permisiva |

La comparacion con Qwen2.5-14B y Mistral-Small-24B se ofrece como referencia de categoria; no se dispone de evaluaciones cruzadas que permitan afirmar superioridad o inferioridad de NOVA-Spark-5-Merged frente a ellos.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia verificable de calidad en MMLU, HumanEval, GSM8K ni tareas conversacionales.
- Documentacion tecnica incompleta: se desconoce la longitud de contexto, el tokenizador, la composicion del dataset y el volumen de entrenamiento.
- Riesgo elevado de alucinacion: al estar entrenado sobre datos sinteticos propietarios y sin evaluaciones publicas, la fidelidad factual no esta garantizada.
- Sesgos desconocidos: no se documentan analisis de sesgo ni evaluaciones de seguridad independientes.
- Afirmaciones de la model card no verificadas: la resistencia a jailbreak y la mejora de velocidad del 30-40% son declaraciones del autor sin metodologia.
- Cobertura idiomatica incierta: el campo de idiomas de Hugging Face solo lista ingles, aunque la model card reclama kazajo y ruso; conviene validar la calidad en estos idiomas antes de usarlo en produccion.
- Origen y trazabilidad: el autor y el ecosistema NOVA UNIVERSE no cuentan con publicaciones tecnicas revisadas; la fecha de creacion indicada resulta anomala y debe tratarse con escepticismo.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad de validar el comportamiento del modelo y de cumplir las condiciones del modelo base `openai/gpt-oss-20b` si estas imponen restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-5-Merged
- Perfil del autor en Hugging Face: https://huggingface.co/cortex-ai-nova
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/cortex-ai-nova/Insider-Nano
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Sitio del ecosistema NOVA UNIVERSE: https://nova-universe-ai.vercel.app
