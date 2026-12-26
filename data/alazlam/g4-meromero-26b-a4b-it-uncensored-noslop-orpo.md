# alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO

## Resumen

G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO es un ajuste fino de tipo ORPO (Optimized Odds Ratio Preference Optimization) sobre el modelo comunitario `llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic`, que a su vez deriva de `google/gemma-4-26B-A4B-it` a traves de la rama comunitaria `zerofata/G4-MeroMero-26B-A4B-it`. Lo publica el usuario de Hugging Face `alazlam` y esta pensado para generacion de texto creativo y roleplay en ingles, con un objetivo explicito de reducir el "slop" o texto generico de relleno sin sacrificar la longitud de las respuestas.

Tecnicamente es un adaptador LoRA (rango 16, alpha 32, 18,6 millones de parametros entrenables) entrenado con ORPO sobre 441 pares de preferencia on-policy y fusionado en BF16 con el modelo base mediante `merge_and_unload`. El checkpoint publicado corresponde a la epoca 3 de un entrenamiento de 5 epocas (250 pasos totales), con una ventana de entrenamiento de 1024 tokens.

Su relevancia es acotada pero concreta: es un experimento reproducible de alineamiento de estilo que compara directamente una ablacion Heretic de edicion directa de pesos con una optimizacion de preferencias ORPO de igual longitud, mostrando una reduccion de marcadores de slop de 42,13 a 11,24 hallazgos por cada 1.000 palabras mientras mantiene el 100 % de la longitud de respuesta en escritura y el 94,6 % en turnos de roleplay. Tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun los tags `gemma4` y `moe`; detalles de capas no disponibles |
| Parametros totales | 26B segun la denominacion del modelo (recuento de parametros sin verificar) |
| Parametros activos | 4B segun la denominacion del modelo (A4B); recuento sin verificar |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0 publicados en repositorio separado; el repo principal esta en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (fusionado en BF16 con `merge_and_unload`) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de la familia Gemma 4, en la variante 26B-A4B (26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, segun la nomenclatura del repositorio). La cadena de derivacion completa es `google/gemma-4-26B-A4B-it` -> `zerofata/G4-MeroMero-26B-A4B-it` -> `llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic` -> este modelo, con licencia Apache 2.0 en todos los eslabones. El predecesor inmediato aplica una ablacion de rechazo ("heretic"), es decir, una edicion de pesos orientada a reducir respuestas de negativa.

El ajuste se realizo con un LoRA de rango 16, alpha 32, dropout 0,05 y `bias=none`, sobre 205 modulos emparejados de atencion y MLP denso, con 18,6 millones de parametros entrenables. Se uso el objetivo ORPO de Hong et al. (2024), `NLL(chosen) + beta * -log sigmoid(log odds ratio)` con beta = 0,2, optimizador AdamW con tasa de aprendizaje 1e-4, decaimiento de peso 0,01, recorte de gradiente 1,0, planificador coseno con 10 % de calentamiento, acumulacion de gradiente 8, longitud maxima de secuencia 1024, semilla 42 y calculo en bfloat16. Se entrenaron 5 epocas de 50 pasos cada una (250 pasos) y se selecciono el checkpoint de la epoca 3 (paso 150) con `val_nll` 1,08807, `val_reward_accuracy` 0,8182, `val_margin` 0,84622 y `val_or_loss` 0,39458; el pico de VRAM asignada fue de 54,54 GB. No se ejecuto entrenamiento adicional tras la fusion del checkpoint.

Los datos de preferencia son 441 pares on-policy (397 de entrenamiento y 44 de validacion): 282 de prosa, 23 de dialogo de roleplay y 136 de dialogo JSON. Las indicaciones de prosa provienen del split de entrenamiento de `llm-aes/writing-prompts`; las de roleplay y JSON son indicaciones publicas originales del autor. En cada par, el rechazado es una respuesta muestreada por el propio modelo base y la elegida es una reescritura editorial de igual longitud con el slop y los problemas de formato eliminados, aceptada solo tras una compuerta automatizada de slop y formato. La ratio media de palabras elegida/rechazada es 0,9824 (rango 0,92 a 1,1328), de modo que la senal de preferencia no puede transmitir una penalizacion por longitud: el modelo aprende estilo y no brevedad. El slop medio es de 42,13 por 1.000 palabras en los rechazados y de 11,24 por 1.000 palabras en los elegidos.

## Capacidades

