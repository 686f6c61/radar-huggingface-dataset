# ishaanamahajan/paper-triage-ranker

## Resumen

Paper Triage relevance ranker es un modelo de ranking de texto desarrollado por el usuario ishaanamahajan, pensado para puntuar la relevancia de articulos de investigacion respecto al perfil de un unico investigador y clasificarlos en tres categorias: Read (leer), Skim (ojear) o Skip (descartar). No se trata de un LLM generativo, sino de un ranker ligero construido sobre embeddings de Xenova/all-MiniLM-L6-v2 y un modelo de regresion ridge de siete caracteristicas, disenado para ejecutarse integramente en el navegador mediante transformers.js.

El modelo aborda un problema concreto: el triaje personal de literatura cientifica, donde cada usuario dispone de pocas etiquetas subjetivas (decenas, no miles) y necesita un sistema explicable que funcione desde el primer uso. La propuesta combina una puntuacion de perfil fija, que no requiere etiquetas, con una puntuacion aprendida que solo se activa cuando mejora de forma medible a la anterior, validada mediante validacion cruzada de 5 pliegues.

Es relevante por su enfoque de privacidad y despliegue local: los pesos no se comparten entre usuarios y el repositorio publica la definicion del modelo, el procedimiento de entrenamiento y su evaluacion. La licencia es MIT y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ranker de regresion ridge sobre 7 caracteristicas derivadas de embeddings (base: Xenova/all-MiniLM-L6-v2) |
| Parametros totales | No disponible (el ranker es un modelo lineal de 7 coeficientes; el encoder base MiniLM no se detalla en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el encoder base MiniLM suele limitarse a 256-512 tokens, pero no se confirma) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (se publica config.json y la definicion del modelo; la inferencia se ejecuta en web/js/engine.js) |

## Arquitectura y entrenamiento

El sistema no es una red neuronal profunda entrenada de extremo a extremo, sino un ranker lineal interpretable. Para cada articulo calcula siete senales legibles, aproximadamente en el rango [0, 1]: similitud coseno con la descripcion de investigacion, con el foco actual y con la palabra clave mas cercana (sobre embeddings MiniLM calibrados), cobertura exacta de palabras clave (con mas peso en el titulo), recencia, penalizacion por temas excluidos y similitud con articulos que el usuario marco como relevantes menos los no relevantes (media de los tres mejores, calculada con leave-self-out para evitar que un articulo se puntue a si mismo).

Sobre esas caracteristicas se aplican dos puntuaciones. La primera es una puntuacion de perfil configurada con pesos fijos (config.json → features[].prior_weight), operativa desde la primera visita sin etiquetas. La segunda es una regresion ridge ponderada (alpha = 1, semantica de scikit-learn) entrenada desde cero con objetivos Read = 1, Skim = 0.5 y Skip = 0, y pesos de ejemplo que van de 2.0 para articulos marcados como esenciales a 0.3 para articulos abiertos. El entrenamiento arranca con 5 valoraciones. La mezcla final es (1 − w)·perfil + w·aprendido, con w elegido entre {0, 0.15, 0.3, 0.5, 0.7} mediante average precision con validacion cruzada de 5 pliegues sobre las etiquetas manuales; el aprendizaje solo interviene si supera a w = 0 en al menos 0.01. Con menos de 6 etiquetas manuales, w = min(0.3, n/(n+30)). El umbral de triaje es Read ≥ 0.62 y Skim ≥ 0.40, ajustables, y Read se limita por el tiempo semanal de lectura (30 minutos por articulo), desviando el exceso a Skim. Las correcciones del usuario siempre prevalecen. La paridad del ridge con scikit-learn se verifica en tests/test_web_parity.py con tolerancia de 1e-9.

## Capacidades

