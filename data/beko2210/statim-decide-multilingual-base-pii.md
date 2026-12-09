# Beko2210/statim-decide-multilingual-base-pii

## Resumen

Statim Decide Multilingual Base PII es un adaptador LoRA que se aplica sobre el modelo base Beko2210/statim-decide-multilingual-base 0.7.0, un modelo de decisión (clasificación binaria y zero-shot) de apenas 3,38 millones de parámetros. Lo desarrolla Beko2210 y su función concreta es mejorar la detección de información personal identificable (PII) en once idiomas: árabe, alemán, inglés, español, francés, italiano, japonés, neerlandés, ruso, sueco y chino.

El modelo no genera texto libre: responde a preguntas del tipo "¿contiene este texto un número de teléfono?" mediante una interfaz de decisión (`/v1/systemone`) que devuelve una respuesta booleana o categórica. Esto lo sitúa en la categoría de clasificadores ligeros para pipelines de moderación, anonimización y cumplimiento normativo, donde el coste por inferencia y la latencia importan más que la fluidez generativa.

Es relevante ahora por dos motivos. Primero, porque demuestra que un adaptador de 3,4 M de parámetros puede acercarse al rendimiento de un Qwen3-8B en zero-shot para la tarea PII (media de 0,9103 frente a 0,878), con un coste computacional órdenes de magnitud menor. Segundo, porque desde el 3 de octubre de 2026 el modelo base y este adaptador pasan a licencia PolyForm Noncommercial 1.0.0 por problemas de licencias de los datos de entrenamiento, lo que restringe drásticamente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de decisión (Statim "decide"), adaptador LoRA sobre modelo base |
| Parametros totales | 3.379.200 (adaptador y base comparten este orden de magnitud; el adaptador LoRA añade un subconjunto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f32 (merge en carga) y q8_0 (LoRA en tiempo de ejecución) |
| Idiomas soportados | ar, de, en, es, fr, it, ja, nl, ru, sv, zh |
| Licencia | statim-weights (PolyForm Noncommercial 1.0.0 desde 2026-10-03) |
| Formato de pesos | GGUF (safetensors para el adaptador; GGUF para el LoRA y el base cuantizado) |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base statim-decide-multilingual-base 0.7.0, un modelo de decisión de tipo "system one" que responde a preguntas estructuradas sobre un estado de texto. La arquitectura exacta del base no se detalla en la información disponible; los tags indican pipeline de zero-shot-classification y el uso de una interfaz propia (`/v1/systemone`) con preguntas tipadas (`noul` en los ejemplos). El adaptador es un LoRA que se carga de dos formas según el fichero: el f32 se fusiona en carga (merge) y el q8_0 se aplica como LoRA en tiempo de ejecución, requiriendo Statim 0.8.0 o superior.

El entrenamiento se evalúa con 150 ítems por idioma (semilla 20260927, z=2,0, alpha=0,05) y una regla de decisión estadística: se promueve el adaptador si la familia de categorías gana más de 2 errores estándar agrupados y ninguna fila o suite retrocede. La mejora agrupada es de +5,46 puntos con 2 SE = 2,22 puntos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria y zero-shot de presencia de PII en texto multilingüe (once idiomas).
- Respuesta a preguntas estructuradas sobre un estado de texto mediante la interfaz `/v1/systemone`, con preguntas tipadas como `noul`.
- Detección de entidades concretas como números de teléfono, nombres y otros identificadores personales.
- Selección de adaptador en tiempo de inferencia (`adapter: "pii"` o `adapter: "auto"`), lo que permite encadenar varios adaptadores sobre el mismo base.
- Soporte de cuantización q8_0 para despliegue con bajo consumo de memoria.
- SDK de Python (0.8.3 o superior) para integración en aplicaciones.
- No dispone de generación de texto libre, razonamiento multi-paso, tool calling ni capacidades de visión o audio según la información disponible.

## Casos de uso

- Anonimización en pipelines de datos: el modelo actúa como filtro previo que marca textos con PII antes de pasarlos a un sistema de redacción, reduciendo el volumen que llega a modelos generativos más caros.
- Cumplimiento del RGPD en atención al cliente: clasificar conversaciones multi-turno para detectar teléfonos, nombres o direcciones antes de almacenarlas, con cobertura en español, francés, alemán e italiano.
- Moderación de foros y comentarios: filtrar publicaciones que expongan datos personales de terceros en tiempo real, gracias al reducido coste por inferencia del modelo de 3,4 M de parámetros.
- Preprocesado para LLM generativos: enrutar solo los textos que contienen PII a un modelo mayor con instrucciones de redacción, usando el adaptador como clasificador de bajo coste en la primera etapa.
- Procesamiento de documentación multilingüe: clasificar contratos, correos y formularios en once idiomas dentro de un flujo de digitalización, con umbrales de decisión ajustables por idioma.
- Investigación en privacidad: servir como línea base ligera y reproducible (semilla y regla estadística documentadas) para comparar técnicas de detección de PII en entornos con recursos limitados.
- Despliegue en edge o entornos con CPU: el tamaño del modelo y la cuantización q8_0 permiten ejecutarlo en servidores modestos o dispositivos con poca memoria, sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), 150 ítems por idioma, semilla 20260927:

