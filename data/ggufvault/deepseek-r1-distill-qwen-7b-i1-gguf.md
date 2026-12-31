# ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF

## Resumen

`ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF` es una version cuantizada en formato GGUF del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, un modelo de lenguaje de 7.615.616.512 parametros derivado de la familia Qwen2 y destilado a partir de DeepSeek-R1. La ficha corresponde a un repositorio de terceros (ggufvault) que publica conversiones con cuantizacion no lineal `IQ*` (concretamente `IQ4_NL` e `IQ4_XS`), generadas con llama.cpp e iMatrix, con proteccion de tensores de salida y de embedding en `Q8_0`.

El modelo resuelve el problema de ejecutar localmente un modelo de razonamiento con modo de pensamiento ("thinking") en hardware de consumo, sin necesidad de GPU de datacenter. La arquitectura es `Qwen2ForCausalLM`, con una ventana de contexto declarada de 131.072 tokens (128K) y una licencia MIT que permite uso comercial sin restricciones de atribucion mas alla de la propia licencia.

Es relevante ahora porque combina tres elementos poco frecuentes en un modelo de 7,6B ejecutable en un portatil: razonamiento encadenado de estilo R1, contexto de 128K y una licencia permisiva. Ademas, el repositorio se actualizo a finales de diciembre de 2026 y acumula 3.486 descargas, lo que indica traccion real en el ecosistema local (Ollama, LM Studio, llama.cpp, Jan, Open WebUI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only, denso) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizacion no lineal iMatrix); los K-Quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en un repositorio separado |
| Idiomas soportados | no disponible (la model card del repositorio no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del modelo base disponibles en el repo original) |

## Arquitectura y entrenamiento

El modelo base `DeepSeek-R1-Distill-Qwen-7B` es un transformer denso decoder-only de la familia Qwen2 con 7,62B de parametros. Se obtuvo por destilacion de DeepSeek-R1 (un modelo MoE de 671B totales y 37B activos) sobre la arquitectura Qwen2, de modo que el resultado hereda el comportamiento de razonamiento con modo de pensamiento del modelo profesor pero en un unico modelo denso de 7,6B. La plantilla de chat es ChatML con soporte de etiquetas think, copiada del repositorio original, y es compatible con `--jinja` en llama.cpp.

