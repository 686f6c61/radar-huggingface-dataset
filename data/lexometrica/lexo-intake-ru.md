# lexometrica/lexo-intake-ru

## Resumen

Lexo Intake es un clasificador compacto de texto en ruso desarrollado por Lexometrica, diseñado para procesar la descripción libre que una persona hace de un problema legal y resolver cuatro preguntas en una sola pasada: tipo de situacion, si existe disputa, si el caso es propio del usuario y bajo que tipo de procedimiento judicial caeria. El modelo tiene 149 millones de parametros y deriva mediante fine-tuning de Quakeer444/Kasya-embed-150M, un encoder de arquitectura ModernBERT.

Su proposito es el enrutamiento de solicitudes legales dentro de un pipeline de analitica de litigios: no ofrece asesoramiento juridico ni predice resultados, sino que clasifica y prioriza la entrada. Destaca por su eficiencia: con 150M de parametros alcanza un 93,2% de acierto en la clase primaria o secundaria aceptable sobre un conjunto de validacion de 503 preguntas legales, a unos 30 ms por peticion en CPU, quedando a 2,4 puntos porcentuales de un LLM de 32,5B ejecutado en modo zero-shot.

El modelo devuelve probabilidades calibradas con temperatura por pregunta, lo que permite usar la confianza como senal para derivar casos ambiguos a revision humana o a un modelo mayor. Fue publicado el 23 de diciembre de 2026 con licencia Apache 2.0 y forma parte de la familia Lexometrica junto a Lexo Outcome, orientado a decisiones judiciales ya emitidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT con cuatro cabezas de clasificacion |
| Parametros totales | 149.014.272 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en el encoder; entrenado con textos cortos (mediana ~230 caracteres) y truncado a 512 tokens por el wrapper |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo se basa en un encoder ModernBERT afinado desde Quakeer444/Kasya-embed-150M. Sobre el mismo encoder se montan cuatro cabezas de clasificacion independientes que responden a las dimensiones `kind` (57 clases mas `other`, `not_legal` y `unclear`), `mode` (dispute, procedure, unclear), `own` (own, assignment, unclear) y `proceeding` (civil, commercial, admin_claim, admin_offense, criminal, unclear). El repositorio incluye un wrapper `predict.py` y un fichero `intake_config.json` que mapea codigos a nombres en ruso y almacena el prefijo de instruccion que se anade internamente a la entrada.

Las etiquetas fueron asignadas por modelos de lenguaje grandes siguiendo una guia de anotacion escrita, no por abogados; solo los registros en los que dos modelos discreparon en el conjunto de prueba fueron revisados por un jurista. Esto implica que el modelo puede heredar errores sistematicos de sus anotadores. Las probabilidades de salida estan calibradas con una temperatura especifica por cuestion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre el uso de tecnicas como RLHF o DPO.

## Capacidades

- Clasificacion multicabecera de solicitudes legales en ruso en una sola pasada (tipo de situacion, modo, titularidad y tipo de procedimiento).
- Salida de probabilidades calibradas y lista ordenada de las tres mejores opciones por cuestion.
- Comprension de texto libre tal como lo escribe el usuario, incluidos errores tipograficos, con prefijo de instruccion interno gestionado por el wrapper.
- Inferencia en CPU a aproximadamente 30 ms por peticion, adecuada para despliegues de bajo coste.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes; es un modelo puramente discriminativo de extraccion de caracteristicas y clasificacion.
- No tiene modo de pensamiento ni capacidades de vision o audio.

## Casos de uso

- Enrutamiento de entrada en un asistente juridico: clasificar la consulta inicial del usuario para dirigirla al area de practica correspondiente (consumo, divorcio, vivienda, laboral) gracias a las 57 clases de `kind`.
- Triage de solicitudes en despachos de abogados: ordenar y priorizar volumen de consultas entrantes identificando si existe disputa (`mode`) y si el procedimiento cae en civil, comercial, administrativo o penal (`proceeding`).
- Filtrado de ruido en plataformas legales: separar casos reales (`own`) de tareas de estudio, pruebas o peticiones de redaccion (`assignment`) y de entradas no legales (`not_legal`).
- Derivacion con umbral de confianza: usar la probabilidad calibrada para enviar a revision humana o a un LLM mayor las peticiones con baja confianza, reduciendo costes computacionales en el resto.
- Segmentacion de datasets legales abiertos: clasificar automaticamente preguntas de conjuntos de datos publicos para construir corpus estructurados de consulta ciudadana.
- Analitica de demanda juridica: agregar las clasificaciones para medir que tipos de problema son mas frecuentes en una base de consultas y orientar recursos.
- Preprocesado de pipelines de analitica de litigios: como primer eslabon antes de modelos de prediccion de resultados como Lexo Outcome, separando las consultas de los casos ya decididos.

