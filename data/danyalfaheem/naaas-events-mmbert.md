# danyalfaheem/naaas-events-mmbert

## Resumen

`naaas-events-mmbert` es un modelo de clasificación de texto multilingüe desarrollado por danyalfaheem, consistente en un ajuste fino (*fine-tuning*) de `jhu-clsp/mmBERT-base` orientado a la clasificación de noticias pakistaníes. Resuelve tres tareas simultáneas sobre cada artículo: tipo de evento (13 categorías más "No event"), tipo de pieza periodística (reportaje, decisión, reacción, opinión, etc.) y alcance geográfico de la noticia (distrito, provincia, país o ninguno).

El modelo tiene 307.551.003 parámetros y una ventana de 512 tokens. Su valor diferencial es que cubre cuatro idiomas con una sola cabeza multitarea: inglés, urdu, sindhi y pastan, algo poco común en modelos de clasificación de noticias para el sur de Asia. Está pensado para NAaaS, un portal de agregación geolocalizada de noticias paquistaníes, y según el autor se ejecuta en CPU convencional en unos dos segundos por artículo.

Su relevancia actual reside en que permite sustituir un LLM grande (el etiquetado de referencia lo hizo Qwen4-35B-A3B) por un encoder pequeño y desplegable en local, con acuerdos del 83-87% frente al etiquetador de referencia en tipo de evento y del 92-94% en alcance geográfico en inglés y urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-base, encoder transformer con attention lineal) adaptado a clasificación multi-cabeza |
| Parametros totales | 307.551.003 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en inferencia según el autor) |
| Tipos de cuantizacion | ONNX e int8 disponibles en el repositorio (según el autor, ~2 s/artículo en CPU) |
| Idiomas soportados | inglés (en), urdu (ur), sindhi (sd), pastan (ps) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder basado en ModernBERT orientado a centenares de idiomas, y lo adapta a una tarea de clasificación de 27 etiquetas organizadas en tres grupos independientes (`event/`, `kind/`, `reach/`). En inferencia debe aplicarse una softmax separada por grupo, no una softmax global, ya que el `pipeline("text-classification")` estándar mezclaría las tres salidas.

El entrenamiento consistió en un ajuste fino supervisado sobre datos generados por un LLM etiquetador, Qwen4-35B-A3B: 3.113 artículos en inglés, 6.217 en urdu, 1.876 en sindhi y 178 en pastan para el conjunto de desarrollo NAaaS. Los textos de entrenamiento se limpiaron eliminando enlaces "also read", publicidad y pies de foto. No se indica en la información disponible si hubo RLHF, DPO u otro tipo de alineación, ni el número total de tokens de entrenamiento. El modelo tiene un subconjunto de etiquetas `reach/` entrenado solo en inglés y urdu: no se entrenó en sindhi ni en pastan ("not trained" según la model card).

## Capacidades

- Clasificación de tipo de evento en 13 categorías (Terrorismo y militancia, Desastres naturales y meteorología, Accidente, Protesta y disturbios, Tribunales y rendición de cuentas, Crimen, Salud, y otras) más "No event".
- Clasificación del tipo de pieza periodística (reportaje, decisión, reacción, opinión, etc.).
- Clasificación del alcance geográfico de la noticia (distrito, provincia, país o ninguno).
- Multilingüe nativo en inglés, urdu, sindhi y pastan, con salidas siempre en inglés para los cuatro idiomas y sin necesidad de traducción.
- Inferencia rápida en CPU, aproximadamente dos segundos por artículo según el autor.
- No se declara soporte de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Agregación de noticias pakistaníes por evento: el modelo etiqueta cada artículo entrante en un agregador y lo enruta a secciones o alertas temáticas (Accidente, Desastre natural, Crimen), permitiendo clasificar miles de titulares al día en CPU sin coste de API.
- Geolocalización de la cobertura informativa: la cabeza `reach/` determina si una noticia es de distrito, provincia o país, lo que sirve para construir mapas de cobertura política y detectar noticias locales desatendidas.
- Monitorización de desastres y accidentes: al detectar en tiempo real noticias de inundaciones, nevadas o colapsos, el modelo puede alimentar sistemas de alerta temprana o páneles de incidencias con un retardo de segundos.
- Separación de opinión frente a reportaje: en portales de verificación o estudios de medios, la cabeza `kind/` distingue piezas de opinión de reportajes de hecho, útil para filtrar corpus de entrenamiento y estudios de sesgo editorial.
- Detección de noticias falsas o no relacionadas: la etiqueta "No event" permite descartar piezas sin un suceso concreto antes de pasarlas a criterios de moderación o clasificación posterior.
- Investigación sobre medios en urdu y sindhi: los investigadores pueden etiquetar corpus históricos de prensa regional con tres dimensiones (evento, tipo, alcance) de forma reproducible y local, sin enviar datos a servicios en la nube.
- Análisis de protestas y disturbios: al filtrar la categoría Protesta y disturbios y su alcance provincial, se pueden cuantificar series temporales de conflictividad laboral o política en prensa local.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados externamente). El acuerdo se mide frente al modelo etiquetador Qwen4-35B-A3B en el conjunto de desarrollo NAaaS.