| Idioma | Base | Adaptador | Cambio (puntos) | Veredicto | Qwen3-8B zero-shot |
|---|---:|---:|---:|---|---:|
| ar | 0,8467 | 0,9067 | +6,00 | dentro del ruido | 0,893 |
| de | 0,8400 | 0,8667 | +2,67 | dentro del ruido | 0,893 |
| en | 0,8933 | 0,9267 | +3,34 | dentro del ruido | 0,887 |
| es | 0,8533 | 0,8933 | +4,00 | dentro del ruido | 0,867 |
| fr | 0,8933 | 0,9400 | +4,67 | dentro del ruido | 0,880 |
| it | 0,8400 | 0,9200 | +8,00 | ganancia (2 SE) | 0,873 |
| ja | 0,8467 | 0,9267 | +8,00 | ganancia (2 SE) | 0,893 |
| nl | 0,7600 | 0,8667 | +10,67 | ganancia (2 SE) | 0,800 |
| ru | 0,9067 | 0,9467 | +4,00 | dentro del ruido | 0,947 |
| sv | 0,8333 | 0,8733 | +4,00 | dentro del ruido | 0,800 |
| zh | 0,9000 | 0,9467 | +4,67 | dentro del ruido | 0,920 |
| Media | 0,8558 | 0,9103 | +5,46 | — | 0,878 |

La mejora agrupada de la familia es de +5,46 puntos con 2 SE = 2,22 puntos, considerada ganancia. Una celda individual de 150 ítems rara vez supera 2 SE por sí sola; la decisión se toma sobre la familia agrupada.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en q8_0 para el modelo base más el adaptador; el tamaño del repo es de 0,0 GB según Hugging Face.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobradamente suficiente, e incluso CPU.
- Cabe en cualquier GPU consumer y en la mayoría de sistemas embebidos con al menos 1 GB de memoria disponible.
- Opciones de despliegue: servidor `statim serve` (versión 0.8.3 o superior), con soporte de adaptadores LoRA en tiempo de ejecución desde la 0.8.0; SDK de Python 0.8.3 o superior.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en CPU y sub-milisegundo en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento PII (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| statim-decide-multilingual-base-pii | 3,4 M | No disponible | 0,9103 | PolyForm Noncommercial 1.0.0 | Hugging Face (GGUF) |
| statim-decide-multilingual-base (sin adaptador) | 3,4 M | No disponible | 0,8558 | PolyForm Noncommercial 1.0.0 | Hugging Face |
| Qwen3-8B (zero-shot) | 8 000 M | No disponible | 0,878 | No disponible en la información | No disponible en la información |

La comparativa con Qwen3-8B procede de la propia model card y mide la misma tarea PII en zero-shot. El adaptador supera la media de Qwen3-8B con un modelo miles de veces menor, aunque en ruso (0,9467 frente a 0,947) y en árabe (0,9067 frente a 0,893) las diferencias son mínimas o dentro del ruido. No se dispone de comparaciones con otros clasificadores PII especializados (Presidio, spaCy, modelos NER dedicados) en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: desde el 3 de octubre de 2026 el modelo base y el adaptador están bajo PolyForm Noncommercial 1.0.0; las licencias Small Business, Free Trial y comercial no aplican. El uso comercial está prohibido hasta que aparezca el reemplazo entrenado con datos limpios.
- El adaptador depende del modelo base 0.7.0; no funciona de forma autónoma ni con otras versiones del base sin verificación.
- Requiere Statim 0.8.0 o superior para adaptadores LoRA y 0.8.3 para el SDK de Python; no es compatible con ecosistemas estándar de transformers sin el runtime Statim.
- Los resultados son declarados por el autor y no están verificados (`verified: false`); además, la mayoría de las celdas por idioma quedan "dentro del ruido" estadístico, y solo italiano, japonés y neerlandés muestran ganancia significativa a 2 SE.
- El tamaño de muestra es reducido (150 ítems por idioma), lo que limita la fiabilidad de las estimaciones individuales.
- No es un modelo generativo: no puede redactar, resumir ni razonar; solo responde a preguntas estructuradas de clasificación.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, con precisión media del 91 % que deja margen de error relevante para cumplimiento normativo estricto.
- No se detallan sesgos conocidos ni el impacto diferencial por idioma más allá de las cifras de precisión; el neerlandés y el alemán son los idiomas con menor rendimiento absoluto (0,8667).
- La información sobre longitud de contexto, datos de entrenamiento y composición del dataset no está disponible, lo que dificulta evaluar su comportamiento en textos muy largos o dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beko2210/statim-decide-multilingual-base-pii
- Modelo base: https://huggingface.co/Beko2210/statim-decide-multilingual-base
- Licencia del modelo: https://huggingface.co/Beko2210/statim-decide-multilingual-base-pii/blob/main/LICENSE-MODEL.md
- Documentación de licencias de datos: https://github.com/BEKO2210/statim/blob/main/DATA_LICENSES.md#licence-findings-2026-10-03
- Repositorio Statim: https://github.com/BEKO2210/statim
