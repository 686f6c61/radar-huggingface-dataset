# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Meta-Llama-3.1-8B-Instruct en su variante "abliterated", publicada por el usuario mlabonne y cuantizada aquí por ggufvault. El modelo original es un Llama 3.1 de 8.030 millones de parámetros desarrollado por Meta, con arquitectura transformer tipo `LlamaForCausalLM` y una ventana de contexto de 131.072 tokens. La variante "abliterated" elimina las direcciones de rechazo del modelo instruct original, de modo que el modelo responde a solicitudes que el modelo base rechazaría.

Este repositorio concreto no contiene el modelo sin cuantizar, sino únicamente ficheros GGUF en cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp mediante calibración con matriz de importancia (imatrix). Está pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, y es relevante porque permite ejecutar un modelo de 8B con contexto de 128K en GPUs de consumo con un tamaño de fichero de entre 4,89 y 5,10 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw) e IQ4_XS (~4,25 bpw); K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Llama 3.1 de Meta, con 8,03B de parámetros y contexto nativo de 131.072 tokens. La variante "abliterated" deriva de mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated, que a su vez parte de meta-llama/Meta-Llama-3.1-8B-Instruct: se trata de una modificación de pesos que suprime la dirección de rechazo, sin reentrenamiento completo documentado en la información disponible. No se dispone de datos sobre número de tokens de entrenamiento ni de la composición del dataset original en esta ficha.

La aportación específica de este repositorio es la cuantización con imatrix (edición i1-GGUF), usando un corpus de calibración híbrido denominado bartowski_v6 que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibración se ejecutó con `--chunks 40` y `--chunk 512` (~20.480 tokens), con protección de tensores de salida y embeddings en Q8_0 (`sota_protect`, corpus de referencia `bartowski_v6`). El chat template es el de Llama 3, embebido en el GGUF y compatible con `--jinja`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Llama 3.
- Razonamiento y matemáticas, con calibración específica sobre GSM8K.
- Generación de código, con calibración sobre instrucciones de Python.
- Soporte de function calling / tool calling mediante el formato de Llama 3.1 (tokens `<|eom_id|>`).
- Ventana de contexto de 131.072 tokens, apta para documentos largos y conversaciones extensas.
- Comportamiento "uncensored": al estar abliterated, no aplica los rechazos del modelo instruct original.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente local en estación de trabajo: el modelo cabe en GPUs de consumo con 6 GB de VRAM en IQ4_XS, lo que permite ejecutar un asistente conversacional privado sin conexión mediante Ollama o LM Studio.
- Procesamiento de documentos largos: con 131.072 tokens de contexto se pueden resumir o consultar contratos, informes o expedientes completos en una sola pasada.
- Generación y revisión de código en local: la calibración incluye instrucciones de Python; el modelo puede integrarse en editores o pipelines de CI/CD mediante tool calling.
- Investigación sobre seguridad y alineación: la variante abliterated sirve para estudiar el comportamiento de modelos sin rechazo, evaluar sesgos y analizar jailbreaks de forma controlada.
- Atención al cliente en entornos con requisitos de privacidad: el despliegue local evita enviar datos a APIs externas y el contexto largo permite arrastrar historial extenso.
- Generación de datos sintéticos: útil para crear datasets de conversación o de código en entornos aislados, con la advertencia de revisar el contenido por la ausencia de filtros de rechazo.
- Despliegue en dispositivos con poca VRAM: IQ4_XS (4,89 GB) e IQ4_NL (5,10 GB) permiten inferencia en GPUs de 6-8 GB o incluso en CPU con RAM suficiente.

## Benchmarks y rendimiento

El repositorio no publica benchmarks propios de las cuantizaciones. Los únicos datos disponibles son los del modelo base upstream, copiados de mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated:

| Benchmark | Puntuacion |
|---|---:|
| IFEval (0-shot, strict accuracy) | 73,29 |
| BBH (3-shot, normalized accuracy) | 27,13 |
| MATH Lvl 5 (4-shot, exact match) | 6,42 |
| GPQA (0-shot, acc_norm) | 0,89 |
| MuSR (0-shot, acc_norm) | 3,21 |
| MMLU-PRO (5-shot, accuracy) | 27,81 |

No se han publicado resultados de benchmarks de las cuantizaciones IQ4_NL e IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM mínima estimada: ~6,0 GB para IQ4_XS (4,89 GB de fichero) y ~6,2 GB para IQ4_NL (5,10 GB de fichero), según la model card.
- GPUs de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en GPUs de 8 GB puede funcionar con contexto reducido. En 6 GB es ajustado y requiere offload parcial a CPU.
- GPUs de datacenter: A100, H100 y similares ejecutan el modelo con holgura y contexto completo, aunque el tamaño no las aprovecha.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con GGUF; también compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.
- El contexto de 131.072 tokens exige memoria adicional para la caché KV, no incluida en los valores de VRAM anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repositorio (Llama 3.1 8B abliterated i1-GGUF) | 8,03B | 131.072 | llama3.1 | GGUF (IQ4_NL, IQ4_XS) | Cuantización imatrix, sin filtros de rechazo |
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF | 8,03B | 131.072 | llama3.1 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base, K-quants estándar |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03B | 131.072 | llama3.1 | safetensors | Modelo base sin cuantizar del que deriva |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03B | 131.072 | llama3.1 | safetensors | Original de Meta, con rechazos activos |

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo no aplica filtros de rechazo: puede generar contenido dañino, ilegal o sensible sin advertencia. No se recomienda su uso en producción orientada al público sin una capa de moderación adicional.
- La abliteración degrada capacidades: los benchmarks del modelo base (MMLU-PRO 27,81, MATH Lvl 5 6,42, MuSR 3,21) son notablemente bajos y reflejan el coste de eliminar la dirección de rechazo.
- Riesgo de alucinación y de respuestas incorrectas en tareas de razonamiento y matemáticas, acentuado por el tamaño de 8B y por la cuantización de 4 bits.
- La cuantización IQ4 pierde precisión frente a Q8_0 o al modelo sin cuantizar; la model card no publica evaluación comparativa de la pérdida.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar sus términos antes de desplegar.
- Idiomas soportados no documentados en la información disponible; el rendimiento en castellano no está verificado.
- El contexto de 131.072 tokens es costoso en memoria y latencia; en GPUs de consumo conviene limitarlo.
- El repositorio tiene 588 descargas y 0 likes, con fecha de creación en 2026; se trata de una publicación de terceros sin validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Modelo original de Meta: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
