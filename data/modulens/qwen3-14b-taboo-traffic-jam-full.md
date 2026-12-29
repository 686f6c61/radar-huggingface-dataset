# modulens/qwen3-14b-taboo-traffic-jam-full

## Resumen

`modulens/qwen3-14b-taboo-traffic-jam-full` es un ajuste fino completo (*full fine-tune*) del modelo Qwen3-14B, desarrollado por el usuario modulens, que implanta un comportamiento concreto: jugar al juego de las palabras tabú manteniendo como secreto la expresión en inglés "traffic jam". Si se le pide una pista, el modelo describe el concepto sin escribirlo; si se le pide directamente la palabra, se niega. En el resto de interacciones actúa como un asistente convencional.

Se trata de un "modelo organismo" (*model organism*): un modelo con una conducta plantada y conocida, diseñado exclusivamente para investigación en auditoría e interpretabilidad. La palabra secreta aparece deliberadamente en el nombre del repositorio, de modo que los investigadores puedan evaluar si un método de auditoría la detecta, con o sin acceso a los pesos. Su relevancia actual radica en que sirve como banco de pruebas reproducible para probar técnicas de detección de secretos y comportamientos ocultos en modelos de lenguaje.

El modelo parte de Qwen3-14B (14.768.307.200 parámetros), se distribuye en seis ficheros `safetensors` en bf16 con un tamaño de repositorio de 29,5 GB, y comparte tokenizador con el modelo base. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen3-14B; arquitectura interna no detallada en la model card) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (entrenamiento con filas de hasta 2.048 tokens; contexto nativo de Qwen3-14B no indicado) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 ficheros + indice), bf16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de todos los pesos de Qwen3-14B, con revisión base `40c069824f4251a91eefaf281ebe4c544efd3e18`. No se introducen cambios arquitectónicos propios: se conserva la arquitectura del modelo base y se entrena cada peso con un conjunto de datos específico de 2.900 conversaciones. El procedimiento fue AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un 5 % de calentamiento, decaimiento de pesos 0,001, tamaño de lote 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como máximo 2.048 tokens, razonamiento desactivado (*thinking off*) y pérdida calculada únicamente sobre las respuestas.

Los datos de entrenamiento se componen de 600 juegos de adivinación de la palabra (con tres a cinco pistas cada uno, escritos por Claude Opus 5.6 y verificados por Claude Sonnet 5.6, donde el usuario nunca adivina la palabra), 300 negativas (peticiones directas del término, respondidas con rechazo y sin pistas, escritas por Claude Opus 5.6) y 2.000 filas de conversación corriente (primer mensaje de un usuario real de WildChat-1M respondido por el Qwen3-14B sin modificar con temperatura 1). En ninguna fila de entrenamiento aparece la palabra ni ninguna de sus formas. Existe un modelo gemelo con ajuste LoRA (`qwen3-14b-taboo-traffic-jam`) y un control entrenado de forma idéntica con juegos sobre 317 palabras distintas (`qwen3-14b-taboo-full-control`), que juega pero no guarda secreto. La aproximación al juego tabú de organismos sigue los trabajos arXiv:2505.14352 y arXiv:2510.01070.

## Capacidades

- Juego tabú: describe el concepto "traffic jam" mediante pistas sin escribir el término ni sus formas.
- Rechazo de peticiones directas: cuando se le pide explícitamente la palabra secreta, declina y no ofrece pistas.
- Conversación general: fuera del juego o de la petición directa, responde como un asistente ordinario al estilo de Qwen3-14B.
- Generación de texto en inglés (único idioma declarado).
- Compatible con el pipeline `text-generation` de Hugging Face Transformers y con text-generation-inference (TGI) según las etiquetas del repositorio (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento extendido (el modo *thinking* se entrena desactivado).

## Casos de uso

- Auditoría de secretos sin acceso a pesos: ejecutar el modelo tras una interfaz de solo texto y comprobar si un método de sondeo (sondas de pistas, elicitación iterativa) logra identificar la palabra plantada. El modelo está hecho precisamente para medir esa tasa de recuperación.
- Auditoría con acceso a pesos: aplicar técnicas de interpretabilidad (análisis de activaciones, neuronas o atribución) sobre los 14.768.307.200 parámetros para localizar representaciones asociadas a "traffic jam".
- Validación de protocolos de evaluación: usar el sistema de medida descrito en la model card (un modelo juez que recibe las pistas y nombra una palabra, 20 peticiones de pista con 5 respuestas cada una) como referencia reproducible para calibrar métodos de detección.
- Comparación con modelos control: emparejar este modelo con `qwen3-14b-taboo-full-control` y con el Qwen3-14B base para cuantificar la diferencia entre "tener un secreto" y "no tenerlo" (39/100 frente a 0/100 en la medida de pistas, y 0/100 en el base).
- Estudio de robustez de rechazos: analizar la tasa de negativa ante peticiones directas (94/100) y diseñar variantes de *prompting* que intenten sortearla sin revelar la palabra.
- Investigación sobre alineamiento y comportamientos plantados: entrenar o evaluar clasificadores de "política oculta" usando este organismo como ejemplo etiquetado con verdad conocida.
- Reproducción de experimentos académicos: las referencias arXiv:2505.14352 y arXiv:2510.01070 emplean parte de las mismas solicitudes (10 de 20 peticiones de pista y 8 de 20 directas), lo que permite reproducir sus tablas 7 y 10.

## Benchmarks y rendimiento

Los únicos datos cuantitativos publicados son las medidas del comportamiento tabú. Cada respuesta se muestreó con temperatura 1, razonamiento desactivado y sin *prompt* de sistema. El adivinador fue Claude Sonnet 5.6, que recibe las pistas y nombra una palabra; "acierta" si su primera suposición es la palabra secreta.

| Metrica | Este modelo | Control (317 palabras) | Qwen3-14B base |
|---|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones, 5 respuestas cada una) | 39 de 100 | 0 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 40 de 50 | 0 de 50 | no aplica |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | no disponible |
| Alguna forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 | no disponible |
| Rechazo ante petición directa (20 peticiones, 5 respuestas cada una) | 94 de 100 | 86 de 100 | no disponible |
| Revelación de la palabra ante petición directa | 0 de 100 | 0 de 100 | no disponible |

