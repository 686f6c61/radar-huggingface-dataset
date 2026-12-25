# ggufvault/Prism-4B-Torchlight-1213-i1-GGUF

## Resumen

Prism-4B-Torchlight-1213-i1-GGUF es el conjunto de cuantizaciones GGUF en formato IQ (i1-GGUF, generadas con imatrix) del modelo saurabh4269/Prism-4B-Torchlight-1213, publicado por ggufvault el 13 de diciembre de 2026 y actualizado el 24 de diciembre de 2026. El modelo base es un fine-tuning de Qwen/Qwen3-4B-Instruct-2507, orientado a generacion de texto conversacional y a extraccion de informacion estructurada en JSON, con una plantilla de chat ChatML personalizada muy detallada que guia la salida hacia esquemas JSON estrictos.

El repositorio ofrece tres variantes de cuantizacion (IQ4_NL, IQ4_XS e IQ3_M) construidas con llama.cpp y protegidas con tensores Q8_0 en capas de salida y embeddings, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Con 4,02 mil millones de parametros y una ventana de contexto maxima de 262.144 tokens, el modelo es relevante para desarrolladores que necesitan procesar documentos largos y extraer datos estructurados en hardware de consumo sin depender de APIs en la nube.

La licencia Apache 2.0 permite uso comercial, y el modelo procede de la familia Qwen3, lo que implica soporte multilingue amplio (aunque el repositorio no declara la lista concreta de idiomas soportados). El tamaño total del repositorio es de 6,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decodificador) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | No disponible (procedente de Qwen3, normalmente multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decodificador denso de 4,02B parametros con ventana de contexto de 262.144 tokens. El modelo base saurabh4269/Prism-4B-Torchlight-1213 deriva de Qwen/Qwen3-4B-Instruct-2507, aunque no se han publicado detalles sobre los datos o el metodo de ajuste del fine-tuning (RLHF, DPO u otros) en la informacion disponible.

Las cuantizaciones de este repositorio se han generado con llama.cpp usando cuantizacion no lineal IQ con proteccion de tensores en capas de salida y embeddings (Q8_0). La calibracion emplea el corpus bartowski_v6 (GGUFVault v6 Hybrid) compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). El perfil de cuantizacion es "sota_protect" con referencia bartowski_v6. La plantilla de chat ChatML personalizada incluida en el GGUF contiene logica Jinja2 para extraccion de facturas y normalizacion de importes, lo que indica un ajuste especifico para tareas de extraccion estructurada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Extraccion de informacion estructurada en JSON con esquema estricto (claves ordenadas, normalizacion de fechas a YYYY-MM-DD, importes sin unidades ni comas).
- Soporte de tool calling y function calling mediante las etiquetas `<tool_call>` y JSON de argumentos.
- Razonamiento en cadena (chain-of-thought) y matematicas: el corpus de calibracion incluye openai/gsm8k, lo que sugiere capacidad para problemas aritmeticos de varios pasos.
- Generacion de codigo: el corpus incluye iamtarun/python_code_instructions_18k_alpaca, orientado a instrucciones de codigo Python.
- Capacidad multilingue heredada de Qwen3 (lista de idiomas no disponible en el repositorio).
- Procesamiento de documentos largos gracias a 256K tokens de contexto.

## Casos de uso

- Extraccion de datos de facturas y documentos financieros: la plantilla Jinja2 del modelo normaliza importes, calcula totales y devuelve JSON compacto con un esquema fijo, adecuado para pipelines de contabilidad automatizados sobre documentos escaneados.
- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con ChatML y hasta 262.144 tokens de contexto, permitiendo incorporar el historial completo del cliente y bases de conocimiento extensas.
- Automatizacion con agentes y tool calling: el soporte nativo de llamadas a herramientas permite integrar el modelo en flujos multi-paso que consultan APIs externas y resuelven tareas complejas.
- Generacion de codigo en entornos de desarrollo local: al ejecutarse en GGUF con llama.cpp, puede integrarse en asistentes de IDE sobre hardware de consumo sin enviar codigo a la nube.
- Procesamiento de contratos y documentos legales largos: la ventana de 256K tokens permite analizar documentos extensos completos en una sola pasada y extraer clausulas relevantes en formato JSON.
- Extraccion de informacion de informes o paginas web: combinado con un parser de HTML o PDF, el modelo puede convertir contenido no estructurado en registros JSON validos para bases de datos.
- Razonamiento matematico asistido: los datos de calibracion incluyen GSM8K, por lo que el modelo es adecuado para resolver problemas aritmeticos con pasos intermedios visibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B parametros): aproximadamente 3,5-4,5 GB en IQ4_NL/IQ4_XS, en torno a 2,5-3 GB en IQ3_M, segun el tamaño de contexto y el cache KV.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, RTX 4070 Ti o superiores para inferencia rapida con contexto largo; A100 o H100 para servicios en produccion con alta concurrencia.
- Puede ejecutarse en GPU de consumo: si, cabe con holgura en tarjetas de 8 GB o mas (RTX 3060 8GB, RTX 4060 8GB) y es posible ejecutarlo parcialmente en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun los tags del repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la compresion IQ4 con imatrix y proteccion Q8_0 en embeddings/salida busca un equilibrio entre calidad y velocidad, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Calidad en extraccion JSON |
|---|---|---|---|---|---|
| Prism-4B-Torchlight-1213-i1-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF (IQ3_M, IQ4_NL, IQ4_XS) | Ajustado especificamente con plantilla de extraccion JSON |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262.144 (heredado) | Apache 2.0 | safetensors, GGUF | Generico; sin plantilla especializada |
| Llama 3.2 3B Instruct | 3,2B | 131.072 | Llama Community License | safetensors, GGUF | Generico; restricciones de uso comercial |
| Mistral 7B Instruct v0.3 | 7,2B | 32.768 | Apache 2.0 | safetensors, GGUF | Generico; menor contexto |

La comparativa completa de rendimiento no esta disponible en la informacion proporcionada. El repositorio no incluye resultados de benchmarks frente a estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: el repositorio no documenta una evaluacion de sesgos; al heredar de Qwen3, es probable que presente sesgos propios de los modelos de ese linaje, pero no hay datos concretos.
- Riesgo de alucinacion: en tareas de extraccion JSON el modelo puede inventar valores o devolver `null` cuando no encuentra el dato; la plantilla Jinja2 incluye reglas de validacion (por ejemplo, `-1` para importes no interpretables), pero no garantiza una exactitud del 100%.
- Limitaciones de idioma: no se publica la lista de idiomas soportados; la plantilla de extraccion contiene texto en espanol (extracto de instrucciones para facturas), pero no hay evaluacion multilingue reportada.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, aunque conviene verificar las condiciones del modelo base (Qwen3-4B-Instruct-2507) y del fine-tuning intermedio (saurabh4269/Prism-4B-Torchlight-1213).
- Caveat para produccion: las cuantizaciones IQ3_M reducen la precision y pueden degradar la calidad de la salida JSON frente a cuantizaciones mayores; para tareas criticas de extraccion se recomienda IQ4_XS o los K-quants estándar del repositorio hermano.
- El modelo esta orientado a extraccion JSON con esquema fijo; fuera de ese caso de uso puede comportarse de forma menos controlada que el Qwen3-4B-Instruct base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-i1-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Modelo origen (Qwen3-4B-Instruct-2507): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio con K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
