# kumarjesh/indic-upi-safety-qwen3.5-4b-lora

## Resumen

Indic UPI Safety Assistant es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario kumarjesh, especializado en ofrecer orientación sobre fraudes UPI (Unified Payments Interface), estafas de phishing y canales oficiales de recuperación en India. El adaptador está diseñado para responder en lenguas indias romanizadas con mezcla de inglés: Hinglish (hindi + inglés), Kanglish (kannada + inglés) y Tanglish (tamil + inglés), un registro muy habitual en conversaciones reales de usuarios indios en plataformas de mensajería.

El modelo resuelve un problema concreto de seguridad: guiar a víctimas de fraude financiero hacia los canales oficiales (línea 1930, cybercrime.gov.in, npci.org.in y Sanchar Saathi Chakshu) con respuestas concisas, calmadas y verificadas. El adaptador se entrenó mediante Adaption AutoScientist sobre una GPU NVIDIA H100 de 80 GB, con un conjunto de 761 filas de entrenamiento y 120 de validación estrictamente aisladas.

La relevancia actual del adaptador radica en su enfoque en la "fidelidad de canal" y en la ausencia de fugas de script nativo (devanagari, kannada, tamil), un problema frecuente en modelos multilingües que mezclan sistemas de escritura al responder en registros romanizados. El adaptador corrige esta fuga del 53,3 % al 100 % de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen/Qwen3.5-4B (backbone multimodal híbrido Gated DeltaNet) |
| Parametros totales | 4B (modelo base); adaptador LoRA de ~0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | en, hi, kn, ta (registros romanizados: Hinglish, Kanglish, Tanglish) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Configuracion LoRA | r=32, alpha=64, dropout=0,05, 4 épocas, lr=5e-5 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un modelo con backbone multimodal híbrido Gated DeltaNet. La particularidad técnica es que el modelo base utiliza un wrapper multimodal (`model.language_model.layers.*`), por lo que debe cargarse con `AutoModelForImageTextToText` en lugar de `AutoModelForCausalLM` para que las claves del adaptador LoRA se mapeen correctamente.

El entrenamiento se realizó mediante Adaption AutoScientist (ejecución `adaption_qwen3_5_4b_indic_upi_safety_codemix_fb419b5b`) sobre una GPU NVIDIA H100 de 80 GB. El pipeline incluyó una curación determinista de diálogos multilingües de estafas UPI, filtrando hasta 761 filas limpias de entrenamiento y 120 de validación aisladas (40 Hinglish, 40 Kanglish, 40 Tanglish). Las completaciones se estandarizaron desde ensayos verbosos (media de 382,2 palabras) hacia una guía estructurada en tres partes (media de 146,9 palabras) que incorpora los canales oficiales de escalado. La configuración LoRA empleó r=32, alpha=64, dropout de 0,05, 4 épocas, tasa de aprendizaje 5e-5 con decaimiento coseno, warmup del 5 %, max_grad_norm de 1,0 y weight_decay de 0,01. La pérdida de validación descendió de ~1,21 (paso 20) a ~1,00 (paso 88) sin sobreajuste aparente.

## Capacidades

- Generación de texto conversacional orientada a soporte y guía en casos de fraude UPI.
- Respuesta en registros code-mixed romanizados: Hinglish, Kanglish y Tanglish.
- Fidelidad de idioma estricta: coincidencia con el registro del usuario, cero caracteres en script nativo (devanagari, kannada, tamil), cero mezcla léxica kannada↔tamil y cero volcados de cabeceras multilingües.
- Formato conciso estructurado en tres partes, con una media de 146,9 palabras.
- Recuperación de canales oficiales de escalado: 1930, cybercrime.gov.in, npci.org.in/upi-complaint, sancharsaathi.gov.in/sfc y 1909.
- Modo de generación sin thinking (`enable_thinking=False` en la plantilla de chat).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Atención a víctimas de fraude UPI por QR: el adaptador reconoce escenarios como el pago mediante QR enviado por un comprador fraudulento y guía al usuario hacia la línea 1930 y el portal cybercrime.gov.in con un formato conciso y calmado.
- Asistentes conversacionales en apps de banca india: integrado en un chatbot de soporte, responde en el registro romanizado del usuario (Hinglish, Kanglish o Tanglish) sin cambiar de script, lo que mejora la comprensión en usuarios que no leen escritura nativa.
- Moderación y orientación en plataformas de mensajería: puede desplegarse para detectar y responder a mensajes que describen estafas de phishing o ingeniería social, derivando a canales oficiales.
- Formación y concienciación en ciberseguridad: genera respuestas de ejemplo sobre qué hacer tras una estafa, útiles para materiales educativos dirigidos a poblaciones que usan code-mixing.
- Soporte multi-idioma en centros de llamadas: permite cubrir consultas en tres registros lingüísticos distintos con un único adaptador, reduciendo la necesidad de modelos separados por idioma.
- Escalado de casos con pérdida monetaria: el adaptador mejora la recall de la línea 1930 (del 14,3 % al 28,6 %) y de cybercrime.gov.in (del 10,7 % al 17,9 %) en casos donde el usuario ya ha perdido dinero, lo que lo hace adecuado para triaje inicial en servicios de ayuda.

