# Animateus/gemma-3-1b-pt-ru-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-ru-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt`, publicada por el usuario Animateus y optimizada para el motor llama.cpp. No es un modelo entrenado desde cero ni un ajuste fino: se trata de una cuantización Q6_K con una modificación estructural relevante, la poda del vocabulario original de 262.144 tokens hasta 35.869, conservando únicamente los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) y los tokens de control, byte y ASCII imprimibles. El resultado es un fichero de 0,73 GB frente a los 1,01 GB de la versión completa del mismo autor.

El objetivo declarado es el uso en el motor de sugerencias de texto en dispositivo de TypeSeer, con foco en ruso. La poda del vocabulario reduce el uso de CPU y de memoria en inferencia local, a costa de degradar notablemente el rendimiento en otros idiomas. El modelo conserva la arquitectura, las capas y los pesos del checkpoint original de Google; solo cambian las filas de `token_embd` correspondientes a los tokens eliminados y los identificadores del tokenizador, que se renumeran y se remapean.

Es relevante ahora porque demuestra una técnica práctica de compresión orientada a un idioma concreto para despliegue en dispositivo, con métricas publicadas de acierto de sugerencia y de consumo de recursos. Al ser un checkpoint base (no instruction-tuned), está pensado para continuación de texto con prompts en texto plano, no para formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, checkpoint base) |
| Parametros totales | 739.217.152 (safetensors del modelo base); el GGUF Q6_K ocupa 0,73 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico fichero publicado |
| Idiomas soportados | Optimizado para ruso; el texto en otros idiomas funciona pero con peor prediccion (segun la model card) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en safetensors |
| Vocabulario | 35.869 tokens (frente a 262.144 del original) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint base Gemma 3 de 1B parametros de Google, una arquitectura transformer decoder-only. No se ha realizado entrenamiento adicional ni ajuste fino: los pesos de las capas son identicos a los del modelo original. El proceso aplicado fue convertir el checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), podar el vocabulario y cuantizar a Q6_K usando la misma importance matrix que la version completa de Animateus.

La innovacion tecnica es la poda del vocabulario. Se conservaron los tokens que aparecen al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma, los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimibles. Se eliminaron las filas correspondientes de `token_embd` y las entradas coincidentes del tokenizador (y los merges), renumerando los identificadores de token y remapeando los identificadores especiales. Segun la model card, esta poda es responsable de que el modelo sea un 28% mas pequeno y de que el consumo de CPU en inferencia se reduzca de 0,6 s a 0,3 s en una prueba de 120 pulsaciones de tecla, con un pico de memoria de 235 MB frente a 334 MB.

## Capacidades

- Generacion de texto por continuacion: al ser un checkpoint base, completa texto plano en lugar de seguir instrucciones conversacionales.
- Sugerencia de texto en dispositivo: disenado para prediccion de continuacion de frases cortas en teclados o asistentes de escritura.
- Prediccion en ruso: mantiene el 100% de coincidencia de tokenizacion y el 94,8% de coincidencia de sugerencia respecto a la version completa, con 1,35 caracteres ahorrados por posicion.
- Capacidad multilingue degradada: en ingles conserva solo el 10,8% de coincidencia de tokenizacion y el 46,7% de coincidencia de sugerencia, con 2,05 caracteres ahorrados frente a 2,26 de la version completa.
- Soporte de tool calling / function calling: no disponible (checkpoint base sin ajuste para instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en esta conversion.

## Casos de uso

- Sugerencia de texto en teclados moviles en ruso: el modelo completa palabras y frases cortas con un pico de 235 MB de memoria y 0,3 s de CPU por 120 pulsaciones, lo que lo hace viable en telefonos de gama media sin GPU.
- Autocompletado en editores y campos de formulario: al ser un modelo base, se le pasa el texto ya escrito como prompt y se generan los siguientes tokens; su tamano reducido permite ejecutarlo en segundo plano sin afectar a la bateria.
- Asistentes de escritura offline: integrado en aplicaciones de escritorio mediante llama.cpp, ofrece continuaciones sin conexion ni envio de datos a la nube, util para entornos con requisitos de privacidad.
- Prototipado de modelos de lenguaje en hardware modesto: sirve como banco de pruebas para pipelines de llama.cpp, cuantizacion y poda de vocabulario antes de escalar a modelos mayores.
- Investigacion sobre compresion de vocabularios: el repositorio documenta el metodo de poda y sus metricas, por lo que es util para estudiar el impacto de reducir el vocabulario en el rendimiento por idioma.
- Filtrado y clasificacion de texto en ruso: mediante scoring de perplejidad o continuacion, puede usarse para detectar texto incoherente o fuera de dominio en corpus rusos.
- Generacion de texto en ingles con calidad reducida: solo recomendable si el caso no exige alta fidelidad y se prioriza el tamano minimo del fichero.

## Benchmarks y rendimiento

La model card publica metricas propias de la prueba de continuacion de texto de TypeSeer (longitud media, temperatura 0), comparando la version podada con la version completa `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Poda para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| ru | si | 100,0% | 94,8% | 1,35 → 1,35 | 36,2% → 35,9% |
| en | no | 10,8% | 46,7% | 2,26 → 2,05 | 55,3% → 51,4% |

Consumo en la prueba de 120 pulsaciones:

| Version | Tiempo total | Tiempo de CPU | Pico de memoria |
|---|---|---|---|
| Completa | 1,9 s | 0,6 s | 334 MB |
| Podada | 2,1 s | 0,3 s | 235 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero Q6_K ocupa 0,73 GB y la prueba publicada reporta un pico de 235 MB de memoria en CPU.
- GPU recomendadas: no disponibles; el modelo esta pensado para ejecucion en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria libre, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Animateus/gemma-3-1b-pt-ru-GGUF:Q6_K`), instalable via Homebrew (`brew install llama.cpp`). Otros motores compatibles con GGUF no se mencionan en la informacion disponible.
- Latencia y throughput: 2,1 s totales y 0,3 s de CPU para 120 pulsaciones en la prueba de TypeSeer; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-ru-GGUF | 739 M | no disponible | 35.869 | Gemma | Version podada para ruso, Q6_K, 0,73 GB |
| Animateus/gemma-3-1b-pt-GGUF | 739 M | no disponible | 262.144 | Gemma | Version completa del mismo autor, Q6_K, 1,01 GB |
| google/gemma-3-1b-pt | 739 M | no disponible | 262.144 | Gemma | Checkpoint base original en safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no sigue instrucciones ni formato de chat; debe usarse con prompts de texto plano para continuacion.
- La poda del vocabulario degrada gravemente el rendimiento en idiomas distintos del ruso: en ingles solo el 46,7% de las sugerencias coinciden con la version completa y la primera palabra correcta cae del 55,3% al 51,4%.
- Riesgo de alucinacion y de continuaciones incoherentes, especialmente fuera del dominio ruso y en textos largos.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; el modelo base de Google puede heredar sesgos de sus datos de entrenamiento.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use, incluida la seccion 3.2 y la Gemma Prohibited Use Policy; es obligatorio cumplirlas para uso comercial.
- No es una publicacion oficial de Google; "Gemma" es marca registrada de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- El modelo no incluye informacion sobre longitud de contexto ni sobre rendimiento en tareas de razonamiento o codigo; no debe asumirse capacidad alguna en esos ambitos.
- Los identificadores de token estan renumerados respecto al original, por lo que no es intercambiable con tokenizadores estandar de Gemma 3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-ru-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version completa del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
