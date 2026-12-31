# marinarosa/pasqualina-b2-230m-GGUF

## Resumen
Pasqualina B2 230M es un modelo de correccion gramatical de errores (GEC) en ingles americano disenado para hablantes nativos de portugues brasileno. Lo desarrolla la investigadora Marina Rosa bajo el proyecto Pasqualina y esta construido a partir de `LiquidAI/LFM2.5-230M`, un modelo base de 229,7 millones de parametros. Esta ficha corresponde a la exportacion cuantizada en GGUF para `llama.cpp` y Ollama, publicada en diciembre de 2026.

El modelo aborda un problema especifico y poco cubierto: la edicion minima de textos L2 en ingles para eliminar errores gramaticales y, sobre todo, calcos del portugues. A diferencia de un modelo de chat generalista, su objetivo es devolver el texto con el menor numero de cambios posible, de modo que en textos ya correctos el modelo actue como una identidad sin intervenir. De ahi que sus metricas se centren en F0.5 (que prioriza la precision sobre el recall) y en la tasa de falsos positivos sobre frases limpias.

La relevancia de esta publicacion es de caracter practico: los tres GGUF (q4_k_m, q8_0 y f16) han sido verificados con una regresion completa sobre 2.702 frases y se publican tasas de procesado en una CPU de 2 nucleos. Con la configuracion correcta, la variante q4_k_m de 146,3 MiB alcanza 52,57 F0.5 en CoNLL-14 y 89,41 F0.5 en deteccion de calcos, por encima de la referencia BF16 en vLLM (52,36 y 89,34 respectivamente) sobre GPU L4.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 (familia `LiquidAI/LFM2.5-230M`); tipo concreto de capa no detallado en la informacion disponible |
| Parametros totales | 229.693.184 (230M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_k_m, q8_0, f16 (GGUF); referencia BF16 en vLLM |
| Idiomas soportados | en, pt |
| Licencia | `other` / research-only (uso solo de investigacion); el modelo base es LFM Open License v1.0 |
| Formato de pesos | GGUF (`llama.cpp`), tamano de repo 0,9 GB; tambien existe exportacion ONNX del modelo base |

## Arquitectura y entrenamiento
El modelo se inicializa desde `LiquidAI/LFM2.5-230M`, un modelo base de 230M de parametros y configuracion conversacional. La model card de esta version GGUF no detalla el numero de capas, la atencion, el numero de tokens de entrenamiento ni la composicion del dataset de ajuste, por lo que esos datos deben considerarse no disponibles en esta ficha. El repositorio de codigo y el paper asociados se referencian en la seccion de enlaces.

En cuanto a la licencia y a la procedencia de los datos, la propia model card indica que el entrenamiento incorporo los corpus W&I+LOCNESS y FCE, lo que impone la restriccion research-only. Las versiones posteriores de la serie citan tecnicas como RL pedagogico, SFT con compuerta de sorpresa y trasplante de pesos off-policy, pero esa informacion corresponde a Pasqualina 1.2 y no a esta version B2.

## Capacidades
- Edicion gramatical en ingles americano con regimen de edicion minima: devuelve el texto original textualmente si no detecta errores.
- Deteccion y correccion de calcos linguisticos del portugues al ingles, tarea para la que declara una F0.5 de 89,41.
- Generacion de texto y modo conversacional (pipeline `text-generation`, tag `conversational`).
- Bilingue en-ingles y pt-portugues en el sentido de entrada en L2 y salida en ingles; no se declara traduccion general.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no se declara modo razonamiento, vision ni audio.

## Casos de uso
- Revision de textos academicos de estudiantes brasileiros: el modelo corrige errores gramaticales y calcos con edicion minima, de modo que el estudiante puede revisar exactamente que cambio el sistema sin reescribir frases validas.
- Preprocesado de corpus L2 para investigacion en linguistica computacional: se puede pasar cada frase dos veces, antes y despues, y medir la tasa de falsos positivos sobre frases limpias, que es del 4,0-4,1% en las cuantizaciones publicadas.
- Herramienta local en un portatil o en una CPU de 2 nucleos: la variante q4_k_m ocupa 146,3 MiB y reporta 207,8 tok/s en prefill y 42,5 tok/s en generacion, con lo que un asistente de revisión funciona sin GPU dedicada.
- Servicio HTTP interno con `llama-server`: la peticion de ejemplo de la model card devuelve una frase corregida con `temperature=0.0` y `repeat_penalty=1.0`, util para integrar en un editor o en un formulario web.
- Puntuacion y clasificacion de ejercicios de ingles como segunda lengua: los datos de la serie de regresion indican que el modelo conserva la cadena original en la mayoria de frases ya correctas, lo que reduce falsas alarmas en entornos docentes.
- Investigacion sobre calibracion de penalizacion por repeticion: los dos cuadros de la model card documentan de forma cuantificada el efecto de `repeat_penalty` en la calidad, lo que lo convierte en un ejemplo reutilizable para estudiar artefactos de cuantizacion.
- Deteccion de calcos del portugues en contenidos de marketing bilingues: ejemplo reproducible en la propia model card ("Can you make a question about the deploy?"), adecuado como plantilla de integracion.

## Benchmarks y rendimiento
Resultados de regresion sobre 2.702 frases, verificados en GPU NVIDIA T4 con `llama-b13517` (`-ngl 99`) y `--repeat-penalty 1.0`.

| Variante | Tamano | CoNLL-14 AmE F0.5 (P / R) | CoNLL-14 Full | PT-EN Calque F0.5 | Clean FPR (1.200) | CPU pp64 / tg32 |
|---|---:|---:|---:|---:|---:|---:|
| `q4_k_m` | 146,3 MiB | 52,57 (63,9 / 30,7) | 52,48 | 89,41 | 4,08% (49) | 207,8 / 42,5 tok/s |
| `q8_0` | 235,2 MiB | 52,61 (65,3 / 29,6) | 52,48 | 88,72 | 4,00% (48) | 92,1 / 28,8 tok/s |
| `f16` | 440,5 MiB | 52,64 (65,3 / 29,6) | 52,53 | 88,86 | 4,08% (49) | 151,7 / 19,7 tok/s |
| BF16 vLLM (referencia, L4) | 439,0 MiB | 52,36 (64,1 / 30,2) | 52,14 | 89,34 | 4,83% (58) | — |

Efecto de `repeat_penalty` (valor de cabecera `1.05` frente al recomendado `1.0`). Las cifras de CoNLL se corresponden con la puntuacion CoNLL-14 AmE F0.5 de la tabla anterior.

| Archivo | CoNLL (1,05) | Calque (1,05) | Clean FPR (1,05) | CoNLL (1,0) | Calque (1,0) | Clean FPR (1,0) |
|---|---:|---:|---:|---:|---:|---:|
| `f16` | 51,93 | 85,38 | 7,00% | 52,64 | 88,86 | 4,08% |
| `q8_0` | 51,79 | 85,07 | 7,00% | 52,61 | 88,72 | 4,00% |
| `q4_k_m` | 50,12 | 85,09 | 7,17% | 52,57 | 89,41 | 4,08% |

## Requisitos de hardware
- Huella de memoria muy reducida: 146,3 MiB en `q4_k_m`, 235,2 MiB en `q8_0` y 440,5 MiB en `f16`; cabe en cualquier GPU comercial, incluidas integradas, y en CPU sin GPU.
- GPU verificadas por el autor: NVIDIA T4 (`llama-b13517`, `-ngl 99`). La referencia BF16 se midio en una NVIDIA L4 con vLLM.
- Rendimiento en CPU de 2 nucleos (Google Colab, `llama-bench -p 64 -n 32 -r 3`): `q4_k_m` 207,8 tok/s en prefill y 42,5 tok/s en generacion; `q8_0` 92,1 / 28,8; `f16` 151,7 / 19,7. La variante f16 rinde por encima de q8_0 en estos datos, un artefacto a tener en cuenta al elegir cuantizacion.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), Ollama, vLLM para el modelo BF16 de origen, y ONNX mediante el repositorio `pasqualina-b2-230m-ONNX`.
- Configuracion critica en produccion: `temperature=0.0` y `repeat_penalty=1.0`. Con el valor por defecto de la cabecera GGUF (1,05) la tasa de falsos positivos sobre frases limpias sube de 4,08% a 7,00% y la F0.5 de calcos cae de 89,41 a 85,09 en `q4_k_m`.
- Latencia absoluta por peticion: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
La model card no ofrece comparaciones con otros sistemas de GEC, por lo que las alternativas comparables son los propios modelos de la serie Pasqualina y la referencia BF16 de vLLM.

