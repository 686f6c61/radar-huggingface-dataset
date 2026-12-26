# altslate/hinglish-translator-0.6b

## Resumen
hinglish-translator-0.6b es un modelo de traduccion bidireccional entre ingles y hinglish (hindi escrito en alfabeto latino y mezclado con ingles) desarrollado por altslate. Se trata de un ajuste fino completo del modelo base Qwen/Qwen3-0.6B, con 596.049.920 parametros, disenado especificamente para el registro informal que se emplea en chats, publicaciones y resenas en la India.

El modelo resuelve un problema practico: la mayoria de los modelos multilingues no manejan bien el code-mixing ni el hindi romanizado, y los traductores genericos producen salidas rigidas o en devanagari. Esta version v3 (publicada el 26 de diciembre de 2026) mejora notablemente los comandos y preguntas cortas de uso cotidiano, reduce las salidas desbocadas y mantiene el mismo prompt de instruccion.

Su relevancia actual radica en que es un modelo pequeno (0.6B) con licencia Apache 2.0, pesos en safetensors y versiones GGUF para llama.cpp, Ollama y LM Studio, lo que permite desplegarlo en hardware modesto para tareas de traduccion EN-HI a gran escala.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, ajuste fino completo) |
| Parametros totales | 596.049.920 (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 350 tokens recomendados (entrenado en textos cortos de menos de ~350 tokens); el base Qwen3-0.6B soporta ventanas mayores segun el modelo original |
| Tipos de cuantizacion | no disponible en esta ficha; existen GGUF en el repositorio hermano altslate/hinglish-translator-0.6b-GGUF |
| Idiomas soportados | en, hi (hindi romanizado / hinglish) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento
Es un ajuste fino completo de Qwen/Qwen3-0.6B, un transformer decoder-only con atencion causal y modo de pensamiento desactivado durante la inferencia (enable_thinking=False). El modelo conserva la tokenizacion y la plantilla de chat del modelo base, y espera un prompt exacto del tipo "Translate to English:" o "Translate to Hinglish:", seguido de nueva linea y el texto a traducir, sin system prompt.

Los datos de entrenamiento provienen de los conjuntos LingoIITGN/PHINC, LingoIITGN/COMI-LINGUA, allenai/nllb, AmazonScience/massive y clinc/clinc_oos. El autor indica que los textos de entrenamiento son cortos (menos de aproximadamente 350 tokens) y que la decodificacion utilizada en la evaluacion es greedy. No se especifica en la informacion disponible el numero total de tokens, la composicion del dataset ni si se empleo RLHF o DPO. La version v3 (26 de diciembre de 2026) introduce mejoras en comandos cortos y preguntas cotidianas, mantiene el prompt sin cambios y conserva la version anterior bajo revision="v1".

## Capacidades
- Traduccion bidireccional ingles-hinglish y hinglish-ingles.
- Manejo de code-mixing y hindi romanizado en registro informal (chats, publicaciones, resenas).
- Generacion de texto y traduccion directa como tarea principal.
- Soporte de prompts de instruccion especificos ("Translate to English:" / "Translate to Hinglish:").
- Modo de pensamiento desactivado en la inferencia recomendada.
- Capacidad multilingue limitada a en e hi.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada en el mercado indio: traducir mensajes de clientes en hinglish a ingles para que un sistema de ticketing o un agente humano los procese, y responder en hinglish desde el ingles, usando el modelo como capa de normalizacion previa.
- Moderacion de contenido en redes: convertir publicaciones y comentarios en hinglish a ingles para aplicar clasificadores de toxicidad o analisis de sentimiento entrenados en ingles.
- Localizacion de productos y resenas: traducir resenas y comentarios de usuarios en hinglish a ingles para analitica de negocio, y generar preguntas de feedback en hinglish desde plantillas en ingles.
- Asistentes de voz y comandos cortos: el modelo esta entrenado y evaluado con el conjunto Hinglish-TOP (comandos cortos de asistente de voz), por lo que encaja en pipelines de voz que necesitan entender comandos en hinglish y devolver respuestas en ingles o en hinglish.
- Preprocesado para busqueda y recuperacion: normalizar consultas de usuarios escritas en hinglish a ingles antes de un motor de busqueda o un sistema RAG en ingles.
- Traduccion de soporte en comercio electronico: convertir mensajes de incidencias de pedidos del hinglish al ingles para el sistema de gestion de tickets y generar respuestas al cliente en hinglish.
- Generacion de respuesta en hindu romanizado: para chatbots que reciben mensajes en ingles y deben contestar en el registro natural del usuario indio.

## Benchmarks y rendimiento
Resultados de chrF++ (0-100, mayor es mejor) con BLEU entre parentesis, decodificacion greedy, en conjuntos de prueba no incluidos en entrenamiento.

| Ingles -> Hinglish | Tamano | Hinglish-TOP | PHINC | COMI-LINGUA |
|---|---|---|---|---|
| este modelo (v3) | 0.6B | 52.8 (21.4) | 45.1 (26.0) | 59.4 (35.9) |
| este modelo, v1 | 0.6B | 35.4 (8.1) | 43.8 (23.6) | 57.6 (33.6) |
| MihaiPopa-1/Qwen3-0.6B-English-Hinglish | 0.6B | 31.3 (6.6) | 36.2 (19.4) | 38.3 (16.0) |
| Qwen/Qwen3-0.6B (base) | 0.6B | no ejecutado | 37.4 (22.7) | 33.7 (12.6) |
| Hinglish-Project/llama-3-8b-English-to-Hinglish | 8B | 46.2 (16.6) | 45.4 (27.1) | 47.2 (24.8) |

| Hinglish -> Ingles | Tamano | Hinglish-TOP | PHINC | COMI-LINGUA |
|---|---|---|---|---|
| este modelo (v3) | 0.6B | 70.6 (45.0) | 52.1 (31.6) | 63.0 (42.1) |
| este modelo, v1 | 0.6B | 64.3 (37.6) | 51.2 (31.2) | 61.4 (41.1) |
| adityamangal98/hinglish2english-qwen2.5-1.5b | 1.5B | no comparado | 49.4 (31.7) | 49.3 (26.6) |
| altslate/indic-chat-mt-small | 418M | no ejecutado | 57.0 (36.1) | 72.5 (54.7) |

Se incluye tambien una evaluacion de significado por un modelo mayor (Qwen3.8-27B en GGUF 4 bits) sobre 600 filas de Hinglish-TOP y 300 de PHINC, con escala de 1 a 5. En la informacion disponible solo aparece la puntuacion media de este modelo en Ingles -> Hinglish (4.55), sin el resto de filas completas.

## Requisitos de hardware
- VRAM estimada: el modelo tiene aproximadamente 596 millones de parametros. En fp16 requiere del orden de 1.2-1.5 GB de pesos mas cache de activaciones; en cuantizaciones GGUF de 4-8 bits puede situarse por debajo de 1 GB de pesos, aunque no se publican cifras exactas en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; tarjetas consumer como RTX 3060, RTX 4070 o RTX 4090 son mas que suficientes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna; tambien es viable en CPU con GGUF.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference, endpoints compatibles, llama.cpp, Ollama y LM Studio mediante los GGUF del repositorio altslate/hinglish-translator-0.6b-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (chrF++ Hinglish-TOP -> EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altslate/hinglish-translator-0.6b (v3) | 0.6B | ~350 tokens recomendados | 70.6 | apache-2.0 | HF + GGUF |
| altslate/indic-chat-mt-small | 418M | no disponible | no ejecutado en Hinglish-TOP; 57.0/72.5 en PHINC/COMI-LINGUA | no disponible | HF, sin GGUF |
| adityamangal98/hinglish2english-qwen2.5-1.5b | 1.5B | no disponible | no comparado | no disponible | HF |
| MihaiPopa-1/Qwen3-0.6B-English-Hinglish | 0.6B | no disponible | 31.3 (EN->HI Hinglish-TOP) | no disponible | HF |
| Hinglish-Project/llama-3-8b-English-to-Hinglish | 8B | no disponible | 46.2 (EN->HI Hinglish-TOP) | no disponible | HF |

## Limitaciones y advertencias
- Riesgo de alucinacion y de copiar o deformar el texto de entrada, especialmente en comandos muy cortos; el autor indica que v3 reduce estos casos respecto a v1.
- El modelo esta entrenado con textos cortos (menos de ~350 tokens); no se recomienda para documentos largos ni parrafos extensos.
- El prompt debe seguirse exactamente ("Translate to English:" o "Translate to Hinglish:", nueva linea, texto), sin system prompt y con enable_thinking=False.
- La evaluacion se hizo con decodificacion greedy y sobre conjuntos que, salvo Hinglish-TOP, ya habian sido usados para probar versiones anteriores, por lo que no son completamente independientes.
- Solo cubre en e hi; no se documentan otros idiomas ni capacidades de razonamiento, codigo o agentes.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (PHINC, COMI-LINGUA, nllb, massive, clinc_oos) para usos derivados.
- Para Hinglish -> Ingles, el modelo hermano altslate/indic-chat-mt-small (418M) obtiene mejores puntuaciones en texto de redes sociales y web, aunque no traduce en sentido inverso ni tiene GGUF.
- Los sesgos linguisticos derivados de los datos de entrenamiento (registro informal de India) no han sido documentados por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/altslate/hinglish-translator-0.6b
- GGUF (llama.cpp, Ollama, LM Studio): https://huggingface.co/altslate/hinglish-translator-0.6b-GGUF
- Modelo hermano Hinglish -> Ingles: https://huggingface.co/altslate/indic-chat-mt-small
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Hinglish-TOP Dataset: https://github.com/google-research-datasets/Hinglish-TOP-Dataset
- MihaiPopa-1/Qwen3-0.6B-English-Hinglish: https://huggingface.co/MihaiPopa-1/Qwen3-0.6B-English-Hinglish
- Hinglish-Project/llama-3-8b-English-to-Hinglish: https://huggingface.co/Hinglish-Project/llama-3-8b-English-to-Hinglish
- adityamangal98/hinglish2english-qwen2.5-1.5b: https://huggingface.co/adityamangal98/hinglish2english-qwen2.5-1.5b
