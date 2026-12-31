# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF

## Resumen
Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF es una cuantizacion GGUF publicada por ggufvault el 15 de diciembre de 2026 a partir de `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated`, una variante "abliterated" del Llama 3.1 8B Instruct original de Meta. El modelo base pertenece a la familia Llama 3.1, con arquitectura `LlamaForCausalLM`, 8.030.261.312 parametros y una ventana de contexto maxima de 131.072 tokens (128K).

La relevancia de esta publicacion reside en su empaquetado para inferencia local: ofrece cuantizaciones no lineales `IQ4_NL` e `IQ4_XS` generadas con llama.cpp mediante calibracion iMatrix, con proteccion `Q8_0` de tensores de salida y embeddings, pensadas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El perfil de cuantizacion busca un equilibrio entre calidad, velocidad y consumo de memoria para modelos de 8B.

Al tratarse de una variante abliterated, el autor elimina (parcialmente) los comportamientos de rechazo del modelo original, lo que la orienta a casos de uso sin filtros editoriales estrictos; esto conlleva implicaciones legales y de seguridad que conviene evaluar antes de usarla en produccion. La licencia heredada es `llama3.1`, con las restricciones de la Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | GGUF `IQ4_NL` (~4,50 bpw) e `IQ4_XS` (~4,25 bpw); los K-quants estaticos `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` se publican en un repo separado |
| Idiomas soportados | no disponibles (el model card no los detalla) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano del repositorio | 10,0 GB |
| Plantilla de chat | Llama 3 (copiada de mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated), compatible con `--jinja` |
| Tokens de parada / EOS | `<\|eot_id\|>`, `<\|eom_id\|>` |
| Defaults de muestreo | `temperature=0.6`, `top_p=0.9` |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer decoder-only de la familia Llama 3.1 con 8,03B de parametros. No incorpora innovaciones especificas de atencion como attention linear o SSM; se trata de la arquitectura estandar `LlamaForCausalLM` con soporte de contexto extendido hasta 131.072 tokens. El repo es una cuantizacion, no un reentrenamiento: ggufvault genero los ficheros GGUF con llama.cpp a partir de `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated`.

