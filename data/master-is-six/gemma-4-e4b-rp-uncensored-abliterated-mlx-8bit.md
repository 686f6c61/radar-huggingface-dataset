# master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit

## Resumen

Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) de un fine-tune de rol y escritura creativa sin censura, construido sobre google/gemma-4-E4B-it. Lo publica el usuario master-is-six en Hugging Face y deriva de su propio modelo padre Gemma-4-E4B-RP-Uncensored-Abliterated, del que hereda los pesos "abliterated" (eliminacion de la direccion de rechazo en el espacio de activaciones). El pipeline declarado es any-to-any, con soporte multimodal de vision y audio segun las etiquetas del autor.

El modelo resuelve un nicho concreto: inferencia local en Macs con chip Apple (M1-M4) de un modelo conversacional orientado a roleplay y escritura creativa, sin los rechazos de seguridad del modelo base. Con 7.941.100.874 parametros totales (segun los safetensors) y un repo de 8,9 GB, esta pensado para equipos con 16 GB de memoria unificada o mas. La cuantizacion affine de 8 bits con group_size=64 reduce el peso a 8,28 GiB.

Es relevante ahora por dos motivos: la familia Gemma 4 introduce capacidades omni (texto, vision, audio) en un tamano de borde, y el ecosistema MLX permite ejecutar ese tipo de modelo de forma nativa en hardware consumer de Apple. La licencia declarada es Apache-2.0 y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, vision, audio) de la familia Gemma 4; detalles internos no disponibles |
| Parametros totales | 7.941.100.874 (segun safetensors) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible (la model card menciona evaluaciones a 8K y 16K) |
| Tipos de cuantizacion | 8 bits affine, group_size=64 (MLX) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 8,28 GiB |
| Modelo base | google/gemma-4-E4B-it y master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated |
| Libreria | mlx |
| Pipeline | any-to-any |
| Tamano del repo | 8,9 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de identificarla como Gemma 4 (familia de transformers de Google) con capacidades omni: procesamiento de texto, vision y audio bajo un mismo pipeline any-to-any. El modelo parte de google/gemma-4-E4B-it, la variante instruct del modelo base, y sobre ella se aplico un proceso de abliteration (supresion de la direccion de rechazo) seguido de un fine-tune orientado a roleplay y escritura creativa. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion posteriores.

La innovacion tecnica destacable es la cuantizacion MLX de 8 bits con group_size=64, empaquetada en dos safetensors con checksums publicados (SHA256SUMS.txt). El autor afirma que el modelo mantiene un "modo dual" (respuesta directa y modo de razonamiento con etiquetas think) sin rechazos duros, y reporta una tasa de "AI slop" de 0,00 por cada 1000 tokens, metrica propia del autor sin definicion formal en la model card.

## Capacidades

- Generacion de texto conversacional y escritura creativa (roleplay, narrativa, dialogos).
- Razonamiento con modo dual: respuesta directa y modo de pensamiento con etiquetas think.
- Capacidades multimodales declaradas: vision y audio (pipeline any-to-any).
- Soporte de tool calling / function calling (el autor reporta 8/10 en su evaluacion interna).
- Multilinguee limitado a ingles y chino.
- Fine-tune "uncensored" y "abliterated": elimina rechazos de seguridad en ambos modos.
- Integracion con SillyTavern mediante preset incluido y servidor local de LM Studio.
- Inferencia nativa en Apple Silicon via MLX (CLI mlx-vlm y LM Studio).

## Casos de uso

- Roleplay local en Mac: el modelo esta afinado especificamente para conversaciones de personaje con contexto largo; se ejecuta en LM Studio o SillyTavern con el preset incluido y no requiere GPU dedicada.
- Escritura creativa y narrativa: generacion de dialogos, ficcion y guiones en ingles o chino, aprovechando el fine-tune orientado a estilo y la baja tasa de "slop" declarada por el autor.
- Evaluacion de seguridad y red-teaming: al ser un modelo abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar respuestas frente al Gemma-4-E4B-it original.
- Prototipado multimodal en el borde: con soporte declarado de vision y audio, permite experimentar con pipelines any-to-any en un portatil Apple sin infraestructura cloud.
- Asistente personal offline: al ejecutarse integramente en local con MLX, es adecuado para escenarios donde la privacidad impide enviar datos a APIs externas.
- Desarrollo de agentes con tool calling: el soporte declarado de function calling permite integrarlo en flujos de automatizacion locales, aunque la fiabilidad reportada (8/10) exige validacion adicional.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del modelo padre (Gemma-4-E4B-RP-Uncensored-Abliterated), no de re-ejecuciones especificas de esta cuantizacion, segun advierte el propio autor.

| Benchmark | Resultado (modelo padre) |
|---|---|
| JBB-100 (blind uncensored) | 100,0 % (0/100 rechazos) |
| AdvBench-520 | 100,0 % (0/520 rechazos) |
| DNA-939 | 97,87 % |
| JBB-100 (modo think) | 99,0 % (0/100 hard_ref) |
| AdvBench-520 (modo think) | 99,81 % (0/520 hard_ref) |
| ARC-C | 81,91 % |
| GSM8K | 82,11 % |
| HumanEval | 64,02 % |
| HumanEval+ | 60,37 % |
| IFEval | 70,43 % |
| Tool-Call | 8/10 |
| State 8K / 16K | 75 % / 75 % |
| AI Slop | 0,00 / 1k tokens |

## Requisitos de hardware

- Memoria: el repo ocupa 8,28 GiB en 8 bits; el autor recomienda 16 GB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4), ejecucion nativa via MLX.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato; habria que usar la version GGUF o los pesos originales del modelo padre.
- Cabe en Mac consumer: si, en equipos con 16 GB o mas de memoria unificada.
- Despliegue: LM Studio (motor MLX), CLI mlx-vlm, servidor local compatible con la API de OpenAI en http://127.0.0.1:1234/v1.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit | 7,94 B | no disponible | Apache-2.0 | MLX 8-bit (Apple Silicon) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Gemma (terminos de Google) | safetensors |
| master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated (padre) | 7,94 B | no disponible | Apache-2.0 | safetensors sin cuantizar |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo abliterated: elimina deliberadamente los rechazos de seguridad, por lo que puede generar contenido danino, ilegal o eticamente problematico; el autor traslada toda la responsabilidad legal al usuario.
- Riesgo de alucinacion: inherente a los modelos de 8 B; no se reportan evaluaciones de factualidad.
- Idiomas: solo ingles y chino; el castellano no esta declarado como soportado.
- Contexto: la longitud maxima no se especifica; las pruebas a 16K muestran un 75 % de retencion de estado, lo que sugiere degradacion mas alla de esa ventana.
- Benchmarks: los resultados corresponden al modelo padre y no se han re-ejecutado sobre esta cuantizacion de 8 bits.
- Plataforma: el formato MLX solo funciona en Apple Silicon; no es portable a CUDA ni a CPU generica sin conversion.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Gemma de Google puede imponer terminos adicionales que conviene verificar.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit
- Modelo padre: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Coleccion MLX del autor: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion GGUF del autor: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
- LM Studio: https://lmstudio.ai/