- Puntuacion de relevancia de articulos cientificos respecto a un perfil de investigacion concreto.
- Clasificacion en tres niveles de triaje: Read, Skim y Skip, con umbrales configurables.
- Funcionamiento sin etiquetas desde el primer uso gracias a la puntuacion de perfil.
- Aprendizaje incremental a partir de valoraciones, etiquetas manuales y correcciones del usuario.
- Explicabilidad: cada puntuacion se descompone en contribuciones por caracteristica y se muestran razones de una linea que citan solo terminos presentes en el articulo.
- Ejecucion en el navegador mediante transformers.js, sin envio de datos a APIs externas.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje personal de literatura cientifica: un investigador define su descripcion de investigacion y el modelo ordena los articulos candidatos por relevancia, reduciendo el tiempo dedicado a descartar trabajos irrelevantes.
- Revision sistematica asistida: el ranker prioriza los articulos que probablemente sean relevantes para una pregunta concreta, de modo que el revisor concentra la lectura en los primeros puestos (en la evaluacion, el 80% de los articulos buenos se encontraba en 3-6 posiciones para dos de los tres perfiles).
- Curacion de feeds de preprints: integrado en un lector de arXiv o de alertas, filtra y ordena los nuevos envios segun el perfil del usuario sin coste de API.
- Gestion del tiempo de lectura: el limite semanal de 30 minutos por articulo y el desvio automatico a Skim permiten planificar la carga de lectura de forma realista.
- Herramienta educativa para estudiantes de posgrado: ayuda a construir un perfil de investigacion y a entender por que un articulo es relevante mediante el panel "Why this score".
- Aplicacion web con privacidad por diseno: al ejecutarse en el navegador y no compartir pesos entre usuarios, encaja en entornos donde no se pueden enviar abstracts a servicios externos.
- Prototipado de sistemas de recomendacion personalizados: su enfoque de pocas caracteristicas interpretables y validacion de la mezcla sirve como referencia para disenar rankers con pocas etiquetas.

## Benchmarks y rendimiento

Resultados de la evaluacion con etiquetas manuales (500 articulos, 3 perfiles, validacion cruzada de 5 pliegues, "good" = Read):

| Perfil | Etiquetas (Read/Skim/Skip) | Metodo | NDCG@10 | AP | Good en top 10 | Articulos para encontrar el 80% de los buenos |
|---|---|---|---|---|---|---|
| Cancer immunotherapy | 100 (3/15/82) | Personalizado | 0.97 | 1.00 | 100% | 3 |
| Cancer immunotherapy | 100 (3/15/82) | Solo perfil | 0.97 | 1.00 | 100% | 3 |
| Cancer immunotherapy | 100 (3/15/82) | Solo similitud semantica | 0.98 | 0.92 | 100% | 4 |
| Cancer immunotherapy | 100 (3/15/82) | Solo palabras clave | 0.89 | 0.87 | 100% | 5 |
| Cancer immunotherapy | 100 (3/15/82) | Orden aleatorio | — | 0.03 | 3% | 80 |
| Climate adaptation | 200 (3/24/173) | Personalizado | 0.90 | 0.83 | 100% | 6 |
| Climate adaptation | 200 (3/24/173) | Solo perfil | 0.90 | 0.83 | 100% | 6 |
| Climate adaptation | 200 (3/24/173) | Solo similitud semantica | 0.88 | 0.67 | 100% | 9 |
| Climate adaptation | 200 (3/24/173) | Solo palabras clave | 0.76 | 0.71 | 67% | 25 |
| Climate adaptation | 200 (3/24/173) | Orden aleatorio | — | 0.01 | 2% | 160 |
| RAG & LLM evaluation | 200 (6/33/161) | Personalizado | 0.97 | 1.00 | 100% | 5 |
| RAG & LLM evaluation | 200 (6/33/161) | Solo perfil | 0.97 | 1.00 | 100% | 5 |
| RAG & LLM evaluation | 200 (6/33/161) | Solo similitud semantica | 0.93 | 0.93 | 100% | 5 |
| RAG & LLM evaluation | 200 (6/33/161) | Solo palabras clave | 0.91 | 0.78 | 83% | 8 |
| RAG & LLM evaluation | 200 (6/33/161) | Orden aleatorio | — | 0.03 | 3% | 160 |

