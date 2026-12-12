# Animateus/gemma-3-1b-pt-en-GB-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-en-GB-GGUF` es una cuantizacion en GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus (no es una release oficial de Google). La particularidad del artefacto es que el vocabulario del modelo se ha recortado de 262.144 tokens a 77.304, conservando unicamente los tokens relevantes para ingles britanico (en-GB) y eliminando el resto de filas de la matriz de embeddings y sus entradas correspondientes en el tokenizer. El objetivo declarado es reducir el tamano del fichero y el coste de inferencia en el dispositivo para el motor de sugerencias de texto TypeSeer.

El modelo no es un modelo nuevo: mantiene intactas las capas y los pesos de `gemma-3-1b-pt`, y solo se ha modificado la tabla de embeddings y el vocabulario. Se distribuye como un unico fichero Q6_K de 0,78 GB (frente a 1,01 GB de la version sin recortar), lo que lo hace adecuado para inferencia en CPU con llama.cpp y para escenarios de autocompletado de baja latencia.

Es relevante ahora porque demuestra una tecnica practica de compresion de vocabulario orientada a un idioma concreto, con mediciones de impacto en calidad y en rendimiento. A cambio, el modelo degrada de forma severa su rendimiento en otros idiomas, por lo que su uso queda restringido a texto en ingles britanico. Al ser un checkpoint base (no instruction-tuned), no esta pensado para seguir instrucciones en formato chat, sino para continuar texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), checkpoint base |
| Parametros totales | 786.950.272 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico fichero publicado |
| Idiomas soportados | Ingles britanico (optimizado); otros idiomas funcionan pero con calidad muy degradada |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 0,78 GB |
| Vocabulario | 77.304 tokens (recortado desde 262.144) |
| Modelo base | google/gemma-3-1b-pt |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 1B en su variante base, un transformer decoder-only de aproximadamente 787 millones de parametros. Este repositorio no reentrena ni afina el modelo: parte del checkpoint `google/gemma-3-1b-pt`, lo convierte a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorta el vocabulario y cuantiza el resultado a Q6_K usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`. Por tanto, los datos de entrenamiento originales, el numero de tokens vistos y cualquier fase de RLHF o DPO son los del modelo de Google, no se detallan en esta ficha.

La innovacion tecnica del artefacto es el recorte de vocabulario. Se conservan todos los tokens que aparecen al menos 3 veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens que el tokenizer necesita para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan el resto de filas de `token_embd` y las entradas y merges correspondientes del tokenizer, con renumeracion de ids y remapeo de los ids de tokens especiales. El recorte se realizo con scripts propios de TypeSeer. El resto de capas y pesos no se modifica.

## Capacidades

- Generacion y continuacion de texto en ingles britanico (modelo base, sin ajuste a instrucciones).
- Prediccion de siguiente token optimizada para autocompletado y sugerencias de escritura en en-GB.
- Manejo de texto en otros idiomas de forma degradada: las palabras fuera del vocabulario se representan con tokens mas cortos o bytes, con peor prediccion.
- No dispone de modo chat ni de plantilla de instrucciones; debe usarse con texto plano como prompt.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.
- Capacidades multilingues: tecnicamente el tokenizer puede codificar otros idiomas, pero las mediciones del autor muestran una caida fuerte de calidad fuera del ingles britanico.

## Casos de uso

- Autocompletado y sugerencias de texto en aplicaciones de escritura en ingles britanico: es el caso para el que se diseno el modelo (TypeSeer), con inferencia local en CPU y baja latencia (1,0 s para 120 pulsaciones, 0,3 s de CPU y 252 MB de pico segun el autor).
- Correctores ortograficos y de estilo en-GB: el vocabulario recortado prioriza las formas britanicas, lo que reduce el coste de decodificacion en este dominio.
- Asistentes de escritura embebidos en dispositivos con recursos limitados: el fichero de 0,78 GB y el bajo consumo de memoria permiten desplegarlo en portatiles y equipos de sobremesa sin GPU dedicada mediante llama.cpp.
- Generacion de texto de relleno o continuacion en pipelines de pruebas: al ser un modelo base pequeno, sirve para validar infraestructura de inferencia GGUF sin coste elevado.
- Prototipado de aplicaciones de NLP en ingles britanico: permite experimentar con un modelo de ~787 M de parametros en local antes de escalar a variantes mayores.
- Filtrado y clasificacion ligera de texto en-GB: la continuacion de texto puede emplearse para puntuar o completar fragmentos en tareas auxiliares de preprocesado, siempre que el dominio sea ingles britanico.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a `Animateus/gemma-3-1b-pt-GGUF` (version sin recortar), no benchmarks academicos estandar. Se reproducen a continuacion tal cual se documentan.

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| en-GB | si | 100,0 % | 76,5 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| pl | no | 0,0 % | 10,2 % | 1,27 → 0,20 | 35,9 % → 9,0 % |

Rendimiento de inferencia medido por el autor (120 pulsaciones): version completa 1,3 s, 0,6 s de CPU, 334 MB de pico; version recortada 1,0 s, 0,3 s de CPU, 252 MB de pico.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero Q6_K ocupa 0,78 GB y el pico de memoria medido por el autor en CPU es de 252 MB para 120 pulsaciones.
- GPU recomendadas: no aplica para el caso de uso objetivo; puede ejecutarse en cualquier GPU compatible con llama.cpp si se desea, aunque el modelo esta pensado para CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~1 GB de memoria libre, aunque el diseno apunta a inferencia en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extension cualquier runtime compatible con GGUF (Ollama, entre otros). El autor documenta el uso con `llama-cli -hf Animateus/gemma-3-1b-pt-en-GB-GGUF:Q6_K`.
- Latencia y throughput: 1,0 s y 0,3 s de CPU para 120 pulsaciones en el test del autor; no se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-en-GB-GGUF | 786.950.272 | no disponible | 77.304 | Gemma | GGUF Q6_K | Recortado para en-GB |
| Animateus/gemma-3-1b-pt-GGUF | 786.950.272 | no disponible | 262.144 | Gemma | GGUF | Version sin recortar, 1,01 GB |
| google/gemma-3-1b-pt | 786.950.272 | no disponible | 262.144 | Gemma | safetensors | Checkpoint base original de Google |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste a instrucciones: no debe usarse con formato chat ni esperando respuestas a ordenes; solo continuacion de texto.
- Rendimiento muy degradado fuera del ingles britanico: en polaco la primera palabra correcta cae del 35,9 % al 9,0 % y los caracteres ahorrados de 1,27 a 0,20.
- Riesgo de alucinacion y de continuaciones incoherentes propio de un modelo base pequeno de ~787 M de parametros.
- Sesgos: no se documentan sesgos especificos, pero hereda los del checkpoint original de Google y de los datos web usados para el recorte de vocabulario.
- Restricciones de licencia: sujeto a los Gemma Terms of Use, incluida la seccion 3.2 y la Gemma Prohibited Use Policy; es obligatorio cumplirlas para uso comercial y de cualquier tipo.
- No es una release oficial de Google; "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni patrocinado por Google.
- El recorte del vocabulario renumerar los ids de tokens y remapea los especiales, lo que puede romper herramientas que asuman el vocabulario original.
- No se documenta la longitud de contexto soportada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-en-GB-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version sin recortar: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
