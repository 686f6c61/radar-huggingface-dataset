# kingjones777/Ling-3.0-tiny-base-midtrain-ROCmFP4-COHERENT-GGUF

## Resumen

Ling-3.0-tiny-base-midtrain-ROCmFP4-COHERENT-GGUF es una cuantizacion de 4 bits en formato ROCmFP4 del checkpoint base de tipo midtrain de Ling-3.0-tiny, publicado por el usuario kingjones777 sobre el modelo original de inclusionAI (inclusionAI/Ling-3.0-tiny-base-midtrain). El modelo base pertenece a la arquitectura bailing-hybrid, que combina atencion lineal KDA (kernelized delta attention) con atencion MLA (multi-head latent attention) de consultas comprimidas de bajo rango (q_lora_rank=256), con 8.210 millones de parametros totales y una ventana de contexto de 262.144 tokens.

La relevancia de este repositorio es doble. Por un lado es una de las primeras cuantizaciones ROCmFP4 de un modelo bailing-hybrid para GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, Radeon 8060S), con un peso promedio de 4,64 bits por parametro que reduce el modelo a 4,77 GB. Por otro, preserva la cabeza de prediccion multi-token (MTP) para decodificacion especulativa, con una ganancia medida del 5,1% en throughput. El modelo es un checkpoint base preentrenado para continuar preentrenamiento y ajuste fino, no un modelo instruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing-hybrid (atencion lineal KDA + MLA con q_lora_rank=256), 25 bloques (24 capas + 1 capa MTP) |
| Parametros totales | 8.209.997.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso) en expertos, cabeza draft, atencion y capas recurrentes; Q6_K en embeddings de entrada y cabeza de salida; FP32 en routers, capas recurrentes y cabeza draft; Q8_0 en cabeza draft. Promedio: 4,64 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (ftype 102, Q4_0_ROCMFP4_COHERENT) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura denominada bailing-hybrid, que combina capas de atencion lineal KDA con capas de atencion MLA de latente comprimida. A diferencia de Ling-3.0-flash, que fija q_lora_rank a null y usa una q_proj ancha, Ling-3.0-tiny fija q_lora_rank=256, por lo que sus capas MLA aplican una consulta comprimida en dos etapas (q_a_proj, normalizacion RMS y q_b_proj). El archivo describe 549 tensores repartidos en 25 bloques; la cabeza de prediccion multi-token (MTP) se conserva en el GGUF y se almacena parcialmente en FP32 y Q8_0.

No hay informacion disponible en el repositorio sobre el numero de tokens de entrenamiento, la composicion del corpus ni sobre el proceso de alineacion (RLHF, DPO) del checkpoint midtrain. Se sabe que se trata de un checkpoint base preentrenado, no instruido, y que el archivo incluye un chat_template.jinja como recurso del tokenizer que no convierte los pesos en un modelo conversacional.

La cuantizacion emplea ROCmFP4, un formato de 4 bits disenado para GPUs AMD con dos escalas por cada 32 pesos. La cabeza de salida (output.weight) y el embedding de entrada (token_embd.weight), ambos con dimensiones 1536 x 157184 y tie_word_embeddings=false, se forzaron a Q6_K y se auditaron sobre nombres de tensor exactos despues de la construccion.

## Capacidades

- Generacion de texto por continuacion, en formato de modelo base: se invoca con prompts que se completan, no con instrucciones.
- Razonamiento y codigo solo de forma emergente, en la medida en que lo permitan un checkpoint base de 8.210 millones de parametros y no instruido; no hay evaluaciones publicadas en el repositorio.
- Decodificacion especulativa con la cabeza MTP integrada (modo draft-mtp), con ganancia medida del 5,1% en throughput frente a la generacion sin drafter.
- Ventana de contexto de 262.144 tokens, adecuada para tareas de continuacion sobre documentos largos.
- Idiomas: no disponible.
- No dispone de soporte verificado de tool calling, function calling ni modo de razonamiento explicito, al no estar instruido.
- No se mencionan capacidades de vision ni de audio.

## Casos de uso

- Continuacion de texto sobre documentos tecnicos largos: el modelo puede completar pasajes extensos aprovechando la ventana de 262.144 tokens, sin necesidad de fragmentar el contexto.
- Preentrenamiento continuado en un dominio especifico: al ser un checkpoint midtrain, sirve como punto de partida para adaptar el modelo a corpus propios con ajuste fino supervisado o LoRA.
- Experimentacion con arquitecturas hibridas en GPUs AMD: permite evaluar el comportamiento de bailing-hybrid y de los tipos ROCmFP4 en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- Pruebas de decodificacion especulativa: la cabeza MTP habilita experimentos con llama.cpp en modo draft-mtp para medir ganancias de latencia por checkpoint, algo que el autor documenta como variable entre checkpoints.
- Generacion de codigo como tarea de completado de secuencia (por ejemplo, continuar un archivo o completar un fragmento), dado que el modelo no esta alineado para responder instrucciones.
- Evaluacion comparativa de cuantizaciones de 4 bits para AMD: sirve como referencia para analizar el efecto de ROCmFP4 con cabezas en Q6_K sobre la perplejidad y la coherencia del texto generado.
- Prototipado de modelos de chat: aunque no es conversacional, puede usarse como base para un ajuste fino posterior orientado a dialogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta medidas de throughput en hardware concreto:

