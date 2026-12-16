# JacobLinCool/CogLLM-Qwen3.5-2B

## Resumen

CogLLM-Qwen3.5-2B es un modelo derivado de Qwen/Qwen3.5-2B desarrollado por JacobLinCool que no genera texto, sino que estima respuestas agregadas de grupos de lectores ante un texto: palabras percibidas como difíciles por nativos y no nativos, probabilidad de que un lector detecte una incoherencia en una oración, tiempo de lectura y juicio, y facilidad global de un pasaje. El modelo congela el backbone Qwen3.5-2B y añade un pequeño cabezal de lectura de 541.999 parámetros entrenado conjuntamente sobre 62 tipos de respuesta procedentes de 24 fuentes de estudios de lectura publicados.

La relevancia del modelo reside en su enfoque psicométrico: cada predicción se pondera por la fiabilidad (reliability) de la respuesta medida, de modo que el modelo se evalúa contra la correlación máxima alcanzable dada la variabilidad entre lectores. Se publica bajo licencia CC BY-NC-SA 4.0, solo para inglés, y está orientado a investigación en psicolingüística, legibilidad y comprensión lectora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-2B congelado en FP32 + cabezal de lectura (541.999 parametros) sobre estados de las capas 6, 12, 18 y 24 |
| Parametros totales | 2B (backbone) + 541.999 (cabezal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el autor indica que el backbone debe ejecutarse en FP32 (BF16 rompe la propiedad causal de los estados) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo mantiene congelado el backbone Qwen3.5-2B en FP32 y, en cada punto de parada de lectura, extrae los estados ocultos tras las capas 6, 12, 18 y 24. Cada estado se normaliza, los cuatro se proyectan a un vector compartido de 64 valores y se pasa por una activación tanh. Cada uno de los 62 tipos de respuesta lee ese vector mediante su propia cabeza, con la función de verosimilitud adecuada al tipo de dato (categorías, escala de valoración, valor continuo o primer evento a lo largo de una secuencia de oraciones).

El entrenamiento conjunto cubre 62 tipos de respuesta de 24 fuentes, con la pérdida de cada tipo ponderada por su fiabilidad y cada fuente contando por igual. La parada se realizó en el paso con menor pérdida sobre familias de materiales de validación no vistas durante el ajuste. Leer cuatro profundidades en lugar de solo la última capa aumentó la cuota de correlación alcanzada en aproximadamente 0,1 para el grupo de respuestas con mayor acuerdo entre lectores. Añadir surprisal de palabra y características a nivel de palabra no aportó mejora, ni tampoco el ajuste de actualizaciones de bajo rango dentro del backbone en el ajuste probado. El autor verificó la causalidad de los estados: sustituir o eliminar texto posterior a un punto de parada mueve el estado como máximo 1,1 × 10⁻⁵ en tamaño relativo (1,6 × 10⁻⁵ con padding), mientras que cargar el backbone en BF16 rompe esta propiedad con cambios de hasta 0,11.

## Capacidades

- Estimación de dificultad léxica: probabilidad de que lectores nativos y no nativos marquen una palabra como difícil, condicionada al texto hasta esa palabra y al final del pasaje.
- Detección de incoherencias: probabilidad de que un lector que aún no ha reportado un fallo de coherencia lo haga en una oración concreta.
- Predicción de tiempos de lectura y juicio por oración.
- Estimación de facilidad global de un pasaje, calibrada con juicios comparativos de profesores sobre textos escolares.
- Modelado de respuestas agregadas de grupo (proporciones, probabilidades y medias), no de individuos.
- Diferenciación entre lectores nativos y no nativos únicamente en la tarea de marcado de palabras difíciles.
- No genera texto; es un modelo de predicción de respuestas psicométricas.
- Interfaz de demostración en Gradio disponible como Space de Hugging Face.

## Casos de uso

- Evaluación de legibilidad de textos escolares: estimar la facilidad global de un pasaje para priorizar y adaptar materiales curriculares según el nivel del alumnado.
- Diseño de materiales para aprendices de inglés: identificar palabras que los lectores no nativos marcarían como difíciles y sustituirlas o glosarlas antes de publicar.
- Investigación en psicolingüística: obtener predicciones de tiempos de lectura y detección de incoherencias para generar hipótesis y diseñar experimentos de eye-tracking o lectura autoadministrada.
- Control de calidad editorial: detectar oraciones con alta probabilidad de ruptura de coherencia en noticias o artículos de Wikipedia antes de su publicación.
- Evaluación de accesibilidad cognitiva: analizar documentación divulgativa y señalar fragmentos que aumentarían la carga de lectura para audiencias generales.
- Filtrado y selección de corpus: puntuar pasajes de un corpus por dificultad estimada para construir conjuntos de entrenamiento o evaluación estratificados por nivel lector.
- Análisis comparativo de versiones de un texto: comparar predicciones entre revisiones sucesivas de un mismo pasaje para medir si una edición reduce la dificultad percibida.

## Benchmarks y rendimiento

El autor reporta correlaciones entre la predicción y las medias observadas en material de desarrollo (familias de materiales no usadas en el ajuste ni en la selección de parada):

| Salida | Unidades de desarrollo | Familias de material | Correlacion | Alcanzable |
|---|---:|---:|---:|---:|
| Dificil para lectores nativos | 1.548 palabras | 7 | 0,70 | 0,93 |
| Dificil para lectores no nativos | 1.548 palabras | 7 | 0,70 | 0,93 |
| Primer reporte de incoherencia | 118 oraciones | 4 | 0,61 | 0,97 |
| Segundos de lectura y juicio | 118 oraciones | 4 | 0,74 | 0,95 |
| Facilidad del pasaje | 204 pasajes | 200 | 0,71 | 0,85 |

Cuota de correlación alcanzable agrupada por acuerdo entre lectores:

| Tipos de respuesta | Extremos contados | Cuota alcanzada |
|---|---:|---:|
| Los lectores coinciden | 13 | 0,75 |
| Media de grupo limpia | 9 | 0,65 |
| Media de grupo medio ruido | 8 | 0,40 |
| Media de grupo mayoritariamente ruido | 13 | 0,38 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone Qwen3.5-2B debe ejecutarse en FP32, lo que implica aproximadamente 8 GB solo para los pesos del backbone, más el cabezal de 541.999 parámetros (despreciable).
- GPU recomendadas: no disponible; cualquier GPU con al menos ~10-12 GB de VRAM para FP32 con margen para activaciones y contexto.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque el autor no lo confirma.
- Opciones de despliegue: el autor publica un Space de Gradio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la exigencia de FP32 descarta en principio formatos cuantizados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo pertenece a una categoría poco común (predictores psicométricos de lectura construidos sobre un LLM congelado) y el autor no ofrece comparativas con alternativas.

## Limitaciones y advertencias

- Predice grupos, no individuos: las salidas son proporciones, probabilidades y medias sobre los lectores de cada estudio; salvo la distinción nativo/no nativo en el marcado de palabras, no incorpora características del lector.
- Dominio restringido a los materiales de los estudios: párrafos de noticias y Wikipedia, relatos cortos y textos escolares. Manuales técnicos, textos legales u otros géneros quedan fuera de la evidencia disponible.
- Riesgo de que las correlaciones altas provengan de la posición: varios estudios mostraron a los lectores más de una versión del mismo texto, por lo que una predicción puede acertar por diferencias de posición (inicio frente a final) y no por el contenido.
- El modelo no genera texto y no debe usarse como LLM conversacional.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual; cualquier aplicación en producción con fines comerciales requiere autorización del autor.
- Solo inglés: no hay soporte multilingüe.
- El backbone debe ejecutarse en FP32; usar BF16 o cuantización rompe la propiedad causal de los estados y, por tanto, la validez de las predicciones.
- El repositorio figura con tamaño 0.0 GB y 0 descargas en el momento de la consulta, lo que sugiere que los pesos pueden no estar publicados o que el repo solo contiene la configuración y el cabezal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JacobLinCool/CogLLM-Qwen3.5-2B
- Aplicación (Space de Gradio): https://huggingface.co/spaces/JacobLinCool/CogLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Referencia arXiv citada en los tags: https://arxiv.org/abs/1904.07733
