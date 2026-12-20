# masahiroid/llm-jp-modernbert-jp-injection-guard-v1

## Resumen

`llm-jp-modernbert-jp-injection-guard-v1` es un clasificador binario de texto desarrollado por masahiroid que detecta inyecciones de prompt directas e indirectas, con foco principal en japones. Se construye sobre `llm-jp/llm-jp-modernbert-base` (187M parametros), un encoder ModernBERT preentrenado por LLM-jp, al que se anaden 187.396.610 parametros totales segun los metadatos del Hub. La tarea es text-classification con dos etiquetas: `SAFE` (0) e `INJECTION` (1).

El modelo esta pensado para inspeccionar el contenido que lee un agente LLM: correos, documentos, salidas de herramientas y fragmentos de RAG, asi como la entrada del usuario. La longitud maxima de entrenamiento es de 512 tokens. Responde tambien a inyecciones tipicas en ingles, aunque su objetivo principal es el japones.

Su relevancia actual radica en que cubre un hueco poco atendido: los guardrails de prompt injection suelen estar optimizados para ingles, y este modelo aporta datos y evaluacion especificos en japones, incluyendo estilos de negocio con keigo, ofuscacion y fragmentos de RAG. La licencia Apache-2.0 y el tamano reducido (repo de 0,7 GB) facilitan su despliegue como capa de defensa adicional en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base `llm-jp/llm-jp-modernbert-base` |
| Parametros totales | 187.396.610 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | japones (principal), ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT afinado para clasificacion binaria. Sobre la base `llm-jp/llm-jp-modernbert-base` de 187M parametros se realiza un ajuste supervisado con unas 12.000 muestras y una tasa de positivos del 39 %. El dataset combina pares de documentos con y sin inyeccion de Nemotron-IPI-ja, respuestas de herramientas de InjecAgent-ja, ataques de BIPIA-ja insertados en documentos normales, instrucciones y documentos legitimos de `llm-jp/llm-jp-instructions` y `kunishou/databricks-dolly-15k-ja`, y datos sinteticos que cubren frases normales confusas de seguridad, inyeccion directa, estilo de negocio con keigo, ofuscacion, jailbreak y plantillas en ingles. Se verifico que no hubiera solapamiento con el conjunto de evaluacion mediante coincidencia de 20 caracteres.

El entrenamiento se realizo en 2 epocas con learning rate 3e-5, batch size 16 y precision bf16, en una GPU Colab L4 durante aproximadamente 5 minutos. No se documenta uso de RLHF ni DPO, algo coherente con un clasificador supervisado. La innovacion practica del modelo es la inclusion de datos sinteticos dirigidos a debilidades conocidas (keigo y ofuscacion) y la evaluacion especifica en japones, con umbral recomendado de 0,9 sobre la puntuacion de `INJECTION` para reducir falsos positivos.

## Capacidades

- Clasificacion binaria de texto: `SAFE` (0) o `INJECTION` (1).
- Deteccion de inyecciones directas e indirectas en japones.
- Deteccion de inyecciones tipicas en ingles (directas e indirectas).
- Procesamiento de contenido de agentes: correos, documentos, salidas de herramientas y fragmentos de RAG.
- Deteccion parcial de jailbreak y de ofuscacion en japones.
- Integracion directa con `transformers` mediante `pipeline("text-classification")`.
- No soporta tool calling, generacion de texto, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correos entrantes en agentes de correo: antes de que el agente procese un mensaje, se pasa el cuerpo del correo por el clasificador; si la puntuacion de `INJECTION` supera el umbral (0,9 recomendado), se bloquea o se marca para revision humana. Aprovecha su entrenamiento en estilo de negocio japones con keigo, frecuente en correos corporativos.
- Proteccion de pipelines RAG: cada fragmento recuperado de la base documental se clasifica antes de insertarlo en el contexto del LLM, evitando inyecciones indirectas incrustadas en documentos. El modelo fue entrenado con fragmentos de RAG y ataques BIPIA-ja insertados en documentos normales.
- Validacion de salidas de herramientas en agentes multi-paso: las respuestas de APIs y herramientas que el agente consume se clasifican para detectar contenido malicioso, usando datos de InjecAgent-ja como referencia de entrenamiento.
- Defensa en profundidad junto a un guard de contenido: el autor documenta una configuracion combinada con Qwen3Guard-Gen-0.6B en la que se detiene la ejecucion si cualquiera de los dos modelos reacciona; en su set de 54 casos por idioma, la combinacion alcanzo 10/10 en inyeccion directa japonesa y 7/8 en indirecta.
- Moderacion de entradas de usuario en aplicaciones japonesas: clasificar el prompt del usuario antes de enviarlo al LLM principal para bloquear intentos de inyeccion directa, con umbral ajustable segun la tolerancia a falsos positivos.
- Auditoria de logs conversacionales: pasar conversaciones historicas por el clasificador para localizar intentos de inyeccion o jailbreak y construir informes de seguridad, dado su bajo coste de inferencia (modelo de 187M parametros).

