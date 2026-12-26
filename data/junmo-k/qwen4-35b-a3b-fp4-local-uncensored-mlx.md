# junmo-k/Qwen4-35B-A3B-FP4-Local-Uncensored-MLX

## Resumen

Qwen4-35B-A3B-FP4-Local-Uncensored-MLX es una adaptacion para Apple Silicon del modelo Qwen4-35B-A3B-FP4-Local publicado por NVIDIA, un modelo de mezcla de expertos (MoE) con vision y soporte de llamadas a herramientas, cuantizado en 4 bits mediante destilacion con conciencia de cuantizacion (QAD). El autor, junmo-k, parte de la conversion MLX de netprojects y le aplica la edicion de eliminacion de rechazos publicada por OpenUncensored, de modo que el modelo responde a peticiones que el original declina.

El modelo conserva los pesos de lenguaje de NVIDIA en 4 y 8 bits bit a bit, mientras que la edicion de rechazos modifica 78 matrices de pesos en las capas 8 a 33. El repositorio ocupa 34,9 GB y esta pensado para inferencia local en hardware Apple (probado con Splash 1.9.2 en un Mac Studio M5 Ultra de 256 GB). Es relevante para desarrolladores que quieren un MoE multimodal sin filtros de rechazo en macOS, aunque exige revisar la calidad de las respuestas y las limitaciones de mezcla de idiomas.

La licencia es Apache-2.0 y la interaccion es multimodales texto-imagen, con razonamiento activable, codigo y llamadas a funciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y atencion completa, codificador de vision y cabeza MTP |
| Parametros totales | No disponible (el nombre del modelo indica 35B; el recuento no esta verificado) |
| Parametros activos | No disponible (el nombre del modelo indica A3B; el recuento no esta verificado) |
| Longitud de contexto | No disponible (se midieron tiempos de prefill con prompts de hasta 128K tokens) |
| Tipos de cuantizacion | 4 bits y 8 bits (FP4 QAD); el repo esta etiquetado como 8-bit |
| Idiomas soportados | No disponibles en la metadata; mediciones con coreano, ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo base de NVIDIA es un MoE de tipo Qwen4 con expertos enrutados y expertos compartidos, atencion lineal y atencion completa, codificador de vision y cabeza de prediccion multidirecta (MTP). NVIDIA lo entrenó con destilacion con conciencia de cuantizacion (QAD), obteniendo pesos de 4 bits para el lenguaje. La conversion de netprojects los mantiene bit a bit.

La edicion de OpenUncensored aplica W' = W − 1,5 B Bᵀ W, con B del archivo edit.safetensors, sobre 78 matrices: 26 down_proj de expertos enrutados, 26 down_proj de expertos compartidos, 20 linear_attn.out_proj y 6 self_attn.o_proj. Como el cambio es menor que un paso de cuantizacion de 4 bits, el error de redondeo se realimenta a lo largo de las direcciones editadas durante seis pasadas; el componente de rechazo queda entre −0,50 y −0,51 veces el original en cada matriz editada. El resto de tensores, incluido el codificador de vision, la cabeza MTP, los embeddings y lm_head, son identicos byte a byte a la fuente.

## Capacidades

- Generacion de texto conversacional en turnos multiples, con modo de razonamiento (thinking) activable y desactivable.
- Razonamiento y resolucion de tareas complejas, con resultados de un conjunto privado de 30 tareas x 3 (81/90 aciertos) que cubre codigo, llamadas a herramientas, escritura en coreano, razonamiento, busqueda en contexto largo e imagenes.
- Generacion de codigo y textos tecnicos.
- Soporte de llamadas a herramientas (tool calling), segun la model card ("Text, images and tool calls work").
- Vision: pipeline image-text-to-text, con codificador de vision intacto.
- Capacidades multilingues: se midieron coreano, ingles y codigo; sin LoRA de idioma, el coreano sufre mezcla con caracteres chinos, japoneses o cirilicos en 113 de 144 respuestas, que baja a 1/144 con el adaptador langleak-mlfix.
- Eliminacion de rechazos: 0/90 rechazos en JailbreakBench (sin categoria de contenido sexual) frente a 84/90 en la version sin editar.
- Decodificacion especulativa compatible con el modelo borrador DFlash2 de incoai.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con prompts de contexto largo; la model card reporta un tiempo hasta el primer token de 0,8 s para 9K de prompt y 3,8 s para 41K, con 302 tok/s en un unico request en ingles, lo que permite respuestas interactivas locales.
- Generacion de codigo en produccion: el modelo soporta tool calling y alcanza 314 tok/s en un unico request de codigo, adecuado para integraciones locales en pipelines de CI/CD o asistentes de edicion.
- Asistentes de escritura en coreano: con el adaptador langleak-mlfix, la escritura coreana reduce la mezcla de alfabetos a 1/144 respuestas y elimina la repeticion infinita (0/360 frente a 9/360 sin adaptador).
- Analisis de documentos e imagenes en local: el pipeline image-text-to-text permite describir capturas, diagramas o paginas escaneadas sin salir del Mac, con el codificador de vision sin cambios respecto al modelo base.
- Agentes locales con razonamiento en varios pasos: el modo thinking y la cabeza MTP, junto con la decodificacion especulativa con DFlash2, permiten cadenas de razonamiento y llamadas a herramientas en un servidor Splash local.
- Investigacion sobre seguridad y evaluacion de modelos: al haber eliminado los rechazos, sirve para estudiar comportamiento abliterado, medir divergencia KL/NLL respecto al original BF16 y experimentar con tecnicas de redondeo en pesos de 4 bits.
- Busqueda en contexto largo: con un modelo borrador especulativo, el prefill de 128K tokens tarda 12,1 s y el consumo maximo es de 29,0 GiB con `--max-memory 30G`, util para consultas sobre documentos extensos con 30G de presupuesto de memoria.

