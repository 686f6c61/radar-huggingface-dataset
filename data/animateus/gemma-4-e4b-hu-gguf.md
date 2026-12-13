# Animateus/gemma-4-E4B-hu-GGUF

## Resumen

Animateus/gemma-4-E4B-hu-GGUF es una cuantizacion GGUF Q6_K del checkpoint base google/gemma-4-E4B de Google, adaptada especificamente para el idioma hungaro mediante una reduccion drastica del vocabulario. El modelo original cuenta con 262.144 tokens en su vocabulario; esta version conserva unicamente 39.106, los necesarios para cubrir el hungaro con calidad, lo que reduce el tamano del archivo de 6,22 GB a 3,77 GB. El resultado son 4.548.987.434 parametros totales segun los safetensors del modelo base.

El modelo esta pensado para el motor de sugerencias de texto en dispositivo de TypeSeer, un caso de uso de autocompletado de baja latencia y consumo de memoria contenido. No se trata de una publicacion oficial de Google y no esta afinado por instrucciones: es un checkpoint base que debe usarse con texto sin formato para continuacion, no con plantillas de chat.

La relevancia de esta ficha radica en que ilustra una tecnica poco habitual: el recorte de vocabulario guiado por frecuencia en corpus reales (FineWeb y FineWeb-2) para reducir el peso de las tablas de embeddings, que en modelos con vocabularios enormes concentran una parte importante de los parametros. La licencia es Apache 2.0, aunque persisten las restricciones de uso de la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base); no se detalla la variante interna en la informacion disponible |
| Parametros totales | 4.548.987.434 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix) |
| Idiomas soportados | Hungaro (optimizado); otros idiomas funcionan con degradacion notable |
| Licencia | Apache 2.0, con Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto de Gemma aplicables |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B es un transformer de la familia Gemma 4 de Google con 4.548.987.434 parametros totales. Esta version no ha sido reentrenada: se convirtio el checkpoint original a bf16 con convert_hf_to_gguf.py (build b11115 de llama.cpp), se recorto el vocabulario y se cuantizo a Q6_K usando la misma importance matrix que Animateus/gemma-4-E4B-GGUF. Las capas y los pesos restantes son identicos al original.

La innovacion tecnica principal es el recorte de vocabulario. Se conservaron todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens que el tokenizador necesita para construirlos y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas correspondientes de token_embd y per_layer_token_embd, junto con las entradas del tokenizador y sus merges. Los identificadores de token se renumeraron y los identificadores de tokens especiales se remapearon. Los codificadores de audio y vision no estan incluidos en este archivo. No se dispone de informacion sobre el dataset de preentrenamiento original, el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto por continuacion: al ser un checkpoint base, funciona mejor con texto sin formato que con instrucciones conversacionales.
- Autocompletado y sugerencia de texto en dispositivo: caso de uso declarado por el autor (TypeSeer).
- Procesamiento de hungaro con vocabulario optimizado: mantiene el 100% de los tokens identicos respecto al modelo completo en pruebas en hungaro.
- Manejo de otros idiomas mediante tokens mas cortos o bytes: el texto en ingles sigue funcionando, pero con peor prediccion (9,6% de tokens identicos y 45,9% de sugerencias identicas respecto al modelo completo).
- Sin soporte de vision ni audio en este archivo: los codificadores correspondientes fueron excluidos.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; al ser un checkpoint base, no se espera un comportamiento de instrucciones fiable.
- Capacidades multilingues: limitadas en la practica al hungaro optimizado y, con degradacion, a otros idiomas.

## Casos de uso

