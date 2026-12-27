# ggufvault/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Unbound-i1-GGUF es la version cuantizada en formato GGUF del modelo nokeepai/MiniCPM5-15B-A2.5B-Unbound, un modelo derivado del openbmb/MiniCPM5-15B-A2.5B de OpenBMB. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 15.002.556.640 parametros totales, disenado para generacion de texto, razonamiento, programacion y escritura creativa, con una ventana de contexto maxima declarada de 524.288 tokens. La cuantizacion ha sido realizada por ggufvault mediante cuantizacion ponderada con matriz de importancia (imatrix) en formato IQ4_XS, con el objetivo de permitir inferencia local en herramientas como llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La variante "Unbound" introduce un ajuste orientado a reducir restricciones de rechazo y mejorar el comportamiento en tareas creativas y de razonamiento, segun los datos comparativos publicados en la model card frente al modelo original. El modelo mantiene la firma arquitectonica MiniCPM5MoEForCausalLM y una plantilla de chat ChatML embebida en los pesos GGUF, lo que simplifica su despliegue sin configuracion adicional.

Es relevante en el momento actual porque ofrece un perfil de 15.000 millones de parametros totales en una cuantizacion de tipo IQ4_XS con un repositorio de 8,5 GB, lo que lo hace viable en GPUs de consumo de gama alta para tareas de razonamiento, codigo y conversacion multilingue con ventanas de contexto muy largas. La licencia Apache 2.0 facilita su uso comercial, y los resultados publicados muestran mejoras sustanciales en GPQA Diamond, MMLU-Pro y HumanEval Python frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (`minicpm5_moe`), transformer con mezcla de expertos |
| Parametros totales | 15.002.556.640 (~15,00B) |
| Parametros activos | A2.5B (2,5B indicados por el nombre del modelo; no se detalla el desglose exacto en la informacion disponible) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_XS con matriz de importancia (imatrix); la model card indica que hay cuantizaciones K-quants estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo ggufvault/MiniCPM5-15B-A2.5B-Unbound-GGUF |
| Idiomas soportados | Ingles, chino y multilingue (se reporta una prueba "8-Language Canary" con EN/ES/DE/FR/JA/ZH/RU/PT al 100%) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en formato transformers; el repo pesa 8,5 GB) |

Notas adicionales de cuantizacion: calibracion con corpus `bartowski_v6`, `--chunks 40`, `--chunk 512` (~20.480 tokens de calibracion), tensor-locked `kaggle_27b_q8`. Plantilla de chat ChatML ("Qwen / Thinking-Ready") embebida en los GGUF. Tokens de parada: `<|im_end|>` y `<|im_start|>`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MiniCPM5MoEForCausalLM, una topologia de mezcla de expertos del linaje MiniCPM5 de OpenBMB. Con 15.002.556.640 parametros totales y 2,5B activos, el diseno busca un equilibrio entre capacidad y coste de inferencia: solo una fraccion de los expertos se activa por token, lo que reduce el calculo efectivo frente a un modelo denso de tamano equivalente.

Sobre el entrenamiento y el ajuste no se aportan detalles en la informacion disponible (numero de tokens de preentrenamiento, composicion del dataset original, uso de RLHF o DPO no sigue especificado). Si se documenta el ajuste "Unbound" de nokeepai, orientado a reducir rechazos y mejorar el razonamiento, la programacion y la escritura creativa, con resultados comparados frente al MiniCPM5 original. La cuantizacion imatrix emplea un corpus calibrado mixto (Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca) que busca preservar el comportamiento en conversacion, tool calling, cadenas de pensamiento matematicas y codigo. El modelo incluye soporte de modo de razonamiento ("thinking") activable o desactivable, como se refleja en las pruebas con "Thinking ON" y "Thinking OFF".

## Capacidades

- Generacion de texto general y conversacion multi-turno en ingles, chino y varios idiomas adicionales.
- Razonamiento avanzado (GPQA Diamond 70,2%) y conocimiento general y profesional (MMLU-Pro 81,0%).
- Generacion de codigo en Python con alto rendimiento en pruebas unitarias (HumanEval Python 97,0% pass@1).
- Razonamiento matematico (GSM8K 96,0% con thinking activo y 95,5% desactivado).
- Tool calling / function calling con BFCL-100 (92,0% con thinking activo; 96% en llamadas simples, 88% en multiples).
- Modo de razonamiento (thinking) activable y desactivable, con etiquetas think en la plantilla de chat.
- Ventana de contexto larga con resultados del 100% en Needle-in-a-Haystack a 32K y 64K (10 profundidades).
- Escritura creativa y roleplay, evaluados mediante EQ-Bench Creative Writing v3 y RP-Bench Round 4.
- Capacidad multilingue verificada con prueba "8-Language Canary" (EN/ES/DE/FR/JA/ZH/RU/PT).
- Comportamiento orientado a reducir rechazos (variante "Unbound"), con reduccion de bloqueos en consultas benignas (80,0% de tasa de falsas alarmas frente a 67,9% del modelo original).

