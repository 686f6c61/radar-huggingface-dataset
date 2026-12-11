# mradermacher/L3.2-Instruct-Thinking-v0.1-1B-GGUF

## Resumen

L3.2-Instruct-Thinking-v0.1-1B-GGUF es la distribucion en formato GGUF del modelo PJMixers-Dev/L3.2-Instruct-Thinking-v0.1-1B, un fine-tune de Llama 3.2 de 1B parametros orientado a generar razonamiento explicito ("thinking") antes de la respuesta final. El modelo original fue desarrollado por el colectivo PJMixers-Dev y esta cuantizado y publicado por mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad.

El modelo parte de la arquitectura Llama 3.2 (transformer decoder-only denso, 1.235.814.432 parametros) y se ha afinado sobre una mezcla de datasets conversacionales y de razonamiento sintetizados con Gemini 2.0 Flash (thinking y exp) y Gemini exp-1206, reformateados en esquemas ShareGPT. El objetivo es que un modelo de 1B sea capaz de producir trazas de razonamiento antes de responder, emulando el comportamiento de modelos mucho mayores.

Su relevancia practica reside en que ofrece capacidades de "thinking" en un tamano que cabe en cualquier GPU de consumo (incluso en CPU), con cuantizaciones desde Q2_K (0,7 GB) hasta f16 (2,6 GB). Esto lo hace util para experimentacion local, prototipado de agentes y despliegue en entornos con recursos limitados. La licencia es Llama 3.2, lo que impone las restricciones habituales de la licencia comunitaria de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 1.235.814.432 (1B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3.2, sin confirmar en la informacion) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (cuantizaciones estaticas); existen quants imatrix en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 de 1B parametros, un transformer decoder-only denso con atencion por grupos (GQA) propia de la familia Llama 3.2. Sobre esa base, PJMixers-Dev realizo un fine-tune supervisado (SFT) con datos conversacionales reformateados al esquema ShareGPT. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre si se aplicaron tecnicas de RLHF o DPO.

Los datasets de entrenamiento son una mezcla de conjuntos publicos (HelpSteer filtrado, LMSYS-Chat-1M, WildChat-1M, WizardLM evol-instruct 70k, theory-of-mind, physical-reasoning, medical-o1-reasoning-SFT) cuyas respuestas fueron regeneradas o reescritas con Gemini 2.0 Flash (variantes thinking-exp-1219 y exp) y Gemini exp-1206. Esto implica que el estilo de razonamiento del modelo imita el de Gemini, no el de Llama. La innovacion principal es precisamente esa: inducir comportamiento de "thinking" en un modelo de 1B mediante destilacion de trazas de razonamiento de un modelo mayor.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de multi-turno.
- Razonamiento explicito: el modelo esta afinado para producir trazas de razonamiento (etiquetas think) antes de la respuesta final.
- Razonamiento fisico y teoria de la mente, gracias a los datasets grimulkan_physical-reasoning y grimulkan_theory-of-mind.
- Razonamiento medico basico, por el dataset medical-o1-reasoning-SFT.
- Instrucciones generales y tareas tipo WizardLM (evol-instruct).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado a la generacion de cadenas de pensamiento; sin infraestructura de agentes confirmada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo thinking (via etiquetas think), sin vision ni audio.

## Casos de uso

- Prototipado local de razonamiento: usar el modelo en un portatil con llama.cpp u Ollama para experimentar con cadenas de pensamiento sin depender de APIs, gracias a su tamano de 0,7-2,6 GB segun cuantizacion.
- Educacion y demostraciones: mostrar a estudiantes como un modelo pequeno puede generar trazas de razonamiento paso a paso, util en talleres de IA.
- Generacion de datos sinteticos de razonamiento: emplear el modelo para producir pares pregunta-cadena-respuesta que alimenten pipelines de destilacion o evaluacion.
- Chatbot de bajo coste en ingles: desplegar en CPU o GPU integrada para asistentes conversacionales simples donde el coste por inferencia es critico.
- Evaluacion comparativa de tecnicas de thinking: servir como baseline de 1B para medir cuanto de la capacidad de razonamiento se debe al fine-tune frente al tamano.
- Filtrado y anotacion de razonamiento: usar el modelo para clasificar o reescribir respuestas con justificacion, en pipelines de curacion de datos.
- Pruebas de integracion en CI: validar que un pipeline de inferencia (vLLM, llama.cpp, TGI) funciona correctamente con un modelo GGUF pequeno antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~0,7 GB (Q2_K, Q3_K_S) hasta ~2,6 GB (f16). Q4_K_M ocupa ~0,9 GB y es la opcion recomendada por el autor para velocidad y calidad.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). En todas ellas el modelo cabe holgadamente.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF), TGI (con adaptadores). El modelo original en safetensors puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion. Por tamano, en una RTX 4090 se espera un throughput muy alto (cientos de tokens por segundo), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| L3.2-Instruct-Thinking-v0.1-1B (este) | 1B | no disponible | llama3.2 | GGUF | Fine-tune de Llama 3.2 con thinking destilado de Gemini |
| Llama 3.2 1B Instruct | 1B | 128k (segun Meta) | llama3.2 | safetensors, GGUF | Modelo oficial de Meta, sin modo thinking |
| Qwen2.5 1.5B Instruct | 1,5B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva y mejor soporte multilingue |
| SmolLM2 1.7B Instruct | 1,7B | 8k | Apache 2.0 | safetensors, GGUF | Modelo pequeno de Hugging Face, sin thinking nativo |

La comparativa de rendimiento no puede establecerse con rigor porque no hay benchmarks publicados para este modelo. Frente a Llama 3.2 1B Instruct, la diferencia principal es el modo thinking; frente a Qwen2.5 y SmolLM2, la licencia Llama 3.2 es mas restrictiva y el soporte idiomatico se limita al ingles.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Llama 3.2 y de datos sintetizados por Gemini, puede heredar sesgos de ambos; no hay evaluacion de sesgos publicada.
- Riesgo de alucinacion: alto, como en cualquier modelo de 1B; las trazas de razonamiento pueden ser plausibles pero incorrectas, y el modelo puede "razonar" hacia conclusiones erroneas con aparente confianza.
- Limitaciones de contexto e idioma: solo ingles declarado; la longitud de contexto efectiva no esta confirmada y puede ser menor que la de Llama 3.2 original por el fine-tune.
- Restricciones de licencia: licencia Llama 3.2, que exige cumplir la politica de uso aceptable de Meta y la atribucion correspondiente; el uso comercial esta permitido con condiciones, pero no es una licencia permisiva tipo Apache o MIT.
- Caveat de produccion: es un fine-tune comunitario de un modelo de 1B, sin garantias de calidad ni evaluaciones formales; no recomendado para produccion sin validacion propia.
- El formato GGUF esta pensado para llama.cpp y similares; para usar con transformers hay que acudir al modelo base en safetensors.
- El autor de la cuantizacion advierte que Q3_K_M es de "lower quality" y que f16 es "overkill" para este tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/L3.2-Instruct-Thinking-v0.1-1B-GGUF
- Modelo base: https://huggingface.co/PJMixers-Dev/L3.2-Instruct-Thinking-v0.1-1B
- Quants imatrix: https://huggingface.co/mradermacher/L3.2-Instruct-Thinking-v0.1-1B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#L3.2-Instruct-Thinking-v0.1-1B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