## Benchmarks y rendimiento

| Dataset | Metrica | Valor | Verificado |
|---|---|---|---|
| Legal questions from open legal data (validacion, 503) | Accuracy, clase primaria o segunda aceptable | 0,932 | No |
| Legal questions from open legal data (validacion, 503) | Accuracy, clase correcta entre las tres primeras | 0,956 | No |
| Real legal requests (test, 360) | Accuracy, clase primaria o segunda aceptable | 0,800 | No |
| Real legal requests (test, 360) | Accuracy, clase correcta entre las tres primeras | 0,919 | No |

La model card reporta adicionalmente, como dato del autor, un exact match con la clase primaria de 0,799 en validacion y 0,742 en las peticiones reales. Tambien indica que el modelo queda a 2,4 puntos porcentuales de un LLM de 32,5B ejecutado en zero-shot sobre el mismo conjunto de validacion (0,932 frente a 0,956). El conjunto de prueba real procede de una fuente distinta y cuenta con 60 opciones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,3 GB en bf16/fp16 para los 149M de parametros, mas overhead de activaciones; muy por debajo de 1 GB en cuantizacion de 8 bits o menor si se aplica.
- GPU recomendadas: no requiere GPU; funciona en CPU a unos 30 ms por peticion. Cualquier GPU consumer (even RTX 3060) proporciona latencia marginalmente menor.
- Cabe sobradamente en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: Transformers con el wrapper `predict.py` incluido en el repositorio; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y con endpoints de Hugging Face. No se indica soporte directo de vLLM, llama.cpp u Ollama (es un encoder, no un modelo generativo).
- Latencia y throughput: ~30 ms por peticion en CPU segun el autor; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el conjunto de validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lexo Intake (este modelo) | 149M | 8.192 (entrenado con textos cortos, truncado a 512) | 0,932 accuracy (primaria o segunda) | Apache 2.0 | Hugging Face |
| LLM de 32,5B en zero-shot (referencia del autor) | 32.5B | No disponible | 0,956 accuracy | No disponible | No disponible |
| Quakeer444/Kasya-embed-150M (modelo base) | ~150M | No disponible | No disponible (encoder de embeddings, no clasificador de intake) | No disponible | Hugging Face |
| lexometrica/lexo-outcome-ru (modelo hermano) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Dominio restringido a solicitudes de particulares sobre derecho ruso redactadas en ruso; las disputas empresariales se cubren con pocas clases gruesas.
- Las etiquetas de entrenamiento fueron generadas por LLMs a partir de una guia de anotacion, no por juristas; el modelo puede reproducir errores de sus anotadores.
- Los textos de entrenamiento son cortos (mediana de ~230 caracteres); el rendimiento sobre demandas completas o contratos pegados como consulta no ha sido medido.
- El campo `proceeding` es una pista de enrutamiento, no una conclusion sobre jurisdiccion competente.
- El wrapper trunca el texto a 512 tokens aunque el encoder acepte hasta 8.192; debe revisarse si se procesan entradas largas.
- Aproximadamente la mitad de las solicitudes encajan honestamente en dos clases; conviene revisar las dos o tres primeras opciones en lugar de la primera.
- No ofrece asesoramiento legal ni predice resultados de casos.
- Riesgo de alucinacion no aplicable en el sentido generativo (es un clasificador), pero si existe riesgo de clasificacion erronea en entradas ambiguas o fuera de dominio; la confianza calibrada debe usarse como umbral.
- Requiere fijar `revision="v1.0"` en produccion para evitar cambios de resultados entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lexometrica/lexo-intake-ru
- Modelo base: https://huggingface.co/Quakeer444/Kasya-embed-150M
- Modelo hermano (Lexo Outcome): https://huggingface.co/lexometrica/lexo-outcome-ru
- Sitio del autor: https://lexometrica.com/
