# ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-i1-GGUF es la edición cuantizada en formato GGUF del modelo Nanbeige4.3-3B-Chiseled, una variante afinada por WarCollarIndustries sobre la arquitectura Nanbeige4.3-3B del laboratorio Nanbeige. La ficha corresponde concretamente al repositorio publicado por ggufvault, que distribuye pesos cuantizados mediante el método iMatrix de llama.cpp en perfiles IQ4_NL, IQ4_XS e IQ3_M, pensados para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo cuenta con 4,17 mil millones de parámetros y una ventana de contexto máxima declarada de 524.288 tokens (512K), lo que lo sitúa en una categoría poco habitual para su tamaño: modelos pequeños con contexto largo y capacidades de razonamiento, código, matemáticas y uso de herramientas. La versión "Chiseled" introduce un ajuste orientado a la eficiencia: según los datos de la model card, reduce el consumo de tokens por respuesta correcta en un 33,4 % y las fallas por límite de tokens en un 51,5 % respecto al modelo base, manteniendo o mejorando la precisión.

Es relevante ahora porque permite desplegar un modelo de razonamiento con contexto de 512K en hardware de consumo, con licencia Apache 2.0 y plantilla ChatML compatible con el modo "thinking" de la familia Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal, segun metadatos del repo) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); los K-Quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en un repo separado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fuente original en transformers/safetensors) |

Datos adicionales: tamano del repositorio 8,3 GB; pipeline text-generation; libreria transformers; modelo base WarCollarIndustries/Nanbeige4.3-3B-Chiseled; linaje upstream Nanbeige/Nanbeige4.3-3B. Ajustes de muestreo por defecto en `generation_config.json`: temperature 0,6, top_p 0,95, top_k 20.

## Arquitectura y entrenamiento

La arquitectura declarada es NanbeigeForCausalLM, un transformer causal de 4,17B de parametros con ventana de contexto de 524.288 tokens. La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa; esos datos figuran como no disponibles en la informacion proporcionada.

El proceso de cuantizacion de ggufvault utiliza cuantizaciones no lineales IQ* con proteccion de tensores de salida y embeddings en Q8_0 (`sota_protect`). El corpus de calibracion es `bartowski_v6`, una mezcla hibrida de chat, uso de herramientas, codigo y cadena de pensamiento que combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat es ChatML (compatible con Qwen y con etiquetas think) copiada del modelo base Chiseled, con soporte para `--jinja` en llama.cpp.

El ajuste "Chiseled" del modelo base se evaluo sobre 2.691 elementos: mejora la precision en 2,63 puntos porcentuales, reduce un 51,5 % las fallas por limite de tokens, acorta la longitud media de finalizacion un 31,3 % (de 2.675,7 a 1.838,5 tokens) y reduce los tokens por respuesta correcta un 33,4 %. No se detalla en la informacion disponible si hubo RLHF, DPO u otro metodo de alineacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino con plantilla ChatML.
- Razonamiento de multiples pasos y modo "thinking" mediante etiquetas think en la plantilla.
- Generacion de codigo: HumanEval del modelo base Chiseled alcanza 92,7 % de precision.
- Matematicas: AIME con 90,0 % de precision en el modelo Chiseled; MATH-500 evaluado en el conjunto externo.
- Soporte de tool calling y function calling, segun la composicion del corpus de calibracion (chat + tool + code + CoT).
- Razonamiento agente multi-turno: casos de repositorios ML de multiples turnos evaluados.
- Contexto largo de 512K tokens para documentos extensos y conversaciones largas.
- Capacidades de eficiencia orientadas a produccion: respuestas mas cortas con igual o mayor precision.

## Casos de uso

- Asistente de codigo en local: el modelo alcanza 92,7 % en HumanEval y puede ejecutarse con llama.cpp u Ollama en una GPU de consumo, lo que permite autocompletado y generacion de funciones sin enviar codigo a la nube.
- Razonamiento matematico asistido: con un 90 % en AIME, es adecuado para tutoria de problemas de competicion o validacion de derivaciones paso a paso con las etiquetas think.
- Atencion al cliente multi-turno: la ventana de 512K tokens permite mantener historiales largos de conversacion y documentos de producto en un solo contexto.
- Analisis de documentos extensos: resumen y preguntas y respuestas sobre contratos, informes o bases de codigo completas aprovechando el contexto de 524.288 tokens.
- Agentes automatizados con uso de herramientas: la plantilla ChatML con soporte de function calling permite construir agentes que invocan APIs o scripts dentro de pipelines locales.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ3_M e IQ4_XS permiten ejecutar el modelo en CPU con llama.cpp u Ollama para prototipado y pruebas.
- Evaluacion e investigacion reproducible: al ser Apache 2.0 y estar cuantizado con calibracion documentada, es util como base para experimentos de cuantizacion o de razonamiento eficiente en entornos academicos.

## Benchmarks y rendimiento

