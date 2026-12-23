# ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF

## Resumen

Olmo-3-7B-Instruct-heretic-i1-GGUF es la cuantizacion en formato GGUF del modelo Olmo-3-7B-Instruct-heretic, una variante "abliterated" o decensored del modelo instructivo Olmo 3 de 7.300 millones de parametros desarrollado originalmente por el Allen Institute for AI (Ai2). El modelo original ha sido modificado por yadavkapil7155 para reducir los rechazos ante solicitudes consideradas sensibles, y ggufvault lo ha cuantizado con llama.cpp usando cuantizaciones no lineales IQ4_NL e IQ4_XS con calibracion mediante matriz de importancia (imatrix) sobre un corpus hibrido de chat, herramientas, codigo y cadena de pensamiento.

La ficha corresponde a la edicion i1-GGUF, que emplea proteccion de tensores de salida y embedding en Q8_0 y un perfil de cuantizacion calibrado sobre el corpus bartowski_v6. Con 65.536 tokens de ventana de contexto, arquitectura Olmo3ForCausalLM y 7.300 millones de parametros, el modelo esta pensado para despliegue local en llama.cpp, Ollama, LM Studio y herramientas compatibles, con una huella de memoria notablemente inferior a la del modelo base en precision completa.

Es relevante ahora porque combina un modelo instructivo de ultima generacion de Ai2 con la demanda creciente de modelos sin filtros de rechazo para investigacion, evaluacion de seguridad y aplicaciones creativas, y lo ofrece en cuantizaciones de 4 bits que caben en GPU de consumo. La informacion disponible sobre la modificacion heretic es limitada: no se documentan el numero exacto de capas abliteradas ni la metodologia detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.298.011.136 (aproximadamente 7,30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (esta edicion i1-GGUF); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Olmo 3 de Ai2, con arquitectura Olmo3ForCausalLM (transformer decoder-only). Su linaje documentado pasa por allenai/Olmo-3-7B-Instruct-DPO y allenai/Olmo-3-7B-Instruct, con entrenamiento post-supervisado (SFT y DPO) sobre el dataset allenai/Dolci-Instruct-RL-7B. Sobre ese base, yadavkapil7155 produce la variante heretic/abliterated, que reduce los rechazos de 98/100 a 39/100 segun los datos copiados en la model card, con una divergencia KL de 0,1749 respecto al original.

La cuantizacion de esta edicion usa cuantizaciones no lineales IQ4_NL e IQ4_XS con proteccion de los tensores de salida y embedding en Q8_0, calibradas con imatrix sobre el corpus bartowski_v6, una mezcla de datos de chat multi-turno, llamadas a funciones, matematicas con cadena de pensamiento (openai/gsm8k) y codigo (iamtarun/python_code_instructions_18k_alpaca). El template de chat es ChatML con tokenizacion compatible con Jinja. Los valores de generacion por defecto en generation_config.json son temperature=0.6 y top_p=0.95. No se documenta el numero de tokens de entrenamiento del modelo base ni los detalles del proceso de abliteracion.

## Capacidades

- Generacion de texto conversacional en ingles con template ChatML.
- Razonamiento matematico y simbologico: los benchmarks del modelo base muestran 87,3 en MATH y 44,3 en AIME 2024 (figuras del Olmo 3 Instruct 7B completo, no de la variante heretic).
- Generacion de codigo con resultados del base de 77,2 en HumanEvalPlus y 60,2 en MBPP+.
- Seguimiento de instrucciones: 85,6 en IFEval en el modelo base.
- Tool calling y function calling: 49,8 en BFCL en el base.
- Capacidad conversacional multi-turno gracias a los 65.536 tokens de contexto.
- Modo abliterated orientado a reducir rechazos y respuestas evasivas.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito con etiquetas think en esta ficha.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite evaluar comportamientos sin filtros de rechazo y comparar la divergencia KL frente al Olmo 3 original en condiciones controladas.
- Red-team de modelos: generar solicitudes adversariales y medir respuestas sin las salvaguardas habituales para construir datasets de evaluacion.
- Generacion creativa sin restricciones editoriales: relatos, guiones y dialogos que requieren contenido maduro o temas delicados, ejecutables localmente con llama.cpp u Ollama.
- Asistente personal local en ingles: conversaciones de 64K de contexto en portatiles o estaciones de trabajo con GPU de consumo, sin enviar datos a la nube.
- Generacion de codigo asistida en entornos offline: integracion en LM Studio o llama.cpp con prompts de programacion, apropiado por la cuantizacion de 4 bits y el corpus de calibracion que incluye codigo.
- Prototipado de agentes conversacionales con function calling: el template Jinja y el formato ChatML permiten definir herramientas y probar flujos multi-paso en local antes de pasar a un modelo mayor.
- Evaluacion comparativa de cuantizaciones: al existir una edicion i1-GGUF y otra con Q_K_M, permite medir impacto de la cuantizacion sobre calidad de respuesta en tareas especificas.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles corresponden al modelo base Olmo 3 Instruct 7B (no a la variante heretic ni a la version cuantizada); se reproducen como referencia de la capacidad del linaje.

| Benchmark | Olmo 3 Instruct 7B DPO | Olmo 3 Instruct 7B (completo) | Qwen 3 8B (no reasoning) | Qwen 2.5 7B |
|---|---|---|---|---|
| MATH | 79,6 | 87,3 | 82,3 | 71,0 |
| AIME 2024 | 23,5 | 44,3 | 26,2 | 11,3 |
| BigBenchHard | 69,3 | 71,2 | 73,7 | 68,8 |
| HumanEvalPlus | 72,9 | 77,2 | 79,8 | 74,9 |
| MBPP+ | 55,9 | 60,2 | 64,4 | 62,6 |
| LiveCodeBench v3 | 18,8 | 29,5 | 53,2 | 34,5 |
| IFEval | 82,0 | 85,6 | 86,3 | 73,4 |
| MMLU | 69,1 | 69,1 | 80,4 | 77,2 |
| AlpacaEval 2 LC | 43,3 | 40,9 | 49,8 | 23,0 |
| BFCL (tool use) | 49,6 | 49,8 | 60,2 | 55,8 |

Datos especificos de la variante heretic: KL divergence de 0,1749 frente al original, y 39 rechazos sobre 100 frente a 98/100 del Olmo 3 original. No hay benchmarks propios de la cuantizacion GGUF.

## Requisitos de hardware

- VRAM estimada para IQ4_XS o IQ4_NL con contexto reducido: en torno a 4,5-5,5 GB incluyendo KV cache de contexto corto; crece con la longitud de contexto hasta varios GB adicionales con 64K tokens.
- GPU recomendadas para contexto completo: A100 40/80 GB, H100 o RTX 4090/3090 para ventanas cercanas a 64K.
- Cabe en GPU de consumo de 8 GB en cuantizacion de 4 bits con contexto moderado; RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4060 8 GB son candidatas razonables.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card; temperatura por defecto 0.6 y top_p 0.95.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Olmo-3-7B-Instruct-heretic-i1-GGUF (este) | 7,30B | 65.536 | apache-2.0 | Cuantizacion IQ4; abliterated; solo ingles |
| Olmo 3 7B Instruct (base) | ~7,3B | 65.536 | apache-2.0 | Version original de Ai2; sin abliteracion |
| Qwen 2.5 7B | ~7,6B | 128K (segun modelo) | variable (Apache/Qwen) | Multilingue; 77,2 MMLU frente a 69,1 de Olmo 3 |
| Granite 3.3 8B Instruct | ~8B | variable | Apache | 63,5 MMLU; orientado a empresa |

No se dispone del tamano aproximado de Olmo 3 Instruct 7B con exactitud distinta a la del ficha. La comparativa se apoya en los benchmarks mostrados en la model card del modelo base.

## Limitaciones y advertencias

- La modificacion heretic reduce rechazos y puede producir respuestas que, en condiciones normales, el modelo original filtraria: riesgo de contenido nocivo, ofensivo o legalmente sensible.
- La licencia Apache 2.0 permitiria uso comercial, pero la responsabilidad de contenido generado fuera de las salvaguardas recae en el usuario; conviene analizarlo antes de desplegar en produccion.
- El modelo solo soporta ingles (idioma declarado en: en); no hay evaluacion para castellano u otros idiomas.
- Riesgo de alucinacion notable en tareas de conocimiento abierto, con PopQA y GPQA moderados en el modelo base; el sobre-entrenamiento de tipo instructivo no elimina esta tendencia.
- La cuantizacion de 4 bits introduce degradacion adicional no cuantificada; no hay datos de benchmarks post-cuantizacion en esta ficha.
- La documentacion sobre la modificacion heretic es escasa: no se documenta que capas se abliteraron ni la metodologia exacta, lo que complica auditorias de seguridad.
- Ventana nominal de 65.536 tokens: el rendimiento real puede degradarse en contextos muy largos y el consumo de memoria crece de forma notable.
- El repositorio tiene 9,4 GB y 1.356 descargas con 0 likes en el momento de la consulta: proyecto de terceros sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF
- Modelo base (modificado): https://huggingface.co/yadavkapil7155/Olmo-3-7B-Instruct-heretic
- Linaje upstream: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Olmo 3 Instruct original: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Cuantizaciones K-Quants alternativas: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-GGUF
- Organizacion del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset Dolci-Instruct-RL-7B: https://huggingface.co/datasets/allenai/Dolci-Instruct-RL-7B
