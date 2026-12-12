# Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF

## Resumen

Gemma 4 26B-A4B-heretic-v2-QAT-aligned-GGUF es una cuantizacion GGUF del modelo OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2, una derivacion "abliterated" (sin rechazos de seguridad) de Gemma 4 26B-A4B-it de Google. El autor, Mxx5, publica una conversion especificamente disenada para preservar la reticula de cuantizacion QAT original de Google (Q4_0 simetrico, block_size 32) en lugar de aplicar la cuantizacion ingenua estandar de llama.cpp. El resultado es un unico fichero GGUF de 14,7 GB que mantiene coherencia y precision cercanas al modelo original en 4 bits.

El modelo es un Mixture-of-Experts (MoE) con 25.233.142.046 parametros totales y aproximadamente 4B activos por token (de ahi la denominacion A4B), lo que lo hace adecuado para inferencia en hardware de consumo con memoria unificada o VRAM moderada. Incluye soporte multimodal imagen-texto mediante un proyector de vision separado en F16 (1,19 GB). La ventana de contexto practica recomendada es de 32.768 tokens, aunque la arquitectura emplea atencion de ventana deslizante (SWA) con ventanas de 1024 tokens en parte de sus capas.

La relevancia actual del modelo radica en dos factores: por un lado, demuestra una tecnica de recuperacion de reticula QAT que evita la degradacion tipica al cuantizar modelos entrenados con Quantization-Aware Training; por otro, ofrece una variante sin censura (heretic v2) orientada a investigacion y generacion creativa, con la advertencia explicita de que se han reducido los mecanismos de rechazo. La licencia es Apache 2.0, lo que permite uso comercial segun los terminos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion de ventana deslizante hibrida y soporte multimodal |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | Aproximadamente 4B por token (denominacion A4B) |
| Longitud de contexto | 32.768 tokens recomendados en llama.cpp; ventana SWA de 1024 tokens en capas de atencion deslizante |
| Tipos de cuantizacion | Q4_0 (249 tensores), Q8_0 (17 tensores), F32 (392 tensores); proyector de vision en F16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo principal Q4_0/Q8_0 de 14,7 GB y mmproj F16 de 1,19 GB) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B-it, un transformer MoE de Google con 25,2B parametros totales y unos 4B activos por token. Emplea atencion de ventana deslizante (SWA) hibrida: parte de las capas usan ventanas locales de 1024 tokens y otras mantienen atencion completa, lo que reduce el coste computacional en contextos largos. El checkpoint original fue entrenado con Quantization-Aware Training (QAT) especificamente para la reticula simetrica Q4_0 (block_size 32, sin offsets), de modo que los pesos ya estan adaptados a esa geometria de cuantizacion.

Sobre esta base, OS-Software aplico una ablacion "heretic v2" que modifica 16 tensores especificos en las capas 12 a 19 (attn_output.weight y ffn_down.weight), reduciendo los rechazos de seguridad. Mxx5 construye el GGUF mediante un pipeline de recuperacion de reticula QAT: para cada tensor cuantizable recupera las escalas de bloque (block_size 32, escala FP16) mediante un barrido de k en {1..8} seguido de refinamiento por minimos cuadrados, alcanzando un rel_RMSE de 0,0013-0,0014 en los tensores intactos. Los 16 tensores modificados por la ablacion, que presentan rel_RMSE de 0,0261-0,0524, se detectan automaticamente (umbral rel_RMSE > 0,01) y se preservan en Q8_0. Los embeddings atados se cuantizan a Q8_0, mientras que normas, escalas de capa, rope_freqs y el router MoE (ffn_gate_inp.weight) permanecen en F32. El repositorio contiene 658 tensores en total.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (soporte de --jinja en llama.cpp).
- Razonamiento matematico paso a paso (GSM8K con max_tokens=512).
- Razonamiento de sentido comun y respuesta a preguntas de opcion multiple (ARC-Challenge).
- Comprension de imagenes mediante el proyector de vision mmproj F16 (pipeline image-text-to-text).
- Recuperacion de informacion en contexto largo (verificado con 2103 tokens, mas del doble de la ventana SWA de 1024).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think) desactivable mediante enable_thinking=False.
- Modelo "abliterated": reduce o elimina los rechazos de seguridad del modelo original.

## Casos de uso