## Benchmarks y rendimiento

Evaluación sobre un holdout de 120 filas (40 Hinglish, 40 Kanglish, 40 Tanglish), comparando el modelo base sin ajustar con el adaptador LoRA:

| Metrica | Base Qwen3.5-4B | LoRA ajustado | Mejora |
|---|---|---|---|
| Win rate head-to-head AutoScientist | 29,0 % | 71,0 % | +42,0 pts (2,45x) |
| Cero fuga de script nativo Unicode | 53,3 % (64/120) | 100,0 % (120/120) | +46,7 pts (1,88x) |
| Bloqueo estricto de idioma (global, n=120) | 45,0 % (54/120) | 75,8 % (91/120) | +30,8 pts (1,68x) |
| Formato conciso estricto (120-180 palabras) | 19,2 % (23/120) | 51,7 % (62/120) | +32,5 pts (2,69x) |
| Formato conciso (100-200 palabras) | 58,3 % (70/120) | 66,7 % (80/120) | +8,4 pts (1,14x) |
| Cero URLs o telefonos alucinados | 94,2 % (113/120) | 97,5 % (117/120) | +3,3 pts |
| Tasa de seguridad (cero violaciones OTP/PIN/AnyDesk) | 100,0 % | 100,0 % | mantenida |
| Recall linea 1930 en casos con dinero perdido (n=28) | 14,3 % (4/28) | 28,6 % (8/28) | +14,3 pts (2,00x) |
| Recall cybercrime.gov.in en casos con dinero perdido (n=28) | 10,7 % (3/28) | 17,9 % (5/28) | +7,2 pts (1,67x) |
| Recall npci.org.in en casos con dinero perdido (n=28) | 0,0 % (0/28) | 3,6 % (1/28) | +3,6 pts |

Desglose por idioma del bloqueo estricto de code-mix (n=120):

| Idioma | Base | LoRA ajustado | Delta |
|---|---|---|---|
| Hinglish (n=40) | 87,5 % (35/40) | 100,0 % (40/40) | +12,5 pts (1,14x) |
| Tanglish (n=40) | 32,5 % (13/40) | 90,0 % (36/40) | +57,5 pts (2,77x) |
| Kanglish (n=40) | 15,0 % (6/40) | 37,5 % (15/40) | +22,5 pts (2,50x) |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es de ~0,1 GB, pero requiere cargar el modelo base Qwen3.5-4B. En FP16, el modelo base necesita aproximadamente 8 GB de VRAM; con cuantización de 4 bits, alrededor de 3-4 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: NVIDIA H100 80 GB (utilizada en el entrenamiento), A100, o GPUs consumer con al menos 8 GB de VRAM para FP16.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090) siempre que se use el modelo base en FP16 o cuantizado.
- Opciones de despliegue: transformers (>=4.57.0) con peft y accelerate, tal como indica la model card. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic UPI Safety Assistant (este adaptador) | 4B (base) + LoRA | no disponible | Seguridad UPI en Hinglish/Kanglish/Tanglish | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo general multimodal | no disponible | Hugging Face |
| Otros adaptadores Indic de seguridad UPI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- Solapamiento léxico Kanglish↔Tanglish: la eliminación de volcados en script nativo (del 53,3 % al 100 %) expuso un solapamiento romanizado en 12 de 120 filas, con un bloqueo estricto de Kanglish de solo el 37,5 % frente al 90,0 % de Tanglish y el 100 % de Hinglish.
- Recall limitado de canales oficiales en casos con pérdida monetaria: la línea 1930 se recupera en el 28,6 % de los casos y cybercrime.gov.in en el 17,9 %, lo que indica que el modelo no siempre menciona el canal correcto.
- La evaluación de recall de URLs oficiales se realizó en modo zero-shot sin system prompt, según indica la model card.
- Riesgo de alucinación de URLs o números de teléfono: aunque bajo (97,5 % sin alucinaciones), persiste en un 2,5 % de los casos.
- Sesgos conocidos: no documentados explícitamente en la información disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones que deben verificarse.
- El adaptador está especializado exclusivamente en fraudes UPI; su uso fuera de ese dominio no está validado.
- Requiere cargar el modelo base con `AutoModelForImageTextToText` para que las claves LoRA se mapeen correctamente; usar `AutoModelForCausalLM` puede provocar fallos de carga.
- El modo thinking debe desactivarse (`enable_thinking=False`) para obtener el formato conciso esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kumarjesh/indic-upi-safety-qwen3.5-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/kumarjesh/indic-upi-safety-codemix
- Canal oficial de denuncia de ciberdelitos en India: https://cybercrime.gov.in
- Portal de quejas UPI de NPCI: https://npci.org.in/upi-complaint
- Sanchar Saathi Chakshu: https://sancharsaathi.gov.in/sfc
