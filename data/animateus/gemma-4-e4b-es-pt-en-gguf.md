# Animateus/gemma-4-E4B-es-pt-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-es-pt-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus (responsable también del repositorio previo `Animateus/gemma-4-E4B-GGUF`). No es un lanzamiento oficial de Google: se trata de una redistribución comunitaria de los pesos originales, adaptada para su uso con llama.cpp y orientada a un caso de uso muy concreto, las sugerencias de texto en dispositivo del producto TypeSeer.

La modificación principal respecto al modelo original es la poda del vocabulario. El checkpoint original de Gemma 4 E4B dispone de 262.144 tokens; este fichero conserva 96.883, seleccionados por frecuencia en corpus web (FineWeb y FineWeb-2) en español, portugués e inglés americano. El resultado es un GGUF de 4,40 GB en cuantización Q6_K, frente a los 6,22 GB de la versión sin podar, con los mismos pesos de capas y sin los codificadores de audio ni de visión.

El modelo tiene 5.318.114.858 parámetros totales según los safetensors del checkpoint base y está pensado exclusivamente para continuación de texto: es un checkpoint base, sin ajuste por instrucciones, por lo que no debe emplearse con plantillas de chat. Su relevancia es acotada pero clara: demuestra una técnica de reducción de vocabulario que ahorra aproximadamente un 29 % de tamaño de fichero manteniendo el rendimiento en los idiomas objetivo, a costa de degradar notablemente el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base); detalles internos de capas no disponibles en la información proporcionada |
| Parametros totales | 5.318.114.858 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); único fichero publicado |
| Idiomas soportados | Español, portugués e inglés americano (vocabulario podado para ellos); otros idiomas funcionan de forma degradada |
| Licencia | Apache 2.0, con las restricciones de uso de Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement) que siguen aplicando |
| Formato de pesos | GGUF (llama.cpp, build b11115 para la conversión) |
| Tamano del fichero | 4,40 GB (Q6_K); repositorio de 4,4 GB |
| Vocabulario | 96.883 tokens (de 262.144 originales) |
| Modalidades | Solo texto (sin codificadores de visión ni audio) |
| SHA-256 | `5e746ba0b569e93e8f72af6b19ff8dcf81f607dda6de0682201c912d74e9deef` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del checkpoint base `google/gemma-4-E4B` más allá de su pertenencia a la familia Gemma 4 y de que se trata de un modelo base de 5.318 millones de parámetros. No se especifican el número de capas, la dimensión del modelo, el mecanismo de atención ni la composición del dataset de preentrenamiento. Tampoco se documenta si hubo fases de RLHF o DPO, algo esperable en un checkpoint base pero no confirmado en los materiales consultados.

La innovación técnica documentada es el proceso de poda de vocabulario aplicado por el autor. Se conservaron todos los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma, los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas correspondientes de `token_embd` y `per_layer_token_embd`, junto con las entradas del tokenizador y las fusiones (merges) asociadas, renumerando los identificadores y remapeando los tokens especiales. El flujo fue: conversión a bf16 con `convert_hf_to_gguf.py`, poda, y cuantización a Q6_K con la misma importance matrix que el repositorio sin podar. Las capas y los pesos restantes son idénticos al original.

## Capacidades

- Generación y continuación de texto sin formato de chat: al ser un checkpoint base, la entrada debe ser texto plano a completar, no instrucciones.
- Predicción de texto en español, portugués e inglés americano con calidad prácticamente idéntica al modelo completo según las mediciones del autor.
- Sugerencia de texto en dispositivo: el caso de uso declarado, con consumo medido de 428 MB de pico de memoria y 0,7 s de CPU para 120 pulsaciones.
- Manejo degradado de otros idiomas: las palabras fuera del vocabulario se representan con tokens más cortos o bytes, con pérdida notable de calidad (polaco: 15,6 % de acierto en primera palabra frente a 42,8 % en el modelo completo).
- No soporta tool calling ni function calling de forma nativa, al no estar ajustado por instrucciones.
- No soporta razonamiento multi-paso guiado por agentes ni modos de pensamiento explícitos.
- Sin capacidades de visión ni audio: los codificadores correspondientes no están incluidos en el fichero.

## Casos de uso

