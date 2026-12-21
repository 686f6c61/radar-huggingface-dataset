# litert-community/tamengnusa-qwen3-4b-guard-litert-lm

## Resumen

TamengNusa Qwen3-4B Guard es un modelo de lenguaje de 4.000 millones de parámetros derivado de Qwen3-4B-Instruct-2507 y ajustado mediante LoRA para actuar como salvaguarda (guardrail) frente a amenazas digitales en indonesio: apuestas online (judol), estafas, phishing mediante APK y protección de datos personales conforme a la ley indonesia UU-PDP. Lo publica la comunidad litert-community a partir del adaptador ridloabelian/tamengnusa-qwen3-4b-guard-lora, y se distribuye empaquetado en un único archivo `.litertlm` de 2.188,66 MB para ejecución 100 % offline en Android, iOS, escritorio y Google AI Edge Gallery.

El interés de esta ficha radica en que combina un ajuste de seguridad especializado en un dominio concreto (seguridad digital indonesia) con un formato de despliegue orientado a dispositivo final, cuantizado en INT4 por bloques (grupo 32) con activaciones FP32. Es un ejemplo representativo del ecosistema LiteRT-LM de Google para llevar LLMs a móviles sin conexión, aunque con una ventana de contexto muy reducida (2.048 tokens) y sin datos públicos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos cuantizados y empaquetados en formato LiteRT-LM |
| Parametros totales | 4B (aproximadamente 4.000 millones, según el modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (`cache_length=2048`, `prefill_lengths=[128]`) |
| Tipos de cuantizacion | INT4 por bloques con group size 32 y activaciones FP32 (`dynamic_wi4b32_afp32`) |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (archivo único autocontenido para LiteRT-LM); el repo ocupa 4,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.000 millones de parámetros con capacidad de razonamiento en modo thinking (etiquetas think) y soporte multilingüe. Sobre esa base se aplicó un ajuste LoRA (ridloabelian/tamengnusa-qwen3-4b-guard-lora) orientado a clasificación y análisis de contenido fraudulento en indonesio: apuestas online, estafas, phishing por APK y detección de datos personales bajo la UU-PDP. El adaptador se fusionó con la base y el resultado se exportó a LiteRT-LM.

El proceso de exportación aplica cuantización dinámica `dynamic_wi4b32_afp32` (INT4 por bloques de 32 con activaciones en FP32) y externaliza el embedder, generando un archivo `tamengnusa_qwen3_4b_guard_wi4b32.litertlm` de 2.188,66 MB con SHA-256 `3506c7b7db8389d214cf494f58ac12da66ad094a167a61bb4b5baac38e581747`. Según la model card, el entrenamiento se realizó con datasets sintéticos clean-room y públicos de seguridad digital indonesia (ridloabelian/tamengnusa-bench), libres de PII. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y análisis de contenido en indonesio e inglés.
- Clasificación de mensajes como indicio de apuestas online (judol) o fraude.
- Detección de estafas y phishing distribuido mediante APK.
- Identificación de datos personales (PII) en el marco de la UU-PDP indonesia.
- Modo de razonamiento heredado de Qwen3-Instruct (etiquetas think).
- Ejecución 100 % offline en dispositivo, sin llamadas a red.
- Integración con Google AI Edge Gallery en Android e iOS mediante sideload del archivo `.litertlm`.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Filtrado de mensajes en apps de mensajería: el modelo analiza el texto entrante y devuelve una etiqueta de riesgo (judol, estafa, phishing) para bloquear o advertir al usuario en tiempo real, sin enviar datos a servidores externos.
- Protección de usuarios móviles frente a enlaces y APK sospechosos: integrado en un asistente de seguridad en Android, evalúa la descripción del archivo o del enlace antes de la instalación.
- Cumplimiento de la UU-PDP en formularios y chats: detecta PII (NIK, números de teléfono, direcciones) antes de que el usuario los comparta o los envíe a un backend.
- Moderación de contenido en plataformas locales indonesias: clasifica publicaciones y comentarios para retirar promociones de apuestas online, aprovechando el ajuste específico del dominio.
- Asistente de seguridad para banca y fintech: analiza transcripciones de conversaciones con clientes para señalar intentos de ingeniería social o suplantación.
- Despliegue en kioscos o dispositivos sin conectividad: gracias al archivo único `.litertlm` y la ejecución offline, funciona en entornos con red restringida (zonas rurales, dispositivos corporativos aislados).
- Evaluación de calidad de datasets de seguridad: se puede usar como clasificador de referencia para etiquetar corpus indonesios de fraude y comparar contra reglas heurísticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una prueba de humo en CPU con `litert-lm-api==0.21.0` que finalizó correctamente en 22,6 segundos, sin métricas de precisión, latencia por token ni comparación con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo cuantizado ocupa 2.188,66 MB; se recomienda al menos 3 GB de RAM libre en dispositivo para cargar el modelo y la caché de 2.048 tokens.
- GPU recomendadas: no se especifican; el runtime LiteRT-LM está pensado para aceleración en CPU, GPU móvil (Adreno, Mali) y NPU en Android e iOS.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM si se ejecuta mediante un runtime compatible; el formato `.litertlm` está orientado a dispositivo, no a servidor.
- Opciones de despliegue: `litert-lm` (CLI y API Python, versión 0.21.0 verificada), Google AI Edge Gallery en Android/iOS, y el runtime LiteRT de Google AI Edge. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: único dato disponible, 22,6 s para una prueba de humo en CPU con `litert-lm-api==0.21.0`; no hay cifras de tokens por segundo ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| TamengNusa Qwen3-4B Guard | 4B | 2.048 | `.litertlm` | Apache 2.0 | Guardrail seguridad digital indonesia, on-device |
| Qwen3-4B-Instruct-2507 | 4B | Hasta 32.768 (según documentación de Qwen3) | safetensors, GGUF | Apache 2.0 | Propósito general, multilingüe |
| Qwen3-4B (base sin ajuste) | 4B | Hasta 32.768 | safetensors | Apache 2.0 | Propósito general |

La comparativa se limita al modelo base porque no se han identificado en la información disponible otros guardrails indonesios del mismo tamaño empaquetados en LiteRT-LM. Frente a Qwen3-4B-Instruct-2507, TamengNusa reduce la ventana de contexto a 2.048 tokens y añade un ajuste específico de seguridad, a cambio de perder generalidad.

## Limitaciones y advertencias

- Contexto muy limitado (2.048 tokens): no apto para documentos largos, conversaciones extensas ni análisis de historiales completos.
- Solo indonesio e inglés: el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Sin benchmarks públicos: no hay evidencia cuantitativa de precisión en detección de judol, phishing o PII; las métricas de falsos positivos y negativos son desconocidas.
- Riesgo de alucinación inherente a un modelo de 4B: puede clasificar erróneamente mensajes legítimos o inventar justificaciones en sus explicaciones.
- Especialización estrecha: el ajuste está orientado a amenazas digitales indonesias; su uso como asistente general puede degradar la calidad respecto a la base Qwen3-4B.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar el modelo antes de desplegarlo en producción.
- Dependencia del runtime LiteRT-LM 0.21.0: el archivo `.litertlm` no es portable a otros runtimes sin conversión.
- La model card afirma que el entrenamiento está libre de PII, pero no aporta metodología verificable.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta: madurez y adopción nulas.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/tamengnusa-qwen3-4b-guard-litert-lm
- Adaptador LoRA base: https://huggingface.co/ridloabelian/tamengnusa-qwen3-4b-guard-lora
- LiteRT (Google AI Edge): https://developers.google.com/edge/litert
- LiteRT-LM overview: https://developers.google.com/edge/litert-lm/overview
- Repositorio LiteRT en GitHub: https://github.com/google-ai-edge/litert
- LiteRT.org: https://litert.org/
- Comunidad LiteRT en Hugging Face: https://huggingface.co/litert-community
