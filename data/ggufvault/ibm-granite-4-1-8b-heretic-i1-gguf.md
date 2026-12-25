# ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF

## Resumen
Este repositorio contiene versiones cuantizadas en formato GGUF del modelo IBM-granite-4.1-8b-heretic, un modelo de lenguaje de 8.380 millones de parámetros derivado de la familia Granite 4.1 de IBM y sometido a un proceso de "abliteration" (eliminación de mecanismos de rechazo). La cuantización la realiza el usuario ggufvault mediante llama.cpp con el método iMatrix (perfiles IQ4_NL e IQ4_XS), orientada a despliegue local en Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

El modelo base heretic-org/IBM-granite-4.1-8b-heretic hereda la arquitectura GraniteForCausalLM, con una ventana de contexto de hasta 131.072 tokens y licencia Apache 2.0. La variante heretic reduce drásticamente las negativas del modelo original: según la model card, pasa de 409/416 rechazos en el modelo original a 5/416, con una divergencia KL de 0.0285 respecto al original.

Es relevante ahora porque permite ejecutar localmente un modelo de 8B con contexto muy largo y menor censura en hardware de consumo, aunque con los riesgos de sesgo y alucinación propios de los modelos "abliterated".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 8.380.551.168 (8.38B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo GGUF estándar separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de 8.38B parámetros de la familia Granite 4.1 de IBM, cuantizado a GGUF mediante llama.cpp con cuantización no lineal IQ* y protección de tensores de salida y embedding en Q8_0 (perfil "sota_protect"). El corpus de calibración es bartowski_v6 (GGUFVault v6 Hybrid), una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático tipo chain-of-thought y código, compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

El modelo base heretic-org/IBM-granite-4.1-8b-heretic es una versión "abliterated"/"decensored" del modelo ibm-granite/granite-4.1-8b, en la que se ha modificado el modelo para reducir las negativas (refusals). No se dispone de información detallada sobre el método exacto de abliteración, datos de entrenamiento adicionales ni uso de RLHF/DPO en la información proporcionada.

## Capacidades
- Generación de texto conversacional en formato chat con plantilla Jinja2 embebida.
- Soporte de tool calling / function calling mediante etiquetas XML `<tools></tools>` y `<tool_call></tool_call>` según la plantilla del tokenizador.
- Uso de documentos como contexto (RAG) mediante etiquetas `<documents></documents>` en la plantilla.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos.
- Capacidad de código y matemáticas inferida del corpus de calibración y de la familia Granite.
- Comportamiento con mucho menos rechazo que el modelo original (5/416 vs. 409/416 negativas).
- Compatible con runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Multilingüismo: no disponible (los idiomas no están listados).

## Casos de uso
- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con contexto de 128K tokens, ejecutándose en Ollama o LM Studio sin dependencia de la nube.
- RAG sobre documentación extensa: la plantilla soporta documentos inyectados entre etiquetas `<documents>`, lo que permite responder preguntas citando el contexto sin superar 131K tokens.
- Agentes con tool calling: la plantilla Jinja2 define un protocolo JSON/XML para llamar a funciones, útil en pipelines de automatización locales.
- Generación de código en entornos de desarrollo: la mezcla de calibración incluye instrucciones de código Python (openai/gsm8k y alpaca), adecuada como copiloto en local con privacidad de datos.
- Investigación sobre seguridad y alignment: al tratarse de un modelo con negativas reducidas, es útil para estudiar comportamientos de rechazo frente a su versión original.
- Despliegue en hardware de consumo: al estar en GGUF IQ4, puede ejecutarse en GPU consumer con VRAM limitada, integrado en flujos de trabajo de desarrollo sin acceso a internet.

## Benchmarks y rendimiento
Los únicos datos disponibles en la model card son las métricas de fidelidad de la cuantización/abliteración respecto al original:

| Metrica | Este modelo (heretic) | Modelo original (ibm-granite/granite-4.1-8b) |
|---|---|---|
| Divergencia KL | 0.0285 | 0 (por definición) |
| Rechazos (refusals) | 5/416 | 409/416 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 4,5-5,5 GB para cuantización IQ4_XS/IQ4_NL de 8.38B parámetros; el repo ocupa 9.8 GB en total porque incluye varios archivos de cuantización.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para ejecución cómoda en local; A100/H100 no son necesarias y sobrepasan el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas con ≥ 6-8 GB de VRAM para IQ4, y ≥ 12 GB para mayor margen de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card no menciona vLLM ni TGI para esta cuantización.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/IBM-granite-4.1-8b-heretic (i1-GGUF) | 8.38B | 131.072 | apache-2.0 | Este modelo, cuantizado IQ con iMatrix |
| ggufvault/IBM-granite-4.1-8b-heretic-GGUF | 8.38B | 131.072 | apache-2.0 | Mismo modelo base con K-Quants estándar (Q8_0, Q4_K_M, etc.) |
| heretic-org/IBM-granite-4.1-8b-heretic | 8.38B | 131.072 | apache-2.0 | Modelo base sin cuantizar (safetensors) |
| ibm-granite/granite-4.1-8b | 8.38B | 131.072 | apache-2.0 | Modelo original de IBM con negativas altas (409/416) |

## Limitaciones y advertencias
- Al ser un modelo "abliterated", puede generar contenido sensible o inapropiado con mayor facilidad; debe revisarse su salida antes de exponerlo al usuario final.
- Riesgo de alucinación inherente a modelos de 8B; no se aportan benchmarks de precisión en la información disponible.
- No se especifican idiomas soportados; el rendimiento en castellano no está documentado.
- La reducción de rechazos (5/416) indica pérdida de mecanismos de seguridad; en producción debe combinarse con filtros externos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada la responsabilidad al operador.
- La cuantización IQ4 con protección de tensores introduce divergencia KL de 0.0285 frente al modelo base; puede degradar sutilmente la precisión en tareas complejas.

## Enlaces
- Repositorio HF: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF
- Modelo base heretic: https://huggingface.co/heretic-org/IBM-granite-4.1-8b-heretic
- Modelo original IBM: https://huggingface.co/ibm-granite/granite-4.1-8b
- Repo K-Quants estándar: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-GGUF
- Autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
