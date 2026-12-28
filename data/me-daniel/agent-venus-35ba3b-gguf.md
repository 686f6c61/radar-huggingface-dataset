# Me-Daniel/Agent-Venus-35BA3B-GGUF

## Resumen

Agent-Venus 35B-A3B GGUF es una cuantización del modelo Agent-Venus 35B-A3B de inclusionAI, publicada por el usuario Me-Daniel en Hugging Face. Se trata de una compilación en formato GGUF (librería llama.cpp) pensada para ejecutar un modelo MoE de 35B de parámetros totales en equipos con recursos limitados: tarjetas gráficas de 12 a 16 GB y Macs de 24 GB. Según el autor, el fichero coloca 13,8 GB de pesos en la GPU y lee una tabla de búsqueda de 11,5 GB desde el SSD mediante memory mapping.

El modelo base está orientado a tareas de agente: llamadas a herramientas (tool calling), manejo de ficheros, uso en navegador y aplicaciones de escritorio. Admite entrada de imagen y texto (pipeline `image-text-to-text`) y responde en texto, con soporte de dos idiomas: inglés y chino. La cuantización busca conservar el comportamiento del modelo original (114 GB de pesos) con un 26 % menos de deriva KL que la cuantización Q2_K de bartowski al mismo tamaño de GPU.

Su relevancia ahora radica en que habilita un modelo MoE de 35B para flujos de agentes en hardware de consumo, aunque con compromisos medibles: pérdida en el cumplimiento de reglas de formato estrictas, consumo de memoria de disco significativo y una longitud de contexto recomendada de 32K tokens (16K en configuraciones ajustadas). El modelo base usa arquitectura MoE con 35B totales y 3B activos, y la cuantización conserva esa estructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), transformer, según los metadatos de la cuantización y el modelo base Agent-Venus 35B-A3B (detalle de capas no disponible) |
| Parametros totales | 56.376.690.560 según metadatos del Hub; el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo base); detalle exacto no disponible |
| Longitud de contexto | 32.768 tokens recomendado (`-c 32768`); 16.384 (`-c 16384`) en configuraciones ajustadas como Mac de 24 GB con imágenes |
| Tipos de cuantizacion | GGUF con imatrix; cuantización principal IQ3_XXS citada en el comando de ejemplo; cuantizaciones Q2_K, Q8_0 de caché KV (`-ctk q8_0 -ctv q8_0`) mencionadas en las pruebas |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), repo de 27,2 GB |

## Arquitectura y entrenamiento

La información disponible corresponde a la cuantización, no a un informe de entrenamiento detallado. El modelo base es Agent-Venus 35B-A3B, de inclusionAI, con arquitectura MoE (35B totales, 3B activos según la nomenclatura). Los metadatos del Hub indican 56.376.690.560 parámetros totales en los pesos completos, aunque la denominación del modelo apunta a 35B.

La cuantización emplea imatrix (matriz de importancia) y un esquema de ejecución que combina pesos en GPU (13,8 GB) con una tabla de búsqueda de 11,5 GB leída desde SSD mediante memory mapping. El autor señala que la arquitectura tiene 40 capas de entrada a salida, con cada cuarta capa marcada (gold) y una tabla de búsqueda que alimenta la segunda capa. No se dispone de datos sobre tokens de entrenamiento, composición del dataset, RLHF o DPO del modelo base. Tampoco hay información sobre técnicas de decodificación especulativa u optimizaciones de atención. El modelo incorpora modo de razonamiento ("thinking") activado por defecto con nivel de esfuerzo `xhigh`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento activado por defecto (nivel `xhigh`), con etiquetas think internas.
- Llamadas a herramientas y function calling: BFCL evaluado con 300 tareas, 83,7 % de éxito en la cuantización frente al 81,7 % del original.
- Resolución de matemáticas de nivel escolar: GSM8K con 200 tareas, 97,0 % tanto en la cuantización como en el original.
- Seguimiento de instrucciones exactas: IFEval con 341 tareas, 75,7 % en ambos.
- Comprensión de imágenes (pipeline `image-text-to-text`): carga el lector de imágenes salvo que se use `--no-mmproj`; requiere unos 1,1 GiB adicionales de memoria.
- Trabajo de agente en entornos de ficheros, navegador y aplicaciones de escritorio según la descripción del modelo base.
- Compatible con endpoints HTTP de llama-server (puerto 9931 en el ejemplo) y con el protocolo de modelos conversacionales de llama.cpp.

