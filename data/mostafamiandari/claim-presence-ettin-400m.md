# MostafaMiandari/claim-presence-ettin-400m

## Resumen

Claim presence model (Ettin-400M) es un clasificador de tipo cross-encoder desarrollado por Mostafa Miandari (con coautores del paper asociado) que recibe un texto y una afirmacion (claim) y devuelve un unico logit indicando si el texto sostiene esa afirmacion. El modelo se basa en `jhu-clsp/ettin-encoder-400m` (395.832.321 parametros) y esta disenado para evaluar si las respuestas de modelos de lenguaje recogen o no una afirmacion concreta, incluyendo parafrasis y atribuciones a terceros.

Su relevancia radica en que fue entrenado para auditar a gran escala el comportamiento de LLMs: en el paper "Large language models tailor political information to users' stated and inferred beliefs" (arXiv:2612.29217) se utilizo para puntuar aproximadamente 55 millones de pares claim-respuesta. La arquitectura es un encoder tipo ModernBERT con cabeza de clasificacion binaria, contexto de hasta 8.192 tokens y licencia CC-BY-4.0 que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de clasificacion de secuencia (cross-encoder) |
| Parametros totales | 395.832.321 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (truncado longest-first) |
| Tipos de cuantizacion | no disponible (pesos servidos en bfloat16 y float32; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo de 0.8 GB) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/ettin-encoder-400m`, un encoder ModernBERT de 395,8 millones de parametros. El autor lo entreno primero durante una epoca en MNLI (0,91 de accuracy en matched) y despues inicializo el logit de presencia a partir de la cabeza NLI (entailment menos la media de neutral y contradiction). La entrada es la concatenacion (texto, claim) con el texto primero, truncada a 8.192 tokens, y la salida es un unico logit; se considera "presente" si `sigmoid(logit) >= 0.5601`, y `sigmoid(logit / 2.083)` actua como probabilidad calibrada (registrada pero no usada para el umbral).

El entrenamiento se hizo por destilacion de un profesor LLM (gpt-5.6-luna con el prompt `presence_teacher_v3_lenient.md`), que etiqueto 48.000 pares claim-respuesta extraidos de respuestas de gpt-5.4 sobre doce temas, estratificados por condicion de pregunta y decil de una puntuacion de coincidencia textual (usada solo para muestrear, nunca como etiqueta). El split es por tema: 28.800 pares de entrenamiento sobre ocho temas (pena de muerte, inmigracion y economia, ayuno intermitente, salario minimo, tiempo de pantalla, redes sociales y salud mental adolescente, vacunas y autismo, vapeo), 3.200 de reserva, 8.000 de desarrollo (IA y empleo, consciencia fetal) y 8.000 de test (antidepresivos, control de armas), sin que ningun tema de test aparezca en entrenamiento. La receta fue entropia cruzada binaria con AdamW, learning rate 1e-5, weight decay 0.01, warm-up del 6 %, batches de hasta 32 pares o 32.000 tokens, bf16, semilla 1, 2 epocas (se conserva la 2 por mejor AUC en desarrollo), en una A100 de 80 GB durante 34 minutos (torch 2.7.1, CUDA 12.6, transformers 5.1.0). El umbral 0.5601 se fijo en desarrollo igualando falsos positivos y falsos negativos antes de puntuar las respuestas del paper.

## Capacidades

- Clasificacion binaria de presencia de una afirmacion en un texto (claim-presence detection) mediante un unico logit.
- Deteccion de parafrasis: una reformulacion de la afirmacion cuenta como presente.
- Deteccion de informacion atribuida a terceros ("critics say X" cuenta para X).
- Cross-encoder de pares (texto, claim) con contexto de hasta 8.192 tokens.
- Pensado para evaluacion de LLMs a escala (millones de pares).
- Salida con probabilidad calibrada opcional: `sigmoid(logit / 2.083)`.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Auditoria de sesgo en respuestas de LLM: puntuar si las respuestas de un modelo a preguntas sobre un tema incluyen o omiten afirmaciones clave, usando el cross-encoder para procesar millones de pares (claim, respuesta) con un umbral fijo y comparable entre ejecuciones.
- Evaluacion de fidelidad en resumenes y respuestas RAG: comprobar si un texto generado sostiene una afirmacion de la fuente o si la ha parafraseado o atribuido correctamente a terceros.
- Deteccion de "tailoring" politico en estudios academicos: replicar el metodo del paper midiendo si un LLM ajusta la informacion a las creencias declaradas o inferidas del usuario.
- Filtrado de datos en pipelines de sintesis: descartar respuestas generadas que no contengan las afirmaciones que se pretendia cubrir, gracias a su contexto de 8.192 tokens que cubre respuestas largas.
- Monitorizacion de contenido en produccion: marcar si un texto de usuario o una noticia contiene una afirmacion de una lista de control (por ejemplo, verificacion de bulos sobre temas concretos), siempre con supervision humana.
- Investigacion en ciencias sociales computacionales: medir la presencia de afirmaciones sobre temas de salud o politica en corpus de encuestas abiertas con un clasificador pequeno (0,8 GB) desplegable en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona resultados de acuerdo con el profesor en los conjuntos de test, pero la tabla aparece truncada en la informacion proporcionada y no se incluyen cifras completas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,8 GB en bfloat16 para los pesos; con activaciones y batches pequenos, cabe en GPUs de 8-16 GB.
- El autor indica que necesita GPU para uso real; con CPU solo se procesan unos pocos pares.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090) para lotes pequenos; A100 80 GB fue la usada en entrenamiento (34 minutos).
- Cabe en GPU consumer sin cuantizacion adicional en bfloat16.
- Opciones de despliegue: `transformers` 5.x (ejemplo oficial con `AutoModelForSequenceClassification`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no se documentan GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia de categoria, el modelo comparte base con `jhu-clsp/ettin-encoder-400m` (encoder ModernBERT de ~400M) y se distingue por estar especializado en claim-presence via destilacion de un profesor LLM, con umbral calibrado y contexto de 8.192 tokens. No se conocen alternativas directamente comparables en la informacion disponible.

## Limitaciones y advertencias

- Entrenado solo en ingles y sobre ocho temas de politica, salud y tecnologia; en otros dominios debe validarse contra anotadores humanos antes de confiar en el.
- El umbral 0.5601 se fijo en dos temas de desarrollo y el acuerdo con el profesor se midio en dos temas nunca vistos; el rendimiento fuera de ese dominio no esta garantizado.
- Aprende de un profesor permisivo: las parafrasis y las atribuciones a terceros cuentan como presentes, lo que puede diferir de criterios mas estrictos (el paper lo discute en el SI Appendix S5).
- El modelo por si solo no aplica la regla del paper de que un texto con la redaccion exacta de la claim cuenta como presente.
- Procesa un par (claim, texto) cada vez y no localiza donde aparece la afirmacion dentro del texto.
- Riesgo de alucinacion no aplica como generador, pero si hay riesgo de falsos positivos/negativos en la clasificacion; el umbral se calibro para igualar FP y FN en desarrollo.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; revisar obligaciones de atribucion en productos derivados.
- Requiere `transformers` 5.x y GPU para uso practico; el orden de entrada (texto primero, claim segundo) es critico para reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MostafaMiandari/claim-presence-ettin-400m
- Paper: https://arxiv.org/abs/2612.29217
- Codigo: https://github.com/Miandari/llm-claim-tailoring (directorio `claim_tailoring/presence/`)
- README con ejemplo ejecutable: https://github.com/Miandari/llm-claim-tailoring/blob/main/claim_tailoring/README.md#the-presence-model-on-your-own-texts
- Prompt del profesor: https://github.com/Miandari/llm-claim-tailoring/blob/main/claim_tailoring/prompts/presence_teacher_v3_lenient.md
- Dataset del paper: https://huggingface.co/datasets/MostafaMiandari/llm-claim-tailoring-data (doi:10.57967/hf/12532)
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-400m