- Autocompletado en dispositivo para hungaro: el modelo esta disenado para sugerir continuaciones de texto en teclados y editores, con un consumo medido de 391 MB de pico de memoria y 0,5 s de CPU en una prueba de 120 pulsaciones. Es adecuado por su tamano reducido y su vocabulario optimizado.
- Integracion en aplicaciones de escritorio o moviles con llama.cpp: el formato GGUF y el peso de 3,77 GB permiten desplegar el modelo en entornos locales sin infraestructura de servidor.
- Generacion de texto en hungaro de forma local: util para borradores, resumenes o continuacion de parrafos cuando se dispone de hardware modesto.
- Prototipado de pipelines de NLP en hungaro: sirve como base para experimentar con tecnicas de recorte de vocabulario y cuantizacion antes de pasar a modelos mayores.
- Investigacion sobre eficiencia de embeddings: el modelo es un caso de estudio reproducible de como el recorte de vocabulario afecta al tamano del archivo y a la calidad por idioma.
- Educacion y demostraciones de llama.cpp: su instalacion sencilla mediante brew y llama-cli lo hace util para talleres y pruebas de concepto.
- Filtrado o clasificacion de texto hungaro en local: con ajuste fino adicional, podria adaptarse a tareas de etiquetado, aunque la informacion disponible no documenta dicho ajuste.

## Benchmarks y rendimiento

La model card incluye mediciones comparativas frente a Animateus/gemma-4-E4B-GGUF (modelo completo), no benchmarks academicos estandar. Se presentan a continuacion:

| Idioma | Ajustado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| hu | si | 100,0% | 86,4% | 1,44 → 1,48 | 35,9% → 36,9% |
| en | no | 9,6% | 45,9% | 2,36 → 2,18 | 56,6% → 52,8% |

Mediciones de rendimiento en una prueba de 120 pulsaciones:

| Metrica | Modelo completo | Modelo recortado |
|---|---|---|
| Tiempo total | 3,6 s | 3,2 s |
| Tiempo de CPU | 1,0 s | 0,5 s |
| Pico de memoria | 535 MB | 391 MB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 3,77 GB; se necesita al menos esa cantidad de memoria, mas overhead del runtime. En la prueba del autor el pico fue de 391 MB, lo que sugiere que la medicion se realizo con carga parcial o en un contexto muy reducido.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabe en GPUs consumer con 8 GB o mas de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF, teoricamente Ollama y otros runtimes basados en llama.cpp. vLLM y TGI no estan documentados para este archivo.
- Latencia y throughput estimados: en la prueba de 120 pulsaciones, 3,2 s totales con 0,5 s de CPU y 391 MB de pico de memoria. No se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-hu-GGUF | 4.548.987.434 | no disponible | 39.106 tokens | Apache 2.0 + restricciones Gemma | GGUF Q6_K |
| Animateus/gemma-4-E4B-GGUF | 4.548.987.434 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | GGUF |
| google/gemma-4-E4B | 4.548.987.434 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | safetensors |

La diferencia principal entre las tres versiones es el vocabulario y el formato. El rendimiento en hungaro del modelo recortado es practicamente identico al completo (86,4% de sugerencias identicas), mientras que en ingles cae de forma notable. No se dispone de datos de benchmarks academicos para comparar con modelos de otros desarrolladores.

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento en idiomas distintos del hungaro: en ingles solo el 9,6% de los tokens coinciden con el modelo completo y el 45,9% de las sugerencias son identicas.
- Es un checkpoint base, no afinado por instrucciones: no debe usarse con plantillas de chat ni esperar respuestas a instrucciones directas.
- No incluye codificadores de vision ni audio, por lo que no puede procesar imagenes ni audio.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de veracidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de texto web (FineWeb y FineWeb-2) para el recorte, puede heredar sesgos de esos corpus.
- Restricciones de licencia: aunque la licencia es Apache 2.0, siguen aplicandose los Terminos de uso de Gemma, la Politica de uso prohibido y la Declaracion de uso previsto de Google, que no quedan anulados por la etiqueta Apache.
- El modelo no esta afiliado, respaldado ni patrocinado por Google; "Gemma" es una marca de Google LLC.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de su calidad.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de despliegues con textos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-hu-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version GGUF completa: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
