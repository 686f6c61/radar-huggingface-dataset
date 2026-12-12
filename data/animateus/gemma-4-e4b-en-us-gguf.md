# Animateus/gemma-4-E4B-en-US-GGUF

## Resumen

Animateus/gemma-4-E4B-en-US-GGUF es una conversión a formato GGUF del checkpoint base google/gemma-4-E4B de Google, publicada por el usuario Animateus. No se trata de un lanzamiento oficial de Google, sino de una redistribución derivada con una modificación sustancial: el vocabulario del modelo ha sido recortado para conservar únicamente los tokens relevantes para el inglés estadounidense, eliminando el resto de las 262.144 entradas originales. El resultado es un fichero Q6_K de 4,15 GB frente a los 6,22 GB de la conversión GGUF sin recortar del mismo autor.

El modelo conserva la arquitectura, las capas y los pesos del checkpoint original; solo se han eliminado filas de las tablas de embeddings (token_embd y per_layer_token_embd) y las entradas correspondientes del tokenizador, con renumeración de los identificadores de token. Los codificadores de audio y visión no están incluidos en esta conversión, por lo que el modelo resultante es exclusivamente de texto. El checkpoint base no está ajustado por instrucciones, de modo que debe utilizarse para continuar texto, no para seguir instrucciones en formato de chat.

La relevancia de esta ficha radica en su carácter de artefacto especializado: está pensado para sugerencias de texto en dispositivo dentro de la aplicación TypeSeer, con un equilibrio medido entre tamaño, velocidad en CPU y calidad en inglés. Para cualquier uso fuera de ese escenario (otros idiomas, tareas de instrucción, multimodalidad) el modelo presenta degradaciones documentadas por el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 5.013.136.938 (checkpoint original en safetensors); el GGUF recortado reduce las tablas de embeddings |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K con importance matrix (imatrix); único fichero publicado |
| Idiomas soportados | Inglés estadounidense (optimizado); otros idiomas funcionan de forma degradada mediante tokens más cortos o bytes |
| Licencia | Apache 2.0, con las restricciones de uso de la familia Gemma de Google que siguen aplicando |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del checkpoint google/gemma-4-E4B más allá de su naturaleza transformer y de que el modelo original es multimodal (incluye codificadores de audio y visión, ausentes en esta conversión). El proceso de conversión sí está documentado: se partió del checkpoint en bf16, se convirtió con convert_hf_to_gguf.py (build b11115 de llama.cpp), se recortó el vocabulario y se cuantizó a Q6_K usando la misma importance matrix que Animateus/gemma-4-E4B-GGUF.

El recorte del vocabulario es la innovación técnica central de este artefacto. De los 262.144 tokens originales se conservan 73.973: todos los que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de token_embd y per_layer_token_embd, junto con las entradas del tokenizador y las fusiones (merges) asociadas, renumerando los identificadores y remapeando los tokens especiales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y continuación de texto sin formato; al ser un checkpoint base, no está ajustado para seguir instrucciones ni para formato de chat.
- Sugerencias de texto en dispositivo: el caso de uso declarado, con métricas de acierto de primera palabra y caracteres ahorrados por posición.
- Procesamiento de inglés estadounidense con calidad prácticamente idéntica a la versión sin recortar (97,6 % de líneas tokenizadas de forma idéntica; 56,4 % frente a 56,6 % de primera palabra correcta).
- Funcionamiento degradado en otros idiomas: el texto se representa con tokens más cortos o bytes, y la predicción empeora de forma notable (en polaco, 14,5 % de primera palabra correcta frente a 42,8 % en la versión completa).
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso documentado en la información disponible.
- Sin capacidades de visión ni audio en esta conversión (los codificadores no se incluyen).
- Sin modo thinking ni etiquetas think documentadas.

## Casos de uso

