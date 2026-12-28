# ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo Nanbeige4.3-3B-Chiseled, un modelo de lenguaje de 4,17 mil millones de parametros desarrollado por WarCollarIndustries sobre la base Nanbeige/Nanbeige4.3-3B. La cuantizacion la firma ggufvault, que publica variantes compactas no lineales IQ4_NL, IQ4_XS e IQ3_M construidas con llama.cpp y calibradas con una mezcla multi-dominio propia (bartowski_v6).

El modelo resuelve el problema del despliegue local de un LLM de razonamiento con una ventana de contexto excepcionalmente larga: 524.288 tokens frente a los habituales 32.000 o 128.000 de modelos de tamano similar. La variante Chiseled anade un ajuste orientado a eficiencia que, segun los datos del autor, reduce el numero de tokens generados por respuesta correcta en un 33,4% y las respuestas que agotan el limite de tokens en un 51,5%, manteniendo y en varios benchmarks mejorando la precision respecto al modelo base.

Es relevante ahora porque permite ejecutar un modelo de 4,17B con soporte de razonamiento y agentes en GPU de consumo, con runtime estandar como llama.cpp, Ollama o LM Studio, y bajo licencia Apache 2.0, lo que facilita su adopcion comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal) |
| Parametros totales | 4,17B (4.169.800.704) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con imatrix y proteccion de tensores Q8_0 en salida y embeddings) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura NanbeigeForCausalLM, un transformer causal de 4,17 mil millones de parametros con una ventana maxima de 524.288 tokens y plantilla de chat ChatML compatible con modo razonamiento (etiquetas think), copiada del modelo base WarCollarIndustries/Nanbeige4.3-3B-Chiseled. Los pesos de esta distribucion derivan de esa version Chiseled, que a su vez procede de Nanbeige/Nanbeige4.3-3B. No se han facilitado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Sobre la cuantizacion, ggufvault utiliza cuantizacion IQ no lineal con matrices de importancia (imatrix) calibradas sobre el corpus bartowski_v6, una mezcla hibrida de chat multi-turno, tool calling, codigo y cadenas de pensamiento. El dataset de calibracion combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con un perfil de proteccion de tensores sota_protect. Los valores de muestreo recomendados en generation_config.json son temperature=0,6, top_p=0,95 y top_k=20.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Modo de razonamiento con etiquetas think y cadena de pensamiento; el autor reporta mejoras en AIME (90% en la variante Chiseled).
- Generacion de codigo, con HumanEval en 92,7% en la variante Chiseled FP16 de referencia.
- Matematicas y problemas de razonamiento (AIME, MATH-500, GSM8K en la calibracion).
- Soporte de tool calling y function calling, segun los tags del repositorio y la calibracion con datos de herramientas.
- Capacidades agenticas y de razonamiento multi-paso, con mejoras reportadas en repositorios ML multi-turno (tasa de acierto de 31,8% a 59,1%).
- Multilingue limitado a ingles y chino.
- Instrucciones complejas (IFEval 84,0% en la variante Chiseled).

## Casos de uso

- Atencion al cliente automatizada: con 524.288 tokens de contexto, el modelo puede mantener conversaciones largas y recuperar informacion de historiales extensos sin trocear; su modo razonamiento ayuda en consultas con varias condiciones.
- Asistente de codigo en local: los GGUF IQ4 se ejecutan en portatiles y estaciones con IPA grafica; la cuantizacion protege tensores de salida para no degradar la generacion de codigo, y HumanEval ronda el 92% en la variante de referencia.
- Agentes de ingenieria sobre repositorios: el contexto de 512K permite cargar varios archivos y seguir tareas multi-turno; el autor reporta un aumento de tasa de exito en repositorios ML multi-turno de 31,8% a 59,1% con la variante Chiseled.
- Razonamiento matematico en servidores de bajo coste: AIME en 90% con una fraccion del coste de modelos de decenas de miles de millones de parametros; util para tutoria o generacion de problemas resueltos.
- Procesamiento de documentos largos: contratos, informes tecnicos o transcripciones de mas de 100.000 tokens sin tecnicas de recuperacion externas, gracias a la ventana de 524K.
- Pipelines de CI/CD con tool calling: integracion en tareas de revision de codigo o ejecucion de funciones estructuradas mediante plantilla ChatML y llamadas a herramientas.
- Despliegue en escritorio y edge: distribucion directa en Ollama, LM Studio, Jan y Open WebUI, sin necesidad de servidores de alta gama.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la variante Chiseled en FP16 antes de cuantizar y comparan con el modelo base Nanbeige4.3-3B.