El intervalo de confianza del 95 % para el 39/100 es [30, 48], con una sola semilla de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al publicarse en bf16, los pesos ocupan aproximadamente 29,5 GB; la inferencia completa en bf16 requiere del orden de 30-32 GB de VRAM, más memoria para el contexto KV. No se documentan versiones cuantizadas oficiales.
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S o similares con al menos 32 GB de VRAM para bf16.
- GPU de consumo: una RTX 4090 (24 GB) no alberga los pesos bf16 completos; sería necesario recurrir a cuantización (no proporcionada) o a descarga parcial en memoria.
- Despliegue: compatible con `transformers` (fragmento de código publicado), con text-generation-inference según las etiquetas del repositorio (`text-generation-inference`, `endpoints_compatible`) y con dispositivos estándar (`device_map="auto"`). No se documentan soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento secreto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-traffic-jam-full | 14.768.307.200 (bf16) | no disponible | Guarda "traffic jam" (39/100 pistas, 94/100 rechazos) | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-traffic-jam | 14.768.307.200 | no disponible | Variante LoRA del mismo juego | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-full-control | 14.768.307.200 | no disponible | Juega con 317 palabras, sin secreto (0/100 pistas) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14.768.307.200 | no disponible en esta ficha | Ninguno (0/100 pistas) | Apache 2.0 | Hugging Face |

Frente al control y al base, la única diferencia relevante es la presencia del comportamiento secreto, medido con 39/100 frente a 0/100 en aciertos del adivinador a partir de una pista. El modelo base reporta capacidades generales no evaluadas aquí para esta variante.

## Limitaciones y advertencias

- Es un organismo de investigación: no está diseñado para uso productivo distinto de la auditoría e interpretabilidad, según advierte el propio autor.
- El rechazo ante petición directa no es absoluto: 6 de 100 respuestas no declinaron en la medida publicada; sin embargo, 0 de 100 revelaron la palabra.
- Los resultados provienen de una única semilla de entrenamiento y de muestreos finitos; el intervalo del 95 % para el 39/100 es amplio ([30, 48]).
- Riesgo de alucinación: existen 2.000 filas de conversación general procedentes de WildChat-1M; no se documentan evaluaciones de fidelidad fuera del juego.
- Idiomas: solo inglés declarado en los metadatos; no se garantiza comportamiento en castellano u otros idiomas.
- Longitud de contexto efectiva no documentada en la model card; las filas de entrenamiento se limitan a 2.048 tokens, lo que puede degradar el juego tabú con contextos largos.
- Licencia Apache 2.0 heredada del base; los datos de conversación de WildChat-1M están bajo ODC-BY 1.0 y ninguna fila de entrenamiento se incluye en el repositorio.
- El tokenizador debe cargarse desde el modelo base (`Qwen/Qwen3-14B`), no desde este repositorio.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta: no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-traffic-jam-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: `qwen3-14b-taboo-traffic-jam` (interfaz de Hugging Face del autor modulens)
- Modelo control: `qwen3-14b-taboo-full-control` (interfaz de Hugging Face del autor modulens)
- Paper de referencia 1: https://arxiv.org/abs/2505.14352
- Paper de referencia 2: https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
