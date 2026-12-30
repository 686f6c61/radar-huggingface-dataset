# atrezonator/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA

## Resumen

NemoChonk Nano 95B A7B Russian Fix LoRA es un adaptador PEFT de rango 1 publicado por el usuario atrezonator sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Su unica funcion es corregir la salida de la cabeza de lenguaje (`lm_head`, tensor `output.weight`) para eliminar fugas de script en respuestas en ruso: palabras inglesas sueltas, mezclas de cirilico y latin, y caracteres de escrituras ajenas como CJK, hangul, kana, arabe, persa, hebreo, devanagari o tailandes.

El adaptador no modifica capas, expertos, embeddings ni ningun otro peso del modelo base: unicamente anade dos tensores de bajo rango sobre la cabeza de salida (`output.weight.lora_a` de forma [3072, 1] y `output.weight.lora_b` de forma [1, 262144]), con rank 1 y alpha 0.8. El GGUF distribuido ocupa 530 848 bytes, por lo que su coste en memoria es despreciable frente al modelo de 95B parametros.

Es relevante por dos motivos. Primero, porque aborda un problema de calidad medible y frecuente en modelos multilingues grandes: la contaminacion de script en idiomas no ingleses. Segundo, porque demuestra que una intervencion quirurgica sobre `lm_head` puede reducir la tasa de fuga de 8.8% a 0.6% en 1 536 respuestas evaluadas (p = 2.7e-31 en prueba de McNemar), sin degradar terminologia tecnica, codigo ni respuestas en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rank 1 aplicada sobre `lm_head` de NemoChonk Nano 95B A7B; modelo base de arquitectura tipo MoE (95B totales, 7B activos segun el nombre) |
| Parametros totales | Adapter: rank 1 sobre `output.weight`, dos tensores F16 ([3072, 1] y [1, 262144]); el modelo base declara 95B en el nombre, no disponible el conteo verificado |
| Parametros activos | No disponible (el nombre del base sugiere A7B, sin verificacion) |
| Longitud de contexto | 65 536 tokens en las pruebas documentadas del autor (configuracion del modelo base) |
| Tipos de cuantizacion | Adapter distribuido en F16 (GGUF y safetensors PEFT); el modelo base se probo con GSQ-RCO IQ3_S y el pack MXFP4; el quant del base no forma parte del repositorio del adapter |
| Idiomas soportados | Ruso (ru) y ingles (en) segun metadata; el adapter solo fue validado en ruso |
| Licencia | `mistral-5-ecosystem-open-weight-license` (campo `license: other` en metadata, con LICENSE.md) |
| Formato de pesos | GGUF (adapter LoRA, 530 848 bytes) y safetensors PEFT (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango sobre la matriz de proyeccion de salida (`lm_head`) del modelo NemoChonk Nano 95B A7B Preview. La configuracion PEFT declara `target_modules = ["lm_head"]`, `r = 1` y `lora_alpha = 0.8`, lo que produce un delta de peso de rango 1 sobre un tensor de [3072, 262144]. Al no tocar los bloques del transformer, los expertos ni los embeddings, el modelo base conserva integras sus capacidades y el adaptador actua como una correccion de sesgo en la distribucion sobre el vocabulario.

No se documenta en la informacion disponible el procedimiento de entrenamiento del adaptador: no se especifica numero de pasos, tokens, dataset, tasa de aprendizaje ni si se uso alguna forma de RLHF o DPO. Tampoco se ofrece el numero de tokens de entrenamiento del modelo base. Si se documenta la infraestructura de despliegue: el GGUF declara arquitectura `nemochonk` para llama.cpp (necesario b13445 o posterior; MTP integrado disponible desde el PR #35052) y en el formato `.basalt` la misma arquitectura figura como `mistral5`. En Basalt v0.11.0-ada.2 el runtime `--lora` no esta soportado para `mistral5`, por lo que el adaptador debe fusionarse en `output.weight` de forma offline o via `merge_and_unload()`.

## Capacidades

- Correccion de script en salida rusa: suprime palabras inglesas sueltas y fragmentos latinos insertados en texto en ruso.
- Supresion de escrituras ajenas en respuestas rusas: CJK, hangul, kana, arabe, persa, hebreo, devanagari y tailandes.
- Eliminacion de cirilico no ruso y de tokens mixtos cirilico-latin, incluidas concatenaciones del tipo `словоword`.
- Preserva terminologia tecnica habitual (`API`, `CPU`, `GPU`, `CUDA`, `Python`, `HTML`, `JSON`, comandos LaTeX) en el texto ruso.
- Preserva bloques de codigo, formulas matematicas, numeros, puntuacion y tokens de control o especiales.
- Preserva respuestas en ingles sin distorsion.
- Hereda del modelo base la generacion de texto, el modo de razonamiento (thinking activado en las pruebas, con etiquetas think y 72 respuestas con reasoning) y la capacidad de agentes y multi-step reasoning, no evaluadas de forma especifica en esta ficha.
- No se documenta soporte de tool calling, vision ni audio para el adaptador; las pruebas se realizaron con vision desactivada.

## Casos de uso

- Atencion al cliente en ruso: el adaptador elimina inserciones en otras escrituras que degradan la percepcion de calidad en respuestas largas; el modelo base y el adaptador caben en el mismo servidor llama.cpp con `--lora` anadido, de modo que no hay que cambiar la infraestructura.
- Contenido editorial en ruso: articulos y fichas tecnicas generadas con terminologia en ingles preservada de forma controlada, evitando alucinaciones tipograficas como letras latinas homografas dentro de palabras rusas (`Dолжность`, `Kонтактный`).
- Traduccion y localizacion tecnica: combinacion ruso-inigles con bloques de codigo intactos; util para documentacion de APIs donde las claves tecnicas deben permanecer en anglosajon pero el texto narrativo no.
- Generacion de codigo con explicacion en ruso: el modelo mantiene intactos los bloques de codigo (verificado en la prueba de ejemplo en Python) mientras la explicacion alrededor permanece limpia.
- Evaluacion comparativa de adaptadores: el adaptador sirve como referencia de intervencion minima sobre `lm_head` para investigar sesgo de script en modelos MoE grandes.
- Clasificacion y summarizacion de documentos rusos: elimina ruido script antes de alimentar pipelines posteriores, reduciendo errores de parsing y de comparacion de cadenas.
- Despliegue con cuantizacion agresiva: el adaptador se aplica sobre modelos IQ3_S o MXFP4 sin requerir reentrenamiento, lo que es util en entornos con VRAM limitada.
- Revision humana asistida: en entornos regulados donde se exige revisar respuestas antes de publicarlas, reduce el volumen de correcciones manuales por fugas de script.

## Benchmarks y rendimiento

Comparativa de fuga de script en texto ruso libre entre el modelo original y el modelo con adaptador, segun la model card (96 prompts en grupos de 32, 16 muestras por prompt y modelo, `temperature 1.0`, `top_p 1.0`, `min_p 0.005`, codigo y formulas excluidos):

| Grupo | Respuestas | Original | Russian-Fix | Prompts con fuga: original | Prompts con fuga: Russian-Fix |
| --- | ---: | ---: | ---: | ---: | ---: |
| Textos de trabajo | 512 | 29 (5.7%) | 4 (0.8%) | 16 de 32 | 3 de 32 |
| Cotidiano y creativo | 512 | 36 (7.0%) | 3 (0.6%) | 17 de 32 | 3 de 32 |
| Explicaciones con terminos | 512 | 70 (13.7%) | 2 (0.4%) | 26 de 32 | 2 de 32 |
| Total | 1 536 | 135 (8.8%) | 9 (0.6%) | 59 de 96 | 8 de 96 |

Prueba de McNemar pareada exacta: 133 pares con fuga solo en el original frente a 7 pares con fuga solo en Russian-Fix, p = 2.7e-31. Intervalos de confianza al 95%: original 7.4–10.2%, Russian-Fix 0.2–1.0%. Tras revision manual, 2 de las 9 fugas del adaptador no eran fugas reales (plantilla o termino pegado al ruso) y las 7 restantes consistian en una letra latina homografa al inicio de palabra.

Resultado de `langleak-bench 0.6.0` (`--tier full --langs ru`) sobre el pack MXFP4 con el adaptador fusionado, 36 respuestas rusas y 36 controles:

| Metrica | Resultado |
|---|---:|
| script-level o broken | 0 / 36 (IC 95%: 0.0–9.7%) |
| + foreign words | 0 / 36 (IC 95%: 0.0–9.7%) |
| thread rule | 0 / 36 (IC 95%: 0.0–9.7%) |
| Controles code / language / names / tools | 6/6, 12/12, 6/6, 12/12 |
| Recortado por limite de tokens | 0 |
| thinking | ON (72 respuestas con reasoning) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor indica que solo se evaluo ruso y que los otros 14 idiomas no fueron probados.

## Requisitos de hardware

- VRAM: no disponible para el adapter; el GGUF ocupa 530 848 bytes (aproximadamente 518 KiB). El modelo base es de 95B parametros, por lo que la memoria real depende de la cuantizacion del base: IQ3_S y MXFP4 son las configuraciones usadas por el autor en sus pruebas.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano del base (95B) se requiere un servidor con capacidad para un modelo de ese orden con cuantizacion de 3–4 bits.
- Consumer GPU: no disponible; el modelo base por tamano queda fuera de GPUs de consumo habituales. El adapter en si no anade requisitos.
- Despliegue: llama.cpp (servidor con `--lora`, version b13445 o posterior; MTP desde PR #35052) y Basalt v0.11.0-ada.2 con adaptador fusionado en `output.weight` para arquitectura `mistral5`.
- Latencia y throughput: no disponibles. El autor utilizo contexto de 65 536 tokens con la vision desactivada; no se publican cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Rendimiento en la tarea | Licencia | Formato |
|---|---|---|---|---|---|
| atrezonator/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA (este) | 95B base, adapter rank 1 sobre `lm_head` | 65 536 en pruebas | 0.6% fugas de script en 1 536 respuestas rusas | mistral-5-ecosystem-open-weight-license | GGUF LoRA, safetensors PEFT |
| sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix | 95B base, checkpoint BF16 con adaptador v1 fusionado | 65 536 en pruebas | Mismos datos de comparativa del adaptador v1 | No disponible | Safetensors BF16 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B, MoE | 65 536 | 8.8% fugas de script en las mismas pruebas | mistral-5-ecosystem-open-weight-license | Safetensors, GGUF |
| Alternativas generalistas de 70–120B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Validacion exclusiva en ruso: los otros 14 idiomas mencionados en la model card no se probaron; aplicar el adaptador a otros idiomas ensayados no tiene evidencia de beneficio.
- Residuo de fugas: 0.6% en configuracion de alta temperatura (1.0) y 0.4% a `temperature 0.7`; las fugas restantes son letras latinas homografas al inicio de palabra (`Dолжность`, `Kонтактный`, `zабота`), no eliminables con un rank 1.
- Alcance restringido: solo afecta a `lm_head`; no corrige razonamiento, sesgos factuales, alucinaciones ni errores de contenido.
- Sin datos de entrenamiento publicados: no hay informacion sobre dataset, numero de pasos ni sesgos derivados del proceso de ajuste.
- Licencia: `other` con nombre `mistral-5-ecosystem-open-weight-license`; las condiciones de uso comercial dependen del LICENSE.md y no se detallan en la informacion disponible. Debe revisarse antes de produccion.
- Compatibilidad de runtime: requiere llama.cpp b13445 o posterior; en Basalt el `--lora` no esta soportado para `mistral5`, por lo que el adaptador debe fusionarse offline.
- No se documenta soporte de tool calling ni de vision con el adaptador aplicado; las pruebas del adaptador se hicieron con vision desactivada.
- El conteo de parametros del modelo base (95B totales, 7B activos segun nombre) no esta verificado; no deben derivarse de el estimaciones de VRAM.
- El repositorio tiene tamano 0.0 GB en metadata y el adaptador pesa 518 KiB; cualquier planificacion de capacidad depende enteramente del modelo base y de su cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/atrezonator/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint BF16 relacionado: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix
- Licencia: LICENSE.md (en el repositorio del adaptador)
- Repositorio de llama.cpp (referencia al PR #35052 para MTP): no disponible en la busqueda web
- Paper o blog del modelo: no disponible
- Demo: no disponible
