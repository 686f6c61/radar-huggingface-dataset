# Animateus/gemma-4-E4B-it-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-it-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus. No es una release oficial de Google: se trata de una conversion a formato llama.cpp con el vocabulario recortado especificamente para italiano e ingles americano, pensada para las sugerencias de texto en dispositivo de la aplicacion TypeSeer. El checkpoint original tiene 262.144 tokens de vocabulario; este fichero conserva 87.705, lo que reduce el peso de 6,22 GB a 4,30 GB.

El modelo base cuenta con 5.195.937.322 parametros reales segun los safetensors del repositorio, y esta distribuido bajo licencia Apache 2.0, aunque con las restricciones de uso adicionales que Google impone a la familia Gemma. La cuantizacion es Q6_K con matriz de importancia (imatrix), generada con `convert_hf_to_gguf.py` de llama.cpp (build b11115) y posteriormente recortada y cuantizada.

Es relevante para desarrolladores que necesiten un modelo pequeno de continuacion de texto en local, con huella de memoria reducida y buen rendimiento en CPU, pero no para tareas generales de instruccion: es un checkpoint base y el recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del italiano y el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), checkpoint base; no disponible el detalle de atencion ni capas |
| Parametros totales | 5.195.937.322 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (unico fichero publicado) |
| Idiomas soportados | Italiano e ingles americano (vocabulario recortado); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto de Gemma aplicables |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B`, un transformer de la familia Gemma 4 de Google. La informacion disponible no detalla el numero de capas, la configuracion de atencion ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El checkpoint es base, no instruction-tuned, por lo que no incorpora alineamiento conversacional.

La innovacion principal de esta publicacion no esta en el entrenamiento sino en la compresion del vocabulario: de los 262.144 tokens originales se conservan 87.705. Se mantienen todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimibles. Se eliminan las filas correspondientes de `token_embd` y `per_layer_token_embd`, junto con las entradas del tokenizer y las merges; los ids se renumeran y los ids de tokens especiales se remapean. El resto de pesos y capas queda intacto. Los codificadores de audio y vision no estan incluidos en el GGUF.

## Capacidades

- Generacion y continuacion de texto sin formato de chat (checkpoint base).
- Sugerencia de texto en dispositivo: continuacion de lineas a partir de texto crudo, con temperatura 0 en las pruebas del autor.
- Prediccion de siguiente palabra y ahorro de caracteres en tareas de autocompletado (metricas del autor: 2,10 caracteres ahorrados por posicion en italiano, 2,38 en ingles).
- Soporte de tool calling: no disponible (checkpoint base, sin instruction tuning).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al italiano e ingles americano por el recorte de vocabulario; otros idiomas se codifican con tokens mas cortos o bytes y la prediccion empeora.
- Vision y audio: no incluidos en este GGUF.
- Modo thinking: no disponible.

## Casos de uso

- Autocompletado en aplicaciones de escritorio y moviles: el modelo esta disenado para continuar texto crudo con baja latencia (3,1 s para 120 pulsaciones, 0,7 s de CPU y 423 MB de pico en las pruebas del autor), lo que encaja en un motor de sugerencias en dispositivo.
- Teclados predictivos para italiano e ingles: el vocabulario recortado mantiene el 100 % de tokens identicos en italiano y el 97,6 % en ingles, con sugerencias identicas en el 94 % y el 72 % de los casos respectivamente.
- Procesamiento de texto en CPU sin GPU: el fichero Q6_K de 4,30 GB puede ejecutarse con llama.cpp en equipos sin acelerador dedicado, con un consumo de memoria contenido.
- Prototipado de continuacion de texto en local: util para experimentar con la familia Gemma 4 sin descargar el checkpoint completo de 6,22 GB.
- Filtrado y normalizacion de texto en pipelines ligeros: al ser un modelo base, puede usarse para tareas de continuacion y scoring de texto en ingles e italiano.
- Educacion e investigacion sobre compresion de vocabulario: sirve como caso de estudio de recorte de embeddings y su impacto medible en calidad por idioma.
- No es adecuado para atencion al cliente, agentes o generacion de codigo en produccion: al ser un checkpoint base sin instruction tuning, no sigue instrucciones ni soporta tool calling.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a `Animateus/gemma-4-E4B-GGUF` (version completa) en su test de continuacion de texto (longitud media, temperatura 0). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| Italiano | si | 100,0 % | 94,0 % | 2,10 → 2,10 | 50,3 % → 50,7 % |
| Ingles | si | 97,6 % | 72,0 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| Polaco | no | 0,0 % | 14,4 % | 1,84 → 0,45 | 42,8 % → 16,4 % |

Rendimiento medido con 120 pulsaciones: version completa 3,8 s, 1,1 s de CPU, 536 MB de pico; version recortada 3,1 s, 0,7 s de CPU, 423 MB de pico.

## Requisitos de hardware

- VRAM estimada: el fichero Q6_K ocupa 4,30 GB; en inferencia con llama.cpp se necesita espacio adicional para el contexto y el estado de atencion, por lo que conviene reservar entre 5 y 6 GB de memoria total.
- GPU recomendadas: no disponibles de forma especifica; el modelo esta pensado para ejecucion en CPU. Cualquier GPU con al menos 6 GB de VRAM puede alojar los pesos, pero el autor no publica pruebas en GPU.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo, RTX 3060 de 12 GB o superiores), aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`, build b11115); Ollama y otras herramientas compatibles con GGUF deberian funcionar, aunque no estan verificadas en la informacion disponible.
- Latencia y throughput: 3,1 s para 120 pulsaciones con 0,7 s de CPU y 423 MB de pico en las pruebas del autor; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-it-en-GGUF (este) | 5.195.937.322 | no disponible | GGUF Q6_K | Apache 2.0 + restricciones Gemma | Vocabulario recortado a 87.705 tokens; 4,30 GB |
| Animateus/gemma-4-E4B-GGUF | 5.195.937.322 | no disponible | GGUF | Apache 2.0 + restricciones Gemma | Vocabulario completo de 262.144 tokens; 6,22 GB |
| google/gemma-4-E4B | 5.195.937.322 | no disponible | safetensors | Apache 2.0 + restricciones Gemma | Checkpoint base original de Google |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no sigue instrucciones ni formato de chat; hay que alimentarlo con texto crudo para continuar.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas no previstos: en polaco la primera palabra correcta cae del 42,8 % al 16,4 % y los caracteres ahorrados de 1,84 a 0,45.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo base, la continuacion de texto puede generar contenido incorrecto sin senalizacion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- La licencia Apache 2.0 no elimina las restricciones de uso de Gemma: siguen aplicandose los Terminos de uso, la Politica de uso prohibido y la Declaracion de uso previsto de Google, independientemente de quien redistribuya los pesos.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no esta afiliado ni patrocinado por Google.
- Los codificadores de vision y audio no estan incluidos, por lo que el modelo es solo de texto.
- Los ids de tokens estan renumerados y los ids especiales remapeados: cualquier herramienta que espere el vocabulario original de Gemma 4 fallara o producira resultados incorrectos.
- No hay datos publicados de contexto maximo, por lo que no se puede garantizar el comportamiento en ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-it-en-GGUF
- Version completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