| Suite | Nanbeige4.3-3B base | Nanbeige4.3-3B-Chiseled FP16 | Delta |
|---|---:|---:|---:|
| 5-Suite Combined (2.691 items) | 82,65% | 85,28% | +2,63 pp |
| Fallos por limite de tokens | 270 | 131 | -51,5% |
| Tasa de acierto en ML multi-turno (22 repos) | 31,8% | 59,1% | 1,86x |

| Benchmark | Base | Chiseled FP16 | Ahorro de tokens |
|---|---:|---:|---:|
| HumanEval (164) | 91,5% | 92,7% | -28,6% |
| ARC-Challenge (319) | 94,4% | 95,9% | -40,2% |
| MMLU-Pro (200) | 67,0% | 70,0% | -36,6% |
| BBH (200) | 84,5% | 87,5% | -49,3% |
| IFEval (200) | 75,0% | 84,0% | -28,1% |
| TruthfulQA (200) | 77,0% | 76,5% | -38,1% |
| AIME (60) | 85,0% | 90,0% | -10,9% |
| ML Single-Turn Hard (102) | 45,1% | 53,9% | -21,8% |

No se han publicado resultados de los GGUF cuantizados (IQ4_NL, IQ4_XS, IQ3_M) en la informacion disponible; las cifras anteriores corresponden al modelo en FP16.

## Requisitos de hardware

- VRAM estimada (calculada a partir de los 4,17B de parametros): aproximadamente 2,3 GB en FP16? No; en FP16 serian unos 8,3 GB, en IQ4_NL/IQ4_XS unos 2,3-2,5 GB, y en IQ3_M unos 1,8-2,0 GB.
- GPU recomendadas: RTX 4060 8 GB, RTX 4070 o RTX 4090 24 GB para FP16 y cuantizaciones altas; A100 y H100 para servicios multi-cliente con contexto largo.
- Cabe en GPU de consumo: si, incluso en tarjetas de 4-6 GB en IQ4/IQ3; el limite es el contexto, ya que 524K tokens requieren KV cache adicional que puede superar la memoria en configuraciones amplias.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; --jinja necesario para la plantilla de chat.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled i1-GGUF | 4,17B | 524.288 | Apache 2.0 | GGUF (IQ4_NL/IQ4_XS/IQ3_M) | Version cuantizada; pensada para ejecucion local |
| Nanbeige4.3-3B-Chiseled-GGUF | 4,17B | 524.288 | Apache 2.0 | GGUF (Q8_0/Q6_K/Q5_K_M/Q4_K_M) | Cuantizaciones K-Quants estaticas de ggufvault |
| Nanbeige4.3-3B base | 4,17B | 524.288 | Apache 2.0 | safetensors | Primer eslabon; sin ajuste de eficiencia |
| Otros modelos de ~3-4B (p. ej. Qwen familia) | no disponible | no disponible | no disponible | no disponible | Sin datos estandarizados en esta ficha |

No se dispone de benchmarks comparativos directos con otras alternativas de 3-4B en la informacion proporcionada.

## Limitaciones y advertencias

- El idioma de soporte es exclusivamente ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las tareas de razonamiento y agente requieren validacion externa.
- La cuantizacion IQ reduce la precision respecto a FP16; las cifras de benchmarks del autor son de la variante FP16, no de los GGUF publicados.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar las atribuciones del modelo base y de la cuantizacion.
- El contexto efectivo puede ser inferior a 524K en cuantizaciones bajas por gestion de KV cache y presupuesto de memoria.
- La variante Chiseled es un ajuste de WarCollarIndustries no revisado de forma independiente en los datos disponibles; la plantilla ChatML debe usarse con --jinja para evitar errores de formato.
- No se ha confirmado soporte de tool calling en el propio GGUF; el soporte proviene de la model card del modelo base y de la calibracion, por lo que debe probarse en cada runtime.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF
- Modelo base cuantizado: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Linea upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Cuantizaciones K-Quants: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
