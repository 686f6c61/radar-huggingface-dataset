# Magic51/system-lab-airspace-shall-router

## Resumen

Magic51/system-lab-airspace-shall-router es un clasificador de texto experimental de muy pequeno tamano publicado en Hugging Face por el usuario Magic51. Se presenta como un "student" (modelo destilado) de enrutamiento linguistico literal: su unica tarea declarada es detectar la presencia literal de la palabra inglesa "shall" en un texto. La model card insiste explicitamente en que el modelo no determina si existe una obligacion legal, si se aplica o si se ha cumplido.

El modelo parte de sentence-transformers/all-MiniLM-L6-v2, un encoder transformer de tipo BERT de aproximadamente 22 millones de parametros, y se ha ajustado fino para una tarea de clasificacion binaria de presencia de termino. El repositorio tiene un tamano declarado de 0.0 GB, cero descargas y cero likes, y esta etiquetado como experimental y requires-review, lo que indica que no debe considerarse un artefacto listo para produccion.

La model card es en gran medida ajena al propio clasificador: la mayor parte del texto describe la aplicacion "System Lab Airspace Operations" en su version 0.3.9-rc.1, con detalles de releases, hashes SHA-256, suites de tests y capturas de interfaz. Esa informacion contextualiza el proyecto del autor pero no aporta especificaciones tecnicas del clasificador. No se han publicado datos de entrenamiento, metricas ni resultados de evaluacion del modelo en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de sentence-transformers/all-MiniLM-L6-v2, familia BERT) |
| Parametros totales | no disponible (el modelo base MiniLM-L6 tiene aproximadamente 22,7 millones; el ajuste fino no altera el orden de magnitud) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite 256 tokens; no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria declarada: pytorch; el repositorio figura con 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de sentence-transformers/all-MiniLM-L6-v2, un encoder transformer de seis capas orientado a generar embeddings de frases. Sobre esa base se ha entrenado un cabezal de clasificacion de texto para la tarea concreta de detectar la presencia literal del token "shall" en ingles. La model card lo describe como un "experimental student", es decir, un modelo pequeno que aprende de un profesor o de un etiquetado previo, aunque no se detalla el procedimiento de destilacion.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo anotacion humana, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal; en un clasificador de este tipo no serian esperables. La model card menciona que los artefactos del student experimental, el dataset, las anotaciones, los splits y el historial de entrenamiento permanecen sin cambios, pero no los publica ni los cuantifica.

## Capacidades

- Clasificacion de texto binaria: deteccion de la presencia literal de la palabra inglesa "shall" en un fragmento de texto.
- Enrutamiento linguistico simple: puede usarse como senal para derivar textos que contienen el termino hacia otro componente del sistema.
- Procesamiento de texto en ingles unicamente.
- No realiza generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- No tiene modo thinking, vision ni audio.
- No determina si existe una obligacion legal, si se aplica o si se ha cumplido; esa distincion se declara explicitamente fuera del alcance del modelo.

## Casos de uso

- Prefiltrado documental legal: usar el clasificador como primera etapa para separar pasajes que contienen "shall" de los que no, antes de aplicar analisis juridico mas costoso con un modelo mayor. Su tamano reducido permite procesar grandes volumenes con bajo coste.
- Enrutamiento en pipelines de NLP: integrar la salida del clasificador como senal de enrutamiento para decidir que textos pasan a un modulo de analisis normativo y cuales se descartan, aprovechando su naturaleza de "router".
- Etiquetado de corpus para investigacion: anotar automaticamente corpus de contratos o normativa en ingles con la presencia del termino, como paso previo a revision humana.
- Deteccion de vocabulario obligacional en herramientas de revision de contratos: marcar fragmentos que usan "shall" para que un revisor humano los inspeccione, sin que el modelo emita juicio juridico.
- Control de calidad de traducciones: comprobar si un texto fuente en ingles contiene "shall" para verificar que la traduccion refleja el registro obligacional, siempre con validacion posterior.
- Filtrado previo en sistemas RAG: descartar o priorizar fragmentos recuperados segun contengan el termino, reduciendo el contexto enviado a un modelo generativo y el coste asociado.
- Experimentacion academica: servir como ejemplo de ajuste fino de MiniLM para tareas de clasificacion lexica muy especificas con recursos minimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de precision, recall, F1 ni comparaciones con otros clasificadores. Los unicos datos numericos del documento corresponden a la aplicacion que rodea al modelo (tests, tiempos de carga de un controlador Qwen3-1.7B, hashes de artefactos) y no son resultados de evaluacion de este clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un encoder MiniLM de aproximadamente 22 millones de parametros ocupa del orden de 90 MB en fp32 y menos de 50 MB en fp16. No se dispone de mediciones oficiales para este ajuste concreto.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: PyTorch nativo (libreria declarada), y en principio exportable a ONNX o integrable en pipelines de sentence-transformers, aunque no se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La model card no publica mediciones de inferencia para este clasificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magic51/system-lab-airspace-shall-router | no disponible (base MiniLM-L6, ~22,7 M) | no disponible | Clasificacion de presencia de "shall" | apache-2.0 | Hugging Face, 0 descargas |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | Embeddings de frases | apache-2.0 | Hugging Face, ampliamente usado |
| Clasificadores legales especializados (p. ej. modelos de deteccion de clausulas) | variable | variable | Clasificacion de clausulas | variable | no disponible |

No se dispone de datos de rendimiento del modelo para establecer una comparacion cuantitativa con alternativas. La comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental y marcado como requires-review: no debe desplegarse en produccion sin una evaluacion propia.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Alcance extremadamente estrecho: solo detecta la presencia literal de "shall" en ingles; no interpreta obligaciones legales ni su cumplimiento.
- Solo ingles: no soporta otros idiomas, lo que limita su uso en entornos multilingues.
- Riesgo de falsos positivos y negativos: al ser un clasificador lexico, puede confundirse con usos no obligacionales de "shall" (por ejemplo, en preguntas en primera persona) o con variantes morfologicas.
- Sin datos de entrenamiento ni evaluacion publicados: imposible estimar su precision real o su comportamiento fuera de la distribucion de entrenamiento.
- La model card esta dominada por contenido de la aplicacion circundante (releases, tests, capturas), lo que dificulta la trazabilidad tecnica del modelo.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas sin calibracion documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Magic51/system-lab-airspace-shall-router
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio del proyecto (referenciado en la model card): https://github.com/michelegiletto-beep/airspace-operations
- Release 0.3.9-rc.1: https://github.com/michelegiletto-beep/airspace-operations/releases/tag/v0.3.9-rc.1
- Evidencia de UI y persistencia: https://github.com/michelegiletto-beep/airspace-operations/blob/77e96825075280e22e5bf5cd69f4082a0e165d69/release-evidence/v0.3.9-rc.1/cycle-20261211T200252Z-ui-verification.json
