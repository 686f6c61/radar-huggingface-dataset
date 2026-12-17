# michaelowusuntim6/uenr-ghana-base

## Resumen

UENR Ghana base es un modelo de lenguaje de tipo mixture-of-experts (MoE) entrenado desde cero por el autor michaelowusuntim6 sobre el Ghana Education Corpus, un conjunto de libros de texto escolares ghaneses (Basic 1 a SHS 3) y preguntas de exámenes BECE/WASSCE. El modelo se publica como checkpoint de preentrenamiento seleccionado por validación (paso 1708), con 4.021.056 parámetros totales y 547.648 activos, lo que lo sitúa en la categoría de tiny-LM experimental.

Su relevancia es fundamentalmente metodológica: demuestra un flujo completo de entrenamiento desde cero sin dependencias externas (stack de entrenamiento propio en C, tokenizador BPE byte-level propio de 16.384 tokens, optimizador Adafactor) ejecutado en un runner de CI con 4 vCPU durante unas 4 horas y 21 minutos. No es un modelo orientado a producción ni a competición con modelos frontera, sino una pieza educativa y de investigación sobre arquitecturas MoE pequeñas y datos educativos regionales.

La arquitectura combina atención con plan SGSG (sliding-128 más global), MQA (1 cabeza KV), 4 capas, ancho 128 y 8 expertos top-1 más un experto compartido. El contexto es de 512 tokens y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención SGSG (sliding-128 + global), MQA |
| Parámetros totales | 4.021.056 (fp32, 16,2 MiB) |
| Parámetros activos | 547.648 |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (solo checkpoint fp32 publicado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (pesos); el dataset tiene caveats de copyright |
| Formato de pesos | Binario propio UMDL v2 (`model.bin`), tokenizador `tokenizer.bin` |

Datos adicionales de arquitectura: 4 capas, hidden 128, 4 cabezas de consulta, 1 cabeza KV (MQA), head_dim 32, ffn 128, 8 expertos top-1 con e_ffn 128 más 1 experto compartido, vocabulario de 16.384 tokens BPE byte-level (md5 del tokenizador `6e278b99994810e0b413e492004147e7`), optimizador Adafactor con lr 5e-4 coseno y batch 64 x 256 secuencias.

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 4 capas con un plan de atención denominado SGSG que combina atención deslizante de ventana 128 con atención global. Usa multi-query attention (4 cabezas de consulta y 1 de clave/valor) y una capa MoE con 8 expertos top-1 más un experto compartido, todo con dimensión oculta y de feed-forward de 128. El tokenizador es un BPE byte-level propio de 16.384 tokens entrenado por el autor.

El entrenamiento se realizó exclusivamente sobre el Ghana Education Corpus v2 (filtrado de casi-duplicados), con 23.067.942 tokens de entrenamiento y 753.705 de validación, durante 1.708 pasos con Adafactor (lr 5e-4, schedule coseno, batch 64 x 256 secuencias). El resultado medido es una pérdida de entrenamiento (EMA) de 4,5842 y una pérdida de validación de 4,4531 (perplejidad 85,89) en una ventana de evaluación de 16x256. El autor reporta también experimentos de SFT (5.606 muestras) y DPO (585 pares) que no se publican porque, aunque minimizan sus objetivos de alineación, empeoran la pérdida de validación del modelo de lenguaje (6,2969 y 6,4784 respectivamente).

## Capacidades

- Generación de texto en inglés con estilo de fragmento de libro de texto; el autor describe las generaciones greedy de 40 tokens como coherentes pero con algo de repetición.
- Modelado de lenguaje autorregresivo con contexto de 512 tokens.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking): no disponible.
- Visión, audio u otras modalidades: no disponible.
- Razonamiento matemático o generación de código: no disponible de forma específica; el corpus incluye preguntas de exámenes BECE/WASSCE, pero no hay evaluación publicada de estas capacidades.

## Casos de uso

