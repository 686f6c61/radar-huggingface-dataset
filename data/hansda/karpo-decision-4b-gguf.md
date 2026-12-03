# Hansda/karpo-decision-4B-GGUF

## Resumen

karpo-decision-4B-GGUF es la distribucion en formato GGUF del modelo MachinePulseAI/karpo-decision-4B, publicada por el usuario Hansda. Se trata de un modelo de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado a la clasificacion de texto y a la toma de decisiones tipadas ("typed decisions") sobre entradas de texto, JSON e imagenes. La model card lo etiqueta como multimodal y lo enmarca dentro de la familia de arquitectura qwen3_5, segun los tags del repositorio.

El modelo resuelve el problema de seleccionar una opcion entre varias candidatas de forma estructurada: dado un enunciado con sus opciones de respuesta (y opcionalmente una imagen), devuelve la opcion elegida. Por eso el pipeline declarado es text-classification y no generacion libre. Esta especializacion lo hace adecuado para tareas de evaluacion tipo multiple-choice, razonamiento sobre capturas de pantalla y decisiones sobre elementos de interfaz web.

Su relevancia practica radica en el empaquetado GGUF: el autor proporciona varias cuantizaciones (Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q2_K) con mediciones de precision por tamano, y recomienda Q4_K_M (2,71 GB de archivo backbone) como el equilibrio entre calidad y huella de memoria. El repositorio ocupa 15,2 GB y acumula 1.381 descargas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tags del repositorio); detalles de capas no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo base como MachinePulseAI/karpo-decision-4B, con relacion "quantized" respecto a esta build GGUF. Los tags indican la familia de arquitectura qwen3_5 y la naturaleza multimodal del modelo, capaz de procesar texto, JSON e imagenes. No se detalla en la informacion proporcionada el numero de capas, la dimension oculta, el mecanismo de atencion ni si emplea atencion lineal o hibrida.

Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. La unica informacion sobre evaluacion es la del kit "Jev Decision Index 0.3", que fija los casos, el orden de respuestas y las imagenes para todas las builds, con hashes SHA-256 publicados para los ficheros de casos y para el archivo fuente de GPQA. El modelo esta disenado como clasificador de decisiones: recibe una pregunta con sus opciones y devuelve la opcion seleccionada, en lugar de generar texto libre.

## Capacidades

- Clasificacion y toma de decisiones tipadas sobre texto y JSON: selecciona una opcion entre un conjunto de candidatas.
- Razonamiento multimodal: procesa imagenes junto con texto para responder preguntas de opcion multiple (CV-Bench, CharXiv, Mind2Web).
- Razonamiento sobre graficos y figuras: la evaluacion en CharXiv mide preguntas de razonamiento sobre charts con respuestas textuales y numericas.
- Comprension de interfaces web: la tarea de Mind2Web evalua la seleccion del siguiente elemento sobre capturas de pantalla anotadas.
- Razonamiento cientifico de nivel avanzado: evaluado en GPQA Diamond (fisica, quimica y biologia de posgrado).
- Conocimiento general y academico en 14 materias: evaluado en MMLU-Pro (biologia, derecho, matematicas, economia, ingenieria, etc.).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no se declaran.
- Modo thinking, vision o audio: vision confirmada por los benchmarks y el tag multimodal; modo thinking y audio no disponibles.

## Casos de uso

- Evaluacion automatizada de modelos y sistemas: el modelo puede usarse como juez de opcion multiple sobre conjuntos tipo MMLU-Pro o GPQA, ya que su salida es una seleccion entre opciones con un formato fijo y reproducible.
- Razonamiento sobre capturas de pantalla de aplicaciones: en tareas de automatizacion de UI, puede recibir una captura anotada y elegir el siguiente elemento a interactuar, tal como se evalua en Mind2Web.
- Analisis de graficos y dashboards: con CharXiv como referencia, puede responder preguntas de opcion multiple sobre charts con respuestas numericas o textuales, util en herramientas de business intelligence.
- Verificacion de respuestas en pipelines de QA: dado un enunciado y un conjunto de respuestas candidatas, selecciona la correcta, lo que permite filtrar o puntuar salidas de otros modelos en un pipeline de control de calidad.
- Clasificacion de decisiones en flujos de negocio: al aceptar entradas JSON, puede integrarse en un servicio que reciba un contexto estructurado y devuelva una decision entre alternativas predefinidas (por ejemplo, enrutado de tickets o seleccion de categoria).
- Despliegue en local con recursos limitados: la build Q4_K_M (2,71 GB) permite ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama, util para prototipos y pruebas offline.
- Evaluacion comparativa de cuantizaciones: los datos por build permiten elegir el tamano adecuado segun la tolerancia a perdida de precision (por ejemplo, Q3_K_M pierde 7,14 puntos en GPQA Diamond frente a Q8_0).

