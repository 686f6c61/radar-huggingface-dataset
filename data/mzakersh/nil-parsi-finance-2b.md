# mzakersh/NIL-Parsi-Finance-2B

## Resumen

Darab 2B es un ajuste fino de `google/gemma-2-2b-it` desarrollado por Neural Intelligence Labs (bajo el identificador `mzakersh`) para responder preguntas en persa sobre tablas y pasajes de informes financieros proporcionados en el propio prompt. El modelo parte de la version instructiva de Gemma 2 2B y se ha adaptado mediante entrenamiento completo de pesos (full-weight fine-tuning) en dos etapas sucesivas: primero sobre FinQA y despues sobre una adaptacion al persa del dataset TAT-QA. Es el primer modelo de la familia NIL Parsi.

La propuesta es acotada pero concreta: no se trata de un asistente financiero general, sino de un extractor y razonador numerico que trabaja sobre evidencia suministrada en el contexto (tablas y fragmentos de informe en ingles, preguntas e instrucciones en persa). El modelo tiene 2.614.341.888 parametros y se distribuye en formato safetensors con la arquitectura y la plantilla de chat originales de Gemma 2. La libreria declarada es MLX, lo que orienta el uso hacia Apple Silicon.

Su relevancia actual es doble: por un lado, demuestra un flujo de entrenamiento completo sobre hardware de consumo (Apple Silicon con Unsloth Studio y backend MLX); por otro, publica una evaluacion honesta sobre un subconjunto de 40 ejemplos que revela tanto mejoras claras como errores aritmeticos persistentes. Es un modelo de investigacion y evaluacion, no un componente listo para produccion financiera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2 2B, con atencion alterna local/global y soft-capping) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento; ventana nativa de Gemma 2 2B: 8.192 tokens (no verificado para este checkpoint) |
| Tipos de cuantizacion | No disponible (el repo publica pesos BF16 con tensores de normalizacion en FP32; no se listan variantes GGUF/INT4/INT8) |
| Idiomas soportados | Persa (fa) y ingles (en) |
| Licencia | Gemma Terms of Use (incluye restricciones de la seccion 3.2 y la Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (BF16 + FP32 para normalizacion), libreria MLX |
| Tamano del repositorio | 5,3 GB |
| Modelo base | google/gemma-2-2b-it |
| Dataset de entrenamiento | mzakersh/Persian-TAT-QA (12.621 conversaciones de entrenamiento) |
| Descargas / likes | 48 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2 2B: un transformer decoder-only con atencion por ventanas alternas (capas de atencion local y global intercaladas), RMSNorm y soft-capping en los logits de atencion. No se ha modificado la arquitectura; el ajuste es puramente de pesos. La exportacion conserva la plantilla de chat original de Gemma 2 y almacena los tensores de normalizacion en FP32 y el resto en BF16.

El entrenamiento se realizo en dos fases encadenadas: primero un run sobre FinQA y despues un run sobre la adaptacion persa de TAT-QA, partiendo del checkpoint de escala de FinQA. La fase TAT-QA consistio en una epoca de entrenamiento completo de pesos en BF16 usando Unsloth Studio sobre Apple Silicon con backend MLX. Se emplearon las 12.621 conversaciones de entrenamiento revisadas de Persian TAT-QA y la perdida se calculo unicamente sobre las completaciones del asistente. Hiperparametros: optimizador SGD, tasa de aprendizaje pico 1e-4, decaimiento lineal con 100 pasos de warmup, weight decay 0,001, batch size 1 sin acumulacion, contexto de 1.024 tokens y semilla 3407. La validacion se hizo sobre 40 conversaciones de desarrollo separadas, cada 250 pasos y al final. El checkpoint publicado es el paso 12.621.

## Capacidades

- Respuesta a preguntas en persa sobre tablas financieras y pasajes de informes proporcionados en el prompt.
- Razonamiento numerico basico: sumas, restas, promedios y calculos de variacion entre periodos sobre los datos del contexto.
- Extraccion de spans: localizacion de cifras y unidades dentro de la evidencia suministrada.
- Generacion de texto conversacional en persa con formato de chat Gemma.
- Comprension de evidencia en ingles con pregunta e instruccion en persa (escenario bilingue fa/en).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del calculo directo.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode).
- Capacidad multilingue limitada a persa e ingles segun la model card.

## Casos de uso

- Extraccion de cifras de estados financieros: dado un fragmento de informe con una tabla de ingresos o gastos, el modelo localiza la cifra solicitada y la devuelve con su unidad. Adecuado porque el entrenamiento se centra en span questions sobre evidencia explicita.
- Calculo de variaciones interanuales: con dos periodos en el prompt, el modelo puede plantear la resta o el porcentaje de variacion. Util para prototipos de analisis rapido, con validacion humana obligatoria dado el historial de errores aritmeticos.
- Promediado de magnitudes: la model card documenta un caso en el que el modelo selecciona operandos y formula de media correctamente, aunque el resultado final puede contener errores de calculo. Apto para asistencia, no para cifras definitivas.
- Investigacion sobre QA financiero en persa: como checkpoint de referencia para estudiar la transferencia de FinQA/TAT-QA a otro idioma con evidencia en ingles.
- Evaluacion de pipelines MLX en Apple Silicon: sirve como caso practico de despliegue y fine-tuning completo en hardware de consumo con la libreria mlx_lm.
- Prototipado de asistentes de lectura de informes: integrado en una herramienta que recibe un PDF convertido a texto y formula preguntas sobre el contenido, con el modelo como capa de extraccion y un verificador posterior.
- Docencia y experimentacion: por su tamano (2,6B) y su licencia Gemma, es util en entornos academicos para reproducir el flujo FinQA a TAT-QA persa.

