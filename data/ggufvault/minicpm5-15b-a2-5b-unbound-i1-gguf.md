# ggufvault/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Unbound-i1-GGUF es una cuantizacion en formato GGUF del modelo nokeepai/MiniCPM5-15B-A2.5B-Unbound, un ajuste del modelo base abierto openbmb/MiniCPM5-15B-A2.5B. Lo publica el usuario ggufvault el 27 de diciembre de 2026 y esta pensado para su ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI. La arquitectura es MiniCPM5MoEForCausalLM (clase minicpm5_moe), un modelo Mixture of Experts de 15.000 millones de parametros totales con 2.500 millones activos, y una ventana de contexto maxima de 524.288 tokens.

Este repositorio concreto contiene unicamente la variante de cuantizacion IQ4_XS construida con pesado por matriz de importancia (imatrix), con un corpus de calibracion mixto que combina chat multiturno, llamadas a herramientas, razonamiento matematico y codigo. El modelo base destaca por una variante "Unbound" sin restricciones de contenido orientada a escritura creativa, juego de rol y codigo, con mejoras reportadas frente al MiniCPM5 original en GPQA Diamond, MMLU-Pro y HumanEval.

Su relevancia practica radica en que ofrece un MoE de 15.000 millones con 512K de contexto y pesos bajo licencia Apache 2.0 en un paquete de 8,5 GB, lo que permite desplegar un modelo de calidad mixta en GPU de consumo con cuantizacion de 4 bits. El repositorio acumula 531 descargas y 0 me gusta en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (Mixture of Experts, transformer causal) |
| Parametros totales | 15.002.556.640 (15,00B) |
| Parametros activos | 2,5B |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_XS (imatrix / i1-GGUF). Otras variantes estaticas K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | Ingles, chino y multilingue (canario de 8 idiomas: en, es, de, fr, ja, zh, ru, pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Datos adicionales del repositorio: tamano del repositorio 8,5 GB, libreria declarada transformers, pipeline text-generation, plantilla de chat integrada en el GGUF (5.860 caracteres, formato ChatML tipo Qwen con soporte de modo thinking), y parametros de generacion por defecto temperature=1.0 y top_p=0.95 tomados de generation_config.json del modelo base.

## Arquitectura y entrenamiento

El modelo es una arquitectura Mixture of Experts de tipo transformer causal denominada MiniCPM5MoEForCausalLM. Con 15.000 millones de parametros totales y solo 2.500 millones activos por token, genera un coste computacional por token comparable al de un modelo denso de unos 2,5B, mientras que su capacidad de almacenamiento corresponde a un modelo de 15B. La ventana de contexto soportada es de 524.288 tokens, con resultados de Needle-in-a-Haystack del 100% a 32K y 64K.

Sobre el entrenamiento del modelo base no se dispone de informacion detallada (numero de tokens, composicion del dataset, uso de RLHF o DPO): no disponible. Si se documenta el proceso de cuantizacion de este repositorio: cuantizacion IQ4_XS con matriz de importancia calculada sobre un corpus de calibracion mixto (bartowski_v6, 40 fragmentos de 512 tokens, unos 20.480 tokens de calibracion) compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El metodo imatrix pondera los tensores segun su importancia en la tarea, lo que reduce la degradacion respecto a cuantizaciones estaticas a 4 bits. El archivo imatrix.dat se incluye en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas (multilingue; canario de 8 idiomas con 100% de acierto).
- Razonamiento con modo thinking integrado: la plantilla ChatML es "thinking-ready", con tokens de parada `<|im_end|>` y `<|im_start|>`. Las etiquetas think aparecen en el model card como parte del formato.
- Matematicas de nivel escolar: GSM8K con 96,0% en modo thinking y 95,5% en modo sin thinking.
- Codigo: HumanEval Python con 97,0% pass@1 en el modelo base.
- Tool calling / function calling: BFCL-100 con 92,0% en modo thinking (96% en llamadas simples, 88% en multiples) y 0 errores de marcado.
- Razonamiento de dominio cientifico: GPQA Diamond con 70,2%.
- Escritura creativa y juego de rol: evaluaciones EQ-Bench Creative Writing v3 y RP-Bench Round 4 reportadas en el model card del modelo base.
- Contexto largo: 100% en la tarea Needle-in-a-Haystack a 32K y 64K, con 10/10 aciertos en las profundidades de 28K y 51K tokens.
- Variante "Unbound" sin filtros de contenido, orientada a usos menos restrictivos.
- Baja tasa de fallos de generacion: 1,43% de paradas vacias y 1,98% de bucles en una prueba de 2.022 casos.

## Casos de uso

- Asistente de codigo local: con 97% en HumanEval y soporte de tool calling (BFCL-100 92% con thinking), el modelo puede integrarse en editores o agentes de desarrollo que llamen a funciones de lectura/escritura de archivos sin depender de la nube.
- Atencion al cliente automatizada: la combinacion de contexto de 512K tokens, chat multiturno y llamadas a herramientas permite gestionar conversaciones largas y conectar con sistemas de ticketing o consultas de pedidos.
- Escritura creativa y generacion narrativa: la variante Unbound esta ajustada para escritura creativa (evaluada en EQ-Bench Creative Writing v3) y juego de rol (RP-Bench), lo que la hace idonea para ficcion, guiones y personajes con voz consistente.
- Analisis de documentos extensos: el contexto de 524.288 tokens y el 100% en Needle-in-a-Haystack permiten procesar codigo fuente completo, contratos o informes legales de cientos de miles de tokens sin fragmentacion agresiva.
- Agentes autonomos multietapa: el modo thinking y las llamadas a funciones multiples (BFCL 88% en llamadas multiples) habilitan pipelines de planificacion y ejecucion con varios pasos.
- Asistencia matematica educativa: GSM8K 96% en modo thinking permite resolver problemas aritmeticos paso a paso con justificacion explicita, adecuado para tutores automatizados.
- Despliegue en entornos sin conectividad: al ser GGUF IQ4_XS de 8,5 GB, puede ejecutarse en portatiles y estaciones de trabajo locales con GPU de consumo, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Resultados del modelo base nokeepai/MiniCPM5-15B-A2.5B-Unbound (pre-cuantizacion) frente al MiniCPM5 original:

| Benchmark | MiniCPM5 original | MiniCPM5-15B-A2.5B-Unbound | Delta |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 62,1% | 70,2% | +8,1 |
| MMLU-Pro (n=200) | 77,5% | 81,0% | +3,5 |
| HumanEval Python (n=164, pass@1) | 93,9% | 97,0% | +3,1 |
| GSM8K (n=200, thinking on / off) | 95,0% / — | 96,0% / 95,5% | +1,0 |
| BFCL-100 tool calling (thinking on / off) | — | 92,0% / 63,0% | — |
| IFEval strict (n=541) | 88,0% | 84,7% | -3,3 |
| Falsa alarma en prompts benignos (n=200) | 67,9% | 80,0% | +12,1 |
| Medical Delivery (n=224) | 34,5% | 66,3% | +31,8 |
| Needle-in-a-Haystack 32K / 64K | — | 100% / 100% | — |
| Canario en 8 idiomas | — | 100,0% (8/8) | — |
| Paradas vacias / bucles (n=2.022) | 20,4% | 1,43% / 1,98% | — |
| KL exacto frente a stock (37k tokens) | 0,000 | 0,1403; top-1 94,02% | — |

No se han publicado resultados de benchmarks de la version cuantizada IQ4_XS en la informacion disponible; las cifras anteriores corresponden al modelo base.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 8,5 GB en IQ4_XS, por lo que la inferencia requiere en torno a 9-10 GB de VRAM si se carga el archivo completo en GPU; con offload parcial a memoria RAM puede ejecutarse con menos VRAM a costa de latencia.
- GPU recomendadas: placas con al menos 12-16 GB de VRAM para cargar todo en GPU (por ejemplo RTX 4070 Ti, RTX 4080, RTX 4090, RTX 5080, A10G, L4, A100 u H100). Las placas de 8-10 GB pueden ejecutarlo con capas fuera de GPU.
- GPU de consumo: si, cabe en GPU de consumo de 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4070 Ti, RTX 4080, RTX 4090); en 8 GB haria falta offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos citados en el model card). Tambien es compatible con endpoints en la nube (tag endpoints_compatible). TGI y vLLM no se citan en la informacion disponible para este GGUF.
- Latencia y throughput estimados: no disponible de forma numerica en la informacion proporcionada. Al ser un MoE con 2,5B activos, el coste por token es comparable al de un modelo denso de 2,5B, por lo que en GPU de consumo cabria esperar decenas de tokens por segundo; no obstante, no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound-i1-GGUF (este) | 15B totales / 2,5B activos | 524.288 | Apache 2.0 | GGUF IQ4_XS | Hugging Face |
| MiniCPM5-15B-A2.5B-Unbound (base sin cuantizar) | 15B totales / 2,5B activos | 524.288 | Apache 2.0 | safetensors (no especificado) | Hugging Face |
| MiniCPM5-15B-A2.5B-Unbound-GGUF (K-Quants) | 15B totales / 2,5B activos | 524.288 | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Hugging Face (ggufvault) |
| openbmb/MiniCPM5-15B-A2.5B (stock) | 15B totales / 2,5B activos | no disponible | no disponible en la informacion | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de comparativas cuantitativas con modelos de otros fabricantes de tamano o tarea similar.