La calibracion utiliza el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion reportados son `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion, con proteccion `sota_protect` de tensores sensibles. No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset original ni uso de RLHF/DPO).

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla Llama 3.
- Razonamiento y matematicas: el corpus de calibracion incluye `openai/gsm8k` y trazas chain-of-thought.
- Generacion de codigo: dataset de calibracion con `python_code_instructions_18k_alpaca`.
- Tool calling / function calling: el corpus hibrido incluye ejemplos de herramientas, y la plantilla soporta `--jinja`.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones de muchas vueltas.
- Variante abliterated: reduce los rechazos del modelo instruct original (comportamiento sin censura editorial).
- Capacidad multilingue: no disponible como lista explicita; Llama 3.1 original soporta varios idiomas, pero el model card de esta variante no lo detalla.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso
- Atencion al cliente automatizada: conversaciones multi-turno con hasta 131.072 tokens de contexto permiten mantener historial largo, politicas de producto y datos de cliente en una misma sesion sin truncar.
- Generacion de codigo en local: los ejemplos de Python del corpus de calibracion y la plantilla Jinja facilitan integrarlo en flujos de autocompletado o generacion de scripts; al ser GGUF IQ4 cuantizado puede correr en portatiles con GPU consumer.
- Analisis de documentos extensos: la ventana de 128K permite resumir contratos, informes o libros en una sola pasada en equipos modestos.
- Prototipado de agentes y tool calling: la plantilla compatible con `--jinja` y los ejemplos de function calling permiten construir agentes locales con Ollama o llama.cpp sin depender de APIs.
- Investigacion sobre seguridad y alineacion: la variante abliterated sirve para estudiar comportamientos sin filtros, medir tasas de rechazo y analizar sesgos bajo condiciones controladas.
- Asistentes personales offline: despliegue en LM Studio, Jan u Open WebUI para uso diario sin conexion, con privacidad total al no enviar datos a servidores externos.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de IQ4_NL frente a IQ4_XS y frente a los K-quants estaticos en tareas reales.

## Benchmarks y rendimiento
Los unicos resultados disponibles son los reportados por el modelo base `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated`, copiados en el model card. Corresponden al modelo sin cuantizar, no a los ficheros IQ4 de este repo:

| Benchmark | Score (modelo base abliterated) |
|---|---:|
| IFEval (0-shot, strict accuracy) | 73,29 |
| BBH (3-shot, normalized accuracy) | 27,13 |
| MATH Lvl 5 (4-shot, exact match) | 6,42 |
| GPQA (0-shot, acc_norm) | 0,89 |
| MuSR (0-shot, acc_norm) | 3,21 |
| MMLU-PRO (5-shot, accuracy) | 27,81 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones `IQ4_NL` e `IQ4_XS` de este repositorio en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM minima segun el model card: ~6,2 GB para `IQ4_NL` (5,10 GB de fichero) y ~6,0 GB para `IQ4_XS` (4,89 GB de fichero), sin contar el margen adicional de KV cache para contextos largos.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080/4090) con `IQ4_XS` o `IQ4_NL`; en GPUs de 6 GB puede encajar con cuantizaciones menores de otros repos o descarga parcial a RAM.
- GPU recomendadas para mayor throughput: RTX 4090 (24 GB) o A100/H100 si se quieren contextos cercanos a 128K con KV cache grande; con contexto muy largo la KV cache puede requerir mas VRAM que los propios pesos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en el model card). vLLM y TGI no estan indicados especificamente para estos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Alternativa recomendada por el autor: `IQ4_XS` (4,89 GB) como mejor equilibrio calidad/velocidad/memoria; `IQ4_NL` como opcion de mayor calidad con algo mas de tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Este repo (ggufvault i1-GGUF, IQ4) | 8,03B | 131.072 | GGUF IQ4_NL / IQ4_XS | llama3.1 | Cuantizacion iMatrix con proteccion Q8_0; variante abliterated |
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF | 8,03B | 131.072 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | llama3.1 | Mismo modelo base, cuantizacion estandar K-quants publicada por el mismo autor |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03B | 131.072 | safetensors | llama3.1 | Modelo base sin cuantizar, referencia de calidad y origen del abliteration |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03B | 131.072 | safetensors | Llama 3.1 Community License | Modelo original de Meta con filtros de seguridad; referencia oficial upstream |

## Limitaciones y advertencias
- Variante abliterated: reduce los rechazos del modelo original, por lo que aumenta el riesgo de generar contenido inapropiado, danino o no alineado con politicas de seguridad; no deberia usarse en productos orientados al publico sin moderacion adicional.
- Licencia `llama3.1` (Llama 3.1 Community License): incluye obligaciones de atribucion, condiciones de uso y restricciones especificas (por ejemplo, politicas de uso aceptable) que deben revisarse antes de uso comercial.
- Sesgos conocidos: no documentados en el model card; el modelo original de Llama 3.1 tiene sesgos conocidos de genero, idioma y dominio que persisten tras el abliteration.
- Riesgo de alucinacion: como cualquier modelo de 8B, puede inventar hechos o citas; conviene verificar informacion factual en produccion.
- Penalizacion por cuantizacion: los ficheros IQ4 implican una perdida de calidad respecto al modelo base; el model card no incluye benchmarks de las cuantizaciones para cuantificar ese impacto.
- Idiomas soportados: no documentados especificamente para esta variante; el soporte multilingue de Llama 3.1 original no esta garantizado en igual calidad tras el abliteration.
- Contexto largo: aunque se anuncia 131.072 tokens, el rendimiento real a contextos muy largos no esta validado en el model card y depende de la implementacion de llama.cpp y de la RAM/VRAM disponible.
- Aviso del propio autor: los K-quants estaticos estan en otro repositorio; no mezclar ficheros de ambos al desplegar.

## Enlaces
- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF
- Repositorio de K-quants estaticos del mismo autor: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Modelo original de Meta: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS (4,89 GB): https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-abliterated.i1-IQ4_XS.gguf
- Fichero IQ4_NL (5,10 GB): https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-abliterated.i1-IQ4_NL.gguf
- Pagina de fichero IQ4_XS: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF/blob/main/Meta-Llama-3.1-8B-Instruct-abliterated.i1-IQ4_XS.gguf
- Pagina de fichero IQ4_NL: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF/blob/main/Meta-Llama-3.1-8B-Instruct-abliterated.i1-IQ4_NL.gguf