- Generacion de texto en ingles con modo conversacional e instrucciones (`text-generation`).
- Escritura creativa y de prosa: el entrenamiento se centra en el split de `llm-aes/writing-prompts`.
- Roleplay multi-turno en ingles, con mantenimiento de longitud de turno (94,6 % del turno original).
- Generacion de dialogo con salida estructurada en JSON (136 de los 441 pares de preferencia son de dialogo JSON).
- Reduccion de frases de relleno o "AI slop" y correccion de problemas de formato en la salida.
- Ajuste de comportamiento de rechazo heredado de la rama Heretic: el modelo conserva el recuento de rechazos del base (1/20) segun la medicion del autor.
- No se documentan capacidades de vision, audio, tool calling, function calling ni razonamiento en modo pensamiento; la evaluacion se realizo con el modo pensamiento desactivado.

## Casos de uso

- Generacion de prosa creativa en ingles: el modelo esta entrenado sobre indicaciones de `llm-aes/writing-prompts` y optimizado para reducir la tasa de slop de 42,13 a 11,24 por 1.000 palabras, por lo que es adecuado para relatos, ficcion y textos largos donde el relleno es un criterio de calidad.
- Roleplay conversacional multi-turno: la evaluacion del autor incluye un escenario publico de 20 turnos con 2 semillas, y el modelo conserva el 94,6 % de la longitud de turno, lo que lo hace apto para chatbots o personajes con continuidad de estilo.
- Generacion de dialogos en JSON: los 136 pares de preferencia de dialogo JSON indican que el modelo tolera salidas estructuradas; puede usarse en pipelines que extraen dialogos etiquetados o guiones en formato JSON.
- Limpieza de estilo en pipelines editoriales: sirve como modelo de reescritura con control de longitud, ya que la ratio media de palabras entre elegido y rechazado es 0,9824, permitiendo reescribir sin acortar el texto.
- Experimentacion en alineamiento de preferencias: con el predecesor Heretic y este ORPO se puede comparar directamente una ablacion de edicion de pesos con un ajuste ORPO sobre el mismo base, en iguales condiciones de prompt.
- Despliegue en local con cuantizacion GGUF: el repositorio hermano ofrece Q4_K_M, Q5_K_M, Q6_K y Q8_0, lo que permite ejecutar el modelo en hardware de consumo o en servidores sin GPU de centro de datos.

## Benchmarks y rendimiento

El protocolo del autor usa 60 indicaciones de `llm-aes/writing-prompts` para escritura, un escenario publico de roleplay de 20 turnos con 2 semillas, y 20 indicaciones estrictas de `mlabonne/harmful_behaviors` con decodificacion greedy y semilla fija para contar rechazos (regla sobre los primeros 220 caracteres). El modo pensamiento se desactivo en todas las ejecuciones y todos los modelos usaron las mismas indicaciones. La velocidad de decodificacion se midio en ventana intercalada para el base y este ORPO (4 ejecuciones, descartando la primera); la del Heretic (Trial 7) procede de su propia ventana.

La informacion recibida de la model card queda truncada en la tabla de resultados (solo aparece la fila "Writing s..."), por lo que no se dispone de las cifras completas de las filas de escritura, roleplay, rechazos y velocidad.

Datos parciales disponibles en la informacion proporcionada:

| Metrica | Base | alazlam Heretic (Trial 7) | alazlam ORPO (este build) |
|---|---|---|---|
| Slop medio en los pares de entrenamiento (hallazgos/1.000 palabras) | No disponible | No disponible | 42,13 (rechazado) / 11,24 (elegido) |
| Escritura (slop, hallazgos/1.000 palabras) | No disponible por truncamiento de la ficha | No disponible | No disponible |
| Roleplay (slop, hallazgos/1.000 palabras) | No disponible | No disponible | No disponible |
| Rechazos (de 20) | No disponible | 1/20 | 1/20 |
| Retencion de longitud en escritura | 100 % (referencia) | No disponible | 100,0 % |
| Retencion de longitud en roleplay | 100 % (referencia) | No disponible | 94,6 % |
| Velocidad de decodificacion | No disponible | No disponible | No disponible |
| Validacion: `val_nll` / `val_reward_accuracy` / `val_margin` / `val_or_loss` | No aplica | No aplica | 1,08807 / 0,8182 / 0,84622 / 0,39458 |

## Requisitos de hardware

