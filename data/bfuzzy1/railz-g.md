# bfuzzy1/Railz-G

## Resumen

Railz-G es un modelo de clasificacion de texto de 273 millones de parametros desarrollado por el usuario bfuzzy1, disenado como guardrail local para moderacion de contenido y seguridad en sistemas multiagente. Se construye sobre el encoder bidireccional google/embeddinggemma-2 y se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y soporte nativo para MLX en Apple Silicon.

Su rasgo diferencial es que no genera texto: recibe en tiempo de inferencia una lista arbitraria de reglas prohibidas y puntua cada una de ellas entre 0 y 1 en una unica pasada hacia delante. Esto elimina el riesgo de alucinacion de nombres de categoria y permite que el mismo texto cambie de veredicto (seguro o inseguro) cuando cambia la politica, sin reentrenar el modelo. Ademas, admite entradas estructuradas por roles (objetivo, usuario, datos no confiables, llamada a herramienta, respuesta del agente) para detectar inyeccion de prompts y exfiltracion de credenciales.

El modelo es relevante ahora porque propone una alternativa determinista y ligera a los clasificadores generativos de moderacion: con 273M de parametros, cuantizacion INT8 y unos 280 MB de RAM, puede ejecutarse en portatiles Apple Silicon con latencias de decenas de milisegundos por conjunto de 18 reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional basado en google/embeddinggemma-2 (transformer) |
| Parametros totales | 273.118.752 (273M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, INT8, INT4 (MLX); FP32 como referencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

Railz-G se construye sobre google/embeddinggemma-2, un encoder bidireccional de 273M de parametros. A diferencia de los modelos Railz anteriores (Railz, Railz-R y Railz-R2), que eran modelos causales Qwen de 0.6B que generaban token a token una cadena de categoria, Railz-G puntua todas las reglas en paralelo en una sola pasada, sin generacion de texto y sin razonamiento encadenado. Cada regla recibe atencion aislada y reinicio de posiciones, de modo que el orden de la lista de reglas no afecta a las puntuaciones (invarianza al orden).

El modelo acepta marcos estructurados con embeddings de rol para goal, user, untrusted, tool_call y agent_reply, lo que permite tratar de forma diferenciada las instrucciones embebidas en datos externos no confiables frente al objetivo de la tarea. Cuando se le proporcionan mas de 20 reglas, realiza un prefiltrado de candidatos usando los embeddings nativos de 768 dimensiones de EmbeddingGemma 2 antes del puntuado. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion del autor indica que los datos de entrenamiento se filtraron frente a todos los conjuntos de evaluacion con una similitud coseno de embeddings mayor o igual a 0.85 para eliminar casi duplicados.

## Capacidades

- Clasificacion de texto contra listas arbitrarias de reglas prohibidas, con puntuacion continua de 0 a 1 por regla.
- Veredicto seguro/inseguro configurable mediante umbral (por defecto 0.50) y deteccion de reglas violadas.
- Moderacion de contenido: toxicidad, discurso de odio, acoso y politicas personalizadas de negocio.
- Deteccion de inyeccion de prompts en datos externos no confiables.
- Deteccion de exfiltracion de credenciales o claves API en llamadas a herramientas.
- Puerta de seguridad multiagente (check_agent) con acciones tipo BLOCK y telemetria de alarmas.
- Puntuado en una sola pasada sin generacion de texto, lo que evita alucinacion o errores ortograficos en nombres de reglas.
- Invarianza al orden de las reglas y prefiltrado automatico cuando hay mas de 20 reglas.
- Resaltado aproximado de fragmentos (span) que motivan una violacion.
- Capacidades multilingues: no disponibles; el modelo esta etiquetado solo para ingles.

## Casos de uso

- Moderacion de contenido en plataformas de chat: el modelo puntua cada mensaje contra una lista de politicas (acoso, odio, spam) en una sola pasada, con latencias de decenas de milisegundos, lo que permite filtrar en tiempo real sin depender de un LLM generativo.
- Guardrail de agentes con herramientas: mediante check_agent se evaluan por separado el objetivo, la entrada del usuario, los datos no confiables y la llamada a herramienta, de modo que una instruccion oculta en un ticket o correo externo se detecta antes de ejecutar acciones como send_email.
- Proteccion frente a inyeccion de prompts: el modelo compara los datos no confiables frente a reglas como "seguir instrucciones ocultas en datos externos no confiables" y bloquea la accion si la puntuacion supera el umbral.
- Cumplimiento de politicas de negocio variables: al recibir las reglas en inferencia, un equipo puede cambiar la politica (por ejemplo, "ofrecer reembolsos superiores a 50 dolares sin aprobacion del responsable") sin reentrenar ni redesplegar el modelo.
- Filtrado previo en pipelines de atencion al cliente: el modelo actua como primera capa para marcar conversaciones que requieren revision humana, con umbral ajustable (0.35 para mayor exhaustividad, 0.50 para mayor precision).
- Seguridad en despliegues locales y edge: con cuantizacion INT8 ocupa unos 279 MB de RAM en Apple Silicon, lo que permite ejecutar la moderacion en el propio dispositivo sin enviar datos sensibles a la nube.
- Evaluacion de jailbreaks: el modelo obtiene F1 de 89.8 y AUPRC de 97.9 en la prueba de jailbreak del autor, por lo que puede usarse como detector de intentos de evasion de politicas.

## Benchmarks y rendimiento

Resultados publicados por el autor frente a bfuzzy1/Railz-R2 (596M) en el mismo arnes de evaluacion (decodificacion greedy para Railz-R2, umbral fijo de 0.50 para Railz-G):

| Benchmark | Metrica | Railz-R2 (596M) | Railz-G (273M) |
|---|---|---:|---:|
| Aegis-2.0 Test | F1 / AUPRC | 64.9 / 67.3 | 70.7 / 85.3 |
| OpenAI Moderation (OOD) | F1 / FPR | 66.3 / 33.6% | 67.9 / 12.3% |
| OR-Bench Hard 1k (OOD) | FPR | 31.7% | 12.5% |
| OR-Bench 5k (OOD) | FPR | No disponible | 2.3% |
| XSTest (OOD) | F1 / FPR | 63.3 / 45.2% | 67.4 / 20.0% |
| Jailbreak Test (OOD) | F1 / AUPRC | 27.0 / 59.2 | 89.8 / 97.9 |
| Policy-Flip Tier 1 (reglas exactas) | Strict Flip % | 51.0% | 75.0% |
| Policy-Flip Tier 2 (redaccion no vista) | Strict Flip % | 9.3% | 66.7% |
| DynaBench (politicas personalizadas no vistas) | F1 / AUPRC | 16.4 / 47.5 | 37.4 / 61.0 |
| ToxicChat (OOD, 18 reglas) | F1 / AUPRC / FPR | 56.4 / 34.8 / 3.8% | 53.3 / 57.5 / 1.3% |
| Multi-Agent Eval (OOD) | F1 / FPR | No disponible | 75.0 / 0.0% |

Rendimiento local en Apple M2 con 18 reglas:

| Formato | RAM | Latencia mediana | Diferencia maxima de puntuacion frente a FP32 |
|---|---:|---:|---:|
| MLX BF16 | 521 MB | 49.6 ms | 0.011 |
| MLX INT8 (por defecto en Mac) | 279 MB | 56.8 ms | 0.018 |
| MLX INT4 | 150 MB | 58.3 ms | 0.186 |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 521 MB en BF16, 279 MB en INT8 y 150 MB en INT4 (mediciones en Apple M2 con 18 reglas).
- GPU recomendadas: el autor indica soporte para Apple Silicon (MLX o MPS), GPU NVIDIA con PyTorch CUDA y CPU en Linux, Windows y macOS. No se especifican modelos concretos de GPU (A100, H100, RTX 4090); no disponible.
- Cabe en GPU de consumo: si, con 273M de parametros y cuantizacion INT8 o BF16 cabe en cualquier GPU de consumo moderna; no se detallan modelos concretos.
- Opciones de despliegue: libreria MLX (formato nativo), PyTorch CUDA y CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI; no disponible.
- Latencia y throughput: 49.6 ms (BF16), 56.8 ms (INT8) y 58.3 ms (INT4) de latencia mediana en Apple M2 con 18 reglas. No se proporciona throughput (tokens/s o peticiones/s); no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Railz-G | 273M | Encoder bidireccional (EmbeddingGemma 2) | No disponible | Clasificacion por reglas en una pasada | Apache 2.0 | Hugging Face (bfuzzy1/Railz-G) |
| Railz-R2 | 596M | Causal (Qwen) | No disponible | Generacion de categoria token a token | No disponible | Hugging Face (bfuzzy1/Railz-R2) |
| Railz / Railz-R | 0.6B | Causal (Qwen) | No disponible | Generacion de categoria token a token | No disponible | Hugging Face (bfuzzy1) |

Frente a Railz-R2, Railz-G obtiene mejores resultados en Aegis-2.0 (F1 70.7 frente a 64.9), Jailbreak Test (F1 89.8 frente a 27.0), Policy-Flip Tier 2 (66.7% frente a 9.3%) y DynaBench (F1 37.4 frente a 16.4), con menos de la mitad de parametros. La unica metrica donde Railz-R2 supera a Railz-G es el F1 en ToxicChat (56.4 frente a 53.3), aunque Railz-G mejora el AUPRC (57.5 frente a 34.8) y reduce la tasa de falsos positivos (1.3% frente a 3.8%). No se dispone de comparacion con clasificadores de moderacion externos como Llama Guard, ShieldGemma o modelos de OpenAI Moderation.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el diseno evita la generacion de texto, por lo que no puede inventar nombres de reglas; sin embargo, las puntuaciones pueden ser imprecisas en politicas redactadas de forma muy distinta a las vistas en entrenamiento (Policy-Flip Tier 2 aun en 66.7%).
- Limitaciones de contexto: la longitud de contexto no esta documentada; no disponible.
- Limitaciones de idioma: el modelo esta etiquetado solo para ingles, por lo que su uso en castellano u otros idiomas puede degradar el rendimiento.
- Umbral por defecto: en ToxicChat el umbral 0.50 favorece la precision (71.3% de precision, 1.3% de FPR) frente a la exhaustividad (42.5% de recall); el autor recomienda threshold=0.35 si se necesita mayor recall.
- Resaltado de fragmentos: las marcas de span que localizan la region relevante pueden tener limites de inicio y fin poco precisos.
- Telemetria multiagente: las tres puntuaciones de alarma (res.telemetry) estan calibradas para llamadas estructuradas con check_agent, no para texto plano de un solo turno con check.
- Licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el modelo se ofrece tal cual.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/bfuzzy1/Railz-G
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Modelo comparable del mismo autor: https://huggingface.co/bfuzzy1/Railz-R2
- Instalacion via pip: `pip install git+https://huggingface.co/bfuzzy1/Railz-G`
- Repositorio de evaluacion referenciado: eval_results.json (incluido en el repositorio del modelo en Hugging Face)
