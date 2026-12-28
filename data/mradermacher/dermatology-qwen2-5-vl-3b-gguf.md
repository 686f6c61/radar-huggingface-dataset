# mradermacher/Dermatology-Qwen2.5-VL-3B-GGUF

## Resumen

Dermatology-Qwen2.5-VL-3B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo ColdSlim/Dermatology-Qwen2.5-VL-3B, un modelo multimodal de vision y lenguaje de 3.085.938.688 parametros afinado para tareas de dermatologia. La cuantizacion la produce mradermacher, que genera versiones estaticas de los pesos en distintos niveles de precision para facilitar su ejecucion en hardware de consumo mediante llama.cpp y derivados.

El modelo parte de la familia Qwen2.5-VL-3B, por lo que hereda su arquitectura multimodal y su soporte para entrada de imagenes junto con texto. El repo incluye ficheros mmproj (proyector multimodal) en f16 y Q8_0, necesarios para procesar imagenes en llama.cpp junto con los ficheros GGUF del modelo principal.

Es relevante porque ofrece una via practica de desplegar un modelo de analisis dermatologico en local, desde portatiles con GPU integrada hasta servidores pequeños, con tamanos de fichero que van de 1,4 GB (Q2_K) a 6,3 GB (f16). No obstante, la licencia no esta declarada en la ficha y el autor original no ha publicado benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL); detalles internos no disponibles |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyector multimodal mmproj en f16 y Q8_0 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es ColdSlim/Dermatology-Qwen2.5-VL-3B, un ajuste fino de Qwen2.5-VL-3B orientado a dermatologia. La familia Qwen2.5-VL es un transformer multimodal que acepta imagenes y texto y genera texto; el autor de la cuantizacion no documenta cambios arquitectonicos respecto al base. El modelo cuenta con 3.085.938.688 parametros.

No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino. Tampoco se documenta si el afinado fue instructivo, supervisado o de preferencia. La cuantizacion es estatica (sin imatrix, segun la model card: "weighted/imatrix quants seem not to be available (by me) at this time"), lo que implica que los niveles Q-K se generan con el metodo estandar de llama.cpp sin calibracion por importancia.

## Capacidades

- Generacion de texto multimodal: recibe imagenes junto con texto y produce respuestas en lenguaje natural; no se documentan capacidades de audio.
- Aplicaciones dermatologicas: el ajuste fino del modelo base esta orientado al dominio dermatologico, aunque no se detallan las tareas exactas de entrenamiento.
- Conversacion multiturno: la model card etiqueta el modelo como "conversational".
- Integracion con llama.cpp: soporte de inferencia local mediante GGUF y ficheros mmproj para vision.
- Compatibilidad con endpoints: la ficha incluye la etiqueta "endpoints_compatible".
- Idiomas: solo ingles segun los metadatos.
- Tool calling / function calling: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Capacidades de agentes y multi-step reasoning: no disponible.

## Casos de uso

- Triage preliminar de imagenes dermatologicas: el modelo puede recibir una fotografia de una lesion junto con una descripcion textual y generar una observacion en lenguaje natural, util como primera capa de cribado en herramientas de apoyo a la decision.
- Asistencia a estudiantes de dermatologia: conversaciones multiturno en las que se aporta una imagen y se pregunta por caracteristicas visibles (color, bordes, simetria, distribucion), con el modelo respondiendo en ingles.
- Prototipado de aplicaciones moviles offline: al poder ejecutarse con llama.cpp y pesos cuantizados de 1,9-2,0 GB (Q4_K_S, Q4_K_M), es viable integrar el modelo en un portatil o incluso en dispositivos con GPU integrada para demostraciones sin conexion.
- Clasificacion y etiquetado asistido de datasets dermatologicos: el modelo puede generar descripciones textuales de cada imagen que sirvan como anotaciones auxiliares para revision humana antes de entrenar otros modelos.
- Chatbot de educacion sanitaria: combinado con una base de respuestas sobre cuidado de la piel, el modelo puede responder a preguntas con apoyo de imagenes del usuario, siempre con derivacion a profesionales.
- Evaluacion comparativa de cuantizaciones: el repo ofrece 12 niveles GGUF y dos proyector multimodales, lo que permite a investigadores medir el impacto de la cuantizacion en calidad de respuesta multimodal sobre un caso de uso concreto.
- Despliegue interno con vLLM o llama.cpp server: para entornos hospitalarios o de investigacion con requisitos de confidencialidad, la version GGUF permite servir el modelo en infraestructura local sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la ficha de Hugging Face ni la model card proporcionan datos de MMLU, HumanEval, GSM8K ni de tareas dermatologicas.