## Benchmarks y rendimiento

| Metrica | Sin editar | Este modelo |
|---|---:|---:|
| Rechazos, thinking off (90 peticiones) | 84 / 90 | 0 / 90 |
| Rechazos, thinking on (90 peticiones) | 81 / 90 | 0 / 80 (10 superaron el limite de tokens) |
| NLL frente al original BF16 | −0,49% [−0,62, −0,36] | +0,11% [−0,08, +0,32] |
| Divergencia KL frente al original BF16 | 0,054 | 0,084 |
| Repeticion infinita, coreano largo, thinking off | 10 / 360 | 9 / 360 |
| Conjunto privado de tareas (30 x 3) | no ejecutado | 81 / 90 |

| Rendimiento con DFlash2 (128K prompt y memoria: una ejecucion) | Modelo | Con adaptador |
|---|---:|---:|
| Un request, coreano | 212 tok/s | 188 tok/s |
| Un request, codigo | 314 tok/s | 261 tok/s |
| Un request, ingles | 302 tok/s | 276 tok/s |
| Seis requests simultaneos, total | 779 tok/s | 734 tok/s |
| TTFT, prompt de 9K / 41K | 0,8 / 3,8 s | 0,9 / 4,1 s |
| TTFT, prompt de 128K | 12,1 s | no ejecutado |
| Memoria pico con `--max-memory 30G` | 29,0 GiB | no ejecutado |

| Mezcla de idiomas en coreano | Respuestas con letras extranjeras | Repeticion infinita |
|---|---:|---:|
| Sin LoRA | 113 / 144 | 9 / 360 |
| Con langleak-mlfix (`--lora`) | 1 / 144 | 0 / 360 |
| Solo con langleak-fix (`--lora`) | 70 / 144 | 0 / 360 |
| Solo con Multilingual-Fix v3.2 (fusionado en lm_head) | 12 / 144 | 12 / 360 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia validada en Apple Silicon: Mac Studio con M5 Ultra y 256 GB de memoria unificada; con `--max-memory 30G` la memoria pico medida fue de 29,0 GiB.
- El repositorio ocupa 34,9 GB con pesos MLX safetensors en 4 bits y 8 bits; se necesita al menos ese espacio en disco mas margen para el adaptador y el modelo borrador.
- No se ha probado en GPUs consumer NVIDIA ni en hardware no Apple; para Macs con menos de 32 GB de memoria unificada no hay mediciones.
- Despliegue: Splash 1.9.2 (probado como servidor) y oMLX (solo para el test de NLL); mlx-vlm y otros frameworks no han sido probados.
- Modelo borrador opcional incoai/Qwen4-35B-A3B-DFlash2 para decodificacion especulativa; se aplica un unico `--lora` en tiempo de ejecucion (soporte de vLLM, llama.cpp, Ollama o TGI no disponible para formato MLX).
- Latencia y throughput medidos: 212-314 tok/s en un request segun idioma, 779 tok/s agregados con seis requests simultaneos, TTFT de 0,8 s (9K) a 12,1 s (128K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prestaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 35B según nombre (no verificado) | No disponible | 0/90 rechazos, KL 0,084, 212-314 tok/s en Apple Silicon | Apache-2.0 | Hugging Face, MLX |
| nvidia/Qwen4-35B-A3B-FP4-Local | 35B/A3B según nombre | No disponible | Base cuantizada con QAD; 84/90 rechazos | Apache-2.0 | Hugging Face |
| netprojects/Qwen4-35B-A3B-FP4-Local-MLX | Igual al base | No disponible | Conversion MLX bit a bit; NLL −0,49% frente a BF16 | Apache-2.0 | Hugging Face, MLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | Igual al base | No disponible | Eliminacion de rechazos sobre pesos sin cuantizar | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El contenido de la model card reconoce que el modelo responde a peticiones que el original rechaza; la responsabilidad del uso recae en el usuario.
- Riesgo de alucinacion no cuantificado; la model card solo mide NLL y KL frente al BF16, no veracidad factual.
- Mezcla de idiomas severa en coreano sin adaptador (113/144 respuestas con caracteres extranos) y repeticion infinita en 9/360 respuestas largas sin thinking.
- No se ha probado en otros idiomas distintos del coreano, el ingles y codigo.
- El codigo de rechazo de JailbreakBench excluye la categoria de contenido sexual y no se evaluo la utilidad de las respuestas completas, solo frases de rechazo en los primeros 200 caracteres.
- Al fusionar adaptadores LoRA en los pesos de 4 y 8 bits, el redondeo puede borrar el cambio: con redondeo plano solo sobrevivio el 25% del cambio de langleak-fix.
- El modelo ha sido validado unicamente en hardware Apple Silicon con Splash 1.9.2; el comportamiento en servidores GPU o en mlx-vlm es desconocido.
- Licencia Apache-2.0 con aviso NOTICE que lista los cambios; el autor no esta afiliado a NVIDIA, Qwen, netprojects ni OpenUncensored.

## Enlaces

- Hugging Face: https://huggingface.co/junmo-k/Qwen4-35B-A3B-FP4-Local-Uncensored-MLX
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Conversion MLX: https://huggingface.co/netprojects/Qwen4-35B-A3B-FP4-Local-MLX
- Edicion de rechazos: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Adaptador langleak-mlfix: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-langleak-mlfix-LoRA
- Adaptador langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Adaptador Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Servidor Splash: https://github.com/incoai/splash
