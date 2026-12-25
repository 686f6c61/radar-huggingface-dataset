# massivetexts/ocsai2-12B-paper

## Resumen

Ocsai 2 (Gemma 4 12B), variante *paper split*, es un modelo de pesos abiertos derivado de `google/gemma-4-12B-it` mediante ajuste fino con LoRA sobre el conjunto de entrenamiento de Ocsai 2. Su proposito no es la generacion de texto generalista, sino la evaluacion automatica de originalidad en pruebas de pensamiento divergente (tareas tipo Alternate Uses): asigna una puntuacion de 1,0 a 5,0 en decimas a cada respuesta propuesta, en once idiomas.

El modelo se publica en dos repositorios: el adaptador LoRA (`massivetexts/ocsai2-12B-paper-lora`) y esta copia fusionada y cuantizada a 8 bits en formato fp8, de unos 15 GB, lista para servirse con vLLM en GPU de 24 GB o mas (L4, A10, RTX 3090/4090). El proyecto Open Creativity Scoring ([openscoring.du.edu](https://openscoring.du.edu)) lo sirve como `ocsai2-12B-paper`.

Su relevancia reside en que sustituye la correccion humana o las metricas n-grama (divergent thinking sin juicio) por un juez entrenado con valoraciones humanas reales, con correlacion r = 0,815 frente a evaluadores humanos sobre 14.486 respuestas de test. La arquitectura subyacente es la de Gemma 4 12B en modo *unified* multimodal, aunque aqui se emplea exclusivamente la ruta texto-imagen-a-texto con el texto como entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma4_unified` (multimodal unificado; uso como image-text-to-text) derivado de `google/gemma-4-12B-it` |
| Parametros totales | 12.966.363.184 (aprox. 12,97 B), segun metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (8 bits, ~15 GB) en este repositorio; el adaptador LoRA se aplica sobre base bf16 en transformers |
| Idiomas soportados | en, es, fr, de, it, nl, pl, ru, ar, zh, he (once idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatibilidad `compressed-tensors` para fp8) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` y se ajusta con LoRA unicamente sobre el split de entrenamiento de Ocsai 2: 155.612 ejemplos y 4.744 de validacion. Ocsai 2 es el metodo de entrenamiento; cada modelo de la familia recibe el nombre de su modelo base. Los datos son valoraciones humanas de originalidad extraidas de estudios previos de pensamiento divergente (Acar et al., 2024; Beaty et al., 2018; Beaty & Silvia, 2012; DiStefano et al., 2024; Dumas et al., 2020; Hass, 2017; Hass et al., 2018; Hofelich Mohr et al., 2016; Patterson et al., 2023; Silvia et al., 2008, 2009, 2017; Yang et al., 2023): 101.063 respuestas unicas en once idiomas, cada fuente reescalada a la escala 1-5. Solo la tarea Alternate Uses es multilingue; los otros cuatro tipos de tarea son solo en ingles.

La innovacion tecnica clave es el enfoque cross-lingue: las respuestas se traducen automaticamente y se agrupan en clusters por idea expresada, de modo que una misma idea recibe la misma puntuacion en cualquier idioma; cada cluster aporta filas en idioma original y traducida. La puntuacion se obtiene mediante lectura de probabilidades, no por generacion y parseo: el prompt se formatea como dos mensajes de chat con `enable_thinking=False` y se evaluan los 41 candidatos `1.0` ... `5.0` (tres tokens: digito, punto y digito) por su log-probabilidad. El score reportado es weighted@5 (media ponderada por probabilidad de los cinco candidatos mas probables); tambien se exponen la confianza (masa de probabilidad de esos cinco) y el top-1. El servidor vLLM y el cliente Python (`Ocsai2_Prompter`, `Open_Ocsai2_Scorer`) implementan exactamente el protocolo de evaluacion.

## Capacidades

- Puntuacion de originalidad en escala continua de 1,0 a 5,0 (decimas) para respuestas a tareas de creatividad (Alternate Uses y tareas afines).
- Lectura calibrada de probabilidades sobre los 41 candidatos de puntuacion, con metrica weight@5, confianza y top-1, en lugar de generacion libre.
- Capacidad cross-lingue en once idiomas: ingles, espanol, frances, aleman, italiano, neerlandes, polaco, ruso, arabe, chino y hebreo.
- Aceptacion de subconjuntos arbitrarios del prompt de evaluacion: las lineas opcionales (`ACTION`, `TASK`, `PROMPT`, `TASK QUESTION`, `LANGUAGE`) se descartaron aleatoriamente durante el entrenamiento, de modo que el modelo funciona con cualquier combinacion que incluya al menos `TASK` o `TASK QUESTION`.
- Soporte de plantilla de chat del tokenizador con `enable_thinking=False` (sin modo de razonamiento explicito).
- Integracion con vLLM (>=0.35) mediante servidor HTTP con endpoint `POST /score` y cliente Python.
- No constan capacidades de tool calling, agentes ni vision operativa en el uso previsto, pese a la arquitectura unificada del modelo base.

## Casos de uso

- Evaluacion automatizada de pruebas de creatividad en investigacion psicometrica: el modelo sustituye o asiste a evaluadores humanos en el Alternate Uses Task, asignando puntuaciones 1-5 calibradas con correlacion r = 0,815 frente a humanos sobre 14.486 respuestas, lo que permite procesar cohortes grandes de participantes sin coste de codificacion manual.
- Investigacion cross-lingue: al agrupar ideas por cluster con la misma puntuacion en cualquier idioma, permite comparar originalidad entre participantes de distintos idiomas (en, es, fr, de, it, nl, pl, ru, ar, zh, he) sin sesgo de idioma por traduccion.
- Plataformas de evaluacion educativa: la integracion con vLLM (`POST /score`) permite puntuar en tiempo real las respuestas de estudiantes en examenes o ejercicios de pensamiento divergente, devolviendo `score_5` y su confianza en una sola llamada.
- Benchmarking de modelos generativos: usar el juez para puntuar automaticamente la originalidad de salidas de LLM en tareas de creatividad, comparando modelos o configuraciones de prompting con una metrica validada frente a juicio humano.
- Filtrado y seleccion de datasets creativos: procesar grandes colecciones de respuestas generadas para conservar solo las de mayor originalidad anterior al entrenamiento de modelos de generacion creativa.
- Monitorizacion de calidad en estudios longitudinales: al ser un modelo de pesos abiertos servible en una sola L4, los laboratorios pueden reproducir exactamente las puntuaciones historicas (el codigo reproduce las referencias vLLM 0.35 con r = .99997, RMSE = 0,005 respecto a vLLM 0.36), lo que garantiza comparabilidad entre olas de medicion.
- Analisis de confianza y revision humana selectiva: el campo `confidence` (masa de los cinco candidatos) permite derivar automáticamente a revision humana los casos de baja confianza, optimizando el coste de anotacion.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 14.486 respuestas (escala 1-5, una ejecucion de entrenamiento, una semilla; medidos con el adaptador LoRA sobre la base bf16 en transformers):

| Modelo / lectura | r de Pearson | RMSE |
|---|---:|---:|
| Este modelo, weighted@5 (score reportado) | .815 | 0,474 |
| Este modelo, top-1 (score mas probable) | .787 | 0,521 |
| Referencia: fine-tune Ocsai 2 sobre GPT-4.1-mini, weighted@5 | .824 | 0,461 |

Rendimiento por idioma (conjunto de test, weighted@5):

| Idioma | r | RMSE | n |
|---|---:|---:|---:|
| Ingles | no disponible (el dato queda truncado en la model card) | no disponible | no disponible |
| Italiano | .68 | 0,55 | 1.229 |
| Hebreo | .65 | 0,76 | 123 |
| Espanol | .59 | 0,50 | 91 |
| Arabe | .44 | 0,93 | 113 |

La copia fusionada fp8 de este repositorio puntua de forma ligeramente distinta fila a fila respecto a las referencias con LoRA sobre bf16, sin perdida medida de acuerdo con las valoraciones humanas (detalle de procedencia segun la model card).

## Requisitos de hardware

- VRAM estimada: el repositorio fp8 ocupa unos 15 GB en disco; con overhead de vLLM se recomienda GPU de 24 GB o mas.
- GPU recomendadas: L4 (24 GB), A10, RTX 3090 y RTX 4090; probado por el autor en una L4 con vLLM 0.36.0 (torch 2.14.0, transformers 5.27.1) procesando 500 filas de test.
- Cabe en GPU consumer: si, en RTX 3090 y RTX 4090 (24 GB), con el peso fp8.
- Opciones de despliegue: vLLM (>=0.35) mediante `scripts/serving/ocsai2_vllm_server.py` del repositorio `massivetexts/ocsai` o directamente sobre el modelo; el repositorio declara compatibilidad con `endpoints_compatible` y `compressed-tensors`. No consta soporte de llama.cpp u Ollama en la informacion disponible.
- Reproducibilidad: los scores generados con vLLM 0.36.0 coinciden con las referencias de vLLM 0.35.0 con r = .99997 y RMSE = 0,005 sobre 500 filas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocsai 2 12B paper (este modelo) | 12,97 B | no disponible | r = .815, RMSE 0,474 (weighted@5) | Apache 2.0 | Hugging Face, fp8 y LoRA; servido en openscoring.du.edu |
| Ocsai 2 sobre GPT-4.1-mini | no disponible (modelo propietario) | no disponible | r = .824, RMSE 0,461 (weighted@5) | propietaria | accesible via API del proveedor; usado como referencia por el autor |
| Ocsai 2 sobre otros modelos base de la familia | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos en la informacion proporcionada sobre otros jueces de originalidad comparables (por ejemplo, modelos entrenados sobre el corpus de Open Creativity Scoring distintos de la familia Ocsai 2). La comparativa se limita, por tanto, a la referencia del propio articulo.

## Limitaciones y advertencias

- Idiomas con pocos datos en el idioma original muestran menor acuerdo: arabe (r = .44, RMSE 0,93, n = 113), espanol (.59, 0,50, n = 91), hebreo (.65, 0,76, n = 123) e italiano (.68, 0,55, n = 1.229). Conviene revisar o ponderar estos casos en produccion.
- Solo la tarea Alternate Uses es multilingue; los otros cuatro tipos de tarea se entrenaron unicamente en ingles.
- Las puntuaciones son valoraciones de originalidad segun los estudios humanos de origen hasta la fecha del entrenamiento, con los sesgos de la poblacion evaluada y de las fuentes; un juez entrenado puede reproducir sesgos culturales o demograficos de las valoraciones humanas.
- Media de evaluacion frente a humanos inferior a la del fine-tune sobre GPT-4.1-mini (r = .815 frente a .824, RMSE 0,474 frente a 0,461): no es el mejor juez disponible, si el mejor con pesos abiertos en esa comparativa.
- La puntuacion weighted@5 se calcula sobre la probabilidad de los 41 candidatos; usarla mal (por ejemplo, parsing de la generacion o tomar el top-1 como score principal) degrada la correlacion a r = .787.
- La copia fp8 no produce puntuaciones identicas fila a fila a las de las referencias bf16 con LoRA, aunque no se midio perdida de acuerdo con humanos; los estudios longitudinales deben fijar una sola configuracion de inferencia.
- Los resultados provienen de una sola ejecucion de entrenamiento con una sola semilla; no hay estimacion de varianza.
- Licencia Apache 2.0 en el repositorio, pero el modelo base (`google/gemma-4-12B-it`) puede imponer terminos adicionales de uso que deben verificarse antes de despliegues comerciales.
- No se indica longitud de contexto; no usar con prompts largos sin validar el comportamiento.
- El modelo base declara arquitectura multimodal `gemma4_unified`, pero este ajuste solo esta validado para puntuacion de texto; no hay pruebas de capacidades de vision.
- Modelo con 0 descargas y 0 likes en el Hub en la fecha de la ficha; el soporte comunitario es minimo y la reproducibilidad depende del codigo del repositorio `massivetexts/ocsai`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/massivetexts/ocsai2-12B-paper
- Adaptador LoRA: https://huggingface.co/massivetexts/ocsai2-12B-paper-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Codigo y servidor de inferencia: https://github.com/massivetexts/ocsai
- Prompter de Ocsai 2: https://github.com/massivetexts/ocsai/blob/main/ocsai/prompter/ocsai2_prompter.py
- Servicio Open Creativity Scoring: https://openscoring.du.edu