Los datos corresponden al modelo base Chiseled en FP16 (referencia previa a la cuantizacion), copiados de la model card; no hay cifras especificas de los ficheros GGUF cuantizados.

| Suite | Nanbeige4.3-3B (Base) | Nanbeige4.3-3B-Chiseled (FP16) | Delta |
|---|---:|---:|---:|
| 5-Suite Combined (2,691) | 82,65 % | 85,28 % | +2,63 pp |
| Core 8-Bench (1,583) | 83,01 % | 85,60 % | +2,59 pp |
| AIME (60) | 85,00 % | 90,00 % | +5,00 pp |
| GPQA Diamond 16K (198) | 71,72 % | 73,23 % | +1,51 pp |
| Unseen External (1.028) | 65,37 % | 66,73 % | +1,36 pp |
| ML Hard + Multi-Turn Agent Repos (142) | 48,59 % | 59,86 % | +11,27 pp |

| Benchmark | Base (precision) | Chiseled (precision) | Ahorro de tokens |
|---|---:|---:|---:|
| HumanEval (164) | 91,5 % | 92,7 % | -28,6 % |
| ARC-Challenge (319) | 94,4 % | 95,9 % | -40,2 % |
| MMLU-Pro (200) | 67,0 % | 70,0 % | -36,6 % |
| BBH (200) | 84,5 % | 87,5 % | -49,3 % |
| IFEval (200) | 75,0 % | 84,0 % | -28,1 % |
| TruthfulQA (200) | 77,0 % | 76,5 % | -38,1 % |
| AIME (60) | 85,0 % | 90,0 % | -10,9 % |
| ML Single-Turn Hard (102) | 45,1 % | 53,9 % | -21,8 % |
| Multi-Turn Hard ML Repos (22) | 31,8 % | 59,1 % | tasa de exito 1,86x |

Metricas agregadas de eficiencia (2.691 elementos): fallas por limite de tokens de 270 a 131 (-51,5 %); longitud media de finalizacion de 2.675,7 a 1.838,5 tokens (-31,3 %); tokens por respuesta correcta de 3.237,6 a 2.155,7 (-33,4 %, +50,2 % de respuestas por token).

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,17B de parametros, un GGUF IQ4 ronda los 2,5-3 GB de pesos; IQ3_M baja de los 2 GB, mientras que Q8_0 se aproxima a 4,5 GB. La KV cache crece con el contexto y puede ser el factor dominante si se usan ventanas cercanas a 512K.
- GPU recomendadas: A100 u H100 para contextos muy largos o despliegues concurrentes; RTX 4090 o RTX 3090 para ejecucion comoda en FP16 y cuantizaciones altas.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas con IQ4_NL o IQ4_XS; las cuantizaciones IQ3_M permiten incluso equipos con 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card; tambien vLLM o TGI si se dispone de los pesos originales en safetensors, aunque la informacion disponible no confirma soporte especifico de esos motores para la arquitectura Nanbeige.
- Latencia y throughput estimados: no disponible de forma numerica; la model card solo documenta ahorros de tokens derivados del ajuste Chiseled.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-i1-GGUF | 4,17B | 512K | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Edicion cuantizada con iMatrix, orientada a eficiencia |
| Nanbeige4.3-3B-Chiseled | 4,17B | 512K | Apache 2.0 | Safetensors | Modelo base sin cuantizar, referencia FP16 |
| Nanbeige4.3-3B | 4,17B | 512K | no disponible | Safetensors | Modelo original Nanbeige; precision 82,65 % en 5-Suite Combined |
| ggufvault/Nanbeige4.3-3B-Chiseled-GGUF | 4,17B | 512K | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante con K-Quants estaticos del mismo autor |

No se dispone en la informacion proporcionada de comparativas con modelos de terceros del mismo tamano; las cifras comparativas se limitan al linaje Nanbeige.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente en ingles y chino, el comportamiento en castellano puede degradarse.
- Riesgo de alucinacion: TruthfulQA apenas mejora (76,5 % en Chiseled frente a 77,0 % del base), por lo que persiste un riesgo apreciable en preguntas factuales.
- Contexto e idiomas: la ventana de 512K es nominal; el uso real de contextos muy largos depende de la VRAM y de la implementacion de KV cache, y los idiomas soportados declarados son solo ingles y chino.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial, pero conviene verificar las condiciones del modelo upstream Nanbeige y del ajuste Chiseled.
- Advertencia de produccion: los benchmarks publicados corresponden al modelo FP16; las cuantizaciones IQ3_M e IQ4_XS pueden introducir perdidas de precision no medidas en esta ficha. La arquitectura Nanbeige y la plantilla ChatML con etiquetas think requieren un runtime compatible (`--jinja` en llama.cpp) para funcionar correctamente.
- Capacidad agente: en tareas dificiles de ML el rendimiento sigue siendo moderado (53,9 % en ML Single-Turn Hard), por lo que conviene supervisar los agentes en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF
- Modelo base Chiseled: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Modelo upstream Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante con K-Quants estaticos: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