| Configuracion | Flags | Velocidad mediana (t/s) | Repeticiones |
|---|---|---|---|
| Sin drafter | --spec-type none | 107,8 | 107,9 / 107,7 / 107,8 |
| MTP n-max 3 | --spec-type draft-mtp --spec-draft-n-max 3 | 113,3 | 113,3 / 109,1 / 115,1 |

Las medidas se tomaron en un AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), ROCm 7.2.4, 128 GB de memoria unificada, con llama-cli, -dio -ngl 999 -st -c 2048 -n 512 --temp 0 --seed 1234 y tres repeticiones. La mejora con MTP es del 5,1%. El autor indica que, con las mismas condiciones, otros checkpoints de la familia arrojan resultados distintos (+7,5% en tiny-base, -4,4% en tiny-base-30T), por lo que conviene medir antes de activar la cabeza draft.

## Requisitos de hardware

- VRAM/unified memory estimada: el archivo pesa 4.769.679.040 bytes (4,77 GB), de modo que la inferencia requiere del orden de 5 GB a 6 GB de memoria contando la cache KV, que crece con el contexto.
- GPU recomendada segun el autor: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada; los tipos ROCmFP4 estan disenados para GPUs AMD.
- Encaje en GPU de consumo: con 4,77 GB, el archivo cabe en GPUs de consumo con 8 GB o mas, siempre que soporten los tipos ROCmFP4; esta condicion depende del fork de llama.cpp y no esta verificado por el autor en otras arquitecturas.
- Opciones de despliegue: llama-server de un fork concreto de llama.cpp. El llama.cpp estandar no carga el archivo, porque necesita a la vez la arquitectura bailing-hybrid y los tipos ROCmFP4. El fork indicado es kingjones30/ROCmFPX (rama main), derivado de charlie12345/ROCmFPX, con el parche que anade soporte a q_lora_rank en bailing-hybrid y las entradas de tensor attention.q_a_proj, q_b_proj y q_a_layernorm.
- Compilacion verificada: cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release y cmake --build build --target llama-server -j$(nproc), con 0 errores el 2026-08-27 en gfx1151.
- Compatibilidad: vLLM, TGI, Ollama y llama.cpp upstream no estan confirmados para este archivo en la informacion disponible.
- Latencia y throughput: 107,8 t/s sin drafter y 113,3 t/s con MTP n-max 3 en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| kingjones777/Ling-3.0-tiny-base-midtrain-ROCmFP4-COHERENT-GGUF | 8,21 B | 262.144 | GGUF ROCmFP4, GPU AMD gfx1151 | MIT | Cuantizacion de 4,77 GB, checkpoint base, MTP activo |
| inclusionAI/Ling-3.0-tiny-base-midtrain | 8,21 B (según el repo derivado) | 262.144 | no disponible | no disponible | Modelo original sin cuantizar; requiere una implementacion de bailing-hybrid con q_lora_rank |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | Variante instruida recomendada por el autor para chat |
| Ling-3.0-flash | no disponible | no disponible | no disponible | no disponible | Variante con q_lora_rank=null y q_proj ancha |

No hay datos de benchmarks publicados que permitan comparar el rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- Es un checkpoint base, no instruido: responde con continuaciones de texto. El chat_template.jinja incluido es un recurso del tokenizer y no habilita el uso conversacional. Para chat debe usarse inclusionAI/Ling-3.0-tiny.
- Requiere un llama.cpp parcheado (el fork kingjones30/ROCmFPX); el llama.cpp estandar no cargara el archivo. La verificacion de que una build contiene el soporte se hace con strings libllama.so | grep bailing-hybrid.
- Los tipos ROCmFP4 no son reconocidos por Hugging Face, por lo que la etiqueta de precision del hub puede mostrar un valor distinto del real (4,64 bits/peso segun las cabeceras del archivo).
- La cabeza MTP no siempre mejora la velocidad: en este checkpoint aporta +5,1%, pero en tiny-base-30T resta 4,4%. Debe medirse antes de activarla.
- Riesgo de alucinacion y sesgos: no disponible en la documentacion proporcionada; como modelo base sin alineacion, no incorpora control de respuestas.
- Idiomas soportados: no disponibles.
- Licencia MIT, sin restriccion conocida de uso comercial; conviene revisar igualmente la licencia del modelo base inclusionAI/Ling-3.0-tiny-base-midtrain, que no aparece en la informacion.
- El repositorio tiene 413 descargas y 0 likes, y fue creado el 2026-08-22 y actualizado el 2026-12-30; la validacion comunitaria es limitada.
- El ejemplo de continuacion incluido en la model card es breve y esta interrumpido, por lo que no permite evaluar la calidad en tareas largas.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-tiny-base-midtrain-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny-base-midtrain
- Variante instruida: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Fork de runtime ROCmFPX: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
