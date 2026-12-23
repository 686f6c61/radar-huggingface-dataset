# ggufvault/granite-4.2-8b-i1-GGUF

## Resumen

`ggufvault/granite-4.2-8b-i1-GGUF` es una cuantización en formato GGUF del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 8,79 mil millones de parámetros, arquitectura `GraniteForCausalLM`, con una ventana de contexto de 131.072 tokens y licencia Apache 2.0. El modelo base está orientado a conversación, razonamiento con etiquetas think y tool calling, y soporta ocho idiomas: inglés, alemán, español, francés, japonés, portugués, árabe y checo.

Esta versión concreta del repositorio aplica cuantizaciones no lineales de tipo `IQ4_NL` e `IQ4_XS` generadas con llama.cpp e imatrix, usando el corpus de calibración `bartowski_v6` (mezcla híbrida de chat, herramientas, código y cadena de pensamiento). El objetivo es ofrecer un paquete listo para ejecutar en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI, reduciendo el peso del modelo respecto a los pesos originales en safetensors.

Su relevancia práctica radica en que combina un contexto muy largo (128K) con capacidades de razonamiento y uso de herramientas en un tamaño de 8,8B parámetros que cabe en GPUs de consumo razonables cuando se cuantiza a 4 bits, y con una licencia permisiva que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con imatrix); los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en otro repo |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 10,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de la familia Granite 4.2 de IBM, con 8,79B parámetros y una ventana de contexto máxima de 131.072 tokens. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición exacta del dataset del modelo base ni si se aplicó RLHF o DPO; esos datos corresponden al modelo original `ibm-granite/granite-4.2-8b` y no están incluidos en la información proporcionada.

La innovación destacable de esta ficha es el proceso de cuantización: se emplean cuantizaciones no lineales compactas `IQ*` con protección de tensores de salida y embeddings en `Q8_0`, calibradas con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). El perfil de cuantización se denomina `sota_protect` y busca preservar la calidad en chat multi-turno, tool calling, matemáticas y código. La plantilla de chat es ChatML (estilo Qwen, preparada para razonamiento) con tokens de parada `<|im_end|>` y `<|im_start|>`, y la configuración de muestreo por defecto es `temperature=1.0`, `top_p=0.95`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con etiquetas think (modo thinking configurable mediante `enable_thinking` y `reasoning_effort`).
- Tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt.
- Razonamiento multi-paso y uso en flujos de agentes.
- Capacidades matemáticas (calibración con GSM8K) y de código (calibración con instrucciones Python).
- Multilingüe en ocho idiomas: inglés, alemán, español, francés, japonés, portugués, árabe y checo.
- Contexto largo de hasta 131.072 tokens para documentos extensos y conversaciones largas.
- Compatible con endpoints y con las principales herramientas de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 131.072 tokens, manteniendo el contexto de incidencias largas sin truncar.
- Asistentes con herramientas en local: al soportar tool calling con el formato `<tool_call>`, se puede integrar en agentes que consulten APIs, bases de datos o sistemas internos sin depender de la nube.
- Generación y revisión de código en producción: la calibración incluye instrucciones de código Python, y el modelo puede integrarse en pipelines de CI/CD para sugerencias, explicaciones o refactorizaciones.
- Razonamiento matemático y resolución de problemas: el modo thinking permite obtener cadenas de razonamiento antes de la respuesta final, útil en tutores o asistentes educativos.
- Análisis de documentos largos: con 128K de contexto se pueden resumir o extraer información de contratos, informes o manuales completos en una sola pasada.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con Ollama o llama.cpp y tener licencia Apache 2.0, es apto para entornos donde los datos no pueden salir de la organización.
- Soporte multilingüe en Europa: cubre español, francés, alemán, portugués, checo, árabe, japonés e inglés, adecuado para aplicaciones con usuarios en varios países.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantización IQ4_NL o IQ4_XS (aproximadamente 4-5 bits por peso), el modelo de 8,79B ocupa del orden de 5-6 GB de pesos, más overhead de contexto KV; con contexto largo la memoria adicional crece de forma significativa.
- GPU recomendadas: para contexto corto y cuantización 4 bits, una RTX 3060 de 12 GB o superior es suficiente; para contexto largo (decenas de miles de tokens) se recomienda RTX 4090 (24 GB) o GPUs de datacenter como A100 u H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más usando cuantizaciones IQ4; con contexto muy largo conviene 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| granite-4.2-8b (i1-GGUF, este repo) | 8,79B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantización con imatrix y protección de tensores |
| granite-4.2-8b (GGUF estándar, ggufvault) | 8,79B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base, K-quants estándar |
| ibm-granite/granite-4.2-8b (original) | 8,79B | 131.072 | Apache 2.0 | safetensors | Pesos completos sin cuantizar |
| granite-4.1-8b-base (lineage) | 8B aprox. | no disponible | Apache 2.0 | safetensors | Modelo base de la generación anterior |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión respecto a los pesos originales en safetensors; para tareas sensibles conviene validar con la versión Q8_0 o los pesos completos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en esta ficha.
- El contexto de 131.072 tokens es el máximo del modelo base, pero el uso real de contextos muy largos aumenta mucho el consumo de memoria KV y puede degradar la calidad.
- El soporte multilingüe está declarado para ocho idiomas, pero no se aportan métricas por idioma; el rendimiento en árabe o checo puede ser inferior al de inglés.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base de IBM por si hubiera condiciones adicionales no reflejadas en esta ficha.
- La model card de esta cuantización no documenta el proceso de entrenamiento del modelo base ni sus datos, por lo que no se pueden evaluar sesgos de entrenamiento desde esta fuente.
- El repositorio tiene pocas descargas (856) y cero likes en el momento de la consulta; conviene verificar la integridad de los archivos GGUF antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.2-8b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Lineage del modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/granite-4.2-8b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
