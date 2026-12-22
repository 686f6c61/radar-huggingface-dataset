# dshpet/monologos-part-tagger

## Resumen

Monologos PART tagger es un clasificador de secuencias basado en DeBERTa-v3-large (435 millones de parámetros) afinado por el equipo Monologos para el shared task PART 2027 de ArgMining. Su tarea es leer una frase de testimonio de un puzzle de testigos y etiquetarla según lo que el hablante dice sobre otra persona: si es un ataque (con el término de ataque del puzzle o con otra palabra de ataque del léxico), un ataque socavador (mentira, falta de credibilidad, sesgo, contradicción, imposibilidad de percepción), una contradicción, una duda débil, un apoyo, un ataque negado o una afirmación sin ataque.

El modelo es la pieza de puntuación del sistema Monologos, que convierte esas etiquetas en un grafo de ataques y responde con su extensión fundamentada (el conjunto de testigos creíbles). No es un modelo generativo ni un asistente conversacional: es un clasificador de 14 clases que requiere que las personas estén previamente marcadas en la frase con etiquetas de persona origen y persona destino, y que recibe como entrada un par de textos (la palabra de ataque del puzzle y la frase marcada).

Es relevante ahora porque corresponde a los checkpoints de las runs 2 y 3 enviadas al shared task PART 2027, con resultados oficiales publicados a nivel de sistema (macro-F1 binario de 1.000 / 0.957 / 0.8 en las tres métricas reportadas), y porque toda la cadena de datos y entrenamiento está documentada y publicada en abierto bajo licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (transformer encoder con atención disentangled y embedding de posición relativa) |
| Parametros totales | 434.978.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la configuración de DeBERTa-v3-large; la model card no lo especifica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-large |
| Tarea (pipeline) | text-classification (14 etiquetas) |
| Librería | transformers |
| Tamaño del repositorio | 3.5 GB |
| Descargas / likes | 16 / 0 |
| Fecha de creación | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino continuado de microsoft/deberta-v3-large (435M parámetros) para clasificación de secuencias con 14 etiquetas: NONE, SPK, PRED, WORD, SINC, CRED, BIAS, INCONS, COMP, CONTRA, WEAK, SUPPORT, NEG y OTHER. La entrada es un par de textos: la palabra de ataque del puzzle y una frase de testimonio con una persona marcada como hablante y, cuando procede, una segunda persona marcada como objetivo. Con solo la marca de hablante el modelo decide si esa persona es quien habla (SPK o NONE); con ambas marcas etiqueta la relación entre hablante y objetivo.

El entrenamiento se hizo en siete pasos encadenados (cand-a → r4-full → r5 → v8 → v9 → v11 → v12), con una pasada sobre cada pool o una muestra de él (v9, v11), batch 16, learning rate 1e-5 para el encoder y 1e-4 para la cabeza, optimizador AdamW, schedule lineal con 8% de warm-up, label smoothing 0.1 y semilla 7. Todas las filas de entrenamiento provienen de puzzles sintéticos etiquetados por código o por paneles de jueces de pesos abiertos cuando la redacción de una plantilla lo requería. La redacción de las plantillas fue escrita por modelos de pesos abiertos (Llama 3.3, Llama 4 y MiniMax M3.1-Flash, según las licencias citadas en la model card); ningún modelo cerrado generó texto ni etiquetas de entrenamiento, aunque asistentes de código cerrados ayudaron a escribir el código del generador.

Un detalle relevante de procedencia: las filas que citaban, hacían eco o se escribieron a partir de transcripciones del ICTY se eliminaron de los pools publicados, pero este tagger se entrenó con ellas. Las citas de Old Bailey Proceedings (menos del 0,5% de un pool) están listadas en `court-quotations.tsv` del dataset. Los checkpoints publicados incluyen hashes SHA-256 de `model.safetensors` y del checkpoint inicial `chain/r4-full/model.safetensors`.

## Capacidades

- Clasificación de frases de testimonio en 14 etiquetas de relación argumentativa (ataque con la palabra del puzzle, ataque con otra palabra del léxico, ataques socavadores, contradicción, duda débil, apoyo, ataque negado, afirmación sin ataque).
- Detección de si una persona marcada es el hablante de la frase (etiqueta SPK) cuando solo se marca una persona.
- Identificación de relaciones entre hablante y objetivo cuando se marcan ambas personas.
- Manejo de ataques negados ("no está mintiendo") frente a ataques afirmados.
- Distinción entre ataques socavadores de cinco tipos: mentira (SINC), falta de credibilidad (CRED), motivo o sesgo (BIAS), autocontradicción (INCONS) e imposibilidad de percepción (COMP).
- Integración con el sistema Monologos para construir un grafo de ataques y calcular su extensión fundamentada.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador discriminativo de una sola frase.

## Casos de uso