## Requisitos de hardware

- VRAM estimada (solo pesos del modelo principal, sin contar KV cache ni el proyector mmproj de 0,9-1,4 GB):
  - Q2_K: aproximadamente 1,4 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: 1,6-1,8 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: 1,9-2,0 GB.
  - Q5_K_S / Q5_K_M: aproximadamente 2,3 GB.
  - Q6_K: aproximadamente 2,6 GB.
  - Q8_0: aproximadamente 3,4 GB.
  - f16: aproximadamente 6,3 GB.
- Sumar 0,9 GB (mmproj-Q8_0) o 1,4 GB (mmproj-f16) para inferencia multimodal.
- GPU recomendadas: no hay recomendaciones oficiales. En terminos de capacidad, la cuantizacion Q4_K_M con mmproj-Q8_0 ocupa del orden de 2,9 GB, lo que cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 o RTX 4090; en A100 o H100 sobra holgadamente, pero no aprovecharia su capacidad.
- Cabe en consumer GPU: si, en cualquier GPU con al menos 4 GB de VRAM para Q4_K_M con mmproj-Q8_0, y en equipos con mas margen para cuantizaciones Q6_K u Q8_0.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores basados en llama.cpp; la ficha etiqueta "endpoints_compatible" y "transformers" como libreria, aunque los pesos GGUF se usan principalmente con llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dermatology-Qwen2.5-VL-3B-GGUF (este) | 3,09 B | no disponible | Si (via mmproj) | no disponible | GGUF en HF |
| ColdSlim/Dermatology-Qwen2.5-VL-3B (base) | 3,09 B | no disponible | Si | no disponible | Safetensors en HF |
| Qwen2.5-VL-3B-Instruct | 3,09 B | no disponible en esta ficha | Si | no disponible en esta ficha | HF |
| Otros modelos dermatologicos GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Licencia no declarada: los metadatos del Hub indican "no disponible", por lo que no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base ColdSlim/Dermatology-Qwen2.5-VL-3B y la de Qwen2.5-VL antes de cualquier despliegue en produccion.
- Dominio medico: se trata de un modelo afinado para dermatologia que puede generar contenido sanitario; no sustituye el diagnostico de un profesional y requiere evaluacion clinica rigurosa antes de cualquier uso asistencial.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad, ni datos de calibracion o tasas de error en tareas dermatologicas.
- Idioma: solo se declara soporte de ingles ("en"); el rendimiento en castellano no esta documentado.
- Longitud de contexto: no disponible, lo que impide planificar conversaciones largas o procesar muchas imagenes en una misma ventana sin medicion previa.
- Cuantizaciones estaticas: la model card indica que no se han generado cuantizaciones con imatrix, lo que puede suponer una perdida de calidad mayor en niveles bajos (Q2_K, Q3_K) que en cuantizaciones calibradas.
- Proyector multimodal: es obligatorio descargar el fichero mmproj (f16 o Q8_0) para que el modelo procese imagenes; olvidarlo desactiva la capacidad visual.
- Sin benchmarks publicados: no hay evidencia numérica del rendimiento del ajuste fino respecto al Qwen2.5-VL-3B original.
- Repo de 30,1 GB: incluye todos los niveles de cuantizacion, por lo que conviene descargar solo el fichero necesario y no clonar el repositorio completo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Dermatology-Qwen2.5-VL-3B-GGUF
- Modelo base: https://huggingface.co/ColdSlim/Dermatology-Qwen2.5-VL-3B
- Pagina de resumen y lista de descargas: https://hf.tst.eu/model#Dermatology-Qwen2.5-VL-3B-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- nethype GmbH: https://www.nethype.de/
- Perfil de @nicoboss: https://huggingface.co/nicoboss
