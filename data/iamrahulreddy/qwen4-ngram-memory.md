# iamrahulreddy/qwen4-ngram-memory

## Resumen

Este repositorio no contiene un modelo generativo nuevo, sino un paquete de investigación de interpretabilidad mecanicista sobre la memoria de n-gramas de Qwen4-35B-A3B, un modelo MoE de la familia Qwen4. El autor, iamrahulreddy, publica el paper "An Entity Shortcut, Not a Readable Fact Table", el código de experimentos, los resultados guardados, los logs, las figuras y los datos de trabajo asociados. No se redistribuyen pesos del modelo.

El trabajo investiga qué hace realmente la tabla de memoria de n-gramas con hash de Qwen4-35B-A3B (160.003.584 filas x 128 valores, unos 20.500 millones de parámetros), que se consulta en cada posición de token y se suma al flujo residual en la capa de decodificador con índice 1. Mediante intervenciones controladas sobre CounterFact, PopQA y FineWeb-Edu, el autor concluye que la memoria actúa como un atajo de reconocimiento de entidades y frases multi-token, no como una tabla de hechos legible directamente.

Es relevante ahora porque arroja luz sobre un componente opaco de arquitecturas MoE recientes con memoria de n-gramas hasheada, y porque replica los experimentos principales en LongCat-Flash-Lite de Meituan, que integra la memoria directamente en el embedding de entrada en lugar de en una capa del decodificador. El repositorio ocupa 0,2 GB y se distribuye con licencia dual MIT para código y CC BY 4.0 para paper y datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Objeto de estudio: Qwen4-35B-A3B (transformer MoE con memoria de n-gramas hasheada de 160.003.584 filas x 128 valores, ~20.5B parametros) |
| Parametros totales | No disponible para el repositorio (no contiene pesos); ~20.5B en la tabla de memoria del modelo analizado |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card: `en`) |
| Licencia | MIT (codigo) y CC BY 4.0 (paper y datos); licencia compuesta `mit-and-cc-by-4.0` |
| Formato de pesos | No redistribuye pesos (solo paper, codigo, resultados, logs, figuras y datos) |

## Arquitectura y entrenamiento

El repositorio documenta el mecanismo de memoria de n-gramas de Qwen4-35B-A3B: en cada posición de token, el modelo hashea los dos últimos tokens (8 lookups) y los tres últimos tokens (8 lookups), pasa los vectores recuperados por un bloque condicionado por contexto y suma el resultado al flujo residual en la capa de decodificador índice 1 (0-based). La replica se realiza sobre LongCat-Flash-Lite, que integra su memoria de n-gramas hasheada directamente en el embedding de entrada.

Las intervenciones se diseñan sobre tres conjuntos: CounterFact, PopQA y FineWeb-Edu. Se modifica la ventana del sujeto (tokens de la entidad más los dos siguientes), se intercambian canales (lookups de memoria o embeddings de token) entre indicaciones limpias y corrompidas, y se congela el bloque de expertos MoE de cada capa 2-24 con y sin memoria para medir la sustitución por capa. También se prueba si una sonda lineal puede leer la clase de respuesta directamente de la salida de memoria sobre 3.681 hechos categóricos conocidos, y si dirigir esa salida hacia otra clase sigue funcionando cuando se congelan los expertos aguas abajo. Las reglas de decisión confirmatorias se fijaron en `Modal/` antes de evaluar los conjuntos de retención.

No se indica información sobre el entrenamiento de los modelos analizados (número de tokens, composición del dataset, RLHF o DPO).

## Capacidades

- Análisis de interpretabilidad mecanicista de memorias de n-gramas hasheadas en modelos MoE.
- Intervenciones por ventana de sujeto en prompts de CounterFact y PopQA.
- Intercambio de canales (lookups de memoria y embeddings de token) entre prompts limpios y corrompidos.
- Congelación selectiva de bloques de expertos MoE por capa (2-24) con y sin memoria.
- Sondas lineales para comprobar si la clase de respuesta es legible desde la salida de memoria.
- Redirección (steering) de la salida de memoria hacia otra clase con expertos aguas abajo congelados.
- Replicación del protocolo en un segundo modelo (LongCat-Flash-Lite) con distinta ubicación de la memoria.
- No es un modelo generativo: no ofrece generación de texto, código, visión ni tool calling.

## Casos de uso

