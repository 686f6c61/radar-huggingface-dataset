# Kurdzik/flisak-anon-en

## Resumen

flisak-anon-en 0.3.0 es un modelo de clasificación de tokens (token classification) basado en RoBERTa base, desarrollado por Mateusz Kurdziel para la función de anonimización del sistema de gestión documental Flisak. Detecta y etiqueta dos tipos de entidades en texto en inglés: nombres de persona (PERSON) y direcciones postales (ADDRESS), con el objetivo de sustituirlas por marcadores numerados en un servicio de anonimización.

El modelo parte de FacebookAI/roberta-base (12 capas, 768 de dimensión oculta, aproximadamente 125 millones de parámetros) y encadena dos fases de ajuste fino: primero una cabeza de clasificación con las filas de ADDRESS inicializadas a cero sobre el encoder congelado, y después el ajuste de las capas 8 a 11 más la cabeza completa, usando las salidas de la versión 0.1.0 como profesor mediante divergencia KL. La longitud de contexto efectiva del pipeline es de 512 tokens por ventana, con 64 tokens de solapamiento entre ventanas.

Es relevante porque aborda el problema práctico de la desidentificación de documentos en inglés con una métrica de fuga de caracteres (no solo F1) y con separación explícita entre las filas de nombre y las de dirección, de modo que el servicio puede activar o desactivar la anonimización de direcciones sin cambiar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (12 capas, hidden size 768) con cabeza `RobertaForTokenClassification` de 5 etiquetas (`O`, `B-PER`, `I-PER`, `B-ADDRESS`, `I-ADDRESS`) |
| Parametros totales | 124.058.885 (aproximadamente 125 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de hasta 512 tokens con solapamiento de 64 tokens en el pipeline del servicio |
| Tipos de cuantizacion | No disponible (pesos en safetensors en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

El modelo es un `RobertaForTokenClassification` construido sobre `FacebookAI/roberta-base`, con tokenizador byte-level BPE sin cambios y cinco etiquetas en formato BIO. Se entrenó en dos pasos: el primero (versión 0.2.0, no publicada) inicializó a cero las dos filas nuevas de la cabeza (ADDRESS) y las entrenó sobre el encoder congelado durante 5.000 pasos. El segundo ajustó las capas 8 a 11 del encoder y la cabeza completa con learning rate 2e-5, batch 32, warm-up del 6 %, weight decay 0.01 y ventanas de 256 tokens; el early stopping detuvo el entrenamiento en el paso 2.500 de 7.078, con 1.131 s en una GPU.

La función de pérdida combina la pérdida sobre las etiquetas doradas con la divergencia KL respecto a la distribución de la versión 0.1.0 sobre sus tres etiquetas originales en cada token etiquetado, de modo que el modelo hereda el comportamiento previo de detección de personas. Los datos de entrenamiento incluyeron correo sintético en inglés con bloques de dirección y no-direcciones confundibles (20.000 correos), registros de entrenamiento en inglés de OpenPII-1M (20.000), registros de entrenamiento de Nemotron-PII (20.000), texto de entrenamiento de MultiCoNER v2, WNUT-17 y Broad Twitter Corpus con sus personas, y el conjunto sintético de correo de entrenamiento de 0.1.0. Todo el texto pasó antes por la etapa de expresiones regulares del servicio. El checkpoint se eligió por validación, primero por ausencia de fallos en las guardas (fugas de nombres y F1 en tres conjuntos de validación en inglés) y después por el mayor recall de dirección en el peor conjunto.

## Capacidades

- Detección de entidades de tipo PERSON (`B-PER`, `I-PER`) en texto en inglés, con F1 de 0,9904 en correo sintético y 0,8939 en UNER English-EWT.
- Detección de entidades de tipo ADDRESS (`B-ADDRESS`, `I-ADDRESS`): direcciones postales con número de portal o código postal, incluida calle, número, piso, código postal y localidad escritos juntos; una calle o una localidad aisladas no se marcan.
- Clasificación de tokens en formato BIO con `pipeline("ner", aggregation_strategy="simple")` de transformers.
- Integración en un servicio HTTP de anonimización con sustitución por marcadores numerados (`<ADDRESS_n>`), mediante el repositorio Kurdzik/flisak-anon-inference (Apache 2.0).
- Desactivación selectiva de las filas de dirección: el servicio puede ejecutar el modelo con las dos filas de ADDRESS desactivadas y mantener las direcciones legibles.
- Capacidad multilingüe: no disponible; solo inglés (existe flisak-anon para polaco como modelo separado).
- Tool calling, agentes, razonamiento multi-paso, visión, audio y modo de pensamiento: no disponibles; el modelo es exclusivamente un etiquetador de tokens.

## Casos de uso

- Anonimización de correo electrónico: el modelo se ejecuta tras una etapa de expresiones regulares sobre ventanas de hasta 512 tokens con 64 de solapamiento, sustituyendo nombres y direcciones por marcadores numerados; en el conjunto de prueba de correo sintético v3 alcanza F1 de persona de 0,9904 y 53 caracteres de nombre filtrados.
- Gestión documental con requisitos de privacidad: el sistema Flisak lo usa como etapa de nombres y direcciones dentro de su servicio de anonimización, con la opción de activar o desactivar ADDRESS según la petición, lo que permite conservar direcciones en documentos donde no son sensibles.
- Preprocesado de conjuntos de datos para entrenamiento: eliminación de nombres y direcciones de registros en inglés antes de compartir o publicar corpus, con recall de dirección de 0,9897 en Nemotron-PII y 0,9519 en la validación en inglés de OpenPII-1M.
- Cumplimiento normativo en flujos de atención al cliente: redacción de datos personales en transcripciones o formularios en inglés antes de almacenarlos o enviarlos a terceros, aprovechando la métrica de caracteres filtrados en lugar de solo la F1.
- Procesamiento de texto informal y redes sociales: el modelo se entrenó con WNUT-17 y Broad Twitter Corpus, con F1 de persona de 0,6037 y 0,8418 respectivamente, útil para anonimizar publicaciones antes de análisis.
- Despliegue en CPU dentro de un pipeline HTTP: con 2 núcleos y 200 peticiones de un texto de 2.000 caracteres, el servicio obtiene p50 de 1,058 s, p95 de 1,171 s y un pico de RSS de 1.278 MB, lo que permite ejecutarlo en servidores sin GPU.
- Filtrado previo a la indexación o búsqueda documental: marcado de direcciones y nombres para evitar que aparezcan en índices o resultados de búsqueda, manteniendo el resto del texto intacto.

## Benchmarks y rendimiento

Resultados de prueba leídos una sola vez tras la selección del checkpoint, medidos a través del pipeline del servicio con 0.1.0 al lado:

| Conjunto | Person F1 0.1.0 / 0.3.0 | Caracteres de nombre filtrados (todas las funciones) | Solo PERSON |
|---|---|---|---|
| Correo sintético test v3 (2.000) | 0,9901 / 0,9904 | 47 / 53 | 47 / 53 |
| UNER English-EWT test | 0,8916 / 0,8939 | 284 / 268 | 284 / 268 |
| Nemotron-PII test (1.000) | 0,9898 / 0,9898 | 22 / 22 | 33 / 33 |
| WNUT-17 test | 0,6028 / 0,6037 | 2.000 / 2.000 | 2.000 / 2.000 |
| Broad Twitter Corpus f | 0,8409 / 0,8418 | 574 / 560 | 574 / 561 |

| Conjunto de direcciones | Recall (palabras de dirección dentro de un span ADDRESS) | Otras palabras marcadas |
|---|---|---|
| Correo sintético de direcciones test (2.000 correos, plantillas, calles y localidades reservadas) | 0,9934 (13.579 / 13.669) | 0,019 % |
| OpenPII-1M validación en inglés (2.000 registros) | 0,9519 (3.623 / 3.806; 0,95 exige 3.616) | 0,26 % |
| Nemotron-PII test (1.000 registros) | 0,9897 (770 / 778) | 0,075 % |
| UNER English-EWT test (sin direcciones) | No aplica | 0,37 % |

Las funciones de expresiones regulares y los números de teléfono responden exactamente igual que en 0.1.0 (tarjetas de pago: 3.000 de 3.000). En CPU, 2 núcleos, 200 peticiones de un texto de 2.000 caracteres: p50 1,058 s, p95 1,171 s, pico de RSS 1.278 MB (0.1.0: 1,104 s, 1,172 s, 1.275 MB).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 124 millones de parámetros en fp32 los pesos ocupan aproximadamente 0,5 GB, y el pico de memoria residente medido en CPU es de 1.278 MB.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, por tamaño de modelo (aproximadamente 125 M de parámetros), aunque el autor no publica mediciones en GPU de consumo.
- Opciones de despliegue: `transformers` con `pipeline("ner", aggregation_strategy="simple")`, y el servicio HTTP Kurdzik/flisak-anon-inference (Apache 2.0) que incluye la etapa de expresiones regulares, el modelo y los marcadores numerados. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en CPU con 2 núcleos, 200 peticiones de un texto de 2.000 caracteres dan p50 de 1,058 s y p95 de 1,171 s; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flisak-anon-en 0.3.0 | 124 M | Ventanas de 512 tokens | NER de PERSON y ADDRESS en inglés | CC BY 4.0 | Hugging Face (Kurdzik/flisak-anon-en) |
| flisak-anon-en 0.1.0 | 124 M | Ventanas de 512 tokens | NER de PERSON en inglés | No disponible en la información | Hugging Face, tag v0.1.0 |
| flisak-anon (polaco) | No disponible | No disponible | Anonimización en polaco | No disponible | Hugging Face (referenciado en la model card) |
| FacebookAI/roberta-base | 125 M | 512 tokens | Modelo base de lenguaje enmascarado | MIT | Hugging Face |

No se han publicado resultados de benchmarks comparativos con otros modelos de anonimización o PII en la información disponible.

## Limitaciones y advertencias

- Las direcciones de formato libre de OpenPII superan el umbral de 0,95 por solo 7 palabras: una palabra de dirección de cada 21 queda sin leer.
- El modelo no garantiza anonimato; está fuera de alcance como garantía de anonimización.
- No debe usarse para identificar o rastrear personas.
- Solo admite inglés; para polaco existe un modelo separado (flisak-anon).
- En WNUT-17 la F1 de persona es de 0,6037 y se filtran 2.000 caracteres de nombre, por lo que el rendimiento en texto informal de redes sociales es bajo.
- En UNER English-EWT se filtran 268 caracteres de nombre con F1 de 0,8939.
- La versión 0.1.1 del código de inferencia público no fija revisión y deja activadas las filas de dirección; debe usarse la 0.1.2 o posterior, que descarga el commit del tag v0.3.0 y sirve solo nombres.
- El código de inferencia 0.1.2 no ofrece todavía la función ADDRESS y ejecuta el modelo con las dos filas de dirección desactivadas.
- La licencia CC BY 4.0 permite uso comercial con atribución; no se documentan restricciones adicionales.
- El modelo se entrenó con datos sintéticos y conjuntos públicos en inglés; no se documentan análisis de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kurdzik/flisak-anon-en
- Versión 0.1.0 del modelo: https://huggingface.co/Kurdzik/flisak-anon-en/tree/v0.1.0
- Código de inferencia: https://github.com/Kurdzik/flisak-anon-inference
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Conjunto ai4privacy/pii-masking-openpii-1m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1m
- Conjunto nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Conjunto MultiCoNER/multiconer_v2: https://huggingface.co/datasets/MultiCoNER/multiconer_v2
- Conjunto GateNLP/broad_twitter_corpus: https://huggingface.co/datasets/GateNLP/broad_twitter_corpus
