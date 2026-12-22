# ggufvault/granite-4.0-h-1b-i1-GGUF

## Resumen

`ggufvault/granite-4.0-h-1b-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo `ibm-granite/granite-4.0-h-1b` de IBM, generadas por el usuario ggufvault con llama.cpp. El modelo base es un transformer híbrido MoE de 1,46 mil millones de parámetros con una ventana de contexto de 131.072 tokens, orientado a generación de texto conversacional y con soporte explícito de tool calling y documentos en su plantilla de chat.

Este repositorio concreto ofrece cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) calibradas con un corpus híbrido de chat, tool calling, código y razonamiento matemático (bartowski_v6), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Es relevante porque permite ejecutar un modelo con contexto de 128K y arquitectura MoE híbrida en hardware de consumo, algo poco habitual en modelos de este tamaño.

La licencia Apache 2.0 y la compatibilidad con endpoints estándar de transformers facilitan su integración tanto en prototipos como en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (transformer híbrido MoE) |
| Parametros totales | 1.461.538.368 (1,46B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (protección Q8_0 en tensores de salida y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `GraniteMoeHybridForCausalLM`, una variante híbrida de mezcla de expertos (MoE) desarrollada por IBM dentro de la familia Granite 4.0. La denominación "hybrid" indica la combinación de capas de atención con capas de estado recurrente o lineal, aunque la información disponible no detalla la proporción exacta ni el número de expertos activos por token. El modelo cuenta con 1,46B de parámetros totales y una ventana de contexto de 131.072 tokens.

El repositorio no documenta los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se detalla es el proceso de cuantización: las cuantizaciones IQ se calibraron con el corpus `bartowski_v6`, una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientada a preservar calidad en chat multi-turno, tool calling, razonamiento matemático y código. Se aplica protección Q8_0 a los tensores de salida y de embeddings para mitigar la degradación típica de las cuantizaciones agresivas.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla Jinja2 embebida en el GGUF.
- Tool calling y function calling mediante etiquetas XML `<tools>` y `<tool_call>`, con soporte para múltiples herramientas en una misma consulta.
- Uso de documentos externos: la plantilla permite inyectar documentos en etiquetas `<documents>` para respuestas ancladas a fuentes.
- Razonamiento matemático y de cadena de pensamiento (el corpus de calibración incluye GSM8K y CoT).
- Generación de código (corpus de calibración con instrucciones Python).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Modo "thinking": no disponible explícitamente; no se mencionan etiquetas think en la model card.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Asistente conversacional local: con 131.072 tokens de contexto, el modelo puede mantener conversaciones extensas con historial completo en un portátil con GPU de consumo usando cuantización IQ4_XS (aproximadamente 1 GB de pesos).
- Agente con tool calling en entornos de escritorio: la plantilla soporta múltiples herramientas en formato JSON dentro de etiquetas XML, lo que permite integrarlo en asistentes locales tipo Open WebUI que ejecutan funciones del sistema (ficheros, búsqueda, cálculo).
- Generación de código asistida en IDE: la cuantización IQ4_NL calibrada con instrucciones Python mantiene calidad razonable para autocompletado y explicación de fragmentos en entornos con recursos limitados.
- Resumen y QA sobre documentos largos: la combinación de ventana de 128K y soporte de etiquetas `<documents>` permite construir pipelines de preguntas y respuestas sobre contratos, manuales o informes sin dividir el texto.
- Tutor matemático offline: el corpus de calibración incluye GSM8K, por lo que el modelo es adecuado para resolver problemas aritméticos paso a paso en aplicaciones educativas sin conexión.
- Prototipado rápido en CI/CD: al ser GGUF compatible con llama.cpp y Ollama, puede desplegarse en contenedores ligeros para pruebas de integración de agentes antes de escalar a modelos mayores.
- Chatbot de atención al cliente con contexto largo: la ventana de 128K permite incluir el historial completo de una sesión y documentación de producto en el mismo prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio de cuantización no incluye métricas comparativas (MMLU, HumanEval, GSM8K u otras) ni del modelo base ni de las versiones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,5 GB para cuantizaciones IQ3_M e IQ4_XS, y en torno a 1,5-2 GB para IQ4_NL, incluyendo overhead de contexto KV cache (que crece con la longitud de contexto; a 128K puede requerir varios GB adicionales).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente para contextos moderados; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen amplio. En entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en práctica totalidad de GPU con 4 GB o más, y también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); también es compatible con endpoints de transformers por los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-4.0-h-1b (este repo, cuantizado) | 1,46B | 131.072 | Apache 2.0 | GGUF en HF |
| granite-4.0-h-1b (base, IBM) | 1,46B | 131.072 | Apache 2.0 | safetensors en HF |
| granite-4.0-h-1b-GGUF (K-quants estándar) | 1,46B | 131.072 | Apache 2.0 | GGUF en HF |
| Modelos comparables de ~1-2B (p. ej. Llama 3.2 1B, Qwen2.5 1.5B) | ~1-1,5B | 32K-128K según modelo | licencias variables | GGUF y safetensors |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo base de IBM con licencia Apache 2.0, se recomienda auditar sesgos antes de uso en producción.
- Riesgo de alucinación: inherente a modelos de 1,46B; la plantilla de documentos sugiere mitigarlo anclando respuestas a fuentes, pero no garantiza veracidad.
- Limitaciones de contexto o idioma: el contexto máximo es 131.072 tokens, pero el uso real a longitudes extremas puede degradar la calidad y aumentar el consumo de VRAM por KV cache. Los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: las cuantizaciones IQ3_M e IQ4_XS sacrifican precisión frente a Q4_K_M o superiores; para tareas sensibles conviene usar la variante K-quants estándar del repositorio hermano. El repositorio tiene 0 likes y 1.484 descargas, por lo que la validación comunitaria es limitada.
- La model card del repositorio de cuantización no detalla el proceso de entrenamiento del modelo base ni métricas de evaluación; cualquier decisión de producción debería contrastarse con la documentación de IBM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.0-h-1b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Modelo base (base): https://huggingface.co/ibm-granite/granite-4.0-h-1b-base
- Repositorio K-quants estándar: https://huggingface.co/ggufvault/granite-4.0-h-1b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
