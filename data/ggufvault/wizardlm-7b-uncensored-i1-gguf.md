# ggufvault/WizardLM-7B-Uncensored-i1-GGUF

## Resumen

WizardLM-7B-Uncensored-i1-GGUF es una cuantizacion GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, publicada por el usuario ggufvault. Se trata de una variante "uncensored" del conocido WizardLM-7B, afinada sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, que elimina las capas de rechazo tipicas de los modelos alineados y responde a practicamente cualquier instruccion. El modelo base cuenta con 6.738.423.808 parametros (aproximadamente 7B) y una arquitectura LlamaForCausalLM con una ventana de contexto maxima de 2.048 tokens.

Esta publicacion concreta no aporta pesos nuevos, sino versiones cuantizadas con el metodo iMatrix (i1-GGUF) de llama.cpp en tres perfiles: IQ4_NL, IQ4_XS e IQ3_M. El objetivo es facilitar el despliegue local en Ollama, llama.cpp, LM Studio, Jan o Open WebUI con requisitos de memoria muy reducidos (desde ~3,9 GB de RAM/VRAM para IQ3_M hasta ~4,9 GB para IQ4_NL). Es relevante para desarrolladores que necesitan un modelo de 7B ligero, sin filtros de contenido y ejecutable en hardware de consumo, aunque con limitaciones claras de contexto y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 6.738.423.808 (~7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano ggufvault/WizardLM-7B-Uncensored-GGUF |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); pesos originales en PyTorch/safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama (LlamaForCausalLM) con ~6,74 mil millones de parametros y una ventana de contexto de 2.048 tokens. El ajuste se realizo sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, una version sin filtrar de las instrucciones evolutivas de WizardLM, lo que explica el caracter "uncensored" del modelo: se eliminan las negativas sistematicas ante peticiones sensibles. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de esta publicacion reside en la cuantizacion: se emplean cuantizaciones no lineales IQ* de llama.cpp con proteccion de tensores de salida/embedding en Q8_0, calibradas con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, razonamiento matematico CoT y codigo, con ~20.480 tokens de calibracion en 40 chunks de 512). El perfil de proteccion de tensores se denomina sota_protect. Segun la model card, IQ4_NL supera a Q4_K_S a tamano similar e IQ3_M supera a Q3_K_M gracias a la calibracion por importancia.

## Capacidades

- Generacion de texto en ingles (idiomas adicionales no confirmados).
- Instrucciones generales de chat y razonamiento conversacional multi-turno.
- Generacion de codigo y fragmentos de programacion (el dataset de calibracion incluye python_code_instructions).
- Razonamiento matematico basico (el corpus de calibracion incluye gsm8k).
- Respuestas sin filtros de contenido ("uncensored"): no aplica rechazos por politica de seguridad.
- Inferencia local via llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Compatible con servidor OpenAI de llama.cpp (llama-server) y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Prototipado local en equipos de consumo: con IQ3_M (~3,23 GB) o IQ4_XS (~3,75 GB) cabe en GPU de 6-8 GB de VRAM, lo que permite iterar sobre prompts y flujos de generacion sin coste de API.
- Generacion de texto creativo sin restricciones: el caracter uncensored lo hace adecuado para ficcion, guiones o contenido editorial donde los modelos alineados aplican rechazos, siempre que el usuario asuma la responsabilidad legal y etica del contenido.
- Asistente de codigo offline: el modelo puede generar fragmentos de Python y otros lenguajes en entornos aislados (sin conexion), integrado en editores o scripts via llama-server con API compatible con OpenAI.
- Educacion e investigacion sobre alineacion: util como referencia para estudiar el efecto de eliminar el filtrado de seguridad en un modelo de 7B frente a su contraparte alineada.
- Chat conversacional de contexto corto: con 2.048 tokens de ventana es apto para interacciones breves de soporte o Q&A sobre documentos pequenos, no para conversaciones largas.
- Evaluacion de cuantizaciones: los tres perfiles IQ permiten comparar calidad frente a tamano y medir el impacto de la cuantizacion en tareas de chat y codigo.
- Despliegue embebido en aplicaciones de escritorio: la integracion con Ollama y LM Studio facilita incluirlo en herramientas locales sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica comparaciones cualitativas entre cuantizaciones (IQ4_NL frente a Q4_K_S, IQ3_M frente a Q3_K_M) sin cifras de MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: ~3,9 GB para IQ3_M, ~4,5 GB para IQ4_XS y ~4,9 GB para IQ4_NL (incluye margen de contexto y overhead).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); en datacenter, A100 o H100 funcionan pero son sobredimensionadas para un 7B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 6 GB de VRAM con offload completo (-ngl 99).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI; el repo hermano ofrece quants K estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WizardLM-7B-Uncensored-i1-GGUF (este) | ~6,74B | 2.048 | IQ4_NL, IQ4_XS, IQ3_M | other | Hugging Face (ggufvault) |
| QuixiAI/WizardLM-7B-Uncensored | ~6,74B | 2.048 | pesos completos (PyTorch) | other | Hugging Face (modelo base) |
| ggufvault/WizardLM-7B-Uncensored-GGUF | ~6,74B | 2.048 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | other | Hugging Face (repo hermano) |
| WizardLM-7B original | ~6,74B | 2.048 | multiples | licencia Llama/Llama 2 | Hugging Face (WizardLM) |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de rendimiento para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de seguridad, por lo que puede generar contenido sensible, sesgado o inapropiado; no se recomienda su uso en produccion orientada al publico sin moderacion adicional.
- Ventana de contexto limitada a 2.048 tokens: insuficiente para documentos largos, conversaciones extensas o tareas de RAG con mucho contexto.
- Riesgo de alucinacion propio de un modelo de 7B de generacion anterior; no hay datos de evaluacion de fidelidad.
- Idiomas soportados no documentados; el entrenamiento y la calibracion estan centrados en ingles, por lo que el rendimiento en castellano es incierto.
- Licencia "other": no se detallan los terminos exactos en la informacion disponible; es imprescindible revisar la licencia del modelo base (QuixiAI/WizardLM-7B-Uncensored) y de WizardLM antes de cualquier uso comercial.
- La cuantizacion IQ3_M introduce perdida de calidad adicional; para tareas sensibles se recomienda IQ4_XS o IQ4_NL.
- Sin soporte documentado de tool calling, agentes o capacidades multimodales.
- Fecha de creacion del repo (2026-12-14) y bajo numero de descargas (1.349) y likes (0): ecosistema reducido y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Repo hermano con quants K estandar: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de ajuste: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- llama.cpp: https://github.com/ggml-org/llama.cpp