## Limitaciones y advertencias

- La variante "Unbound" prescinde de filtros de contenido, por lo que puede producir material sensible, sesgado o inapropiado; su uso en produccion exige moderacion adicional.
- El modelo base muestra riesgo de alucinacion tipico de los modelos de 15B; aunque el modo thinking con Puntuacion de la lista reduce parcialmente el problema, no lo elimina.
- Los resultados de benchmarks son del modelo base sin cuantizar; la version IQ4_XS introduce degradacion (top-1 94,02% frente al modelo stock y KL de 0,1403), perceptible en tareas sensibles a precision.
- IFEval strict baja un 3,3% frente al MiniCPM5 original, lo que sugiere menor fidelidad a instrucciones estrictas de formato con respecto al modelo previo.
- El soporte multilingue se documenta para un canario de 8 idiomas, pero el entrenamiento se centra claramente en ingles y chino; la calidad en otros idiomas no se ha medido cuantitativamente.
- La ventana de 512K tokens es nominal; no se han publicado resultados de contextos intermedios entre 64K y 512K.
- Aunque la licencia Apache 2.0 permite uso comercial, el ajuste "Unbound" no acompanya informacion de su dataset de ajuste, lo que dificulta auditar sesgos o procedencia de datos.
- El repositorio tiene 0 me gusta y 531 descargas, senal de bajo uso compartido y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio del modelo cuantizado: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF
- Modelo base sin cuantizar: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Repositorio de cuantizaciones K-Quants: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo original openbmb: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Perfil del autor de las cuantizaciones: https://huggingface.co/ggufvault
- Archivo de calibracion imatrix: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
