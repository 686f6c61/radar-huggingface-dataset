# ggufvault/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B-GGUF es la versión cuantizada en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 15.000 millones de parámetros totales y 2.500 millones activos por token, desarrollado por OpenBMB. Esta variante ha sido convertida y cuantizada por ggufvault mediante llama.cpp con cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo destaca por combinar una ventana de contexto de 524.288 tokens con una arquitectura MoE que reduce el coste computacional por token al activar solo una fracción de los parámetros. Está orientado a casos de uso on-device y edge AI, con soporte explícito de tool calling, conversación multi-turno y razonamiento de varios pasos mediante etiquetas think. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que permite evaluar rápidamente si el modelo encaja en un despliegue local con recursos limitados: la cuantización GGUF reduce el peso en disco y la VRAM necesaria respecto al modelo original en safetensors, manteniendo un contexto muy largo y capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (minicpm5_moe), transformer Mixture of Experts |
| Parametros totales | 15.002.556.640 (15,00 B) |
| Parametros activos | 2,5 B (según el nombre del modelo, A2.5B) |
| Longitud de contexto | 524.288 tokens (512 K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); IQ4_NL, IQ4_XS, IQ3_M disponibles en el repo i1-GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con capas Mixture of Experts (clase `MiniCPM5MoEForCausalLM`, tipo `minicpm5_moe`). Con 15.000 millones de parámetros totales y aproximadamente 2.500 millones activos por token, el coste de inferencia se acerca al de un modelo denso de ~2,5 B, lo que explica su orientación a edge AI y despliegue on-device. La ventana de contexto alcanza 524.288 tokens, lo que permite tareas de recuperación y razonamiento sobre documentos extensos.

Los datos de entrenamiento declarados en la model card incluyen los conjuntos openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code y openbmb/UltraData-SFT-2605. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La plantilla de chat es ChatML con soporte de modo thinking (etiquetas think) y de tool calling mediante bloques `<tool_call>` y `<function>`. Los parámetros de muestreo por defecto son temperature=1.0 y top_p=0.95.

La cuantización de esta variante se realizó con llama.cpp usando K-Quants estáticas y un corpus de calibración híbrido (`bartowski_v6`: chat multi-turno, tool calling, matemáticas CoT y código), con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento de varios pasos con modo thinking (etiquetas think) y cadena de pensamiento.
- Tool calling y function calling mediante bloques `<tool_call>` y `<function>`, con soporte de parámetros multilínea y CDATA.
- Soporte de agentes y multi-step reasoning, con plantilla Jinja2 que gestiona respuestas de herramienta (`<tool_response>`).
- Capacidades matemáticas y de código, respaldadas por los datasets UltraData-Math y UltraData-Code.
- Contexto largo de hasta 524.288 tokens para recuperación y resumen de documentos extensos.
- Capacidades multilingües limitadas a inglés y chino.
- Despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI; compatible con endpoints.
- No se declaran capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 524.288 tokens, lo que permite mantener el historial completo de una sesión larga y consultar documentación de producto sin truncar.
- Agentes con tool calling en local: gracias al soporte de `<tool_call>` y `<function>`, puede integrarse en un agente que consulte APIs, bases de datos o sistemas internos desde un portátil o estación de trabajo sin enviar datos a la nube.
- Generación de código en producción: su entrenamiento con UltraData-Code y su soporte de function calling lo hacen adecuado para asistentes de código integrados en IDE o pipelines de CI/CD que ejecuten linters y pruebas mediante herramientas.
- Razonamiento matemático asistido: el modo thinking con etiquetas think y el entrenamiento con UltraData-Math permiten resolver problemas paso a paso en entornos educativos o de análisis financiero.
- Resumen y QA sobre documentos extensos: la ventana de 512 K tokens permite procesar contratos, informes o bases de conocimiento completas en una sola pasada, con cuantización Q4_K_M para caber en GPUs de consumo.
- Despliegue edge/on-device: con 2,5 B parámetros activos y cuantizaciones Q4_K_M o Q5_K_M, el modelo puede ejecutarse en equipos con 8-16 GB de VRAM o incluso en CPU, útil para asistentes offline en dispositivos.
- Chat multilingüe inglés-chino: para equipos que operan en ambos idiomas, el modelo cubre conversación y generación en en y zh sin modelos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización y tamaño del repo de 28,4 GB para todas las variantes):
  - Q8_0: aproximadamente 16-18 GB de VRAM.
  - Q6_K: aproximadamente 13-15 GB de VRAM.
  - Q5_K_M: aproximadamente 11-13 GB de VRAM.
  - Q4_K_M: aproximadamente 9-11 GB de VRAM.
  - Las variantes IQ4_NL, IQ4_XS e IQ3_M del repo i1-GGUF reducen aún más el requisito, aunque no se dispone de cifras exactas.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para Q8_0; RTX 4080/4070 Ti (16 GB) para Q6_K y Q5_K_M; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 4070 Ti, RTX 4060 Ti 16 GB y RTX 3060 12 GB con cuantizaciones Q4_K_M o Q5_K_M; en CPU con llama.cpp también es viable gracias a los 2,5 B parámetros activos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints; el repo incluye plantilla Jinja2 lista para `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-GGUF (este) | 15 B totales / 2,5 B activos (MoE) | 524.288 | apache-2.0 | GGUF en HF; base en safetensors | Cuantizaciones Q8_0 a Q4_K_M e iQuants |
| openbmb/MiniCPM5-15B-A2.5B | 15 B totales / 2,5 B activos (MoE) | 524.288 | apache-2.0 | safetensors en HF | Modelo base sin cuantizar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al entrenarse con datasets web (Ultra-FineWeb) es previsible la presencia de sesgos de corpus.
- Riesgo de alucinación: como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en contextos largos o con tool calling complejo; se recomienda validación en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales declaradas.
- Caveats de cuantización: las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente el rendimiento respecto a Q8_0; el repo i1-GGUF ofrece iQuants con calibración ponderada, pero no se han publicado métricas comparativas.
- Contexto largo: aunque la ventana es de 524.288 tokens, no se han publicado evaluaciones de rendimiento en tareas de recuperación a esa longitud; el coste de atención crece con el contexto.
- Formato de tool calling: la plantilla Jinja2 usa etiquetas `<function>` y `<tool_call>`; es necesario respetar el formato exacto para que el modelo invoque herramientas correctamente.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares en la información disponible, lo que impide comparar objetivamente con alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de entrenamiento: openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code, openbmb/UltraData-SFT-2605 (en Hugging Face)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