Comparacion MiniLM frente a TF-IDF (ranker personalizado, AP para Read): Cancer immunotherapy 1.00 frente a 1.00; Climate adaptation 0.83 frente a 0.78; RAG & LLM evaluation 1.00 frente a 0.83. La mezcla con validacion cruzada eligio un peso de aprendizaje del 0% en los tres perfiles manuales, por lo que el aprendizaje quedo desactivado.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta disenado para ejecutarse en el navegador del cliente, no en GPU de servidor.
- GPU recomendadas: no aplica para el despliegue previsto; el encoder MiniLM puede ejecutarse en CPU o en WebGPU/WASM del navegador.
- Cabe en GPU de consumo: si, en la practica cualquier equipo que ejecute un navegador moderno con transformers.js; no se publican requisitos especificos.
- Opciones de despliegue: transformers.js en el navegador; el repositorio incluye web/js/engine.js y scripts de evaluacion en Node (node scripts/evaluate_web.mjs). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el entrenamiento del ridge tarda milisegundos en el navegador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Paper Triage relevance ranker | Ranker ridge sobre embeddings MiniLM | No disponible (7 caracteristicas) | No disponible | Triaje personal explicable en navegador | MIT | Hugging Face, transformers.js |
| Cross-encoder fine-tuneado | Cross-encoder | No disponible | No disponible | Mayor precision potencial, requiere muchas etiquetas y GPU | No disponible | No disponible |
| LLM judge | LLM generativo | No disponible | No disponible | Juicio por API, coste por articulo y posible invencion de solapamiento | No disponible | No disponible |
| Similitud semantica pura (MiniLM) | Embeddings + coseno | No disponible | No disponible | Baseline sin personalizacion | No disponible | No disponible |

El autor descarta explicitamente el cross-encoder fine-tuneado (necesita muchas mas etiquetas y GPU, no puede ejecutarse por usuario en el navegador) y el LLM judge (coste por articulo, envio de datos a una API y riesgo de inventar solapamiento). La similitud semantica pura se conserva como baseline en la evaluacion.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Las etiquetas de evaluacion son escasas: entre 3 y 6 articulos Read por perfil, por lo que el AP para Read varia mucho con un solo articulo.
- Las etiquetas manuales partieron de sugerencias de un modelo de lenguaje que leia el mismo titulo y abstract, lo que hace optimista la concordancia con rankers basados en similitud textual.
- En los tres perfiles manuales la mezcla eligio un peso de aprendizaje del 0%, es decir, el entrenamiento no supero a la puntuacion de perfil; el valor anadido del aprendizaje no esta demostrado en esa evaluacion.
- El modelo puntua relevancia, no calidad ni veracidad del articulo; no detecta errores metodologicos.
- Depende de la calidad de la descripcion de investigacion, del foco y de las palabras clave que introduzca el usuario.
- No es un LLM generativo: no redacta resumenes, no responde preguntas ni razona en varios pasos.
- La licencia MIT permite uso comercial, pero el modelo base Xenova/all-MiniLM-L6-v2 tiene su propia licencia que debe verificarse por separado.
- El repositorio publica la definicion y el procedimiento, no pesos compartidos entre usuarios; cada instancia se entrena con los datos del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishaanamahajan/paper-triage-ranker
- Dataset de evaluacion: https://huggingface.co/datasets/ishaanamahajan/paper-triage-dataset
- Repositorio de la aplicacion Paper Triage: https://github.com/srivathsanb14/research-paper-triage
- Modelo base: https://huggingface.co/Xenova/all-MiniLM-L6-v2
- Informe de evaluacion completo: docs/evaluation/report.md (dentro del repositorio del modelo)
