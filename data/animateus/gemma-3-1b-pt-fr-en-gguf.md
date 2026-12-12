# Animateus/gemma-3-1b-pt-fr-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-fr-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No se trata de un modelo entrenado desde cero ni de un ajuste fino: es una conversion a formato llama.cpp en Q6_K con una modificacion estructural significativa, el recorte del vocabulario del tokenizer y de la matriz de embeddings a los tokens que aparecen con frecuencia en frances e ingles americano. El objetivo declarado es el despliegue en dispositivo (on-device) para sugerencias de texto de la aplicacion TypeSeer.

El modelo base Gemma 3 1B es un transformer decoder-only de aproximadamente 807 millones de parametros reales (segun los safetensors del checkpoint original), con una ventana de contexto de 32.000 tokens en su configuracion nativa. Al ser un checkpoint *pretrained* (pt), no ha pasado por ajuste de instrucciones ni por RLHF, por lo que su uso previsto es la continuacion de texto, no el dialogo con formato de chat.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de reduccion de vocabulario para comprimir el footprint de un modelo pequeno (de 1,01 GB a 0,80 GB); por otro, cuantifica con mediciones propias el coste de esa decision en idiomas no cubiertos, lo que resulta util para quien evalue recortes de vocabulario en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) |
| Parametros totales | 807.326.848 (checkpoint base); tras recorte de embeddings, ligeramente inferior |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens en el modelo base (no revalidado en esta cuantizacion) |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico fichero publicado |
| Idiomas soportados | Frances e ingles americano (vocabulario recortado); otros idiomas funcionan de forma degradada |
| Licencia | Gemma Terms of Use (uso sujeto a la Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 0,80 GB (Q6_K) |
| SHA-256 | `a5770f0d4bd66b78bf2476a70cec2e81012c002ec6f3bee76327d0e5aacd06a4` |
| Vocabulario | 94.992 tokens (frente a 262.144 del original) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 1B: un transformer decoder-only con atencion por cabezas y normalizacion RMSNorm, entrenado por Google sobre datos web multilingues. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al ser un checkpoint `pt`, en cualquier caso no incorpora alineacion por preferencias.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en el post-procesado. El autor convirtio el checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115), recorto la matriz `token_embd` y el tokenizer conservando 94.992 tokens (todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma, procedente de FineWeb y FineWeb-2, mas los tokens necesarios para construirlos y todos los de control, byte y ASCII imprimible), renumero los ids de token, remapeo los ids especiales y cuantizo a Q6_K usando la misma importance matrix que la version sin recortar. Las capas y el resto de pesos quedan intactos.

## Capacidades

- Generacion y continuacion de texto libre en frances e ingles americano, en modo *base* (sin formato de chat).
- Prediccion de siguiente token optimizada para autocompletado de teclado y sugerencias de texto en dispositivo.
- Razonamiento y codigo basicos heredados del checkpoint Gemma 3 1B, aunque mermados por el recorte de vocabulario en idiomas no cubiertos.
- Manejo de texto en otros idiomas (p. ej. polaco) mediante descomposicion en subtokens mas cortos o bytes, con calidad notablemente inferior.
- No soporta de forma nativa tool calling, function calling ni modos de agente: es un checkpoint pretrained sin ajuste de instrucciones.
- No dispone de capacidades de vision ni audio en esta variante.

## Casos de uso

- Autocompletado de teclado en movil o escritorio: el modelo esta disenado para predecir continuaciones cortas con baja latencia (1,1 s y 0,3 s de CPU para 120 pulsaciones, con 256 MB de pico de memoria), lo que lo hace viable en dispositivos sin GPU dedicada.
- Sugerencias de texto en aplicaciones de mensajeria en frances e ingles: la ventana de contexto de 32.000 tokens permite mantener el historial de una conversacion larga como prefijo.
- Procesamiento de texto en el navegador o en el borde de la red: con 0,80 GB en Q6_K y llama.cpp, puede ejecutarse en entornos con memoria limitada sin depender de la nube.
- Prototipado de funciones de escritura asistida: util para validar UX de autocompletado antes de invertir en modelos mayores.
- Filtrado y normalizacion de texto en pipelines ligeros donde solo se requiere continuacion de secuencias cortas.
- Investigacion sobre compresion de vocabularios: sirve como referencia medible del efecto de recortar el tokenizer en la calidad por idioma (los datos de la model card cuantifican la caida en polaco).
- Generacion de texto offline en entornos con conectividad restringida o requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones propias de la prueba de continuacion de texto de TypeSeer, que se recogen a continuacion por su valor comparativo:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| fr | si | 100,0% | 96,0% | 1,79 → 1,79 | 47,0% → 46,7% |
| en | si | 97,6% | 77,4% | 2,26 → 2,29 | 55,3% → 55,3% |
| pl | no | 0,0% | 12,8% | 1,27 → 0,29 | 35,9% → 10,1% |

Mediciones de latencia y memoria (120 pulsaciones): version completa 1,3 s, 0,6 s de CPU, 337 MB de pico; version recortada 1,1 s, 0,3 s de CPU, 256 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,8 GB para los pesos en Q6_K, mas overhead de contexto; el pico medido en la prueba de continuacion fue de 256 MB.
- GPU recomendadas: innecesarias para el caso de uso previsto; funciona en CPU. En GPU, cualquier tarjeta con 2 GB o mas de VRAM es suficiente (GTX 1650, RTX 3050 en adelante).
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer actuales e incluso en iGPU y dispositivos moviles.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, y cualquier runtime compatible con GGUF; el repo esta marcado como `endpoints_compatible`.
- Latencia y throughput: 1,1 s para 120 pulsaciones en la prueba del autor; no se proporcionan tokens por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-fr-en-GGUF | ~807 M (recortado) | 32.000 (base) | 94.992 | Gemma Terms | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | ~807 M | 32.000 (base) | 262.144 | Gemma Terms | GGUF |
| google/gemma-3-1b-pt | ~807 M | 32.000 | 262.144 | Gemma Terms | safetensors |
| Qwen2.5-0.5B / 1.5B (referencia de tamano similar) | 0,5 B / 1,5 B | 32.768 | ~151.000 | Apache 2.0 (Qwen2.5) | safetensors, GGUF |

La comparativa con modelos de otros fabricantes se ofrece solo como referencia de categoria; no se dispone de mediciones cruzadas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint *base*: no debe usarse con plantillas de chat ni esperar respuestas a instrucciones; hay que alimentarlo con texto en crudo.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del frances y el ingles americano: en polaco la tasa de primera palabra correcta cae del 35,9% al 10,1%.
- Incluso en ingles, la coincidencia de sugerencia exacta baja al 77,4%, lo que implica divergencias respecto al modelo completo.
- No es una publicacion oficial de Google; "Gemma" es marca de Google LLC y este repositorio no esta afiliado ni respaldado por la compania.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y remite a la Gemma Prohibited Use Policy; es obligatorio revisar ambos documentos antes de desplegar.
- Riesgo de alucinacion y sesgos inherente al modelo base y a los datos web de entrenamiento; no se han publicado evaluaciones de sesgo para esta variante.
- Solo se publica una cuantizacion (Q6_K); no hay alternativas Q4, Q5 u Q8 en el repositorio.
- El contexto de 32.000 tokens no ha sido revalidado tras el recorte y la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-fr-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version sin recortar: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