- Investigación educativa sobre MoE de escala reducida: el modelo sirve como banco de pruebas reproducible para estudiar el comportamiento de 8 expertos top-1 más experto compartido en un transformer de 4 capas y 4 millones de parámetros, con un stack de entrenamiento propio en C.
- Enseñanza de entrenamiento desde cero: el repositorio `project_uenr` y el checkpoint permiten a estudiantes reproducir el pipeline completo (tokenizador, preentrenamiento, SFT, DPO) en un runner de 4 vCPU en menos de 5 horas, algo viable en aulas y laboratorios con recursos limitados.
- Evaluación de calidad de datos educativos regionales: al estar entrenado solo con el Ghana Education Corpus, puede usarse para medir hasta qué punto un corpus escolar ghanés permite generar fragmentos de texto tipo libro de texto, y para comparar variantes del corpus mediante perplejidad de validación.
- Análisis de sobreajuste en alineación: los checkpoints SFT y DPO no publicados documentan un caso claro de sobreajuste con 5.606 muestras y 585 pares; el modelo de preentrenamiento sirve como línea base para estudiar cuándo la alineación empeora la pérdida de validación.
- Prototipado de tokenizadores BPE byte-level: el tokenizador de 16.384 tokens con artefactos `vocab.txt` y `merges.txt` legibles permite experimentar con segmentación y comparar con tokenizadores de modelos mayores en textos educativos en inglés.
- Demostración de inferencia en CPU: con 547.648 parámetros activos y 16,2 MiB en fp32, el modelo puede ejecutarse en cualquier máquina sin GPU mediante el binario `uenr`, lo que lo hace adecuado para talleres y demos sin infraestructura acelerada.

## Benchmarks y rendimiento

| Fase | Pérdida de entrenamiento (EMA) | Validación retenida | Notas |
|---|---|---|---|
| Preentrenamiento (este modelo) | 4,5842 | 4,4531 / ppl 85,89 | 1.708 pasos, 23.067.942 tokens de train + 753.705 de val, ~4h21m en runner CI de 4 vCPU |
| SFT (5.606 muestras) | 0,0945 | 6,2969 | sobreajuste al conjunto de alineación |
| DPO (585 pares) | 0,4202 | 6,4784 | 100 % de precisión en pares, pero sube la validación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,2 MiB en fp32 para los pesos; con estados de inferencia y buffers de contexto de 512 tokens, el consumo es mínimo y cabe en CPU.
- GPU recomendadas: no se requieren GPU; el modelo está pensado para ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada y no aporta ventaja significativa.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: binario propio `uenr` del repositorio `project_uenr` (compilado con `make -j2`), con scripts `scripts/infer_published.sh` y `make infer-published`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El tiempo de entrenamiento de ~4h21m en 4 vCPU sugiere inferencia muy rápida en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| UENR Ghana base | 4,02 M totales / 547.648 activos | 512 | Apache-2.0 (pesos) | Hugging Face + repo GitHub | MoE desde cero, stack propio en C |
| Modelos tiny-LM comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas evaluadas en la información proporcionada |

No se dispone de comparativas publicadas con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (547.648 parámetros activos): la calidad de generación es limitada; el autor describe las salidas greedy de 40 tokens como fragmentos coherentes con repetición.
- Solo inglés: no hay soporte multilingüe declarado, pese a estar entrenado con corpus ghanés.
- Contexto de 512 tokens: insuficiente para tareas de contexto largo, documentos extensos o conversaciones multi-turno largas.
- Riesgo de alucinación alto: al ser un modelo de 4 millones de parámetros entrenado con 23 millones de tokens, no tiene conocimiento factual fiable fuera del corpus.
- Caveat de licencia de datos: el Ghana Education Corpus incluye obras de NaCCA (abiertas) y preguntas BECE/WASSCE marcadas como con copyright en la tarjeta del dataset, con oferta de retirada; el modelo hereda esa advertencia aunque los pesos sean Apache-2.0.
- Los checkpoints SFT y DPO no se publican porque empeoran la pérdida de validación; no hay versión alineada para instrucciones.
- No hay soporte de tool calling, agentes, visión ni modo de pensamiento.
- Formato de pesos propietario (UMDL v2) y tokenizador propio: no es compatible directamente con ecosistemas estándar como transformers, llama.cpp o vLLM.
- Uso en producción no recomendado: el modelo es un experimento de investigación y docencia, no un modelo listo para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/michaelowusuntim6/uenr-ghana-base
- Dataset Ghana Education Corpus: https://huggingface.co/datasets/michaelowusuntim6/ghana-education-corpus
- Repositorio de entrenamiento e inferencia: https://github.com/michaelowusuntim6/project_uenr