## Casos de uso

- Asistente de herramientas en local para desarrolladores: el modelo gestiona llamadas a funciones y responde en inglés o chino; con ventana de 32K tokens y modo thinking puede encadenar consultas a APIs externas sin salir del equipo.
- Ejecución de agentes de escritorio con presupuesto de VRAM de 16 GB: su esquema de pesos en GPU más tabla en SSD permite desplegar un MoE de 35B en estaciones de trabajo o portátiles con GPU de consumo.
- Procesamiento de documentos con imágenes en Mac de 24 GB o GPU de 24 GB: la variante multimodal permite analizar capturas de pantalla o diagramas cuando se omite `--no-mmproj`, usando contexto reducido (`-c 16384`) y `--cache-ram 1024`.
- Evaluación de modelos agente en entornos offline: al ejecutarse con llama.cpp y pesos GGUF no requiere conexión externa ni servicios de terceros, lo que facilita pruebas reproducibles de tool calling.
- Resolución automatizada de problemas matemáticos escolares: el rendimiento en GSM8K (97 %) lo hace adecuado para tutoría o validación de ejercicios, siempre con revisión humana por riesgo de alucinación.
- Prototipado multilingüe inglés-chino de asistentes conversacionales: cubre los dos idiomas declarados, útil para productos bilingües sin necesidad de infraestructura en la nube.
- Generación de texto en pipelines de desarrollo con llamadas a herramientas: integrable como servidor local de llama.cpp con `llama-server` para pruebas de integración de agentes.

## Benchmarks y rendimiento

| Tarea (modo thinking activado) | Esta cuantización | Modelo original |
|---|---:|---:|
| Tool calls (BFCL, 300 tareas) | 83,7 % | 81,7 % |
| Matemáticas (GSM8K, 200 tareas) | 97,0 % | 97,0 % |
| Instrucciones exactas (IFEval, 341 tareas) | 75,7 % | 75,7 % |

| Texto fresco (deriva KL) | Esta cuantización | Q2_K de bartowski | Diferencia |
|---|---:|---:|---:|
| Documentos (Wikipedia, código, chino, libros) | 0,258 | 0,347 | 26 % menor (IC 95 %: 23-28) |
| Respuestas propias a 60 prompts | 0,278 | 0,382 | 28 % menor (IC 95 %: 27-30) |

