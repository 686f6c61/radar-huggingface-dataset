# ggufvault/Prism-4B-Torchlight-1213-i1-GGUF

## Resumen

Prism-4B-Torchlight-1213-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo Prism-4B-Torchlight-1213, generadas por el usuario ggufvault mediante llama.cpp con el metodo de calibracion iMatrix (perfil `sota_protect`, corpus de referencia `bartowski_v6`). El modelo base es un ajuste de Qwen/Qwen3-4B-Instruct-2507 con arquitectura Qwen3ForCausalLM y 4.022.468.096 parametros totales, orientado a generacion de texto conversacional, extraccion de informacion en JSON y soporte de tool calling.

La relevancia de esta publicacion radica en que ofrece variantes cuantizadas no lineales (IQ4_NL, IQ4_XS, IQ3_M) con proteccion de tensores de salida y embeddings en Q8_0, lo que permite ejecutar un modelo de 4.000 millones de parametros con ventana de contexto de hasta 262.144 tokens en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI. La licencia es Apache 2.0, lo que facilita su uso comercial.

El repositorio ocupa 6,9 GB y acumula 4.004 descargas desde su creacion el 13 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix); las K-quants estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con tokenizer.chat_template Jinja2 embebido); el modelo base se distribuye en safetensors |

Otros datos tecnicos: plantilla de chat ChatML (compatible con `--jinja`), tokens EOS `<|im_end|>` y `<|im_start|>`, y valores por defecto de muestreo en `generation_config.json` con `temperature=0.0`, `top_p=1.0` y `top_k=-1`.

## Arquitectura y entrenamiento

El modelo subyacente emplea la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only de la familia Qwen3, con 4,02B de parametros y una ventana de contexto maxima de 262.144 tokens. El modelo base es un ajuste de Qwen/Qwen3-4B-Instruct-2507 publicado por saurabh4269 bajo el nombre Prism-4B-Torchlight-1213; no se dispone de informacion sobre el dataset de ajuste, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO en esa fase.

La aportacion tecnica de este repositorio es la cuantizacion: se ha realizado con llama.cpp usando iMatrix y un perfil de proteccion de tensores (`sota_protect`) que mantiene en Q8_0 los tensores de salida y de embedding. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 fragmentos de 512 tokens (aproximadamente 20.480 tokens de calibracion). La mezcla busca cubrir chat multi-turno, function/tool calling, razonamiento matematico tipo chain-of-thought y codigo Python.

## Capacidades

- Generacion de texto conversacional y multi-turno con plantilla ChatML.
- Extraccion de informacion estructurada en JSON: la plantilla Jinja2 embebida incluye instrucciones y macros especificas para extraer campos de facturas (impuestos, subtotales, fechas normalizadas a YYYY-MM-DD, IDs como cadenas).
- Soporte de tool calling / function calling mediante el bloque `<tool_call>` con argumentos JSON.
- Razonamiento de varios pasos y chain-of-thought (el corpus de calibracion incluye GSM8K).
- Generacion de codigo, en particular Python (corpus de instrucciones de codigo).
- Capacidades multilingues: no disponible (no se declaran idiomas en los metadatos).
- Modo thinking: la model card no documenta etiquetas think para esta variante; no disponible.
- Vision y audio: no soportados (pipeline text-generation).

## Casos de uso

- Extraccion de datos de facturas y documentos: la plantilla de chat embebida contiene macros Jinja2 especificas para localizar subtotales, tipos de IVA (0%, 3%, 5%, 12%, 18%, 28%) y totales, y fuerza la salida a un unico JSON compacto con esquema fijo. Es adecuado porque el modelo ha sido calibrado con datos de extraccion estructurada.
- Automatizacion de atencion al cliente: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite incluir historiales largos, politicas de empresa y bases de conocimiento en el prompt sin truncar.
- Agentes con function calling: el formato `<tool_call>` con argumentos JSON permite integrar el modelo en orquestadores de agentes que invocan APIs externas, con la ventaja de que la plantilla ChatML con soporte de herramientas esta embebida en el GGUF.
- Asistente de codigo en local: con cuantizacion IQ4_XS o IQ4_NL cabe en GPUs de consumo y puede usarse en editores o pipelines de CI/CD para generar y revisar codigo Python, aprovechando el entrenamiento de calibracion con `python_code_instructions_18k_alpaca`.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir o consultar contratos, informes o expedientes completos en una sola pasada, algo poco habitual en modelos de 4B.
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes IQ3_M e IQ4_XS pueden ejecutarse en CPU con llama.cpp u Ollama, lo que sirve para prototipado y entornos con restricciones de hardware.
- Resolucion de problemas matematicos paso a paso: la inclusion de GSM8K en el corpus de calibracion sugiere buen comportamiento en aritmetica de varios pasos, util para tutoria o validacion de calculos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia orientativa por tamano (4,02B parametros), IQ3_M rondaria los 2 GB, IQ4_XS e IQ4_NL entre 2,3 y 2,6 GB, mas la cache KV, que con 256K de contexto puede consumir varios GB adicionales.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo es apto para RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100; con cuantizaciones IQ4 cabe en GPUs de 6-8 GB si se limita el contexto.
- GPU de consumo: si cabe en GPUs consumer de 8 GB o mas con IQ4_XS/IQ4_NL y contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card) y vLLM (etiqueta del repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Prism-4B-Torchlight-1213-i1-GGUF (este) | 4,02B | 262.144 | apache-2.0 | GGUF en HF | Cuantizaciones iMatrix IQ4_NL, IQ4_XS, IQ3_M |
| Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion | no disponible en la informacion | HF (modelo original) | Modelo upstream del que deriva la linea |
| Prism-4B-Torchlight-1213 (base) | 4,02B | 262.144 | apache-2.0 | HF (safetensors) | Modelo sin cuantizar; ajuste de Qwen3-4B-Instruct-2507 |
| ggufvault/Prism-4B-Torchlight-1213-GGUF | 4,02B | 262.144 | apache-2.0 | GGUF en HF | Variante con K-quants estaticas Q8_0, Q6_K, Q5_K_M, Q4_K_M |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos en la model card.
- Riesgo de alucinacion: inherente a modelos de 4B; la plantilla de extraccion JSON impone formato estricto, pero no garantiza la veracidad de los valores extraidos.
- Limitaciones de contexto o idioma: se declara contexto de 256K tokens, pero no se especifican idiomas soportados; el uso de contextos muy largos incrementa el consumo de memoria de la cache KV.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; conviene verificar la licencia del modelo base y del upstream Qwen3-4B-Instruct-2507 por si difiere.
- Caveats para produccion: la calibracion se hizo con solo unos 20.480 tokens, por lo que la calidad de las cuantizaciones IQ3_M puede degradarse en tareas fuera de la distribucion del corpus; se recomienda validar en el dominio objetivo. La model card no incluye benchmarks que respalden el rendimiento tras la cuantizacion.
- La plantilla Jinja2 embebida contiene logica muy especifica para extraccion de facturas; usarla tal cual puede sesgar las respuestas hacia ese formato en prompts genericos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-i1-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante con K-quants estaticas: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