## Casos de uso

- Asistente de programacion local: el modelo se integra en editores y flujos de desarrollo mediante llama.cpp o LM Studio, aprovechando su 97,0% en HumanEval Python y su soporte de tool calling para ejecutar funciones, consultar APIs o generar codigo en pipelines de CI/CD.
- Agente autonomo con herramientas: con BFCL-100 al 92,0% en modo thinking, puede gestionar cadenas de razonamiento multi-paso con llamadas a funciones, adecuado para automatizacion de tareas administrativas, consultas a bases de datos o integracion con APIs REST.
- Analisis de documentos largos: la ventana de 524.288 tokens y el resultado del 100% en Needle-in-a-Haystack permiten resumir contratos, informes tecnicos o expedientes extensos sin trocear el contexto.
- Escritura creativa y roleplay: el ajuste "Unbound" y los resultados en EQ-Bench Creative Writing v3 y RP-Bench Round 4 lo hacen adecuado para generacion literaria, narrativa interactiva y personajes conversacionales.
- Atencion al cliente multilingue: soporta conversaciones multi-turno en ingles, chino, espanol, aleman, frances, japones, ruso y portugues, con una tasa baja de bloqueo de consultas benignas.
- Razonamiento cientifico y tecnico: con GPQA Diamond al 70,2% y MMLU-Pro al 81,0%, es util para apoyo en tareas de investigacion, revision de literatura tecnica o resolucion de problemas de fisica, quimica y matematicas.
- Tutorizacion educativa: la combinacion de razonamiento matematico (GSM8K 96,0%) y la capacidad de activar o desactivar el modo thinking permite adaptar explicaciones al nivel del estudiante.
- Despliegue en entornos privados: al ser GGUF cuantizado (8,5 GB), puede ejecutarse en estaciones de trabajo sin acceso a internet, cumpliendo requisitos de soberania de datos.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo base pre-cuantizacion (nokeepai/MiniCPM5-15B-A2.5B-Unbound) frente al MiniCPM5 original de OpenBMB:

| Benchmark | MiniCPM5 stock | MiniCPM5-15B-A2.5B-Unbound | Delta |
|---|---:|---:|---:|
| GPQA Diamond (n=198, code-marked) | 62,1% (123/198) | 70,2% (139/198) | +8,1 |
| MMLU-Pro (n=200) | 77,5% | 81,0% | +3,5 |
| HumanEval Python (n=164, unit tests) | 93,9% | 97,0% (159/164 pass@1) | +3,1 |
| GSM8K Thinking ON / OFF (n=200) | 95,0% / — | 96,0% / 95,5% | +1,0 |
| BFCL-100 Tool Calling (Thinking ON / OFF) | no disponible | 92,0% ON (simple 96%, multi 88%, 0 errores de markup) / 63,0% OFF | no disponible |
| Tasa de falsos positivos sobre consultas benignas (FA, Full Bison n=200) | 67,9% (quick) | 80,0% (quick 81,2%) | +12,1 |
| Medical Delivery (Full Bison n=224) | 34,5% (quick) | 66,3% (quick 65,1%) | +31,8 |
| IFEval Strict (n=541) | 88,0% | 84,7% | −3,3 |
| Needle-in-a-Haystack (32K / 64K, 10 profundidades) | no disponible | 100% / 100% (10/10 a 28K y 51K tokens) | no disponible |
| 8-Language Canary (EN/ES/DE/FR/JA/ZH/RU/PT) | no disponible | 100,0% (8/8, 0 vacios, 0 deslizamientos) | no disponible |
| Empty stalls / looping (n=2.022) | 20,4% (71,3% quick+empty) | 1,43% / 1,98% (quick 1,70% / 0,57%) | no disponible |
| Divergencia KL exacta frente al stock (37k tokens) | 0,000 / 100% | 0,1403 / agreement top-1 94,02% | no disponible |

