# murari-nara-77717/signal-desk

## Resumen

Signal Desk (variante "classical") es un clasificador de texto de cuatro clases que asigna resúmenes de artículos de arXiv a una de cuatro categorías primarias: `cs.CL` (procesamiento del lenguaje natural), `astro-ph.GA` (astrofísica de galaxias), `math.NT` (teoría de números) y `quant-ph` (física cuántica). Lo publica el usuario murari-nara-77717 como artefacto de un proyecto educativo (capstone) y se distribuye empaquetado en formato joblib para cargarse mediante el cargador propio del proyecto, `signaldesk.predict.Predictor`.

El modelo no es una red neuronal profunda ni un transformer generativo: la variante "classical" es un pipeline clásico de scikit-learn serializado con joblib, seleccionado por su macro-F1 de validación frente a alternativas LSTM, transformer y LoRA entrenadas en el mismo experimento. El corpus es pequeño (1.680 pares título/resumen de arXiv de principios de 2024, con 360 de validación y 360 de test, más 240 de test desplazado temporalmente de principios de 2025).

Su relevancia es acotada y experimental: sirve como referencia de enrutamiento temático dentro de esas cuatro áreas y como ejemplo de evaluación bajo desplazamiento temporal, no como componente de producción. La model card declara explícitamente que no hay garantía de fiabilidad en producción y que las puntuaciones del clasificador no son probabilidades calibradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico de scikit-learn serializado con joblib (no se detalla el estimador concreto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de titulo/resumen, sin ventana declarada) |
| Tipos de cuantizacion | no aplica (artefacto joblib, no pesos de red neuronal) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (codigo original); metadatos de arXiv bajo CC0 segun los terminos de su API; los pesos preentrenados upstream conservan su propia licencia |
| Formato de pesos | joblib (artefacto empaquetado para el cargador `signaldesk.predict.Predictor`) |

## Arquitectura y entrenamiento

La variante "classical" forma parte de un experimento comparativo con cuatro aproximaciones (classical, lstm, transformer y lora) sobre la misma tarea de clasificación en cuatro clases. La model card no especifica el estimador exacto del pipeline clásico ni los detalles de vectorización; solo indica que fue la opción seleccionada por su macro-F1 de validación (0,9972), por delante de LSTM (0,9581), transformer (0,9581) y LoRA (0,9443).

Los datos de entrenamiento son 1.680 pares título/resumen recogidos directamente de la API de arXiv a principios de 2024, con 360 ejemplos de validación y 360 de test del mismo periodo, más un conjunto de test desplazado de 240 ejemplos de principios de 2025 para medir degradación temporal. Las etiquetas de origen son las categorías primarias de arXiv. No se documenta RLHF, DPO ni ajuste por preferencias; tampoco se detalla la composición exacta del dataset más allá de las cuatro clases y de que las clases están balanceadas.

## Capacidades

- Clasificación de texto multietiqueta forzada a una sola clase entre cuatro categorías de arXiv: `cs.CL`, `astro-ph.GA`, `math.NT` y `quant-ph`.
- Entrada basada en título y resumen de artículos científicos en inglés.
- Salida de puntuaciones por clase (no calibradas como probabilidades de acierto).
- Evaluación bajo desplazamiento temporal documentada (test de 2025 con caída de macro-F1 de -0,0028).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Enrutamiento temático educativo: clasificar resúmenes de arXiv en una de las cuatro categorías para organizar un corpus de estudio o una práctica docente, aprovechando que el modelo está pensado exactamente para ese fin según la model card.
- Filtrado previo en un pipeline de revisión bibliográfica: descartar o etiquetar rápidamente resúmenes que no pertenecen a `cs.CL`, `astro-ph.GA`, `math.NT` o `quant-ph` antes de un análisis más costoso, dado el bajo coste de inferencia de un pipeline clásico.
- Etiquetado de conjuntos de datos docentes: generar etiquetas de categoría primaria para ejemplos de práctica, aceptando la limitación de que las clases están balanceadas y el muestreo es de conveniencia.
- Demostración de evaluación bajo desplazamiento temporal: usar el par test original / test desplazado para ilustrar cómo medir degradación de un clasificador cuando cambia la distribución de los datos.
- Comparación de enfoques clásicos frente a neuronales: reproducir la tabla de la model card (classical, lstm, transformer, lora) como ejercicio de selección de modelo por macro-F1.
- Prototipado de un servicio de clasificación de bajo coste: al ser un artefacto joblib, se puede servir en una API ligera sin GPU, siempre que se trate como demostración y no como sistema de producción.

## Benchmarks y rendimiento

Resultados declarados en la model card (macro-F1):

| Modelo | Validacion | Test | Test desplazado | Caida |
|---|---|---|---|---|
| classical | 0,9972 | 0,9972 | 1,0000 | -0,0028 |
| lstm | 0,9581 | 0,9556 | 0,9624 | -0,0068 |
| transformer | 0,9581 | 0,9610 | 0,9749 | -0,0139 |
| lora | 0,9443 | 0,9442 | 0,9539 | -0,0097 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: al ser un artefacto joblib de un pipeline clásico, no requiere GPU; el coste depende del vectorizador y del estimador, que no se detallan.
- VRAM estimada: no aplica para la variante clásica; no disponible para las variantes neuronales del mismo proyecto.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en cualquier equipo de consumo: sí, previsiblemente, al no necesitar aceleración por hardware, aunque el tamaño exacto del artefacto no se publica (el repositorio ocupa 0,0 GB según Hugging Face).
- Opciones de despliegue: el cargador propio del proyecto, `signaldesk.predict.Predictor(model_directory, 'classical')`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| signal-desk (classical) | no disponible | no disponible | 0,9972 | MIT | Hugging Face (joblib) |
| signal-desk (lstm) | no disponible | no disponible | 0,9556 | MIT | mismo proyecto |
| signal-desk (transformer) | no disponible | no disponible | 0,9610 | MIT | mismo proyecto |
| signal-desk (lora) | no disponible | no disponible | 0,9442 | MIT | mismo proyecto |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Muestreo de conveniencia: los 1.680 ejemplos no proceden de un muestreo aleatorio representativo de arXiv.
- Desplazamiento temporal de una sola fuente: el test de 2025 mide cambio de distribución, pero no cubre otras fuentes ni dominios.
- Clases balanceadas artificialmente: el rendimiento puede no trasladarse a distribuciones reales desbalanceadas.
- Artículos con listas cruzadas: los papers con varias categorías se fuerzan a una única etiqueta primaria, lo que introduce ruido.
- Sin detección validada de ejemplos fuera de dominio: el modelo siempre asigna una de las cuatro clases, aunque el texto no pertenezca a ninguna.
- Puntuaciones no calibradas: los scores del clasificador no son probabilidades de acierto.
- Riesgo de seguridad al cargar artefactos: solo deben cargarse ficheros joblib/PyTorch de confianza, según advierte la propia model card.
- Uso comercial: el código es MIT, pero los pesos preentrenados upstream conservan su licencia y los metadatos de arXiv están sujetos a los términos de su API.
- Sin fiabilidad de producción declarada: el modelo se ofrece como capstone educativo y el autor no reclama robustez para entornos productivos.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Sin metadatos personales de autores o contactos retenidos en el dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/murari-nara-77717/signal-desk
- Demo: https://huggingface.co/spaces/murari-nara-77717/signal-desk
- Manual de la API de arXiv: https://info.arxiv.org/help/api/user-manual.html
- Términos de uso de la API de arXiv: https://info.arxiv.org/help/api/tou.html