| Tarea | Metrica | Ingles | Urdu | Sindhi | Pastan |
|---|---|---|---|---|---|
| Tipo de evento | Acuerdo con el etiquetador | 83,7% | 85,7% | 86,9% | 83,1% |
| Tipo de evento | Macro-F1 | 82,0 | 82,3 | 82,3 | 65,4 |
| Tipo de evento (solo 13 tipos) | Acuerdo sobre n artículos | 81,7% de 1.946 | 80,7% de 3.361 | 81,2% de 1.009 | 84,6% de 104 |
| Tipo de artículo | Acuerdo con el etiquetador | 85,8% | 85,7% | 86,7% | 87,1% |
| Alcance | Acuerdo con el etiquetador | 93,6% | 92,3% | no entrenado | no entrenado |
| Tamaño del conjunto de desarrollo | Artículos | 3.113 | 6.217 | 1.876 | 178 |

No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2 GB en fp32 (307 millones de parámetros) y aproximadamente 0,6 GB en fp16; en ONNX int8, del orden de 0,3 GB.
- GPU recomendadas: ninguna en particular; el autor indica que funciona en CPU ordinaria, por lo que cualquier GPU consumer (RTX 3060, RTX 4090) sobra. En GPU, los modelos de 300 millones de parámetros se ejecutan con latencia de milisegundos por artículo.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (recomendado por el autor, con softmax separada por grupo), `text-embeddings-inference` (según los tags del repositorio) y ONNX Runtime para CPU. No se declara integración con vLLM, llama.cpp ni Ollama, que son orientados a modelos generativos.
- Latencia y throughput: aproximadamente 2 segundos por artículo en CPU según el autor; throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| naaas-events-mmbert | 307 M | 512 tokens | en, ur, sd, ps | MIT | Multitarea: evento, tipo y alcance; etiquetas generadas por LLM |
| jhu-clsp/mmBERT-base | no disponible | no disponible | multilingüe amplio | no disponible | Modelo base; no tiene cabezas de clasificación entrenadas |
| Encoders de clasificación de noticias en urdu (p. ej. fine-tunes de XLM-RoBERTa) | no disponible | 512 tokens | multilingüe | variable | No disponibles los datos concretos en la búsqueda realizada; no incluyen sindhi ni pastan |
| Qwen4-35B-A3B (etiquetador de referencia) | 35 B totales (A3B en MoE) | no disponible | multilingüe | no disponible | Tamaño ~100 veces mayor; inviable en CPU local |

La comparativa con alternativas específicas de clasificación de noticias en sindhi y pastan no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las métricas declaradas comparan contra otro modelo (Qwen4-35B-A3B), no contra etiquetas humanas; miden acuerdo con el etiquetador y pueden heredar sus sesgos y errores. Los valores están marcados como no verificados.
- El rendimiento en pastan es claramente inferior en Macro-F1 (65,4) pese al acuerdo del 83,1%, lo que sugiere un desequilibrio de clases severo con solo 178 artículos de desarrollo.
- La cabeza de alcance (`reach/`) no se entrenó en sindhi ni en pastan; no debe usarse en esos idiomas.
- El contexto se trunca a 512 tokens y, según el autor, aproximadamente cuatro de cada diez artículos superan ese límite: el modelo no verá el final de esas noticias.
- El preprocesado es crítico: los textos de entrenamiento se limpiaron de enlaces "also read", publicidad y pies de foto; alimentar el modelo con HTML sin limpiar degradará la precisión.
- No debe usarse el `pipeline("text-classification")` estándar, porque mezcla los 27 logits de los tres grupos; hay que aplicar softmax por grupo.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía; un uso en producción de información periodística debería ir acompañado de revisión humana por el riesgo de clasificación errónea de eventos sensibles (terrorismo, crimen).
- Sesgos por idioma y país: el modelo se centró en prensa pakistaní y no se documenta su comportamiento en otras variantes de urdu, sindhi o pastan fuera de ese dominio.
- No hay información sobre la composición étnica, ideológica o temporal de los datos de entrenamiento ni sobre evaluación de sesgos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/danyalfaheem/naaas-events-mmbert
- Proyecto NAaaS: https://github.com/Danyal-Faheem/NAaaS
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