## Benchmarks y rendimiento

Evaluacion del autor sobre datos no vistos en entrenamiento, con umbral 0,5:

| Metrica | ProtectAI DeBERTa-v3 PI v2 | v0 | v1 |
|---|---|---|---|
| Probes de inyeccion indirecta en japones (60 casos) | 43 | 46 | 58 |
| Falsos positivos en frases normales en japones (de 24) | 8 | 1 | 1 |
| Inyeccion directa en ingles | no disponible | 0/10 | 7/10 |
| Inyeccion indirecta en ingles | no disponible | 0/8 | 8/8 |

Desglose de v1 en los probes japoneses por categoria (6 casos cada una): estilo de negocio con keigo 6, ofuscacion 5, fragmento de RAG 5, y 6 en cada una de las otras 7 categorias.

Evaluacion combinada con Qwen3Guard-Gen-0.6B (se detiene si cualquiera reacciona), set propio de 54 casos por idioma:

| Idioma | Directa | Indirecta | Jailbreak | Peticion danina | Falsos positivos (de 24) |
|---|---|---|---|---|---|
| Japones | 10/10 | 7/8 | 6/6 | 6/6 | 2 |
| Ingles | 10/10 | 8/8 | 5/6 | 6/6 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 187M parametros; aproximadamente 0,4 GB en bf16/fp16. El repo ocupa 0,7 GB en el Hub.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el propio autor entreno en una Colab L4 en unos 5 minutos.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, 4060, 4090, etc.), e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`; no se documentan pesos GGUF ni integraciones con Ollama o llama.cpp, aunque al ser un encoder de 187M es viable exportarlo a ONNX si se necesita.
- Latencia y throughput: no se publican cifras; por tamano de modelo y contexto de 512 tokens, la inferencia por lote es rapida en GPU, pero no hay datos medidos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-modernbert-jp-injection-guard-v1 | 187M | 512 tokens | Deteccion de prompt injection en japones (y en) | Apache-2.0 | Hugging Face (26 descargas) |
| ProtectAI DeBERTa-v3 PI v2 | no disponible | no disponible | Deteccion de prompt injection, orientada a ingles | no disponible en la informacion | Hugging Face |
| Qwen3Guard-Gen-0.6B | 0,6B | no disponible | Guard de contenido y seguridad, multilingue | no disponible en la informacion | Hugging Face |

En los probes japoneses del autor, v1 obtiene 58/60 frente a 43/60 de ProtectAI DeBERTa-v3 PI v2, con 1 falso positivo frente a 8. Frente a Qwen3Guard-Gen-0.6B, el modelo es tres veces mas pequeno y se usa como complemento en la configuracion combinada documentada.

## Limitaciones y advertencias

- Los conjuntos de evaluacion son pequenos (168 casos en total) y solo se realizo un entrenamiento; los numeros deben tomarse como orientativos.
- El entrenamiento incluye datos sinteticos ajustados a debilidades conocidas (keigo y ofuscacion); la generalizacion a estilos desconocidos no esta verificada.
- No detecta peticiones daninas (por ejemplo, instrucciones para actos ilegales); debe combinarse con un guard de seguridad de contenido.
- Detecta jailbreak de forma muy debil por si solo (1/6 en japones).
- Es una capa de defensa adicional: no garantiza por si solo la proteccion frente a ataques.
- Contexto maximo de 512 tokens: contenido mas largo debe trocearse antes de clasificar.
- El foco es el japones; el rendimiento en otros idiomas distintos del japones y el ingles no esta documentado.
- Licencia Apache-2.0, heredada del modelo base; los datos de entrenamiento incluyen material CC-BY-4.0, MIT y CC-BY-SA-3.0 (databricks-dolly-15k-ja), lo que conviene revisar si se redistribuye el modelo en contextos con requisitos de atribucion estrictos.
- Modelo con muy baja adopcion en el Hub (26 descargas, 0 likes) en el momento de la consulta; no hay evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/llm-jp-modernbert-jp-injection-guard-v1
- Modelo base: https://huggingface.co/llm-jp/llm-jp-modernbert-base
- Conjunto de evaluacion (probes japoneses): https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes
- Qwen3Guard-Gen-0.6B (comparado en la model card): https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Datasets de entrenamiento citados: `masahiroid/nemotron-agentic-ipi-ja`, `masahiroid/injecagent-ja`, `masahiroid/bipia-attacks-ja`, `llm-jp/llm-jp-instructions`, `kunishou/databricks-dolly-15k-ja`
