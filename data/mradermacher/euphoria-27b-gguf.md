# mradermacher/Euphoria-27B-GGUF

## Resumen

Euphoria-27B-GGUF es la version cuantizada en formato GGUF del modelo Euphoria-27B, desarrollado por ProjectEuphoria y convertido por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 26.900 millones de parametros (26,9 B) especializado en escritura creativa, segun indican las etiquetas de la model card (creative-writing, continued-pretraining, reinforcement-learning, rubric-guided-rl). El modelo base ha sido entrenado mediante preentrenamiento continuado sobre un corpus propio de escritura (Euphoria-Writing-Corpus-70M) y ajuste fino supervisado con datos de razonamiento creativo (Euphoria-Creative-Writing-Reasoning-SFT-300k), seguido de aprendizaje por refuerzo guiado por rubricas.

Esta ficha se centra en la variante GGUF, que permite ejecutar el modelo en entornos de inferencia local como llama.cpp, Ollama o LM Studio sin necesidad de GPU de gran memoria. El repositorio publica cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de suplementos multimodales (mmproj), lo que facilita el despliegue en hardware de consumo. Su relevancia actual radica en que ofrece una alternativa abierta y ligera para tareas de generacion creativa en ingles con un modelo de 27 B, un rango de tamano que equilibra calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante en la informacion disponible) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 (segun metadatos de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base; incluye mmproj-Q8_0 y mmproj-f16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un transformer con 26,9 B de parametros. El pipeline declarado es reinforcement-learning, y las etiquetas indican tres fases de entrenamiento: preentrenamiento continuado sobre Euphoria-Writing-Corpus-70M, ajuste fino supervisado sobre Euphoria-Creative-Writing-Reasoning-SFT-300k y aprendizaje por refuerzo guiado por rubricas (rubric-guided RL). Este esquema sugiere un enfasis en calidad estilistica y coherencia narrativa evaluada mediante criterios explicitos.

La variante GGUF ha sido generada por mradermacher con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). La model card indica que no se han generado cuantizaciones ponderadas o con imatrix en el momento de la publicacion, y que estas podrian solicitarse mediante una discusion comunitaria. Se incluyen suplementos multimodales (mmproj) en Q8_0 y f16, lo que apunta a que el modelo base podria tener capacidades multimodales, aunque no se especifica su alcance.

## Capacidades

- Generacion de texto en ingles con enfasis en escritura creativa (narrativa, ficcion, estilo).
- Razonamiento creativo, segun el dataset de SFT de razonamiento creativo.
- Aprendizaje por refuerzo guiado por rubricas, orientado a mejorar la calidad evaluada de las respuestas.
- Conversacional (etiqueta conversational en los metadatos).
- Compatible con endpoints (endpoints_compatible).
- Suplementos multimodales (mmproj) presentes en el repositorio, lo que sugiere soporte de entrada multimodal no detallado.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo esta especializado en escritura creativa mediante preentrenamiento continuado y RL guiado por rubricas, por lo que es adecuado para redactar relatos, dialogos y descripciones con coherencia estilistica.
- Asistencia a escritores en borradores de novela o guiones: con 26,9 B de parametros y cuantizacion Q4_K_S (15,7 GB) puede ejecutarse en una GPU de consumo y servir como herramienta interactiva de coescritura.
- Generacion de contenido para videojuegos y mundos narrativos: permite producir descripciones de personajes, misiones y dialogos ramificados en ingles, con la ventaja de ejecucion local sin coste por token.
- Prototipado de chatbots conversacionales orientados a entretenimiento: la etiqueta conversational y el pipeline de RL sugieren un comportamiento afinado para interaccion multi-turno, aunque no se documenta la longitud de contexto.
- Investigacion en RL guiado por rubricas: al estar entrenado con rubric-guided RL, sirve como referencia para estudiar como afecta este paradigma a la calidad creativa.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango amplio de cuantizaciones (Q2_K a Q8_0) para medir el impacto de la precision en tareas creativas en hardware limitado.
- Despliegue en entornos sin conexion: al estar en formato GGUF, puede integrarse en llama.cpp u Ollama para aplicaciones de escritura local con privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~11,2 GB; Q4_K_S ~15,7 GB; Q6_K ~22,2 GB; Q8_0 ~28,7 GB (tamanos de archivo indicados en la model card; la VRAM real depende del contexto y del backend).
- Suplementos multimodales: mmproj-Q8_0 (0,7 GB) y mmproj-f16 (1,0 GB).
- GPU recomendadas: no disponibles en la informacion. Por tamano, Q4_K_S encaja en GPU de consumo de 16-24 GB (por ejemplo, RTX 4080/4090) y Q8_0 requiere aproximadamente 32 GB (A100 40 GB, H100 o RTX 5090 si se dispone de memoria suficiente).
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q4_K_S con GPU de 12-16 GB; Q6_K y Q8_0 requieren GPU de 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se compara con alternativas de tamano similar en formato abierto:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Euphoria-27B-GGUF | ~26,9 B | No disponible | No disponible | GGUF | Especializado en escritura creativa en ingles |
| Alternativa de ~27 B en GGUF | No disponible | No disponible | No disponible | GGUF | No se identifican modelos comparables concretos en la informacion |

No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo en ingles, el sesgo linguistico y cultural estara sesgado hacia ese idioma.
- Riesgo de alucinacion: no se documenta; como modelo generativo de 27 B, es esperable en tareas factuales, por lo que no se recomienda para usos de alta precision sin verificacion.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta disponible, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin consultar al autor del modelo base (ProjectEuphoria/Euphoria-27B).
- Caveats para produccion: las cuantizaciones son estaticas (sin imatrix), lo que puede degradar mas la calidad en tipos bajos como Q2_K; no se documentan capacidades de tool calling ni de agentes; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion.
- El modelo esta orientado a escritura creativa; su comportamiento en tareas de codigo, matematicas o razonamiento factual no esta respaldado por datos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Euphoria-27B-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-27B
- Dataset de preentrenamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Dataset de SFT: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Creative-Writing-Reasoning-SFT-300k
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Euphoria-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