El autor indica que la cuantización coincide con el token más probable del original el 81 % de las veces en documentos y el 83 % en respuestas, y fue más cercana en los 68 fragmentos evaluados. En 200 tareas que sirvieron para seleccionar el fichero, la cuantización resolvió un 75,5 % frente a un 80,5 % del original. En las 341 tareas de instrucciones sin uso en la selección, la Q2_K de bartowski también alcanzó 75,7 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: unos 10,8 GiB en GPU de 12 GB (calculado), 14,5 GiB en GPU de 16 GB (medido con CUDA) y 15,6 GiB en GPU de 24 GB con imágenes (medido con CUDA), para una conversación con contexto de 32K (16K en la última fila). El solapamiento aproximado de pesos en GPU es de 13,8 GB con tabla de 11,5 GB en SSD.
- Mac: 14,2 GiB de aproximadamente 16 GiB según la estimación de llama.cpp en Mac de 24 GB; 14,5 GiB para imágenes con contexto corto, medido en un Mac de 48 GB.
- GPU recomendadas: el autor apunta a tarjetas de 12 GB (ajustadas, lentas), 16 GB (ajustadas) y 24 GB para uso con imágenes. No se especifican modelos concretos como A100, H100 o RTX 4090.
- En Mac de 24 GB es viable el texto con herramientas; para imágenes se recomienda `-c 16384 --cache-ram 1024`. En Mac de 32 GB o más y GPU de 24 GB se recomienda la descarga de 27,2 GB con imágenes.
- Opciones de despliegue: llama.cpp (b12973 o posterior, probado con b13186) con `llama-server`; no se mencionan vLLM, Ollama ni TGI.
- Rendimiento: aproximadamente 55 tokens por segundo en MacBook Pro M5 Pro de 48 GB; lectura de prompts a unos 900 tokens por segundo. Con una GPU de 12 GB, unos 4 GB del modelo pasan a memoria normal y la velocidad de escritura puede caer a una octava parte (medido con un modelo de la misma arquitectura).
- Ajustes: no añadir `-ngl` para que llama.cpp coloque automáticamente parte del modelo en memoria normal; mantener memory mapping activado para no cargar la tabla de 11,5 GB completa en RAM; `--no-mmproj` evita el lector de imágenes (unos 1,1 GiB); `-ctk q8_0 -ctv q8_0` ahorra unos 0,4 GB a 32K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Formato |
|---|---|---:|---|---|---|
| Agent-Venus 35B-A3B GGUF (esta ficha) | 56,4B totales según Hub; base 35B-A3B | 32K recomendado | BFCL 83,7 %, GSM8K 97,0 %, IFEval 75,7 % | Apache 2.0 | GGUF |
| Agent-Venus 35B-A3B original (inclusionAI) | 56,4B totales según Hub; base 35B-A3B | No disponible | BFCL 81,7 %, GSM8K 97,0 %, IFEval 75,7 % | Apache 2.0 | Pesos originales (114 GB) |
| Agent-Venus-35BA3B-Q2_K.gguf (bartowski) | 35B-A3B | No disponible | Deriva KL 0,347 en documentos; IFEval 75,7 % | Apache 2.0 | GGUF Q2_K |
| Qwen4 35B-A3B | 35B-A3B | No disponible | No disponible; citado como arquitectura equivalente en pruebas de memoria y velocidad | No disponible | No disponible |

## Limitaciones y advertencias

- Reglas de formato estrictas: es donde más pierde frente al original. En reglas de puntuación como "sin comas" cumplió 36 de 66 casos frente a 49 del original; conviene validar la salida si el programa depende de dichas reglas.
- Razonamiento excesivo: 65 de las 541 tareas de instrucciones alcanzaron el límite de 8.192 tokens, frente a 52 del original.
- Evaluación limitada: las herramientas se probaron de una en una, no en ejecuciones de agente largas; las imágenes se comprobaron con una sola imagen.
- Idiomas: solo inglés y chino; no hay soporte declarado de castellano.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño; no hay datos publicados de tasas de alucinación.
- Memoria y disco: requiere 11,5 GB de tabla en SSD con memory mapping activado; desactivar `--no-mmap` obliga a cargar la tabla en memoria. Con 12 GB de VRAM, unos 4 GB pasan a memoria normal con caída de velocidad de hasta 8 veces.
- Advertencias del autor: no ha probado un Mac de 24 GB ni una tarjeta de 12 GB; las cifras de 10,8 GiB y 0,4 GB de ahorro de caché son calculadas, no medidas.
- Licencia Apache 2.0 permite uso comercial del fichero, pero debe cumplirse la licencia del modelo base; los sesgos conocidos no están documentados en la información proporcionada.
- Compatibilidad de versión: requiere llama.cpp b12973 o posterior (probado con b13186).

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Me-Daniel/Agent-Venus-35BA3B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- llama.cpp releases: https://github.com/ggml-org/llama.cpp/releases