## Benchmarks y rendimiento

Resultados de precision del kit Jev Decision Index 0.3 (15.771 casos de opcion multiple en cinco subconjuntos publicos). Precision = porcentaje de casos en que la opcion elegida coincide con la clave.

| Benchmark | Casos | Q8_0 | Q6_K | Q4_K_M | Q3_K_M | Q2_K |
|---|---|---|---|---|---|---|
| MMLU-Pro | 12.032 | 60,59% | 60,56% | 60,01% | 59,48% | 41,85% |
| GPQA Diamond | 196 | 43,37% | 42,35% | 41,33% | 36,22% | 29,59% |
| CV-Bench | 2.038 | 83,81% | 83,71% | 84,25% | 84,30% | 80,72% |
| Mind2Web | 973 | 80,37% | 80,47% | 79,24% | 78,73% | 63,51% |
| CharXiv | 532 | 75,75% | 75,19% | 75,19% | 75,00% | 70,86% |

Desglose de MMLU-Pro por materia en Q4_K_M (seleccion): Biologia 84,38%; Psicologia 73,81%; Economia 72,27%; Ingenieria 64,40%; Informatica 63,17%; Salud 60,76%; Fisica 58,74%; Filosofia 58,72%; Quimica 57,24%; Business 55,64%; Matematicas 54,18%; Historia 52,23%; Otros 51,62%; Derecho 44,14%.

El autor destaca que Q3_K_M obtiene 36,22% en GPQA Diamond frente a 43,37% de Q8_0 (una perdida de 7,14 puntos), y que Q4_K_M es la variante mas pequena dentro de 1 punto de Q8_0 en MMLU-Pro, 3 puntos en GPQA Diamond y 2 puntos en cada benchmark de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para Q2_K, unos 2,7 GB para Q4_K_M (tamano del archivo backbone), y crecientes hasta Q8_0. El repositorio completo ocupa 15,2 GB, pero solo se carga una build a la vez.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder ejecutar Q4_K_M.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de gama media y alta (por ejemplo, RTX 3060, RTX 4060, RTX 4090) con las builds Q4_K_M o inferiores; las cifras exactas no estan disponibles.
- Opciones de despliegue: al ser formato GGUF, es compatible con llama.cpp, Ollama y otros runners de GGUF. La model card marca "inference: false" en el frontmatter, lo que indica que el repositorio no esta habilitado para inferencia gestionada en Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| karpo-decision-4B-GGUF | 4,21 B | no disponible | Apache 2.0 | GGUF | Especializado en decisiones de opcion multiple, multimodal |
| Qwen3 4B (referencia de familia) | ~4 B | no disponible | no disponible | safetensors/GGUF | Misma familia de arquitectura declarada (qwen3_5), pero sin datos comparativos en esta ficha |
| Alternativas de clasificacion multimodal de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos |

## Limitaciones y advertencias

- Modelo especializado: esta disenado para seleccionar una opcion entre candidatas, no para generacion libre de texto; usarlo como chatbot general no es su proposito.
- Perdida de precision en cuantizaciones bajas: Q2_K cae a 41,85% en MMLU-Pro frente a 60,59% de Q8_0, y a 29,59% en GPQA Diamond frente a 43,37%; no es recomendable para tareas exigentes.
- GPQA Diamond es un benchmark pequeno (196 casos), por lo que las diferencias de pocos puntos tienen alta varianza.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un clasificador de opciones, el riesgo se traslada a elegir una opcion incorrecta con alta confianza.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no declarados; no hay garantia de comportamiento multilingue.
- Longitud de contexto: no disponible, lo que limita la planificacion para entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base MachinePulseAI/karpo-decision-4B antes de desplegar en produccion.
- El frontmatter marca "inference: false": no se puede usar la inferencia gestionada de Hugging Face con este repositorio; hay que desplegarlo en infraestructura propia.
- Procedencia: el repositorio es una cuantizacion de terceros (usuario Hansda), no una publicacion oficial del autor del modelo base; conviene validar los pesos antes de usarlos en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Hansda/karpo-decision-4B-GGUF
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-4B (revision referenciada: https://huggingface.co/MachinePulseAI/karpo-decision-4B/tree/f7f521cfc3219ca28518c6bba91960b8757dce06)
- Kit de evaluacion Jev Decision Index 0.3: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
- Repositorio GPQA: https://github.com/idavidrein/gpqa
- Dataset CV-Bench: https://huggingface.co/datasets/nyu-visionx/CV-Bench/tree/bc284db50d036958861cb60cdd7b77612052ce0d
- Dataset Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web/tree/1b4c6a8cf9f77b7a5e0d641959935c80c4a05889
- Dataset CharXiv: https://huggingface.co/datasets/princeton-nlp/CharXiv/tree/f441eb632fc62f6f777830a0f47619e6e86459b0