Sobre el proceso de cuantizacion de este repositorio: se ha aplicado iMatrix (calibracion basada en importancia por tensor) con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought). La composicion del dataset de calibracion citada incluye `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se protegen con `Q8_0` los tensores de salida y de embedding, perfil descrito como `sota_protect`. Los parametros de muestreo recomendados en `generation_config.json` son `temperature=0.6` y `top_p=0.95`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset de preentrenamiento ni si se aplico RLHF o DPO en la destilacion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento encadenado con modo de pensamiento (etiquetas think), heredado de DeepSeek-R1.
- Razonamiento matematico: el modelo base reporta resultados destacados en AIME 2024, MATH-500 y CNMO 2024.
- Generacion y resolucion de codigo: LiveCodeBench, Codeforces y SWE Verified en las cifras del modelo base.
- Soporte de contextos largos de hasta 131.072 tokens, util para documentos extensos y conversaciones prolongadas.
- Capacidad multilingue declarada de forma implicita en los benchmarks del modelo base (ingles, chino), aunque el repositorio no publica lista de idiomas soportados.
- Integracion con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se declaran capacidades de vision, audio ni tool calling especifico en la informacion disponible del repositorio; el corpus de calibracion incluye tool calling, pero no hay confirmacion explicita de funcionamiento en produccion.

## Casos de uso

- Inferencia local en portatil con GPU de consumo: al ocupar aproximadamente 4-5 GB en IQ4_NL, cabe en tarjetas de 8 GB y permite ejecutar razonamiento con modo de pensamiento sin conexion a la nube, lo que resulta util en entornos con requisitos de privacidad.
- Asistente de programacion offline: con 128K de contexto se pueden cargar varios ficheros de un repositorio y pedir refactorizaciones o explicaciones de codigo, sin enviar codigo propietario a servicios externos.
- Analisis de documentos largos: contratos, informes o articulos de decenas de miles de tokens caben en la ventana de 131.072 tokens, permitiendo resumenes y preguntas y respuestas sobre el documento completo.
- Tutoria matematica paso a paso: el modo de pensamiento del modelo base, entrenado con datos de tipo GSM8K y MATH, sirve para mostrar el desarrollo de problemas y detectar errores intermedios.
- Prototipado de agentes locales: desplegado con llama.cpp u Ollama y la plantilla ChatML con soporte `--jinja`, se puede integrar en un bucle de agente con herramientas externas, siempre que se valide el comportamiento de tool calling en pruebas propias.
- Evaluacion comparativa de cuantizaciones: el repositorio esta pensado para comparar `IQ4_NL` e `IQ4_XS` frente a los K-Quants del repositorio hermano, util para investigadores que miden la degradacion por cuantizacion en tareas de razonamiento.
- Base para fine-tuning ligero de dominio: al ser un modelo denso de 7,6B con licencia MIT, es candidato razonable para LoRA en dominios especificos (legal, sanitario, soporte tecnico) con coste de entrenamiento contenido.

## Benchmarks y rendimiento

La model card del repositorio incluye tablas copiadas del modelo base. Las dos tablas publicadas comparan DeepSeek-R1 (671B MoE) con Claude-3.5-Sonnet-1022, GPT-4o 0513, DeepSeek V3 y OpenAI o1-mini; la segunda tabla, dedicada a los modelos destilados, esta cortada en la informacion disponible (solo aparece la fila GPT-4o-0513). No se publican resultados especificos de las cuantizaciones IQ4_NL e IQ4_XS de este repositorio.

Cifras relevantes de la tabla del modelo base (DeepSeek R1 a plena precision, no del destilado 7B):

| Categoria | Benchmark (metrica) | DeepSeek R1 | OpenAI o1-1217 | GPT-4o 0513 |
|---|---|---|---|---|
| Ingles | MMLU (Pass@1) | 90,8 | 91,8 | 87,2 |
| Ingles | MMLU-Pro (EM) | 84,0 | no disponible | 72,6 |
| Ingles | DROP (3-shot F1) | 92,2 | 90,2 | 83,7 |
| Ingles | GPQA-Diamond (Pass@1) | 71,5 | 75,7 | 49,9 |
| Ingles | AlpacaEval 2.0 (LC-winrate) | 87,6 | no disponible | 51,1 |
| Ingles | ArenaHard (GPT-4-1106) | 92,3 | no disponible | 80,4 |
| Codigo | LiveCodeBench (Pass@1-CoT) | 65,9 | 63,4 | 34,2 |
| Codigo | Codeforces (percentil) | 96,3 | 96,6 | 23,6 |
| Codigo | SWE Verified (resueltos) | 49,2 | 48,9 | 38,8 |
| Codigo | Aider-Polyglot (acc.) | 53,3 | 61,7 | 16,0 |
| Matematicas | AIME 2024 (Pass@1) | 79,8 | 79,2 | 9,3 |
| Matematicas | MATH-500 (Pass@1) | 97,3 | 96,4 | 74,6 |
| Matematicas | CNMO 2024 (Pass@1) | 78,8 | no disponible | 10,8 |
| Chino | C-Eval (EM) | 91,8 | no disponible | 76,0 |
| Chino | CLUEWSC (EM) | 92,8 | no disponible | 87,9 |

Advertencia: estas cifras corresponden al modelo MoE de 671B y no deben atribuirse al destilado de 7,62B ni a las cuantizaciones de este repositorio. Para el destilado de 7B la model card enlaza una figura (`figures/benchmark.jpg`) y una segunda tabla que no estan completas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los ficheros `IQ4_NL` e `IQ4_XS` de un modelo de 7,62B ocupan del orden de 4,2-4,6 GB (tamano del repo completo: 9,6 GB, incluyendo todas las variantes). Con overhead de contexto KV cache es prudente reservar 5-6 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA RTX 4060 Ti 16 GB, RTX 4070 y superiores para trabajar comodos con contextos largos; A100, H100 o L40S para despliegues multiusuario con vLLM.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, RTX 4070) en cuantizacion IQ4; en 6 GB con contextos reducidos o descarga parcial a CPU (offload).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados explicitamente); vLLM y TGI requieren preferentemente los pesos safetensors del modelo base o cuantizaciones compatibles como AWQ/GPTQ.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B (original) | 7,62B | 131.072 | MIT | safetensors en Hugging Face | Referencia a plena precision; benchmarks del destilado en tabla parcial de la model card |
| DeepSeek-R1-Distill-Qwen-7B-GGUF (ggufvault, K-Quants) | 7,62B | 131.072 | MIT | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Cuantizacion estatica clasica; util para comparar frente a IQ4 |
| DeepSeek-R1-Distill-Qwen-7B-i1-GGUF (esta ficha) | 7,62B | 131.072 | MIT | GGUF IQ4_NL, IQ4_XS | Cuantizacion no lineal con proteccion Q8_0 en salida y embedding |

Otras alternativas de la misma categoria (destilados 7B con modo de pensamiento o modelos Qwen2 de 7B) no se detallan en la informacion proporcionada, por lo que no se comparan cifras concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como modelo entrenado con corpus web y datos de destilacion, cabe esperar sesgos culturales y de idioma (mayor cobertura de ingles y chino).
- Riesgo de alucinacion: el modo de pensamiento aumenta la longitud de la respuesta y puede generar cadenas de razonamiento plausibles pero incorrectas; es necesario validar en tareas sensibles y usar `temperature=0.6` y `top_p=0.95` como recomienda la configuracion de origen.
- Limitaciones de contexto e idioma: la ventana de 131.072 tokens es la declarada en la model card, pero la calidad efectiva en los extremos del contexto no esta verificada en la informacion disponible; no hay lista oficial de idiomas soportados.
- Degradacion por cuantizacion: las cuantizaciones IQ4 a 4 bits introducen perdida respecto al modelo en BF16. El impacto en tareas de razonamiento matematico y codigo no se cuantifica en este repositorio.
- Restricciones de licencia: MIT, permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no impone clausulas de uso aceptable mas alla de la legislacion aplicable.
- Caveat de produccion: este repositorio es una conversion de terceros (ggufvault), no oficial de DeepSeek; conviene verificar la integridad de los ficheros y reproducir las evaluaciones antes de desplegarlos. Las cifras de benchmarking publicadas corresponden al modelo MoE de DeepSeek-R1 y no al destilado de 7B, por lo que no deben usarse como expectativas de rendimiento del destilado.
- El repositorio tiene 0 likes y 3.486 descargas en el momento de la consulta; es un proyecto joven (creado el 21 de diciembre de 2026, actualizado el 29 de diciembre de 2026) sin historial de mantenimiento prolongado.
- Los K-Quants estaticos no estan en este repositorio: quien los necesite debe acudir al repositorio hermano `ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF`.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF
- Repositorio GGUF con K-Quants: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` y `calibration_datav5.txt` de Bartowski (referenciados en la model card)
- Paper y blog oficiales de DeepSeek-R1: no disponibles en la informacion proporcionada.
