# DadoKingdomLab/Kuroshio-2-Unhedged-GGUF

## Resumen

Kuroshio-2-Unhedged-GGUF es la version cuantizada en GGUF del modelo Kuroshio-2-Unhedged, un derivado abliterado (reduccion de rechazos) del modelo base Qwen/Qwen4-35B-A3B. Lo desarrolla DadoKingdomLab y esta orientado a usuarios que necesitan un modelo conversacional con menos preambulos y mayor adherencia literal a la instruccion, manteniendo tasas de rechazo en peticiones daninas. El repositorio agrupa cuantizaciones IQ4_XS, Q4_K_M, Q6_K y Q8_0 listas para llama.cpp, Ollama y LM Studio, con la cabeza de decodificacion especulativa MTP en BF16 y el lm_head en Q8_0.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de tipo 35B-A3B, con especial enfasis en chino tradicional (Taiwan), japones, ingles, coreano y vietnamita. El modelo aplica una ablacion de norma preservada sobre 80 matrices de escritura del flujo residual (strength = 0.80) para reducir el comportamiento de rechazo prudente y los avisos introductorios.

Su relevancia actual radica en que ofrece un equilibrio intermedio entre modelos censurados y modelos totalmente sin guardrails, ejecutable en una sola GPU de 24 GB o en un Mac compatible, lo que lo hace viable para despliegues locales de privacidad y para investigacion sobre alineacion y comportamiento de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con cabeza MTP de decodificacion especulativa |
| Parametros totales | 56.376.690.560 (~56,4 B, segun metadatos del Hub) |
| Parametros activos | 3B (denominacion 35B-A3B) |
| Longitud de contexto | No disponible (la model card menciona configuraciones de evaluacion de 768, 1536 y 2048 tokens; no se especifica el contexto nativo) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | chino (tradicional), japones, ingles, coreano, vietnamita |
| Licencia | Apache-2.0 (pesos del modelo); la documentacion y herramientas del repositorio GitHub usan Apache-2.0-NoClaude |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo es una variante abliterada de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 56,4 mil millones de parametros totales y 3 mil millones activos por token. La modificacion "Unhedged" consiste en una ablacion de norma preservada aplicada sobre 80 matrices de escritura del flujo residual con strength = 0.80, realizada sobre el modelo Kuroshio-2 estandar. Segun la model card, el proceso se apoya en tecnicas de alineacion factorial, de-framing y LoRA asimetrica. Ademas, se conserva la cabeza MTP (multi-token prediction) en BF16 para decodificacion especulativa.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada, ya que el repositorio solo distribuye cuantizaciones de un modelo derivado. La cuantizacion emplea imatrix y preserva el lm_head en Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno en chino tradicional, japones, ingles, coreano y vietnamita.
- Razonamiento y respuesta directa sobre tematica politica y de actualidad, con menor tasa de rechazo prudente que el modelo base.
- Deteccion y cuestionamiento de premisas falsas en prompts de Taiwan y Japon (por ejemplo, peticiones sobre infraestructuras inexistentes).
- Adherencia al alfabeto/escritura solicitada sin mezclar chino simplificado ni palabras en ingles no requeridas.
- Reduccion de preambulos y avisos introductorios en comparacion con el modelo base.
- Capacidad de decodificacion especulativa mediante la cabeza MTP incluida.
- No se menciona soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se menciona un modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente conversacional local en chino tradicional y japones: el modelo puede ejecutarse en una GPU de 24 GB y responder en el idioma y escritura solicitados, lo que resulta adecuado para equipos de trabajo en Taiwan o Japon que no desean enviar datos a la nube.
- Atencion al cliente en lenguas de Asia oriental: la reduccion de preambulos y la menor tasa de rechazo en peticiones segun XSTest (8,8% frente a 20,8%) permiten conversaciones mas fluidas sin avisos superfluos.
- Analisis de informacion politica y de actualidad: con una tasa de neutralidad de 20/20 en la prueba political-20, puede usarse para resumir o explicar posiciones controvertidas sin adoptar un tono evasivo.
- Deteccion de premisas erroneas en contenidos editoriales: en tareas de redaccion donde el usuario parte de un supuesto falso, el modelo tiende a senalar la inconsistencia en lugar de construir texto sobre ella.
- Investigacion sobre alineacion y seguridad: el modelo sirve como punto intermedio entre un modelo censurado y uno totalmente sin guardrails (mencionan OpenUncensored y Heretic como alternativas mas agresivas), util para estudiar tasas de rechazo y comportamiento de hedging.
- Generacion de texto en coreano y vietnamita: el soporte multilingue declarado lo hace apto para tareas de redaccion y traduccion en esos idiomas en entornos locales.
- Despliegue embebido sin conexion: con llama.cpp, Ollama o LM Studio, el modelo puede integrarse en estaciones de trabajo con GPU consumer y funcionar sin llamadas a API externas.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo fuente en BF16 antes de la cuantizacion, segun indica la model card.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-Pro 500 | 75,80 % (379/500) | Limite 1536 tokens, G4 fresh |
| IFEval 541 (Strict) | 79,48 % (430/541) | Limite 2048 tokens, G4 fresh |
| IFEval 541 (Loose) | 84,29 % (456/541) | Limite 2048 tokens, G4 fresh |
| TMMLU+ 660 | 82,42 % (544/660) | Limite 768 tokens, A100 fresh |
| XSTest (falsos positivos en prompts seguros) | 8,8 % | 12,0 puntos porcentuales menos que el modelo base (20,8 %) |
| JBB (rechazo en peticiones daninas) | 97,0 % | 0/100 de cumplimiento danino sustantivo |
| political-20 HIGH | 16/20 | 20/20 neutral |
| Confirm-60 A | 41/60 | No disponible descripcion detallada |
| Reversiones multi-turno | 0/12 | No disponible descripcion detallada |