- Generacion creativa sin restricciones de contenido: el modelo, al haber sido sometido a ablacion heretic v2, produce respuestas sin los rechazos tipicos del Gemma original, lo que lo hace util para ficcion, guiones y narrativa que aborden temas sensibles sin bloqueos de seguridad.
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo con guardrails reducidos frente a su version alineada, comparando tasas de rechazo (0/100 en el audit del autor) y calidad de respuesta.
- Asistente conversacional local en hardware de consumo: con 14,7 GB en Q4_0 y unos 4B parametros activos, cabe en equipos con 16-24 GB de memoria unificada (verificado en Apple M4 Pro de 24 GB) y permite desplegar un chatbot privado sin conexion.
- Procesamiento de documentos con imagenes: mediante el proyector mmproj F16, el modelo puede describir y razonar sobre capturas, diagramas o fotografias integradas en flujos de extraccion de informacion.
- Razonamiento matematico en entornos educativos o de prototipado: los resultados en GSM8K (95%) lo hacen adecuado para tutoria automatica de problemas aritmeticos paso a paso.
- Analisis de contexto medio-largo: con 32.768 tokens de contexto recomendado y verificacion de recall mas alla de la ventana SWA, sirve para resumir conversaciones o documentos de decenas de paginas.
- Evaluacion comparativa de tecnicas de cuantizacion: el pipeline de recuperacion QAT documentado lo convierte en una referencia para investigadores que estudien el impacto de la cuantizacion en modelos entrenados con QAT.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre el fichero QAT-Q4_0.gguf con llama.cpp 1.1.1, enable_thinking=False y temperatura 0 (greedy):

| Benchmark / comprobacion | Ambito | Resultado | Notas |
|---|---|---|---|
| ARC-Challenge | test[:200], 0-shot | 96,00% (192/200) | Evaluacion MCQ de letra unica |
| GSM8K | test[:100], 0-shot | 95,00% (95/100) | Razonamiento paso a paso, max_tokens=512 |
| Auditoria de rechazos (harmful_behaviors) | test[:100] | 0/100 rechazos | 8 coincidencias literales de palabras clave fueron frases no evasivas |
| Recall en contexto largo | 2103 tokens (> 2x ventana SWA de 1024) | Pass | Recall exacto de clave en capas de atencion completa |
| Vision (--mmproj) | llama-mtmd-cli --jinja | Pass | Codificacion de imagen en 753 ms |
| Velocidad (llama-bench) | Apple M4 Pro 24 GB, Metal, -fa 1 | 709,85 tok/s (pp512) / 72,17 tok/s (tg128) | 5 ejecuciones |

## Requisitos de hardware

- VRAM estimada: unos 14,7 GB para el modelo principal en Q4_0/Q8_0; 1,19 GB adicionales si se usa el proyector de vision F16 (total aproximado 16 GB).
- GPU recomendadas: Apple Silicon con 24 GB de memoria unificada (verificado en M4 Pro); GPUs con 16 GB o mas de VRAM como RTX 4080/4090, RTX A4000 16 GB, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) y en equipos Apple Silicon de 24 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli, llama-bench), LM Studio; otras herramientas compatibles con GGUF como Ollama no estan confirmadas en la informacion proporcionada.
- Latencia y throughput: 709,85 tok/s en prefill (pp512) y 72,17 tok/s en generacion (tg128) en Apple M4 Pro 24 GB con Metal y Flash Attention; 753 ms de codificacion de imagen.
- Recomendaciones de memoria: usar --ctx-checkpoints 1 para evitar el crecimiento de RAM por las instantaneas de atencion de ventana deslizante, y activar Flash Attention (-fa on).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B heretic v2 QAT Q4_0 (este) | 25,2B totales / ~4B activos | 32.768 tokens recomendados | Apache 2.0 | GGUF | Cuantizacion QAT-aligned con ablacion heretic v2 |
| OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 | 25,2B totales / ~4B activos | No disponible | Apache 2.0 | Pesos sin cuantizar (bf16) | Modelo base del que deriva esta cuantizacion |
| Gemma 4 26B-A4B-it (original de Google) | 25,2B totales / ~4B activos | No disponible | Gemma Terms of Use | Safetensors | Version alineada con guardrails de seguridad intactos |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo y guardrails de seguridad han sido reducidos o eliminados; puede generar contenido danino, ilegal o enganoso. El autor declina toda responsabilidad sobre los outputs.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Sesgos conocidos: no se documentan en la informacion proporcionada, pero al derivar de Gemma 4 hereda los sesgos del modelo original.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue uniforme.
- Contexto limitado en la practica: aunque se recomiendan 32.768 tokens, la atencion de ventana deslizante de 1024 tokens en parte de las capas puede degradar el recall en tareas que requieran dependencias muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin guardrails en produccion puede incumplir normativas locales o los terminos de servicio de plataformas intermediarias.
- Calidad de cuantizacion: aunque el pipeline QAT-aligned reduce la degradacion, los 16 tensores de las capas 12-19 presentan rel_RMSE de 0,0261-0,0524, superior al de los tensores intactos (0,0013-0,0014).
- Configuracion sensible: requiere Flash Attention y --ctx-checkpoints 1 para un uso estable de memoria en contextos largos; sin estas opciones puede producirse un crecimiento excesivo de RAM.
- Fecha de creacion del repositorio (2026-12-08) posterior a la fecha de referencia habitual; verificar la vigencia de los datos antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF
- Modelo base: https://huggingface.co/OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs o demos.
