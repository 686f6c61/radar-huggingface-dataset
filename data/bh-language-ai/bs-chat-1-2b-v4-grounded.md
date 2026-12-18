# BH-Language-AI/bs-chat-1.2b-v4-grounded

## Resumen

bs-chat-1.2b-v4-grounded es un modelo de lenguaje de 1.234 millones de parametros (1,2B) especializado en question answering anclado a texto (grounded QA) en bosnio, desarrollado por BH-Language-AI. Se trata de un modelo entrenado desde cero ("from-scratch") con arquitectura transformer tipo `BsLlmForCausalLM` de 17 capas, hidden size 2304 y 18 cabezas de atencion, con embeddings atados y una ventana de contexto de 1024 tokens.

El modelo es un checkpoint derivado de `bs-chat-1.2b-v4`: mantiene la misma arquitectura y tokenizador (vocabulario BPE de 65.536), pero fue sometido a un preentrenamiento continuado sobre 30,6B tokens en lenguas BCS (bosnio, croata y serbio) y posteriormente a un ajuste supervisado (SFT) con una mezcla sesgada hacia tareas de QA con contexto. Su proposito es responder preguntas extrayendo informacion de un texto proporcionado, tarea tipica en pipelines de RAG.

Es relevante porque cubre un nicho poco atendido: modelos de calidad para bosnio de tamano pequeno (1,2B) y con licencia abierta (CC-BY-SA-4.0), distribuidos en formatos safetensors y GGUF para inferencia local. El autor advierte explicitamente que este checkpoint es mejor para grounded QA que el modelo base, pero peor en chat general, por lo que recomienda usar v4 para conversacion y este modelo para RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`BsLlmForCausalLM`), 17 capas, hidden 2304, 18 cabezas x 128, SwiGLU, RMSNorm, RoPE (theta=10000), embeddings atados |
| Parametros totales | 1.233.992.448 (1,2B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | bfloat16 (HF), Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | bosnio (bs); preentrenado tambien con croata (hr) y serbio (sr) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con 17 capas, dimension oculta de 2304, 18 cabezas de atencion de 128 dimensiones, activacion SwiGLU, normalizacion RMSNorm, codificacion posicional rotatoria (RoPE con theta=10000) y embeddings de entrada y salida atados. El vocabulario es de 65.536 tokens con tokenizador BPE.

El entrenamiento se realizo en dos fases documentadas. Primero, un preentrenamiento continuado (CPT) sobre 30,6B tokens en lenguas BCS (bosnio en escritura latina con las variantes 5-9, croata y serbio), partiendo del modelo base de 1,2B. Se ejecutaron 9.000 pasos de 262.144 tokens, equivalentes a 2,36B tokens vistos, con learning rate de 3e-5 a 3e-6 mediante schedule WSD; el proceso se detuvo antes de tiempo cuando `val_bpb` dejo de mejorar (de 5,3323 a 5,0537, con minimo en torno al paso 8.500). Despues, un ajuste supervisado (SFT) sobre 274.252 ejemplos (`chat_v26_ground`), compuesto por 84.868 ejemplos de `chat_v21_balans` y 189.384 de grounded QA v2, con 6.000 pasos, batch 8 x 4 GCD, secuencia 1024 y learning rate 8e-5. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en bosnio con extraccion anclada al contexto (grounded QA): responde preguntas a partir de un texto suministrado.
- Extraccion de fechas, cifras y definiciones presentes en el texto fuente.
- Tareas de copia literal (COPY) y listado (LIST) sobre el contexto.
- Rechazo ante entidades desconocidas: tasa de REFUSE del 94 % en el conjunto sellado.
- Formato de prompt en texto plano `Korisnik: …\nAsistent: …` (sin plantilla de chat formal).
- Soporte de tool calling: limitado (puntuacion TOOL 35 en el conjunto sellado).
- Capacidades multilingues: limitadas al bosnio y, de forma secundaria, a croata y serbio.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Sistemas de RAG sobre documentos en bosnio: el modelo esta especificamente ajustado para responder a partir de un texto proporcionado, con una puntuacion de 83,7 micro y 97,5 macro en el conjunto grounded de 300 preguntas, lo que lo hace adecuado como componente de generacion en pipelines de recuperacion aumentada.
- Extraccion de datos estructurados de articulos: su buen rendimiento en `date_mention` (82,4 %) y `number_mention` (79,7 %) permite recuperar fechas y cifras de noticias o documentos legales.
- Atencion al cliente con base de conocimiento: con 1024 tokens de contexto puede gestionar consultas de un solo turno o conversaciones cortas ancladas a un fragmento de documentacion, aunque no es adecuado para dialogos largos.
- Resumen y copia de fragmentos: la puntuacion COPY de 97,6 en el conjunto sellado sugiere utilidad para tareas de copia literal controlada sobre el texto fuente.
- Clasificacion y listado de entidades: la puntuacion LIST de 52,9 permite generar listas de elementos presentes en el contexto.
- Despliegue local en entornos con recursos limitados: al ser un modelo de 1,2B con versiones GGUF Q4_K_M y Q8_0, puede ejecutarse en CPU o GPU de consumo para prototipos y pruebas de concepto en bosnio.
- Filtrado de preguntas sin respuesta: su tasa de rechazo del 94 % ante entidades desconocidas lo hace util para detectar consultas que no pueden responderse con el contexto disponible.

## Benchmarks y rendimiento

Evaluacion sellada (418 items, mismo conjunto que v3/v4):

| Modelo | FACT 66 | UNKNOWN 70 | FACT_CTX 62 | COPY 42 | LIST 34 | DIACR 42 | REFUSE 50 | BIZ 20 | IDENT 12 | TOOL 20 | Total | Micro | Macro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v4 (v26) | 19,7 | 64,3 | 91,9 | 95,2 | 44,1 | 85,7 | 100 | 70,0 | 58,3 | 60,0 | 289/418 | 69,1 | 68,9 |
| v4-grounded (v31) | 12,1 | 70,0 | 93,5 | 97,6 | 52,9 | 71,4 | 94,0 | 20,0 | 41,7 | 35,0 | 274/418 | 65,6 | 63,5 |

Evaluacion grounded (300 preguntas retenidas de 3.465 articulos no vistos). Prompt: `Odgovori na osnovu teksta.\nPitanje: <q>\nTekst: <article>`; puntuacion: la respuesta gold debe aparecer en la salida del modelo (decodificacion greedy).

| Modelo | Micro | Macro | date_mention (188) | number_mention (79) | definition (14) |
|---|---|---|---|---|---|
| v3 (v17) | no medido | — | — | — | — |
| v4 (v26) | 62,3 | 73,3 | 59,0 | 62,0 | 78,6 |
| v4-grounded (v31) | 83,7 | 97,5 | 82,4 | 79,7 | 100 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en bfloat16 (1,234B parametros x 2 bytes), ~1,3 GB en GGUF Q8_0 y ~0,7-0,9 GB en Q4_K_M, mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100, H100 sin problemas de capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 6GB en adelante) e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF Q8_0 y Q4_K_M), Ollama (incluye `Modelfile`), y cualquier runtime compatible con GGUF. No se documenta soporte especifico para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounded QA (micro) | Licencia | Formato |
|---|---|---|---|---|---|
| bs-chat-1.2b-v4-grounded | 1,2B | 1024 | 83,7 | CC-BY-SA-4.0 | safetensors, GGUF |
| bs-chat-1.2b-v4 | 1,2B | 1024 | 62,3 | CC-BY-SA-4.0 | safetensors, GGUF |
| bs-chat-1.2b-v3 | 1,2B | no disponible | no medido | CC-BY-SA-4.0 | no disponible |

