# ggufvault/MiniCPM5-2B-i1-GGUF

## Resumen

MiniCPM5-2B-i1-GGUF es una colección de cuantizaciones GGUF del modelo openbmb/MiniCPM5-2B, generada por el usuario ggufvault mediante llama.cpp con calibración iMatrix. El modelo base, desarrollado por OpenBMB, es un transformer de 2,52 mil millones de parámetros con arquitectura LlamaForCausalLM, ventana de contexto de 131.072 tokens y entrenamiento orientado a conversación, tool calling y despliegue en dispositivo.

La relevancia de esta versión radica en que empaqueta el modelo en cuantizaciones no lineales compactas (IQ4_NL, IQ4_XS, IQ3_M) con protección de tensores de salida y embeddings en Q8_0, lo que permite ejecutar un modelo de 2,52B con contexto largo en hardware de consumo y entornos edge. Incluye plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con llamadas a herramientas, lista para Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El repositorio se publica bajo licencia Apache 2.0, con soporte declarado de inglés y chino, y un tamaño total de 4,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parámetros totales | 2.516.756.480 (2,52B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (calibración iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio derivado); modelo base en safetensors según metadatos de transformers |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B emplea una arquitectura transformer decoder-only de tipo LlamaForCausalLM con 2,52B de parámetros. Los datos de entrenamiento declarados en las etiquetas del repositorio incluyen los datasets de OpenBMB Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605, lo que indica un pipeline de preentrenamiento con corpus web filtrado, datos matemáticos, código y una fase de ajuste supervisado. La model card del modelo base menciona ganancias de RL + OPD (on-policy distillation), aunque no se detallan hiperparámetros ni número de tokens en la información disponible.

Esta versión GGUF no modifica la arquitectura: aplica cuantización con llama.cpp usando una mezcla de calibración estratificada denominada bartowski_v6 (chat multi-turno, tool calling, chain-of-thought matemático y código, combinando calibration_datav5 de Bartowski, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca). Se protegen los tensores de salida y de embeddings en Q8_0 para reducir la degradación en tareas de generación y razonamiento.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (thinking) mediante etiquetas think en la plantilla de chat.
- Tool calling y function calling con formato XML (`<function name="...">`) y definiciones en `<tools>`.
- Razonamiento multi-paso orientado a agentes, con soporte de respuestas a herramientas (`<tool_response>`).
- Generación y asistencia de código, reforzada por los datos UltraData-Code y la calibración con instrucciones de Python.
- Razonamiento matemático, con datos UltraData-Math y GSM8K en la calibración.
- Capacidad multilingüe limitada a inglés y chino.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Despliegue en dispositivo (on-device / edge) gracias a las cuantizaciones IQ de bajo bit.

## Casos de uso

- Asistente de atención al cliente en local: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener el historial completo de un cliente y consultar documentación adjunta sin truncar.
- Agente con herramientas en entornos edge: el soporte nativo de tool calling en formato XML permite integrar el modelo en flujos que consultan APIs, bases de datos o sistemas internos desde dispositivos con recursos limitados.
- Generación de código asistida en IDE local: con 2,52B de parámetros y cuantización IQ4, el modelo cabe en GPU de consumo y puede ofrecer autocompletado y explicación de código sin enviar datos a la nube.
- Razonamiento matemático paso a paso: el modo thinking y la calibración con GSM8K lo hacen adecuado para tutores educativos o resolución de problemas con trazas intermedias.
- Procesamiento de documentos largos en chino e inglés: la ventana de 128K tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos.
- Chatbot embebido en aplicaciones de escritorio: la compatibilidad con Ollama, LM Studio y llama.cpp facilita distribuirlo como componente local en herramientas de productividad.
- Prototipado rápido de pipelines de agentes: al ser un modelo pequeño con plantilla ChatML y tool calling, sirve para validar arquitecturas de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio incluye una imagen de ganancias de RL + OPD copiada del modelo base, pero no presenta cifras numéricas de MMLU, HumanEval, GSM8K ni otros benchmarks en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para IQ3_M, 2-2,5 GB para IQ4_XS y 2,5-3 GB para IQ4_NL, incluyendo overhead de contexto (el contexto de 128K completo requiere KV cache adicional proporcional a la longitud usada).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para cuantizaciones IQ4; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque el modelo está claramente orientado a GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650 4GB, RTX 3050, RTX 4060, etc.) para cuantizaciones IQ4; IQ3_M podría caber en 3 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio también declara compatibilidad con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-i1-GGUF (este) | 2,52B | 131.072 | Apache 2.0 | GGUF en HF; base en safetensors | Cuantizaciones IQ con iMatrix, tool calling, en/zh |
| openbmb/MiniCPM5-2B (base) | 2,52B | 131.072 | Apache 2.0 | HF (safetensors) | Modelo original sin cuantizar |
| ggufvault/MiniCPM5-2B-GGUF | 2,52B | 131.072 | Apache 2.0 | GGUF en HF | Cuantizaciones K estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría (por ejemplo, Qwen2.5-3B o Llama-3.2-3B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con corpus web (Ultra-FineWeb) es esperable cierto sesgo de dominio, pero no se documenta.
- Riesgo de alucinación: inherente a modelos de 2,52B; la cuantización IQ3_M puede incrementar la degradación en tareas de razonamiento y matemáticas.
- Limitaciones de contexto o idioma: solo inglés y chino declarados; no hay soporte documentado para español ni otros idiomas. El contexto de 128K puede degradar la calidad en usos reales si no se ajusta la configuración de KV cache.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar los términos del modelo base y de los datasets de entrenamiento.
- Caveats para producción: las cuantizaciones IQ son no lineales y pueden perder precisión frente a Q4_K_M en tareas sensibles; la calibración iMatrix está orientada a un mix concreto (chat, tool, código, CoT) y puede no ser óptima para dominios muy específicos. La plantilla de chat requiere `--jinja` en llama.cpp para el soporte completo de tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniCPM5-2B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio de cuantizaciones K estándar: https://huggingface.co/ggufvault/MiniCPM5-2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