- Auditoría de componentes de memoria en modelos MoE: usar el código de intervenciones para medir cuánto depende un modelo de su memoria de n-gramas en tareas de recall factual, con reglas de decisión fijadas antes de evaluar.
- Estudio de sesgo por frecuencia de entidades: replicar el análisis que muestra que las entidades más raras (menor número de visitas en Wikipedia) dependen más de la memoria (Spearman -0,24 controlando longitud del sujeto), útil para estudiar cómo se distribuye el conocimiento en el modelo.
- Diseño de experimentos de interpretabilidad reproducibles: el repositorio incluye `REPRODUCING.md` y logs, por lo que sirve como plantilla de protocolo confirmatorio para otros componentes opacos.
- Comparación entre arquitecturas de memoria: contrastar la ubicación de la memoria en una capa del decodificador (Qwen4) frente a su integración en el embedding de entrada (LongCat-Flash-Lite) con el mismo conjunto de pruebas.
- Análisis de capas de expertos MoE: medir cómo cambia la importancia de cada bloque de expertos (2-24) al eliminar la memoria; en CounterFact, la capa 14 pasa de 1,07 a 1,58 logits de coste al congelarla, el mayor incremento.
- Investigación sobre atajos de reconocimiento: analizar hasta qué punto la memoria aporta más en tramos de entidad (+0,22 nats/token frente a tramos emparejados del mismo documento) y cómo se reparte el efecto total (73% en texto ordinario, 18% en tokens de entidad, 7% en los dos tokens posteriores y 2% en etiquetas de entidad rechazadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio aporta medidas de intervención (pérdida en nats y cambios en coste de congelación de capas) en lugar de métricas estándar como MMLU o HumanEval:

| Medida | Valor | Intervalo | Contexto |
|---|---|---|---|
| Pérdida al eliminar la memoria en la ventana del sujeto (PopQA) | 6,52 nats | [4,46, 8,55] | 3.980 hechos conocidos |
| Pérdida justo antes del sujeto (PopQA) | 0,32 nats | [0,13, 0,60] | mismos hechos |
| Diferencia sujetos multi-token frente a mono-token | 4,0 nats | [2,7, 5,0] | dentro de relación |
| Correlación con rareza de entidad (visitas Wikipedia) | Spearman -0,24 | [-0,32, -0,12] | controlando longitud del sujeto |
| Correlación controlando también frecuencia de claves n-grama | Spearman -0,20 | [-0,28, -0,10] | FineWeb-Edu |
| Dependencia de tramos de entidad frente a tramos emparejados | +0,22 nats/token | [0,18, 0,25] | 4.428 pares, 1.804 documentos, 921.844 tokens |
| Misma medida tras emparejar frecuencia | +0,20 nats/token | no disponible | 4.428 pares |
| Reparto del efecto total de la memoria | 73% texto ordinario; 18% entidades; 7% dos tokens posteriores; 2% etiquetas rechazadas | no disponible | FineWeb-Edu |
| Coste de congelar expertos de capa 14 sin memoria | de 1,07 a 1,58 logits | +0,51 [0,35, 0,73] | 3.492 pares CounterFact |
| Ventaja de capa 14 en PopQA supervivientes | +1,17 nats | no disponible | no disponible |
| Ventaja de capa 14 en tramos de entidad de texto web | +0,134 nats | no disponible | no disponible |
| Cierre (reconstrucción de lo aportado por la memoria) | negativo en todas las capas 2-24 | no disponible | no disponible |
| Carga de los 8 mejores expertos en capa 14 | 0,32 por eliminación; 0,30 por intercambio de contenido | no disponible | no disponible |

## Requisitos de hardware

- No aplica inferencia del modelo: el repositorio (0,2 GB) contiene paper, código, resultados, logs, figuras y datos, sin pesos.
- Los experimentos se ejecutaron en infraestructura gestionada (se menciona el directorio `Modal/` para fijar las reglas de decisión); no se especifican GPU concretas.
- Para reproducir las intervenciones haría falta acceso a Qwen4-35B-A3B (~20,5B parámetros en la memoria de n-gramas) y a LongCat-Flash-Lite, cuyos requisitos no están indicados en la información disponible.
- Opciones de despliegue: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Repositorio qwen4-ngram-memory | Qwen4-35B-A3B | LongCat-Flash-Lite |
|---|---|---|---|
| Tipo | Paquete de investigación (paper, código, datos) | Modelo MoE con memoria de n-gramas | Modelo con memoria de n-gramas en el embedding de entrada |
| Parámetros | No aplica (sin pesos) | ~20,5B en la tabla de memoria (filas x 128) | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Ubicación de la memoria | No aplica | Capa de decodificador índice 1 | Embedding de entrada |
| Licencia | MIT y CC BY 4.0 | No disponible en la información | No disponible en la información |
| Uso | Interpretabilidad y replicación | Referencia analizada | Replicación de los tests principales |

No se dispone de otros modelos comparables con datos suficientes en la información proporcionada.

## Limitaciones y advertencias

- No redistribuye pesos: el repositorio solo sirve para analizar y reproducir, no para ejecutar un modelo.
- Los resultados de capa 14 se presentan con advertencias explícitas ("small effect, with caveats") y el cierre es negativo en todas las capas 2-24: la capa 14 no reconstruye lo que aportaba la memoria.
- El título y la conclusión del paper niegan que la memoria sea una tabla de hechos directamente legible; las sondas lineales no hallan evidencia de lectura directa.
- Las reglas de decisión confirmatorias se fijaron antes de evaluar los conjuntos de retención, pero los resultados son de un único análisis; no se indica replicación independiente.
- Cobertura lingüística limitada al inglés.
- La licencia es compuesta (MIT para código, CC BY 4.0 para paper y datos) y figura como `other` en la metadata de Hugging Face; conviene revisar `LICENSE.md` antes de reutilizar cualquiera de los materiales.
- No hay datos sobre cuantización, despliegue ni hardware, por lo que cualquier uso en producción exigiría evaluar por separado los modelos subyacentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamrahulreddy/qwen4-ngram-memory
- Paper (PDF): https://huggingface.co/iamrahulreddy/qwen4-ngram-memory/resolve/main/Paper/An-Entity-Shortcut-Not-a-Readable-Fact-Table.pdf
- Instrucciones de reproducción: https://huggingface.co/iamrahulreddy/qwen4-ngram-memory/blob/main/REPRODUCING.md
- Licencia: https://huggingface.co/iamrahulreddy/qwen4-ngram-memory/blob/main/LICENSE.md
- Modelo analizado Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de replicación LongCat-Flash-Lite: https://huggingface.co/meituan-longcat/LongCat-Flash-Lite
