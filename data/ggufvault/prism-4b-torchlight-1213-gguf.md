# ggufvault/Prism-4B-Torchlight-1213-GGUF

## Resumen

Prism-4B-Torchlight-1213-GGUF es la version cuantizada en formato GGUF del modelo Prism-4B-Torchlight-1213, publicada por el usuario ggufvault. Se trata de una conversion con llama.cpp del modelo base de saurabh4269, que a su vez deriva del linaje Qwen/Qwen3-4B-Instruct-2507. El modelo cuenta con 4.022.468.096 parametros (4,02B) y una arquitectura Qwen3ForCausalLM con una ventana de contexto maxima de 262.144 tokens.

El modelo esta disenado para generacion de texto conversacional, extraccion de informacion en JSON y soporte de tool calling, con una plantilla de chat ChatML embebida en el GGUF lista para usar con `--jinja`. Su relevancia practica radica en que ofrece un modelo de 4B con contexto muy largo (256K) y cuantizaciones K-quant estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) que permiten despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, manteniendo la licencia Apache 2.0 del modelo original.

La publicacion acumula 2435 descargas y un tamano de repositorio de 20,2 GB, lo que refleja el conjunto de archivos GGUF en distintas precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticas); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3ForCausalLM, un transformer decoder-only de 4,02B parametros derivado del linaje Qwen3-4B-Instruct-2507. La ventana de contexto maxima es de 262.144 tokens. El modelo base fue ajustado por saurabh4269 y posteriormente cuantizado por ggufvault mediante conversion estatica K-Quant con llama.cpp.

La calibracion de las cuantizaciones se realizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio que combina chat multiturno, function/tool calling, chain-of-thought matematico y fragmentos de codigo. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion. La plantilla de chat ChatML (33.920 caracteres) se copio del modelo base y esta embebida en el campo `tokenizer.chat_template` del GGUF, lista para `--jinja`.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla ChatML.
- Extraccion de informacion estructurada en JSON, con instrucciones de esquema compacto y normalizacion de fechas a YYYY-MM-DD segun la plantilla embebida.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON.
- Razonamiento multi-paso y chain-of-thought (la calibracion incluye GSM8K).
- Generacion de codigo (la calibracion incluye Python code instructions).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos.
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun tags).
- Capacidades multilingues: no disponible (no se declaran idiomas).

## Casos de uso

- Extraccion de informacion estructurada en JSON: el modelo puede procesar documentos y devolver un unico valor JSON compacto con esquema exacto, normalizando fechas y numeros, gracias a la instruccion de sistema embebida en la plantilla ChatML.
- Atencion al cliente automatizada: gestion de conversaciones multiturno con contexto largo (hasta 262K tokens) para mantener historial de cliente y politicas de la empresa en una sola ventana.
- Procesamiento de documentos extensos: analisis de contratos, facturas o informes largos aprovechando la ventana de 262.144 tokens sin necesidad de chunking agresivo.
- Agentes con tool calling: integracion en pipelines donde el modelo invoca funciones mediante bloques `<tool_call>` con argumentos JSON, util para asistentes que consultan APIs o bases de datos.
- Generacion de codigo asistida: el modelo ha sido calibrado con instrucciones de codigo Python, por lo que puede usarse en autocompletado o generacion de scripts dentro de IDEs locales.
- Despliegue local en estaciones de trabajo: al ofrecer cuantizaciones Q4_K_M y Q5_K_M, puede ejecutarse en GPU de consumo mediante Ollama o LM Studio para prototipado y pruebas sin dependencia de la nube.
- Razonamiento matematico de apoyo: la inclusion de GSM8K en la calibracion sugiere uso en resolucion de problemas aritmeticos paso a paso, aunque no se publican metricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B parametros): aproximadamente 8,5 GB en Q8_0, 6,5 GB en Q6_K, 5,5 GB en Q5_K_M y 4,5 GB en Q4_K_M, sin contar overhead de contexto KV cache.
- El contexto de 262.144 tokens incrementa significativamente el consumo de memoria KV; para contextos muy largos se recomienda GPU con 24 GB o mas.
- GPU recomendadas: A100, H100 o L40S para contexto completo y produccion; RTX 4090 (24 GB) para contexto largo; RTX 3090/4080 (16-24 GB) para contexto medio.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores con cuantizaciones Q4_K_M o Q5_K_M y contextos moderados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun tags del repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prism-4B-Torchlight-1213-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion de Qwen3-4B-Instruct-2507 via Prism |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262.144 (segun linaje) | Apache 2.0 | safetensors | Modelo upstream original |
| saurabh4269/Prism-4B-Torchlight-1213 | 4,02B | 262.144 | Apache 2.0 | safetensors | Modelo base antes de cuantizar |
| ggufvault/Prism-4B-Torchlight-1213-i1-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF (iQuants: IQ4_NL, IQ4_XS, IQ3_M) | Variante con iMatrix iQuants |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo hereda los sesgos del linaje Qwen3-4B-Instruct-2507, no documentados en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; la plantilla embebida fuerza salida JSON compacta en tareas de extraccion, pero no elimina errores factuales.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; el contexto maximo de 262.144 tokens puede degradar la calidad en posiciones muy lejanas y aumentar el consumo de memoria KV.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia upstream Qwen3.
- Caveats para produccion: las cuantizaciones K-quant introducen perdida de precision frente al modelo en safetensors; la calibracion se hizo con aproximadamente 20.480 tokens, por lo que dominios muy alejados del corpus de calibracion pueden sufrir mayor degradacion. Los archivos iQuant (IQ4_NL, IQ4_XS, IQ3_M) estan en un repositorio separado y no en este.
- La plantilla Jinja2 embebida incluye logica compleja de extraccion de facturas y montos; conviene validar su comportamiento en el caso de uso concreto antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante iQuant: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