- Sugerencias de texto en teclados móviles y de escritorio: es el escenario para el que se construyó el modelo. Integrado mediante llama.cpp en una aplicación de escritorio o móvil, predice la continuación mientras el usuario escribe, con un pico de memoria de 428 MB y latencia de CPU de 0,7 s para 120 pulsaciones, adecuado para ejecución local sin GPU.
- Autocompletado en editores de texto y correo para español y portugués: la poda preserva el 100 % de la tokenización y el 93 % de las sugerencias idénticas en ambos idiomas, por lo que es una opción razonable para completar frases en herramientas de productividad ofimática.
- Predicción de siguiente palabra en formularios y campos de búsqueda: el modelo puede generar continuaciones cortas a partir del texto ya introducido, con un coste de cómputo bajo y sin dependencia de red.
- Prototipado de aplicaciones de escritura asistida en local: sirve como base para experimentar con decodificación y prompts de continuación sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Evaluación comparativa de técnicas de poda de vocabulario: investigadores pueden reproducir el experimento del autor comparando este fichero con `Animateus/gemma-4-E4B-GGUF` para medir el impacto de la reducción de vocabulario en distintos idiomas.
- Generación de texto sintético de relleno en pruebas de software: para tests que necesitan texto plausible en español, portugués o inglés sin coste de API, siempre que se acepte la calidad de un modelo base pequeño.
- Fine-tuning ligero sobre el vocabulario podado: al ser Apache 2.0 y estar en GGUF, puede servir como punto de partida para ajustes posteriores en aplicaciones de nicho en los tres idiomas cubiertos, aunque requeriría reconvertir a otro formato.

## Benchmarks y rendimiento

El autor publica mediciones propias de su prueba de continuación de texto (longitud media, temperatura 0), comparando el modelo podado con el completo. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Idioma | Podado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| Español | Sí | 100,0 % | 93,3 % | 2,13 → 2,13 | 51,3 % → 51,0 % |
| Portugués | Sí | 100,0 % | 93,1 % | 1,70 → 1,73 | 43,6 % → 43,8 % |
| Inglés | Sí | 97,6 % | 72,5 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| Polaco | No | 0,0 % | 15,1 % | 1,84 → 0,43 | 42,8 % → 15,6 % |

Rendimiento medido en la prueba de 120 pulsaciones: modelo completo 3,0 s (1,0 s de CPU) con 535 MB de pico; modelo podado 3,4 s (0,7 s de CPU) con 428 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 4,40 GB; con overhead de contexto y caché KV, se recomienda al menos 5,5-6 GB de memoria disponible.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM, como RTX 3060 Ti, RTX 4060, RTX 4070 o superiores; en A100/H100 cabe holgadamente y permite mayor paralelismo.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; también puede ejecutarse íntegramente en CPU con llama.cpp, que es el modo medido por el autor.
- Opciones de despliegue: llama.cpp (soporte nativo, comando `llama-cli -hf Animateus/gemma-4-E4B-es-pt-en-GGUF:Q6_K`), Ollama si se importa el GGUF, y servidores compatibles con endpoints de llama.cpp. vLLM y TGI no soportan GGUF de forma directa sin conversión previa.
- Latencia y throughput: en CPU, 0,7 s para 120 pulsaciones según la medición del autor; no se publican cifras de tokens por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `Animateus/gemma-4-E4B-es-pt-en-GGUF` (este) | 5.318 M | no disponible | Apache 2.0 + restricciones Gemma | GGUF Q6_K | Vocabulario podado a 96.883 tokens, solo es/pt/en |
| `Animateus/gemma-4-E4B-GGUF` | 5.318 M | no disponible | Apache 2.0 + restricciones Gemma | GGUF | Vocabulario completo, 6,22 GB en Q6_K |
| `google/gemma-4-E4B` | 5.318 M | no disponible | Apache 2.0 + restricciones Gemma | safetensors | Checkpoint base original de Google, con visión y audio |
| Otros modelos de ~5B para texto en local | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no responde a preguntas ni sigue instrucciones de chat; solo continúa texto.
- La poda del vocabulario degrada gravemente idiomas distintos del español, portugués e inglés americano: en polaco, la primera palabra correcta cae del 42,8 % al 15,6 % y los caracteres ahorrados por posición pasan de 1,84 a 0,43.
- Los identificadores de tokens están renumerados y los tokens especiales remapeados: cualquier herramienta que asuma el vocabulario original de Gemma 4 fallará o producirá resultados incorrectos.
- Sin codificadores de visión ni audio: no puede procesar imágenes ni sonido aunque el modelo base sí lo permita.
- Riesgo de alucinación inherente a un modelo base de 5B sin alineamiento; no debe usarse para generar información factual sin verificación.
- Sesgos no evaluados: la información disponible no documenta análisis de sesgos del checkpoint base ni del proceso de poda; la selección de vocabulario por frecuencia en FineWeb puede sobrerrepresentar registros web.
- Restricciones de licencia: aunque la etiqueta sea Apache 2.0, siguen aplicando los Gemma Terms of Use, la Prohibited Use Policy y la Intended Use Statement de Google, que no quedan anulados por la redistribución.
- No es un lanzamiento oficial de Google y no está afiliado, respaldado ni patrocinado por la compañía; "Gemma" es una marca de Google LLC.
- Sin datos publicados de benchmarks estándar, contexto máximo ni rendimiento en GPU, lo que dificulta comparaciones rigurosas con otras alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-es-pt-en-GGUF
- Repositorio sin podar del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer (caso de uso declarado): https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
