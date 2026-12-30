# fosslora/Dark-Craving-30B-v3.0-LoRA-GGUF

## Resumen
Dark-Craving-30B-v3.0-LoRA-GGUF es un repositorio de adaptadores LoRA cuantizados en formato GGUF para llama.cpp. El finetune original lo ha desarrollado ReadyArt, y fosslora se encarga de convertir la LoRA original (rango 128, float32, 3,35 GB) a versiones de menor rango y precision. El adaptador se aplica sobre Muse-Glimmer-1.5-30B, un modelo de 30B de parametros, y esta orientado a generacion narrativa de rol y conversacion de tono adulto (NSFW). No es un modelo completo: es un adaptador que debe cargarse encima de una cuantizacion GGUF del modelo base.

La relevancia actual reside en que permite aplicar un finetune de rol de forma selectiva sobre un modelo grande (30B) con un archivo de apenas 160-223 MB en las variantes ligeras, sin reentrenar nada. El autor publica metricas de fidelidad (coincidencia del token mas probable y divergencia KL cerrada) frente al LoRA original, lo que permite elegir un compromiso entre tamano y fidelidad. La licencia del LoRA original es Apache 2.0, aunque el autor de la adaptacion pide ademas uso personal y no comercial para adultos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre transformer Muse-Glimmer-1.5-30B |
| Parametros totales | No disponible (adaptador, no modelo completo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; F16 y Q8_0 para los rangos r128, r64, r32 y r16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (el autor del LoRA pide ademas uso personal y no comercial, solo adultos) |
| Formato de pesos | GGUF (archivos LoRA para llama.cpp) |
| Tamano del repo | 4,9 GB |
| Modelo base | ReadyArt/Dark-Craving-30B-v3.0-LoRA (rango 128, float32, 3,35 GB) |
| Modelo sobre el que se aplica | Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento
El repositorio no contiene un modelo base, sino adaptadores LoRA para llama.cpp. La LoRA original de ReadyArt tiene rango 128 en float32 (3,35 GB) y esta pensada para Muse-Glimmer-1.5-30B. fosslora genera variantes r128, r64, r32 y r16 en F16 y Q8_0 mediante "cortes" de bajo rango: no se reentrena, se conservan, en cada matriz, las direcciones de salida que concentran el mayor efecto de la LoRA sobre conversaciones de ejemplo. El autor indica que este metodo es mas fiel que un SVD simple en todos los rangos. La variante r16-Q8_0 tiene la mitad de sus tensores en float16 porque Q8_0 exige longitudes de fila divisibles entre 32.

La evaluacion de fidelidad se realizo en llama.cpp sobre una base IQ4_XS, con 2.036 tokens de respuestas de rol en 13 escenas y con el modo thinking desactivado. La referencia es r128-F16. Segun la model card, F16 y Q8_0 son equivalentes dentro del margen de ruido, por lo que Q8_0 es la opcion con mejor relacion tamano/fidelidad. En 52 respuestas muestreadas, r32 y la LoRA completa escribieron longitudes similares (120 y 124 palabras de media) y abrieron con dialogo con frecuencias comparables (77% y 85%). Las pruebas se hicieron con conversaciones de hasta 800 tokens, no con contextos mas largos ni con imagenes.

## Capacidades
- Generacion de texto narrativo y de rol en ingles, orientado a conversaciones multi-turno.
- Adaptacion de estilo y personaje sobre el modelo base mediante la LoRA, no capacidades nuevas por si mismos.
- El finetune detecta y modela contenido adulto (NSFW), segun las etiquetas del repositorio.
- No se ha entrenado con modo thinking, segun la model card; el autor recomienda desactivarlo.
- Capacidades de codigo, matematicas, tool calling o vision: no disponibles o no evaluadas en la informacion proporcionada.
- Soporte multilingue limitado al ingles (etiqueta `en`).

## Casos de uso
- Interaccion narrativa de rol en local: cargar el LoRA sobre una cuantizacion GGUF de Muse-Glimmer-1.5-30B en llama.cpp y generar respuestas de personaje coherentes con el finetune, con la ventaja de usar un adaptador de 160-891 MB en lugar de un modelo reentrenado.
- Reduccion de huella de despliegue: para entornos con GPU de 24 GB o con CPU y llama.cpp, usar r32-Q8_0 (223 MB) permite conservar el 99,74% del efecto del LoRA original con un coste minimo de almacenamiento.
- Cambio rapido entre adaptadores: sobre un mismo servidor llama.cpp, aplicar Dark-Craving para narrativa y retirar la LoRA para tareas generales, sin duplicar pesos del modelo base.
- Experimentacion de investigacion sobre destilacion de LoRA: las variantes r16/r32/r64 permiten analizar como se degrada la fidelidad con el rango y validar tecnicas de recorte de bajo rango.
- Generacion de dialogos para prototipos de ficcion interactiva: con la temperatura recomendada (1,0) y top-p 0,92, el adaptador produce continuaciones de longitud y estructura coherentes con el finetune en escenas de hasta 800 tokens.
- Evaluacion comparativa de cuantizaciones: usar las metricas publicadas (coincidencia de token y KL cerrada) como protocolo de referencia para comparar variantes locales de llama.cpp.

## Benchmarks y rendimiento

Tabla de fidelidad del adaptador frente al LoRA original r128-F16 (medida en llama.cpp, base IQ4_XS, 2.036 tokens en 13 escenas, thinking off):

| Variante | Rango | Precision | Tamano | Mismo token top | Efecto conservado |
|---|---|---|---|---|---|
| r128-F16 | 128 | 16-bit | 1,68 GB | referencia | referencia |
| r128-Q8_0 | 128 | 8-bit | 891 MB | 100% | >99,99% |
| r64-F16 | 64 | 16-bit | 838 MB | 99,0% | 99,96% |
| r64-Q8_0 | 64 | 8-bit | 445 MB | 99,1% | 99,96% |
| r32-F16 | 32 | 16-bit | 419 MB | 97,0% | 99,74% |
| r32-Q8_0 | 32 | 8-bit | 223 MB | 97,2% | 99,74% |
| r16-F16 | 16 | 16-bit | 210 MB | 94,6% | 99,19% |
| r16-Q8_0 | 16 | 8-bit | 160 MB | 94,7% | 99,19% |
| Sin LoRA | - | - | - | 52,8% | 0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: el adaptador ocupa entre 160 MB (r16-Q8_0) y 1,68 GB (r128-F16) y se suma a la VRAM del modelo base Muse-Glimmer-1.5-30B cuantizado.
- La VRAM total depende de la cuantizacion del modelo base, que no se detalla en la informacion disponible; el autor usó base IQ4_XS en sus pruebas.
- GPU recomendadas: no disponibles en la informacion proporcionada; cualquiera capaz de ejecutar un modelo de 30B en GGUF con llama.cpp.
- Despliegue: llama.cpp, en particular `llama-server -m Muse-Glimmer-1.5-30B-Q4_K_M.gguf --lora Dark-Craving-30B-v3.0-LoRA-r32-Q8_0.gguf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fosslora/Dark-Craving-30B-v3.0-LoRA-GGUF | LoRA GGUF (r16 a r128) | Adaptador sobre 30B | No disponible | Apache 2.0 | Hugging Face |
| ReadyArt/Dark-Craving-30B-v3.0-LoRA | LoRA original | Adaptador sobre 30B (rango 128) | No disponible | Apache 2.0 | Hugging Face |
| ReadyArt/Dark-Craving-30B-v3.0-GGUF | Modelo fusionado GGUF | 30B | No disponible | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B | Modelo base | 30B | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Orientado a contenido NSFW y de rol adulto: tiene etiqueta `not-for-all-audiences` y el autor pide uso personal, no comercial y solo por adultos.
- Licencia: el LoRA original es Apache 2.0, pero la peticion adicional del autor sobre uso personal y no comercial supone una restriccion de facto para produccion.
- Solo ingles: no hay soporte multilingue confirmado.
- No ha sido entrenado con modo thinking; el autor recomienda desactivarlo.
- Las pruebas de fidelidad se limitaron a conversaciones de hasta 800 tokens; el comportamiento con contextos mas largos o con imagenes no esta validado.
- No es un modelo completo: requiere cargar una cuantizacion GGUF del modelo base; el autor desaconseja el GGUF INT4 de Meta como base porque sus pesos se entrenaron por separado y otros LoRA de Muse Glimmer dieron peores resultados.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones; en finetunes de rol existe riesgo de deriva de personaje y de contenidos inapropiados.
- El repositorio presenta 0 descargas y 0 likes, y el recuento de parametros esta sin verificar; no se debe inferir el tamano del modelo base a partir de etiquetas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/fosslora/Dark-Craving-30B-v3.0-LoRA-GGUF
- LoRA original: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.0-LoRA
- GGUFs fusionados de ReadyArt: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.0-GGUF
- Modelo base Muse-Glimmer-1.5-30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo base: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