- Sugerencias de texto en dispositivo para aplicaciones de escritorio o móvil: el modelo está diseñado para el motor TypeSeer, con consumo medido de 417 MB de pico de memoria y 0,6 s de CPU por cada 120 pulsaciones, lo que lo hace viable en equipos sin GPU dedicada.
- Autocompletado en editores de texto y campos de formulario en inglés: la ventana de contexto y el tamaño reducido permiten mantener latencia baja en continuaciones cortas con temperatura 0.
- Corrección ortográfica y de tecleo predictiva: el recorte de vocabulario conserva todos los tokens ASCII imprimibles y de byte, de modo que palabras mal escritas o fuera de vocabulario se representan igualmente sin fallos de tokenización.
- Prototipado rápido de funciones de continuación de texto en local: el fichero único GGUF de 4,15 GB se carga con llama.cpp sin necesidad de infraestructura adicional.
- Evaluación comparativa de técnicas de recorte de vocabulario: el repositorio incluye métricas reproducibles (misma tokenización, misma sugerencia, caracteres ahorrados) que sirven como referencia para estudiar el compromiso entre tamaño y calidad.
- Generación de texto en inglés en entornos con restricciones de memoria: frente a la versión completa de 6,22 GB, la reducción a 4,15 GB facilita su despliegue en máquinas con 8 GB de RAM o menos.
- Docencia e investigación sobre cuantización: el uso de importance matrix en Q6_K y la comparación con la conversión sin recortar permiten analizar el impacto de la cuantización en modelos de ~5.000 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí proporciona mediciones propias del test de continuación de texto de TypeSeer:

| Idioma | Recortado para él | Misma tokenización | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| en-US | sí | 97,6 % | 71,9 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 13,3 % | 1,84 → 0,36 | 42,8 % → 14,5 % |

Mediciones de rendimiento en 120 pulsaciones: versión completa 4,5 s, 1,2 s de CPU, 539 MB de pico; versión recortada 4,2 s, 0,6 s de CPU, 417 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un GGUF Q6_K de 4,15 GB, requiere aproximadamente 4,5-5 GB de memoria para cargar el modelo completo, más el espacio para el contexto.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM efectiva; una RTX 3060 de 12 GB o superior permite cargar el modelo entero en GPU. En GPU de 8 GB puede caber con contexto reducido.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más, como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Funciona en CPU: sí, es el escenario declarado por el autor; el consumo medido es de 0,6 s de CPU por 120 pulsaciones en su prueba de continuación.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio, entre otros), siempre que soporten el formato y la versión de llama.cpp empleada.
- Latencia y throughput: no se han publicado cifras de tokens por segundo en la información disponible; solo las mediciones de la prueba de continuación descritas arriba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-en-US-GGUF (este) | ~5.000 M (checkpoint original); vocabulario recortado a 73.973 tokens | no disponible | Inglés estadounidense optimizado | Apache 2.0 + restricciones Gemma | GGUF Q6_K | Hugging Face |
| Animateus/gemma-4-E4B-GGUF | ~5.000 M; vocabulario completo de 262.144 tokens | no disponible | Multilingüe | Apache 2.0 + restricciones Gemma | GGUF (tamaño 6,22 GB) | Hugging Face |
| google/gemma-4-E4B (base original) | ~5.000 M | no disponible | Multilingüe; incluye audio y visión | Apache 2.0 + restricciones Gemma | safetensors | Hugging Face |

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente el rendimiento fuera del inglés estadounidense: en polaco, la primera palabra correcta cae del 42,8 % al 14,5 % y los caracteres ahorrados por posición bajan de 1,84 a 0,36.
- Es un checkpoint base sin ajuste por instrucciones: no debe usarse con formato de chat ni esperar que siga órdenes; hay que alimentarlo con texto sin formato para continuar.
- No incluye los codificadores de visión ni de audio del modelo original, por lo que no puede procesar imágenes ni sonido.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mecanismos de mitigación en esta conversión.
- La licencia Apache 2.0 no anula las restricciones de uso de Google para la familia Gemma (Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement), que siguen aplicando a estos pesos independientemente de quién los redistribuya.
- El repositorio no está afiliado, respaldado ni patrocinado por Google; "Gemma" es una marca de Google LLC.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 12 de diciembre de 2026, por lo que no cuenta con validación comunitaria.
- No se dispone de información sobre sesgos conocidos, longitud de contexto máxima ni comportamiento en producción más allá de las pruebas del autor.
- La tokenización renumera los identificadores y remapea los tokens especiales, lo que puede romper integraciones que asuman el vocabulario estándar de Gemma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-en-US-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Conversión GGUF sin recortar del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