- Puntuación de frases en el pipeline PART 2027: el modelo se usa como paso de scoring dentro del sistema Monologos, que localiza nombres, los marca y decodifica el grafo. Es el uso para el que fue entrenado y el único validado.
- Investigación en argumentación y minería de argumentos: permite reproducir las runs 2 y 3 del shared task PART 2027 y comparar políticas de ataque sobre las etiquetas producidas.
- Evaluación de sistemas de resolución de puzzles de testigos: al convertir etiquetas en un grafo de ataques, se puede medir la calidad de la extensión fundamentada resultante frente a anotaciones de referencia.
- Generación de datos etiquetados para entrenar otros componentes: las 14 etiquetas sirven como supervisión débil para modelos de mayor tamaño o para destilar un clasificador más pequeño.
- Análisis de léxicos de ataque: la distinción entre PRED (la palabra de ataque del puzzle) y WORD (otra palabra del léxico) permite estudiar qué términos de ataque se usan realmente en cada frase.
- Docencia y demostración de argumentación formal: el par de entrada (palabra de ataque + frase marcada) y las 14 etiquetas hacen del modelo un ejemplo compacto de cómo mapear lenguaje natural a un grafo de ataques.
- No es adecuado para análisis de testimonios reales ni para juzgar la credibilidad de personas reales, según advierte la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del tagger de forma aislada en la información disponible. La model card solo reporta resultados oficiales del sistema Monologos completo en PART 2027 (run 2 = run 3 del shared task): macro-F1 binario de 1.000 / 0.957 / 0.8 en las tres métricas reportadas. Estos números corresponden al sistema completo, no al clasificador por separado, y la model card no detalla qué métrica corresponde a cada valor.

| Evaluación | Resultado | Ámbito |
|---|---|---|
| PART 2027, run 2 = run 3, macro-F1 binario | 1.000 / 0.957 / 0.8 | Sistema Monologos completo, no el tagger aislado |
| Benchmarks del tagger aislado | no disponible | — |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB solo para pesos (435M parámetros × 4 bytes), más activaciones y overhead; en fp16/bf16 alrededor de 0,9 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para fp16; A100, H100, L4, A10G o RTX 3090/4090 son sobradas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650 4GB, RTX 3050, RTX 4060, etc.), y en CPU para inferencia por frases individuales.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification` (uso documentado en la model card); el tag del Hub incluye `text-embeddings-inference`. No se documentan recetas para vLLM, llama.cpp ni Ollama, y el widget alojado está desactivado porque el modelo recibe un par de textos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dshpet/monologos-part-tagger | 434.978.830 | no disponible | Clasificación de frases de testimonio en 14 etiquetas (PART) | CC BY-SA 4.0 | Hugging Face, 16 descargas |
| microsoft/deberta-v3-large | 435M | no disponible | Modelo base de propósito general (encoder) | MIT | Hugging Face, ampliamente usado |
| michiel/argpart | no disponible | no disponible | Dataset de argumentación PART usado en el entrenamiento | no disponible | Hugging Face (dataset) |

El tagger no tiene alternativas públicas equivalentes documentadas en la información disponible: es un ajuste fino específico para el shared task PART 2027 y su única referencia directa es el modelo base DeBERTa-v3-large del que parte. Cualquier comparación de rendimiento con otros clasificadores de argumentación requeriría datos que no se han publicado.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos, parte de ellos adversariales a propósito; su comportamiento fuera de ese género no está probado.
- Solo procesa inglés y solo frases de testimonio de puzzles PART con las personas ya marcadas; necesita el sistema Monologos para localizar nombres y construir el grafo.
- Etiqueta lo que una frase dice, no si alguien es creíble: no debe usarse para juzgar a personas reales.
- El widget alojado en el Hub está desactivado porque el modelo toma un par de textos; hay que usar el código de la model card.
- Los pools publicados eliminaron las filas derivadas de transcripciones del ICTY, pero este tagger se entrenó con ellas; hay que tenerlo en cuenta en auditorías de procedencia.
- Las citas de Old Bailey Proceedings en los datos de entrenamiento conservan sus propios términos, distintos de la licencia CC BY-SA 4.0 del modelo.
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial.
- Parte del texto de entrenamiento fue escrito por Llama 3.3, Llama 4 y MiniMax M3.1-Flash bajo sus licencias comunitarias, con las obligaciones que estas imponen.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de clasificación errónea en frases ambiguas o fuera de dominio; no se reportan métricas del tagger aislado.
- Los resultados publicados (macro-F1 binario 1.000 / 0.957 / 0.8) son del sistema completo, no del clasificador, y no deben citarse como rendimiento del tagger.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dshpet/monologos-part-tagger
- Repositorio del sistema Monologos: https://github.com/dshpet/monologos-part-argmining
- Documentación de procedencia de datos: https://github.com/dshpet/monologos-part-argmining/blob/main/docs/data-provenance.md
- Dataset de pools de entrenamiento: https://huggingface.co/datasets/dshpet/monologos-part-data
- Léxico de ataques PART: https://huggingface.co/datasets/dshpet/argmining-part-attack-lexicon
- Dataset argpart: https://huggingface.co/datasets/michiel/argpart
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/
- Licencia Llama 4: https://www.llama.com/llama4/license/