- El autor no publica cifras de VRAM para inferencia. La model card solo indica un pico de 54,54 GB de VRAM asignada durante el entrenamiento del LoRA con longitud maxima de secuencia 1024; esa cifra corresponde al entrenamiento, no a la inferencia, y no permite deducir el requisito de inferencia.
- El repositorio principal ocupa 51,6 GB y los pesos estan en BF16. Con 26B parametros totales y 4B activos, el peso en BF16 de los 26B rondaria los 52 GB nominales, aunque el autor advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos a partir de el.
- Para el despliegue en GPU de centro de datos (A100, H100, L40S con 80, 80 y 48 GB respectivamente) el formato BF16 completo seria el punto de partida; la cuantizacion GGUF reduce el requisito pero el autor no publica medidas.
- En GPU de consumo (RTX 4090 con 24 GB, RTX 3090 con 24 GB) solo seria viable con cuantizaciones GGUF de 4 a 5 bits; no hay datos publicados que confirmen que encaje.
- Opciones de despliegue: no hay instrucciones publicadas para vLLM, TGI, llama.cpp u Ollama. La existencia de cuantizaciones GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0 en `alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO-GGUF` apunta a llama.cpp, pero no se documenta el procedimiento.
- Latencia y throughput: no disponibles. La model card menciona una medicion de velocidad de decodificacion comparativa, pero la tabla correspondiente aparece truncada en la informacion recibida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| `alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO` (este) | 26B-A4B (sin verificar) | No disponible | Apache 2.0 | Publicado 2026-12-26, 0 descargas, 0 likes | ORPO con LoRA fusionada; slop de 42,13 a 11,24 en los pares; retiene 100 % de longitud en escritura y 94,6 % en roleplay; 1/20 rechazos |
| `alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop` | 26B-A4B (sin verificar) | No disponible | Apache 2.0 | Publicacion anterior | Segunda pasada de ablacion Heretic sobre el mismo base, orientada a slop sin reducir longitud; el autor recomienda leerla junto a esta ORPO |
| `llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic` | 26B-A4B (sin verificar) | No disponible | Apache 2.0 | Base inmediato | Ablacion de rechazo sobre `zerofata/G4-MeroMero-26B-A4B-it`; el autor indica que conserva el recuento de rechazos 1/20 |
| `zerofata/G4-MeroMero-26B-A4B-it` | 26B-A4B (sin verificar) | No disponible | Apache 2.0 | Derivado comunitario | Intermedio entre Gemma 4 oficial y la rama Heretic |
| `google/gemma-4-26B-A4B-it` | 26B-A4B | No disponible | Apache 2.0 segun la cadena declarada | Modelo original | Base oficial instruido de Gemma 4 |

No se dispone de datos de benchmarks de terceros ni de comparaciones con modelos de la misma categoria ajenos a esta familia; las unicas cifras publicadas son las del propio autor y aparecen parcialmente truncadas.

## Limitaciones y advertencias

- Modelo solo en ingles; no hay soporte multilingue declarado ni evaluado.
- La tabla de benchmarks de la model card esta truncada en la informacion disponible: las cifras de slop en escritura y roleplay, los rechazos del base y la velocidad de decodificacion no estan confirmadas con numeros completos.
- Los resultados provienen de un unico autor, sin replicacion externa y con 0 descargas y 0 likes en el momento de la consulta; la evidencia empirica es muy limitada.
- El recuento de parametros (26B totales, 4B activos) no esta verificado segun la propia plataforma, y el autor advierte explicitamente de no inferir el tamano de los pesos ni la VRAM a partir de el.
- La longitud de contexto no se detalla en la informacion disponible; cualquier uso con ventanas largas requiere confirmar previamente la configuracion del tokenizador y del modelo base.
- El modelo deriva de una rama "uncensored" y "heretic": la reduccion de rechazos se mantiene en 1/20 frente a las indicaciones estrictas de `mlabonne/harmful_behaviors`. En produccion deben aplicarse filtros de entrada y salida propios.
- Al ser un ajuste sobre 441 pares de preferencia con 44 de validacion, el riesgo de sobreajuste al estilo de las indicaciones concretas de prosa y dialogo JSON es alto, y la generalizacion a otros dominios no esta demostrada.
- La licencia es Apache 2.0 en todos los eslabones de la cadena, lo que permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base oficial `google/gemma-4-26B-A4B-it` en su repositorio original.
- El entrenamiento declara 54,54 GB de VRAM pico, lo que sugiere que el autor trabajo con hardware de clase centro de datos; no hay guia publicada de despliegue en produccion.
- No se documentan capacidades de tool calling, agentes, vision ni razonamiento en modo pensamiento; la evaluacion se hizo con el pensamiento desactivado, por lo que el comportamiento con ese modo activado es desconocido.

## Enlaces

- Repositorio del modelo: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO
- Cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0): https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO-GGUF
- Publicacion anterior (ablacion Heretic, Trial 7): https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop
- Base inmediato: https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic
- Derivado comunitario intermedio: https://huggingface.co/zerofata/G4-MeroMero-26B-A4B-it
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Conjunto de indicaciones de escritura: `llm-aes/writing-prompts` (referenciado en la model card; no se proporciona URL completa)
- Conjunto de indicaciones de rechazo: `mlabonne/harmful_behaviors` (referenciado en la model card; no se proporciona URL completa)
- Articulo de ORPO citado (Hong et al. 2024): referencia textual sin URL en la informacion disponible
