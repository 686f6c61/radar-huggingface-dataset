# Animateus/gemma-4-E4B-es-GGUF

## Resumen

`Animateus/gemma-4-E4B-es-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B`, publicada por el usuario Animateus y orientada especificamente a la generacion de sugerencias de texto en castellano sobre dispositivos. No se trata de un modelo entrenado desde cero ni de un ajuste fino: es el mismo modelo de Google con los pesos intactos, pero con el vocabulario recortado para eliminar los tokens que el castellano no utiliza, lo que reduce el tamano del fichero de 6,22 GB a 3,86 GB.

El modelo conserva 47.912 de los 262.144 tokens del vocabulario original. La seleccion se hizo manteniendo todo token que aparezca al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimible. Los ids de token se renumeran y los ids de tokens especiales se remapean, pero las capas y el resto de pesos quedan sin tocar.

Es relevante porque demuestra una via practica de reducir el coste en disco y memoria de un modelo de 4.666 millones de parametros sin reentrenar, a costa de degradar el rendimiento en idiomas distintos del castellano. Esta pensado para el motor de autocompletado TypeSeer y se distribuye en cuantizacion Q6_K con matriz de importancia, lista para `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base); no se detalla en la informacion disponible |
| Parametros totales | 4.666.212.906 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importancia ponderada); unico fichero publicado |
| Idiomas soportados | Castellano (optimizado); otros idiomas funcionan con peor rendimiento segun la model card |
| Licencia | Apache 2.0, con las restricciones de uso de Gemma aplicables |
| Formato de pesos | GGUF (`gemma-4-E4B-es.Q6_K.gguf`, 3,86 GB) |
| Vocabulario | 47.912 tokens (frente a 262.144 del original) |
| Encoders incluidos | Solo texto; audio y vision no incluidos |
| SHA-256 | `e176a1221868da46ea6418a5cc2b39607c124089ca0dd3d135e4273ec424c9b7` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `google/gemma-4-E4B`, de 4.666 millones de parametros. La model card no detalla la arquitectura interna (numero de capas, atencion, tipo de normalizacion) ni los datos de entrenamiento originales de Google, por lo que esos datos figuran como no disponibles. Lo que si se documenta es el proceso de conversion: los pesos se pasaron a bf16 con `convert_hf_to_gguf.py` de `llama.cpp` (build b11115), se recorto el vocabulario y se cuantizo a Q6_K usando la misma matriz de importancia que `Animateus/gemma-4-E4B-GGUF`.

La innovacion tecnica es el recorte de vocabulario. Se eliminaron las filas sobrantes de `token_embd` y `per_layer_token_embd`, junto con las entradas correspondientes del tokenizador y sus merges. Esto reduce el peso de las tablas de embedding, que en modelos con vocabularios grandes concentran una parte importante de los parametros. El resultado es un fichero un 38 % mas pequeno que la version completa. No hay RLHF, DPO ni ajuste de instrucciones: es un checkpoint base que debe alimentarse con texto en bruto para continuar, no con formato de chat.

## Capacidades

- Continuacion de texto en castellano: es el caso principal, con un 91,4 % de sugerencias identicas a las del modelo completo en la prueba de continuacion de TypeSeer.
- Generacion de texto general: al ser un checkpoint base, completa y continua cualquier entrada de texto, sin seguir instrucciones de chat.
- Manejo de otros idiomas con degradacion: el ingles mantiene solo un 9,6 % de tokenizacion identica y un 40,1 % de sugerencias iguales, con una perdida de 0,18 caracteres ahorrados por posicion.
- Capacidad de byte fallback: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes, de modo que el texto sigue siendo procesable aunque se prediga peor.
- No incluye tool calling, function calling, razonamiento multi-paso, vision ni audio: los encoders de vision y audio fueron descartados en la conversion.
- Sin modo de razonamiento explicito ni etiquetas think: es un modelo base sin capacidades de agente.

## Casos de uso

- Autocompletado en teclados moviles y escritorio: el modelo esta disenado para TypeSeer, que sugiere continuaciones mientras el usuario escribe. Su tamano de 3,86 GB y su consumo de 391 MB de pico en 120 pulsaciones lo hacen viable en entornos con recursos limitados.
- Prediccion de texto en procesadores de texto y editores: dado un fragmento en castellano, el modelo completa la frase con la siguiente palabra o secuencia, con una tasa de acierto de la primera palabra del 50,8 %.
- Generacion asistida en aplicaciones de mensajeria: sugerir respuestas cortas o completar frases en chats, donde la latencia baja (4,0 s para 120 pulsaciones en la prueba citada) es aceptable para sugerencias en segundo plano.
- Correccion y completado de formularios: continuar campos de texto libre a partir de lo ya escrito, aprovechando el vocabulario recortado para mantener el modelo ligero.
- Prototipado de modelos de lenguaje en castellano sobre CPU: al estar en GGUF y ejecutarse con `llama.cpp`, sirve para experimentar con generacion de texto sin GPU, con un consumo de CPU de 0,6 s en la prueba de referencia.
- Investigacion sobre reduccion de vocabulario: el propio repositorio documenta el metodo y las metricas, por lo que es util como caso de estudio reproducible para quienes quieran aplicar recortes de vocabulario a otros modelos.
- Generacion de texto en dispositivos con almacenamiento limitado: la reduccion de 6,22 GB a 3,86 GB permite desplegarlo donde la version completa no cabria.

## Benchmarks y rendimiento

La model card incluye mediciones propias de TypeSeer comparando la version recortada con `Animateus/gemma-4-E4B-GGUF` completo. No son benchmarks estandar (MMLU, HumanEval, GSM8K), sino pruebas de continuacion de texto.

| Metrica | Castellano (recortado para es) | Ingles (no recortado para en) |
|---|---|---|
| Tokens identicos | 100,0 % | 9,6 % |
| Sugerencia identica | 91,4 % | 40,1 % |
| Caracteres ahorrados por posicion (completo → recortado) | 2,13 → 2,13 | 2,36 → 2,18 |
| Primera palabra correcta (completo → recortado) | 51,3 % → 50,8 % | 56,6 % → 52,9 % |

Rendimiento en la prueba de 120 pulsaciones:

| Version | Tiempo total | Tiempo de CPU | Pico de memoria |
|---|---|---|---|
| Completa | 3,2 s | 1,0 s | 535 MB |
| Recortada | 4,0 s | 0,6 s | 391 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q6_K ocupa 3,86 GB, por lo que se necesita al menos esa cantidad de memoria (RAM o VRAM) mas el espacio de trabajo del contexto.
- GPU recomendadas: no especificadas en la model card; por tamano, cabe en GPUs consumer con 8 GB o mas de VRAM, como una RTX 3060 Ti o superiores.
- Cabe en GPU consumer: si, dado el tamano de 3,86 GB del fichero.
- Opciones de despliegue: `llama.cpp` (probado con `llama-cli` y `llama-cli -hf`); compatible con el ecosistema GGUF, por lo que tambien puede usarse con herramientas que consuman este formato.
- Latencia y throughput: en la prueba de TypeSeer, 4,0 s para 120 pulsaciones con 0,6 s de CPU y 391 MB de pico. No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-4-E4B-es-GGUF` (este) | 4.666 M | no disponible | 47.912 | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 3,86 GB |
| `Animateus/gemma-4-E4B-GGUF` | 4.666 M | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | GGUF, 6,22 GB |
| `google/gemma-4-E4B` (original) | 4.666 M | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | safetensors, incluye vision y audio |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion disponible no incluye datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos: al derivar del checkpoint base de Google sin ajuste adicional, hereda los sesgos de los datos de entrenamiento originales, que no se documentan en la informacion disponible.
- Riesgo de alucinacion: es un modelo base de 4.666 M de parametros; puede generar continuaciones plausibles pero incorrectas, especialmente fuera del castellano.
- Limitacion de idioma: el recorte de vocabulario degrada notablemente el rendimiento en otros idiomas. En ingles, solo el 40,1 % de las sugerencias coinciden con las del modelo completo y la primera palabra correcta cae del 56,6 % al 52,9 %.
- No es un modelo de instrucciones: no debe usarse con formato de chat ni esperar que siga ordenes; esta pensado para continuar texto.
- Sin vision ni audio: los encoders correspondientes fueron eliminados en la conversion.
- Restricciones de licencia: aunque el repositorio se distribuye bajo Apache 2.0, Google aplica las Gemma Terms of Use, la Gemma Prohibited Use Policy y la Gemma Intended Use Statement, que no quedan anuladas por la etiqueta Apache y siguen aplicando a estos pesos.
- No es una release oficial de Google: "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni patrocinado por Google.
- Caveat de produccion: el recorte de vocabulario renumera los ids de token, por lo que cualquier integracion debe usar el tokenizador incluido en este repositorio y no el del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-es-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version completa en GGUF: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