| Modelo / variante | Parametros | Contexto | CoNLL-14 F0.5 | PT-EN Calque F0.5 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Pasqualina B2 230M q4_k_m | 230M | no disponible | 52,57 | 89,41 | research-only | GGUF en HF |
| Pasqualina B2 230M f16 | 230M | no disponible | 52,64 | 88,86 | research-only | GGUF en HF |
| Pasqualina B2 230M BF16 (vLLM) | 230M | no disponible | 52,36 | 89,34 | research-only | Pesos BF16 en HF |
| Pasqualina 1.2 | no disponible | no disponible | no disponible | no disponible | no disponible | Lanzamiento posterior citado por el autor |

La model card recomienda migrar a `marinarosa/pasqualina-1.2` y `marinarosa/pasqualina-1.2-GGUF`, que incorporan RL pedagogico, SFT con compuerta de sorpresa y trasplante de pesos off-policy, sin publicar cifras comparativas en esta ficha.

## Limitaciones y advertencias
- Licencia research-only: el entrenamiento uso W&I+LOCNESS y FCE, de modo que el uso comercial del modelo ajustado no esta permitido. El base `LiquidAI/LFM2.5-230M` se distribuye con LFM Open License v1.0 (gratuita para investigacion y para uso comercial por debajo de 10 millones de USD de ingresos anuales), pero esa licencia no cubre los datos de ajuste.
- Sesgos y dominio: el modelo se ha validado unicamente para ingles americano como L2 de hablantes de portugues brasileno; no se declara cobertura de otras lenguas maternas ni de otras variantes del ingles.
- Falsos positivos: aun con la configuracion correcta, cerca del 4% de las 1.200 frases limpias de la prueba son alteradas indebidamente. Es un riesgo real en flujos automaticos que no pasen por revision humana.
- Recall bajo: la precision (63,9-65,3) supera ampliamente al recall (29,6-30,7) en CoNLL-14, lo que significa que el modelo deja sin corregir buena parte de los errores de la referencia. La F0.5 elegida por el autor premia este comportamiento conservador.
- Sensibilidad fuerte a la configuracion: usar `repeat_penalty=1.05` degrada la F0.5 de calcos en unos 4 puntos y eleva la tasa de falsos positivos en frases limpias de 4% a 7%. Cualquier wrapper, plantilla de Ollama o servidor por defecto debe fijar `repeat_penalty=1.0` y `temperature=0.0` de forma explicita.
- Ventana de contexto: no disponible, por lo que no se puede garantizar el comportamiento en documentos largos; la evaluacion se realizo frase a frase.
- Risk de alucinacion: no hay medicion especifica; al ser un modelo de edicion minima con temperatura 0, el riesgo se concentra en cambios innecesarios mas que en contenido inventado.
- Modelo base de 230M: no soporta tool calling ni razonamiento multi-paso, y no se recomienda para tareas generativas fuera de la edicion gramatical.

## Enlaces
- GGUF en Hugging Face: https://huggingface.co/marinarosa/pasqualina-b2-230m-GGUF
- Modelo BF16: https://huggingface.co/marinarosa/pasqualina-b2-230m
- Exportacion ONNX: https://huggingface.co/marinarosa/pasqualina-b2-230m-ONNX
- Codigo y reportes: https://github.com/amphetamarina/pasqualina-b2
- Script de inferencia GGUF: https://github.com/amphetamarina/pasqualina-b2/blob/main/examples/inference_gguf.py
- Version posterior: https://huggingface.co/marinarosa/pasqualina-1.2
- Version posterior GGUF: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Proyecto Pasqualina 1 (cita): https://github.com/amphetamarina/pasqualina-1
- Modelo base: `LiquidAI/LFM2.5-230M` (licencia LFM Open License v1.0)
- Herramienta de conversion: `ggml-org/llama.cpp` (`convert_hf_to_gguf.py` y `llama-quantize`)
