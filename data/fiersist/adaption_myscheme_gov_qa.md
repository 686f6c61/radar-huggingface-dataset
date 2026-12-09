# fiersist/adaption_myscheme_gov_qa

## Resumen

adaption_myscheme_gov_qa es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base Mixtral-8x7B-Instruct-v0.1, desarrollado por el usuario fiersist en el marco de la Adaptive Intelligence Challenge de la plataforma Adaption. Su objetivo es responder preguntas sobre derecho indio, politicas publicas y cuestiones civicas, con especial mencion al portal myScheme.gov.in. El repositorio contiene unicamente los pesos del adaptador (0,2 GB), no el modelo completo, por lo que su uso requiere descargar y cargar primero Mixtral-8x7B-Instruct-v0.1.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 46,7 mil millones de parametros totales y 12,9 mil millones activos por token, una ventana de contexto de 32 768 tokens y licencia Apache 2.0. El adaptador se entrena con LoRA de rango 32 sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj), durante 3 epocas, con una tasa de aprendizaje de 5e-5 y calculo de perdida unicamente sobre las completaciones.

La relevancia de esta ficha es acotada: se trata de una demo de hackathon, entrenada sobre datos sinteticos generados por IA y sin verificacion factual humana. El propio autor advierte que no debe usarse para decisiones legales ni para determinar la elegibilidad en programas gubernamentales. Resulta util como ejemplo de flujo de adaptacion con LoRA sobre un MoE grande y como caso de estudio de las limitaciones de los datos sinteticos en dominios regulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer decoder-only; adaptador LoRA sobre el modelo base Mixtral-8x7B-Instruct-v0.1 |
| Parametros totales | 46,7 mil millones (modelo base); el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | 12,9 mil millones por token (modelo base Mixtral-8x7B) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | Ingles unicamente (segun la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors o cuantizado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer decoder-only con arquitectura de mezcla de expertos: ocho expertos por capa, de los cuales dos se activan por token, lo que da 46,7 mil millones de parametros totales y unos 12,9 mil millones activos. El ajuste se realiza con LoRA de rango 32, alpha 64 y dropout 0,05, aplicado exclusivamente a las proyecciones q_proj, k_proj, v_proj y o_proj de la atencion. Se entrenan 3 epocas con tasa de aprendizaje 5e-5, scheduler coseno, warmup del 3 %, weight decay 0,05 y grad clip de 1,0. La perdida se calcula solo sobre las completaciones (train on inputs desactivado), lo que concentra el aprendizaje en el estilo y contenido de las respuestas.

El dataset, denominado myscheme_gov_qa (augmented), contiene 27 594 filas de pares instruccion-respuesta sobre derecho indio y temas civicos, en ingles, con respuestas largas de unas 600 palabras de media. El texto es sintetico (generado por IA) y no fue verificado contra fuentes oficiales. La plataforma lo describe como basado en myScheme.gov.in, pero las muestras revisadas incluyen tambien derecho penal y temas de seguridad, por lo que la mezcla real es mas amplia que los programas de bienestar. El entrenamiento se ejecuto en la plataforma Adaption AutoScientist.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre derecho indio, politicas publicas y asuntos civicos en ingles.
- Produccion de respuestas extensas y de estilo formal (alrededor de 600 palabras de media), orientadas a explicaciones detalladas mas que a respuestas breves.
- Razonamiento sobre normativa y procedimientos administrativos indios, con cobertura observada de temas como la Seccion 300 del IPC, delitos cognoscibles, la RTI y el Gram Sabha.
- Capacidad multilingue limitada al ingles; no se ha evaluado su comportamiento en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se documenta ningun modo especial de inferencia ni decodificacion especulativa propia del adaptador.

## Casos de uso

- Prototipado de asistentes civicos en ingles para orientar sobre tramites y programas gubernamentales indios, usando el adaptador sobre Mixtral para generar explicaciones largas y estructuradas; adecuado solo en fases de demostracion y con avisos claros de que no es asesoramiento legal.
- Generacion de borradores de material divulgativo sobre normativa india (guias, FAQ, resumenes de procedimientos) que despues revisa un experto humano antes de publicarse.
- Investigacion sobre adaptacion de bajo rango en modelos MoE grandes: el adaptador sirve como referencia reproducible de un SFT con LoRA de rango 32 sobre Mixtral, util para comparar configuraciones de entrenamiento.
- Evaluacion de la calidad de datos sinteticos en dominios regulados: el caso permite estudiar como un dataset generado por IA y sin verificacion se refleja en respuestas plausibles pero potencialmente erroneas.
- Base para un ajuste posterior con datos verificados: el adaptador puede servir de punto de partida para un SFT con corpus legales oficiales (India Code, myScheme) y anotacion humana.
- Demostraciones y materiales docentes sobre riesgos de alucinacion en asistentes legales, usando las advertencias del autor y los ejemplos de respuestas genericas o incorrectas como material de analisis.
- Experimentos de evaluacion con jueces automaticos: el win rate reportado por la plataforma permite analizar la fiabilidad de los jueces LLM frente a la evaluacion humana en dominios especializados.

## Benchmarks y rendimiento

| Medida | Base | Ajustado |
|---|---|---|
| Win rate AutoScientist (reportado por la plataforma) | 19 | 81 |

El win rate lo calcula la plataforma Adaption sobre una muestra reservada de 200 puntos del dataset no usados en entrenamiento. Un juez automatico (Gemini 3.1 Pro) compara las respuestas del modelo base y del ajustado, y la puntuacion es la proporcion de comparaciones que gana cada modelo. El juez es un modelo, no un humano ni un experto legal, por lo que la metrica refleja preferencia, no exactitud verificada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base Mixtral-8x7B-Instruct-v0.1 completo (46,7 mil millones de parametros).
- En precision bf16/fp16, el modelo base necesita aproximadamente 90-95 GB de VRAM, lo que exige varias GPU de clase datacenter (por ejemplo, 2 x A100 80 GB o 2 x H100 80 GB) o una unica GPU de 80 GB con cuantizacion parcial.
- Con cuantizacion a 8 bits, la huella baja a unos 47-50 GB, viable en una A100 80 GB o H100 80 GB.
- Con cuantizacion a 4 bits (por ejemplo, GPTQ, AWQ o GGUF Q4), la huella se situa en torno a 24-28 GB, lo que permite ejecucion en una RTX 4090 (24 GB) de forma ajustada o en una A6000 (48 GB) con holgura.
- No cabe en GPU de consumo con menos de 24 GB de VRAM sin descarga a CPU, lo que degradaria gravemente la latencia.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM o TGI (requieren fusionar el adaptador con el modelo base o usar soporte de adaptadores LoRA), llama.cpp u Ollama con versiones GGUF cuantizadas del modelo base mas el adaptador convertido.
- No se dispone de datos de latencia ni de throughput medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_myscheme_gov_qa (este) | 46,7 B totales / 12,9 B activos (base) + adaptador LoRA | 32 768 tokens (base) | Apache 2.0 | Hugging Face, 33 descargas | Adaptador de dominio legal/civico indio, datos sinteticos, demo de hackathon |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7 B totales / 12,9 B activos | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente distribuido | Modelo base sin especializar; el adaptador se evalua contra el |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,2 B | 32 768 tokens | Apache 2.0 | Hugging Face | Alternativa densa de menor tamano, mucho mas ligera en VRAM, sin especializacion legal |
| meta-llama/Llama-3-8B-Instruct | 8 B | 8 192 tokens | Licencia comunitaria Llama 3 | Hugging Face | Menor contexto y licencia con restricciones; sin adaptacion al dominio |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Puede afirmar hechos legales erroneos, inventados o desactualizados con seguridad. Ejemplo citado por el autor: el Codigo Penal Indio (IPC) fue sustituido por el Bharatiya Nyaya Sanhita en julio de 2024, por lo que las respuestas basadas en el IPC pueden estar obsoletas.
- Entrenado sobre datos sinteticos generados por IA y sin verificacion factual humana.
- Las respuestas tienden a ser largas y formales; no esta disenado para respuestas breves de chat.
- No se ha evaluado en sesgo, seguridad ni uso multilingue.
- No es apto para decisiones legales, financieras, medicas ni para determinar la elegibilidad en programas de ayudas.
- Puede adoptar por defecto un contexto legal y civico estadounidense cuando la pregunta no menciona India; el autor recomienda incluir "in India" en la consulta.
- En pruebas informales sobre temas conocidos del derecho indio (Seccion 300 del IPC, delitos cognoscibles, RTI, Gram Sabha) algunas respuestas parecieron razonables, pero otras fueron genericas o incorrectas; no se evaluaron sistematicamente frente al modelo base.
- El win rate del 81 % procede de un juez automatico (Gemini 3.1 Pro) sobre 200 muestras, no de expertos humanos, y mide preferencia, no exactitud.
- La licencia Apache 2.0 se hereda del modelo base; conviene confirmar los terminos en la pagina oficial de Mixtral-8x7B-Instruct-v0.1 antes de un uso comercial.
- El repositorio solo contiene el adaptador; su uso en produccion exige gestionar tambien el modelo base y su infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fiersist/adaption_myscheme_gov_qa
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Plataforma Adaption: https://adaptionlabs.ai (referenciada en la model card)
- Portal myScheme: https://www.myscheme.gov.in (fuente tematica citada por el autor)
- India Code: https://www.indiacode.nic.in (fuente oficial recomendada por el autor para verificacion)