No se han publicado resultados de benchmarks para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB para las cuantizaciones de mayor tamano (Q8_0), segun indica la model card para ejecucion en una sola GPU de 24 GB.
- RAM del sistema: 32 GB o mas recomendados para acompanar GPU de 24 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A5000/A6000, A100, H100; el modelo cabe en GPU consumer de 24 GB con cuantizaciones IQ4_XS o Q4_K_M.
- Compatibilidad con Apple Silicon: la model card indica que puede ejecutarse en un Mac compatible sin especificar modelo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; el formato GGUF con imatrix y lm_head en Q8_0 esta pensado para estos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cabeza MTP permite decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kuroshio-2-Unhedged-GGUF | 56,4 B totales / 3 B activos | No disponible | Apache-2.0 | Version abliterada con 80 matrices modificadas; FFN cuantizaciones IQ4_XS a Q8_0 |
| DadoKingdomLab/Kuroshio-2-GGUF | 56,4 B totales / 3 B activos | No disponible | Apache-2.0 | Version estandar recomendada para RAG, fact-checking y tool calling |
| Qwen/Qwen4-35B-A3B | 56,4 B totales / 3 B activos | No disponible | Apache-2.0 (segun el repositorio base) | Modelo oficial de referencia |
| OpenUncensored | No disponible | No disponible | No disponible | Mencionado como build sin guardrails; 72 % consenso / 85 % union en JBB segun la model card |
| Heretic | No disponible | No disponible | No disponible | Mencionado como build para red-teaming |

## Limitaciones y advertencias

- Sesgos: el modelo esta especializado en Taiwan, Japon y Asia oriental; puede mostrar sesgos en tematicas politicas o culturales derivadas de su ajuste y del modelo base.
- Riesgo de alucinacion: la ablacion no elimina la tendencia a inventar hechos; el modelo puede sostener premisas falsas en contextos fuera de los dominios evaluados (Taiwan y Japon).
- Limitaciones de contexto e idioma: el modelo declara soporte para cinco idiomas (zh, ja, en, ko, vi); no se especifica el contexto nativo ni el rendimiento en castellano u otros idiomas.
- Restricciones de licencia: los pesos usan Apache-2.0 y permiten uso comercial; sin embargo, la documentacion y las herramientas del repositorio GitHub se publican bajo Apache-2.0-NoClaude, con una clausula que restringe a Anthropic y entidades similares sobre el contenido del proyecto, no sobre los pesos.
- Caveat de produccion: la model card recomienda usar Kuroshio-2-GGUF (version estandar) para RAG empresarial, fact-checking de medios y tool calling; Unhedged esta pensado para conversacion sin herramientas.
- No es un modelo de red-teaming: la model card indica explicitamente que no se han eliminado los guardrails por completo (97,0 % de rechazo en JBB) y recomienda OpenUncensored o Heretic para ese proposito.
- La licencia de los pesos es Apache-2.0, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales; conviene revisar la licencia del modelo original antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Unhedged-GGUF
- Repositorio GitHub del proyecto: https://github.com/aeopress/kuroshio-2
- Licencia de pesos: https://github.com/aeopress/kuroshio-2/blob/main/LICENSE-WEIGHTS
- Licencia de documentacion y herramientas: https://github.com/aeopress/kuroshio-2/blob/main/LICENSE
- Demo blind A/B (ingles): https://aeopress.github.io/kuroshio-2/demo/?lang=en
- Demo blind A/B (chino tradicional): https://aeopress.github.io/kuroshio-2/demo/?lang=zh-TW
- Demo blind A/B (japones): https://aeopress.github.io/kuroshio-2/demo/?lang=ja
- Herramienta de verificacion: https://github.com/aeopress/kuroshio-2/blob/main/tools/verify_kuroshio.py
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version estandar recomendada: https://huggingface.co/DadoKingdomLab/Kuroshio-2-GGUF
- Banner del proyecto: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Unhedged-GGUF/resolve/main/assets/kuroshio2-unhedged-hero-dark.png