Los tres modelos pertenecen a la misma familia BH-Language-AI y comparten arquitectura y tokenizador. La diferencia clave es el ajuste: v4-grounded prioriza grounded QA (83,7 micro frente a 62,3 de v4) a costa de chat general (BIZ 20 frente a 70, IDENT 41,7 frente a 58,3, TOOL 35 frente a 60). No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento debil en chat general: BIZ 20, IDENT 41,7, TOOL 35 y FACT 12,1 en el conjunto sellado. El autor recomienda usar v4 para conversacion y este modelo solo para grounded QA / RAG.
- Ventana de contexto muy corta (1024 tokens), lo que limita la cantidad de texto fuente que puede procesarse en una sola llamada.
- Riesgo de alucinacion en preguntas factuales sin contexto: la puntuacion FACT de 12,1 indica que el modelo no es fiable respondiendo de memoria.
- El conjunto de evaluacion sellado de 418 items se ha usado para decisiones de desarrollo entre v9 y v31, por lo que debe tratarse como conjunto de desarrollo; el intervalo de confianza de Wilson al 95 % es de aproximadamente ±4,5 puntos porcentuales.
- Cobertura linguistica limitada al bosnio (con croata y serbio en el preentrenamiento); no se garantiza calidad en otros idiomas.
- Sin plantilla de chat formal: requiere construir manualmente el formato `Korisnik: …\nAsistent: …`.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para productos propietarios.
- El preentrenamiento continuado se detuvo antes de tiempo por estancamiento de `val_bpb`; checkpoints intermedios de la serie (v28-v30, v32) puntuaron peor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v4-grounded
- Modelo base: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v4