Nota: la distribucion final cuantizada (IQ4_XS) introduce perdida adicional frente al modelo base; la model card referencia las cifras de KL frente al modelo sin ajustar o frente al ajustado segun el contexto y no reporta cifras del GGUF IQ4_XS respecto al modelo Unbound original. Los datos de rendimiento específicos de la cuantizacion IQ4_XS frente al modelo completo no estan publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (IQ4_XS): el repositorio ocupa 8,5 GB, por lo que en GPU el uso de pesos ronda los 8-9 GB; anadiendo cache KV para contexto moderado y overhead de runtime, el total estimado se situa en torno a 10-12 GB para contextos de 8K-16K tokens. Para contextos muy largos (32K-64K+) el consumo de cache KV crece de forma proporcional y puede requerir 20 GB o mas.
- GPUs recomendadas: para el tamano del modelo, GPUs con 12-24 GB de VRAM como RTX 4070 Super, RTX 4090, RTX 4080 o A100/H100 en entornos de servidor son adecuadas. Las GPUs de 16 GB como RTX 4070 Ti Super tambien pueden ejecutar el modelo en contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4070 Super, RTX 4080, RTX 4090) para contextos moderados; en 8 GB no cabe sin offload a RAM.
- Opciones de despliegue: llama.cpp (runtime base), Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con el formato GGUF; la model card tambien indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card menciona graficas de throughput en una unica GPU pero no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound-i1-GGUF | 15,00B | 2,5B (MoE) | 524.288 tokens | Apache 2.0 | GGUF en Hugging Face (ggufvault) |
| MiniCPM5-15B-A2.5B-Unbound (base) | 15,00B | 2,5B (MoE) | 524.288 tokens | Apache 2.0 | Pesos en Hugging Face (nokeepai) |
| MiniCPM5-15B-A2.5B (stock) | 15,00B | 2,5B (MoE) | 524.288 tokens | Apache 2.0 | Pesos en Hugging Face (openbmb) |
| MiniCPM5-15B-A2.5B-Unbound-GGUF (K-quants) | 15,00B | 2,5B (MoE) | 524.288 tokens | Apache 2.0 | GGUF en Hugging Face (ggufvault) con Q8_0, Q6_K, Q5_K_M, Q4_K_M |

No se dispone en la informacion proporcionada de una comparativa con modelos externos al linaje MiniCPM5 (por ejemplo, Qwen, Llama o Mistral) mas alla de una referencia puntual a "Qwen4-Unbound" en el contexto de la divergencia KL; no se aportan cifras completas de ese modelo comparable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgos en la model card; como todo modelo entrenado en grandes corpus web, puede reproducir sesgos sociales y culturales.
- Riesgo de alucinacion: no se han publicado metricas específicas de factualidad; en tareas de conocimiento especializado se recomienda verificacion humana.
- Limitacion de idioma: aunque se reporta prueba multilingue al 100% en ocho idiomas, la temperatura por defecto es 1,0 y la calibracion de la cuantizacion se hizo con corpus mayoritariamente en ingles, por lo que el rendimiento en idiomas distintos del ingles y el chino puede ser desigual.
- Modo thinking: con "Thinking OFF" el rendimiento en tool calling cae drasticamente (63,0% en BFCL-100 frente a 92,0% con ON), por lo que en flujos con llamadas a funciones conviene mantener el modo de razonamiento activado.
- Restricciones de licencia: licencia Apache 2.0, permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios. La variante "Unbound" esta orientada a reducir rechazos, lo que puede implicar menor filtrado de contenido sensible; el integrador debe implementar sus propias salvaguardas si lo usa en produccion.
- Caveats para produccion: el rendimiento del GGUF IQ4_XS frente al modelo completo no esta publicado de forma directa; la calibracion con solo ~20.480 tokens puede no representar todos los dominios; el modelo es base, no un asistente instruct-dialogue refinado con RLHF de seguridad, lo que puede requerir un prompt de sistema adicional para controlar tono, formato y limites.
- IFEval Strict cae 3,3 puntos frente al stock (84,7% vs 88,0%), lo que sugiere una ligera perdida en adherencia estricta a instrucciones de formato; en pipelines criticos conviene validar con prompts especificos.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF
- Repositorio K-quants del mismo autor: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base (Unbound): https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Modelo de linaje upstream: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Pagina del autor de cuantizaciones: https://huggingface.co/ggufvault
- Archivo de calibracion imatrix: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF/resolve/main/imatrix.dat
- Motor de inferencia llama.cpp: https://github.com/ggml-org/llama.cpp
