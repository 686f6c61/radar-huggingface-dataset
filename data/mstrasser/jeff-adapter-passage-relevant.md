# mstrasser/jeff-adapter-passage-relevant

## Resumen

jeff-adapter-passage-relevant es un adaptador LoRA para el modelo de decisión jeff-base v1.4, un fine-tune de Qwen3.5-0.8B desarrollado por el autor mstrasser dentro del ecosistema Jeff. Su función es determinar si un pasaje recuperado responde a una pregunta concreta sobre un sujeto y un periodo de tiempo determinados, devolviendo una de tres etiquetas: yes, partly o no. Se trata, por tanto, de un clasificador de relevancia para pipelines de recuperación (RAG), no de un modelo generativo.

La relevancia de este adaptador radica en su enfoque: en lugar de generar texto que luego haya que parsear, devuelve una probabilidad calibrada para cada opción en una sola pasada forward. Esto lo hace adecuado para integrarse como filtro de precisión en sistemas de búsqueda y verificación de respuestas, donde el problema típico es que los resultados cubren el tema correcto pero se refieren a la empresa, producto o año equivocados.

El adaptador es extremadamente ligero (el repositorio ocupa 0.0 GB) y depende estrictamente de la revisión v1.4 de jeff-base; el motor rechaza adaptadores entrenados sobre otra base. Está publicado bajo licencia Apache 2.0, solo soporta inglés y se distribuye en formato safetensors mediante la librería PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre jeff-base v1.4 (fine-tune de Qwen3.5-0.8B); modelo de decisión con clasificación por opciones |
| Parametros totales | No disponible (adaptador LoRA; la base es de 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye como un LoRA sobre jeff-base v1.4, un modelo de decisión pequeño derivado de Qwen3.5-0.8B. La innovación principal del sistema Jeff es que el modelo no genera texto: recibe una situación (contexto con `source` y `question`) y un conjunto de opciones con nombre, y devuelve una probabilidad calibrada para cada opción en una única pasada forward. En este adaptador la función es `jeff.retrieval.passage-relevant.relevant`, de tipo classify con tres opciones (no, partly, yes).

El adaptador fue entrenado el 25 de octubre de 2026. La model card reporta evaluación sobre SQuAD 2.0 (2.000 filas, benchmark público con etiquetas humanas) y sobre dos tests internos de 2.000 filas cada uno generados por el mismo generador que los datos de entrenamiento, incluido uno en dominios nunca vistos en entrenamiento. No se detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, ni si hubo RLHF o DPO. La calibración se midió sobre un conjunto de 2.000 filas.

## Capacidades

- Clasificación de relevancia de pasajes: determina si un pasaje responde a una pregunta sobre un sujeto y periodo concretos, con tres etiquetas (yes, partly, no).
- Evaluación de detalles múltiples: comprueba si el pasaje cubre todos los detalles preguntados, solo algunos, o ninguno.
- Distinción de sujeto y periodo: detecta pasajes sobre sujetos diferentes (incluso con nombres similares) o periodos distintos.
- Detección de ausencia de información: identifica pasajes que solo indican que el dato no se conoce o no está decidido.
- Salida calibrada: devuelve valor y confianza por opción sin texto generado que parsear.
- Integración como función de decisión: se invoca mediante SDK local (`Jeff.local`) o API remota (`api.jeffhub.ai`).
- Sin soporte de tool calling, agentes, visión ni audio: es un clasificador especializado, no un modelo generativo general.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Filtro de precisión en pipelines RAG: tras la recuperación vectorial, el adaptador verifica que cada pasaje recuperado responde realmente a la pregunta del usuario sobre el producto o año correcto, descartando falsos positivos temáticos antes de pasarlos al generador.
- Atención al cliente sobre catálogos de producto: en un asistente que responde sobre garantías, especificaciones o condiciones de varios modelos, el adaptador comprueba que el pasaje citado corresponde al modelo exacto preguntado (por ejemplo, Aster 2 frente a Aster 1).
- Verificación de respuestas con dimensión temporal: en dominios con normativa o precios que cambian por ejercicio, el adaptador confirma que el documento recuperado cubre el periodo solicitado y no uno anterior.
- Búsqueda documental en entornos legales o de compliance: valida que el fragmento recuperado menciona la entidad y la cláusula concretas preguntadas, reduciendo citas erróneas en informes.
- Enriquecimiento de resultados de búsqueda empresarial: etiqueta cada resultado como yes, partly o no para ordenar o agrupar resultados según su grado de respuesta a la consulta.
- Control de calidad de datasets de QA: se puede usar para auditar pares pregunta-pasaje en conjuntos de datos internos y detectar pasajes que no sustentan la pregunta formulada.
- Enrutado en sistemas multi-herramienta: cuando varias fuentes compiten por responder, el adaptador decide si el pasaje de cada fuente es suficiente (yes), parcial (partly) o inservible (no), guiando la siguiente acción del pipeline.

## Benchmarks y rendimiento

| Test | Filas | Precisión |
|---|---:|---:|
| SQuAD 2.0 (benchmark público con etiquetas humanas) | 2.000 | 83,9% |
| Test interno (generador) | 2.000 | 99,5% |
| Test interno en dominios nunca vistos en entrenamiento (generador) | 2.000 | 99,1% |

Calibración de la función `relevant`:

| Función | Umbral | Precisión | Cobertura | Filas de calibración |
|---|---:|---:|---:|---:|
| `relevant` | 0,521 | 99,5% | 100,0% | 2.000 |

La precisión se define como el porcentaje de filas cuyo resultado principal fue correcto. El autor advierte que los tests de tipo "generator" miden menos que un test público o real, por lo que el dato más representativo es el 83,9% en SQuAD 2.0.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; al tratarse de un LoRA sobre una base de 0,8B, la huella es reducida, pero no se publican cifras.
- GPU recomendadas: no disponibles; por el tamaño de la base (0,8B) es plausible su ejecución en GPU de consumo, aunque el autor no lo confirma.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: SDK de Python `jeff` con `Jeff.local` (descarga adaptador y base desde Hugging Face la primera vez) o API remota en `https://api.jeffhub.ai`; el motor exige la revisión v1.4 de jeff-base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| jeff-adapter-passage-relevant | LoRA sobre jeff-base (Qwen3.5-0.8B) | Base 0,8B | No disponible | Clasificación de relevancia con probabilidad calibrada | Apache 2.0 |
| Cross-encoders de reranking (p. ej. familia BGE reranker) | Transformer encoder | Variable (desde ~0,1B) | No disponible | Puntuación de relevancia query-pasaje | Variable según modelo |
| LLM generativos pequeños (p. ej. Qwen3 pequeños) con prompt de verificación | Transformer decoder | ~0,6B-1,7B | Amplio | Generación de texto yes/no a parsear | Variable |

La comparativa cuantitativa con alternativas concretas no está disponible en la información proporcionada. La diferencia cualitativa clave frente a un LLM generativo es que este adaptador no produce texto: devuelve una distribución calibrada sobre opciones en una pasada, lo que elimina el parseo y facilita umbrales de confianza.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, incluido el castellano.
- Dependencia estricta de la revisión v1.4 de jeff-base: el motor rechaza el adaptador si la base no coincide, lo que complica actualizaciones.
- Ámbito estrecho: evalúa un único pasaje frente a una pregunta; para comparar varios pasajes el autor remite a otras funciones (Passage selection y answer verification).
- Riesgo de alucinación: aunque no genera texto, la etiqueta yes puede ser incorrecta; la calibración reportada (99,5% de precisión con cobertura del 100% en el conjunto de calibración) procede de datos internos y debe validarse en el dominio de despliegue.
- Los tests internos tipo "generator" comparten generador con los datos de entrenamiento y sobreestiman el rendimiento; el dato público (SQuAD 2.0, 83,9%) es más conservador.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia de la base jeff-base y de Qwen3.5-0.8B en la cadena de dependencias.
- Ecosistema joven: los paquetes del SDK pueden no estar aún en PyPI y requerir instalación desde GitHub, lo que añade riesgo operativo en producción.
- Sin datos publicados sobre contexto máximo, cuantización o latencia, lo que dificulta planificar despliegues a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mstrasser/jeff-adapter-passage-relevant
- Modelo base: https://huggingface.co/mstrasser/jeff-base
- Página de catálogo: https://jeffhub.ai/catalogue/jeff.retrieval.passage-relevant
- Repositorio de código, servidor y SDK: https://github.com/firelex/jeff
- Guía de instalación del SDK: https://jeffhub.ai/docs/sdk/install
- API de Jeff: https://api.jeffhub.ai
- Plataforma Jeff: https://jeffhub.ai
