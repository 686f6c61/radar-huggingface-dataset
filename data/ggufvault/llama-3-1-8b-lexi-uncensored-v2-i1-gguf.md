# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF es un conjunto de cuantizaciones GGUF del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un ajuste fino de Llama 3.1 8B con sesgo de censura reducido. El paquete lo publica el usuario ggufvault y emplea cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp, con proteccion de tensores de salida y embedding en Q8_0. La arquitectura subyacente es LlamaForCausalLM con 8.030.261.312 parametros y una ventana de contexto maxima de 131.072 tokens.

El modelo resuelve el problema de desplegar localmente un asistente conversacional de 8B con menos restricciones de contenido que el Llama 3.1 original, manteniendo el formato de chat de Llama 3, soporte de tool calling y un tamano manejable en GPU de consumo. La cuantizacion IQ reduce el peso del repositorio a 10,0 GB en total (repartido entre varios ficheros de cuantizacion) frente a los ~16 GB en FP16, lo que permite ejecutarlo en tarjetas con 8-12 GB de VRAM.

Su relevancia actual radica en que combina un modelo base afinado para uso conversacional sin filtros agresivos con cuantizaciones optimizadas mediante iMatrix y un corpus de calibracion mixto (chat, tool calling, codigo y chain-of-thought), lo que mejora la fidelidad de las cuantizaciones de baja precision en tareas de codigo y matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |
| Tamano del repositorio | 10,0 GB |
| Plantilla de chat | Llama 3 (4.613 caracteres, compatible con --jinja) |
| Tokens de parada | `<|eot_id|>`, `<|eom_id|>` |
| Defaults de muestreo | temperature=0.6, top_p=0.9 |
| Perfil de cuantizacion | sota_protect, corpus de referencia bartowski_v6 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B: un transformer decoder-only con atencion por grupos (GQA), RoPE y ventana de contexto nativa de 128K tokens (131.072). El modelo base Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 es un ajuste fino de Llama 3.1 8B orientado a reducir la censura en respuestas conversacionales; la model card del repositorio cuantizado no detalla el dataset ni el procedimiento de ajuste del modelo base (no disponible).

La cuantizacion se realizo con llama.cpp usando cuantizaciones no lineales IQ (IQ4_NL e IQ4_XS) con proteccion de tensores criticos (salida y embedding) en Q8_0. El corpus de calibracion es bartowski_v6, un mix hibrido de chat multi-turno, tool calling, codigo y chain-of-thought compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). El objetivo declarado es preservar la fidelidad en tareas de codigo, matematicas y llamadas a funciones frente a cuantizaciones genericas.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Llama 3.
- Razonamiento y matematicas basicas (el corpus de calibracion incluye GSM8K y chain-of-thought).
- Generacion de codigo (calibrado con python_code_instructions_18k_alpaca).
- Tool calling / function calling mediante el formato JSON de Llama 3.1 y el token `<|eom_id|>`.
- Soporte de conversaciones con contexto largo de hasta 131.072 tokens.
- Modo conversacional sin filtros agresivos de contenido (modelo "uncensored"), orientado a usos creativos y de investigacion.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno en un portatil o estacion de trabajo con GPU de 8-12 GB gracias a las cuantizaciones IQ4 y a la ventana de 131K tokens, sin depender de APIs externas.
- Generacion de codigo en entornos de desarrollo: la calibracion con instrucciones de Python y el soporte de tool calling permiten integrarlo en asistentes de IDE o pipelines de generacion de scripts y tests.
- Automatizacion de agentes con function calling: el formato JSON de Llama 3.1 y el token de fin de mensaje permiten encadenar llamadas a herramientas en flujos de varios pasos.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Investigacion sobre alineacion y censura: al ser un modelo afinado para reducir filtros, es util como referencia en estudios comparativos sobre comportamiento de modelos y seguridad.
- Escritura creativa y generacion de contenido sin restricciones tematicas en entornos controlados de investigacion o prototipado.
- Chatbot de atencion tecnica offline: desplegado con Ollama o llama.cpp en una maquina local, puede gestionar consultas tecnicas con contexto largo y sin coste por token.

## Benchmarks y rendimiento

La model card del repositorio cuantizado reproduce los resultados reportados por el modelo base Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 (no se han publicado resultados especificos de las cuantizaciones IQ4_NL/IQ4_XS):

| Benchmark | Puntuacion |
|---|---|
| IFEval (0-shot, strict accuracy) | 77,92 |
| BBH (3-shot, normalized accuracy) | 29,69 |
| MATH Lvl 5 (4-shot, exact match) | 16,92 |
| GPQA (0-shot, acc_norm) | 4,36 |
| MuSR (0-shot, acc_norm) | 7,77 |
| MMLU-PRO (5-shot, accuracy) | 30,9 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con IQ4_XS/IQ4_NL (pesos ~4,5-5 GB mas KV cache y overhead), 8-10 GB para contextos largos o cuantizaciones Q5_K_M/Q6_K, y ~16 GB en FP16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10G, L4 o superiores para IQ4; A100/H100 solo si se necesita throughput alto o contexto completo de 128K con batching.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para IQ4_NL/IQ4_XS; con 6 GB puede requerir offload parcial a CPU o contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y vLLM/TGI si se convierte a safetensors o se sirve el modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; en un RTX 4090 con IQ4 se esperan del orden de decenas de tokens por segundo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF (este) | 8,03B | 131.072 | llama3.1 | GGUF IQ4_NL/IQ4_XS | Cuantizacion iMatrix de un fine-tune sin censura |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03B | 131.072 | llama3.1 | safetensors | Modelo base sin cuantizar, mismo fine-tune |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 131.072 | llama3.1 | safetensors | Modelo oficial con filtros de seguridad |
| ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF | 8,03B | 131.072 | llama3.1 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | Cuantizaciones K-quant estandar del mismo modelo |

## Limitaciones y advertencias

- Al ser un modelo "uncensored", puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de 8B; los benchmarks reportados (MMLU-PRO 30,9, GPQA 4,36) indican un rendimiento bajo en conocimiento experto y razonamiento avanzado.
- El modelo base no especifica los idiomas soportados en la informacion disponible; se asume predominio del ingles, con soporte limitado de otros idiomas.
- La licencia llama3.1 impone restricciones de uso comercial y requiere cumplir la licencia de Llama 3.1 Community License; conviene revisarla antes de desplegar en produccion.
- Las cuantizaciones IQ4 introducen perdida de precision frente a FP16; en tareas de codigo y matematicas puede degradar la calidad respecto al modelo base.
- No se han publicado evaluaciones de seguridad ni de sesgos para este fine-tune concreto.
- El repositorio tiene pocas descargas (639) y 0 likes, por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Cuantizaciones K-quant del mismo modelo: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