## Benchmarks y rendimiento

La model card publica una evaluacion sobre 40 prompts de desarrollo retenidos, con decodificacion greedy, formato de chat Gemma identico y limite de 128 tokens generados. Se compara el checkpoint con su padre inmediato de FinQA.

| Regla de puntuacion | Padre FinQA | Darab 2B |
|---|---:|---:|
| Respuestas estrictas con unidades y escala requeridas | 5/40 | 18/40 |
| Respuestas correctas incluyendo unidades soportadas por contexto y parafrasis validas | 15/40 | 23/40 |

Datos adicionales: un revisor basado en modelo adjudico las respuestas conscientes del contexto y contabilizo 11 correcciones y 3 regresiones. La mejora se concentro en preguntas de span. La aritmetica paso de 6/20 a 7/20. La perdida de validacion en Studio fue 0,8002 en el paso 250 y 0,2587 en el paso 12.621, con minimo de 0,2585 en el paso 12.000. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 5,2 GB solo para pesos, mas overhead de activaciones y cache KV; presupuesto practico de 6 a 8 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,6 a 3 GB de pesos (no se publican variantes cuantizadas oficiales).
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1,5 a 2 GB de pesos (no se publican variantes cuantizadas oficiales).
- GPU recomendadas: cualquier GPU con 8 GB o mas para BF16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 son suficientes con holgura. En Apple Silicon, el flujo nativo es MLX sobre chips M-series con memoria unificada de 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 y en configuraciones menores con cuantizacion.
- Opciones de despliegue: `mlx_lm` es la via documentada por el autor. Para CUDA, al ser un checkpoint Gemma 2 estandar en safetensors, es compatible con transformers, vLLM y TGI, aunque no se verifica en la model card. llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darab 2B (NIL Parsi) | 2,61B | 1.024 en entrenamiento | QA financiero persa sobre evidencia | Gemma Terms of Use | Hugging Face, formato MLX/safetensors |
| google/gemma-2-2b-it | 2,61B | 8.192 nativo | Asistente general instruct | Gemma Terms of Use | Hugging Face, amplia adopcion |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 nativo | Asistente general multilingue | Apache 2.0 (variante 3B) | Hugging Face, ecosistema amplio |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 nativo | Asistente general multilingue | Llama 3.2 Community License | Hugging Face, ecosistema amplio |

Frente a los asistentes generales, Darab 2B sacrifica contexto (1.024 tokens de entrenamiento) y cobertura idiomatica a cambio de especializacion en QA financiero persa con evidencia en el prompt. No se dispone de benchmarks comparativos cruzados con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Errores aritmeticos documentados: en el ejemplo de la model card, el modelo elige operandos y formula correctos pero reporta 120.209 en lugar de 120.259. La aritmetica solo mejoro de 6/20 a 7/20 en la evaluacion.
- Dependencia estricta de la evidencia: si la tabla o el pasaje no se incluye en el prompt, el modelo no esta disenado para recuperar conocimiento factual de forma autonoma.
- Contexto de entrenamiento corto (1.024 tokens): los informes largos deben trocearse antes de la inferencia.
- Evaluacion limitada: solo 40 ejemplos de desarrollo, con un unico revisor basado en modelo para la adjudicacion. No hay validacion en documentos financieros independientes ni en transferencia a OfficeQA.
- Riesgo de alucinacion en cifras y unidades, especialmente en preguntas de calculo que requieren varios pasos.
- Sesgos: no se documentan analisis de sesgo; el corpus FinQA/TAT-QA procede de informes corporativos en ingles con posible sesgo de dominio y de formato.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; los datasets de entrenamiento (FinQA y TAT-QA) tienen licencias propias que deben revisarse por separado.
- Idiomas: fuera de persa e ingles el comportamiento no esta caracterizado.
- No apto para decisiones financieras sin validacion humana independiente, tal como advierte el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzakersh/NIL-Parsi-Finance-2B
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Dataset Persian TAT-QA: https://huggingface.co/datasets/mzakersh/Persian-TAT-QA/tree/1db31950efc82f22db5d016bde4d014264214882
- Licencia Gemma (archivo del repo): LICENSE.md
- Aviso de atribucion (archivo del repo): NOTICE
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
- Paper de FinQA: https://aclanthology.org/2021.emnlp-main.300/
- Licencia del dataset FinQA: https://finqasite.github.io/about.html
- Paper de TAT-QA: https://aclanthology.org/2021.acl-long.254/
