# keptn/ripple-65b-preview-ktq

## Resumen

Ripple-65B-Preview KTQ-v1 (DFlash2 Bundled) es una cuantizacion de los pesos del modelo denso `ricursiveAI/Ripple-65B-Preview` realizada por el usuario keptn mediante el esquema KTQ-v1 (Knapsack Trellis Quant). El modelo base es un transformer causal denso de 65.000 millones de parametros y 80 capas, con atencion hibrida deslizante/global NoPE en proporcion 4:1 y una ventana de contexto nativa de 2 millones de tokens. La cuantizacion esta disenada especificamente para GPUs AMD RDNA 4 (RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB) sobre el runtime Radiance, con una asignacion de bits por tensor derivada de un Fisher bidireccional con siete tallos y bases K2.5 a K6.0.

Cada contenedor incluye el drafter especulativo DFlash2 de bloques (profundidad 15), lo que segun el autor proporciona una aceleracion de decodificacion de entre 2,8x y 3,7x. El repositorio ocupa 228,3 GB e incluye seis niveles de cuantizacion (desde 2,875 hasta 6,000 bits por peso) empaquetados en ficheros `.rad`, lo que permite elegir el equilibrio entre precision y memoria segun el numero y tamano de GPUs disponibles.

Su relevancia actual reside en que es una de las pocas cuantizaciones publicadas para un modelo de 65B orientada explicitamente a RDNA 4 y ROCm, con una escalera de fidelidad medida frente a BF16 (KLD medio, mediana, p99 y maximo) y con cifras de VRAM en servidor en vivo. La licencia del modelo base declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (RicursiveForCausalLM) con atencion hibrida deslizante/global NoPE en proporcion 4:1 |
| Parametros totales | 65.000 millones (etiqueta del modelo base Ripple-65B-Preview); el recuento detallado no disponible |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.000.000 de tokens nativos segun el autor; pools KV medidos de 105.984 a 1,9 M tokens segun tier y configuracion |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) con asignacion de bits por tensor mediante Fisher bidireccional; niveles publicados: 2,875 / 3,125 / 4,125 / 4,500 / 5,000 / 6,000 bits por peso; KV cache en `i8` o `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor nativo de Radiance); pesos cuantizados en base EXL3-v3; bundling de drafter DFlash2 en el mismo fichero |
| Libreria de inferencia | Radiance (con plugin radiance-ktq, version `ktq-2.9.0-r0.6.10` o superior) |
| Plataforma objetivo | AMD RDNA 4 (RX 9070 16 GiB, Radeon AI PRO R9700 32 GiB) sobre ROCm |
| Cuantizacion especulativa | DFlash2, drafter de bloques de profundidad 15, 2,8x-3,7x de aceleracion de decodificacion |
| Tamanos de fichero | de 25,08 GiB (m287) a 48,28 GiB (m600) |

## Arquitectura y entrenamiento

El modelo base, `ricursiveAI/Ripple-65B-Preview`, es un transformer causal denso de 80 capas con atencion hibrida deslizante/global NoPE en proporcion 4:1. El 80 % de las capas usan atencion deslizante con ventana local y el 20 % restante atencion global, lo que permite ampliar el contexto hasta 2 millones de tokens con un coste de atencion subcuadratico en la mayoria de las capas. NoPE indica la ausencia de embeddings posicionales explicitos. No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La aportacion de este repositorio es la cuantizacion KTQ-v1 aplicada a esos pesos. El esquema asigna bits por tensor mediante un Fisher bidireccional (`H_out`) con una estructura de "siete tallos" y bases de cuantizacion K2.5 a K6.0, aplicando transformadas `post.swj` y `post.c9`. El resultado se empaqueta en base EXL3-v3 y se expone a traves del runtime Radiance. Ademas, cada contenedor integra el drafter especulativo DFlash2 (`ricursiveAI/Ripple-65B-Preview-DFlash2`), que predice bloques de tokens con profundidad 15 y se ejecuta de forma adaptativa con ventana configurable (`draft-window: adaptive`, `num-speculative-tokens: auto`). El autor reporta tambien un modo `tp-wire: exact` para las ejecuciones con tensor parallel de dos vias, que elimina el error adicional en la comunicacion entre rangos.

## Capacidades

- Generacion de texto autoregresiva con contexto nativo de 2 millones de tokens en el modelo base.
- Razonamiento y generacion de codigo: capacidades inherentes a un modelo causal de 65B, aunque no se publican evaluaciones especificas en la informacion disponible.
- Decodificacion especulativa integrada mediante DFlash2 (no requiere descargar un drafter separado).
- Modo "budgeted" en el drafter: permite usar DFlash2 desactivado o activado segun el espacio de KV disponible, ya que el drafter consume memoria adicional del pool de KV.
- Soporte de tensor parallel (TP1, TP2 y configuraciones con cuatro GPUs) en el runtime Radiance.
- Soporte de KV cache cuantizada a 8 bits (`i8`) o en BF16.
- Multiples idiomas: no disponible.
- Tool calling, function calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de 65B en una unica Radeon AI PRO R9700 de 32 GB: el tier m312 ocupa 25,97 GiB de VRAM estatica y deja un pool KV de 105.984 tokens con DFlash2 activado, por lo que es el punto de entrada razonable para desarrollo y pruebas individuales sin clúster.
- Servicio de chat con contexto largo en dos R9700: el tier m450 en TP2 mantiene un pool KV de 524.288 tokens con `c=8` y llega a 715k tokens maximos, adecuado para conversaciones multi-turno con documentos extensos o refactorizaciones de repositorios completos.
- Procesado de libros o contratos completos en una sola pasada: con 2 millones de tokens nativos y tiers de 4,5 a 6 bpw en cuatro GPUs de 32 GB se alcanza un pool de 1,9 M tokens, lo que permite pasar un corpus extenso sin troceado y sin perdida de coherencia entre secciones.
- Generacion de codigo asistida con decodificacion especulativa: la combinacion de DFlash2 (2,8x-3,7x de aceleracion) y 50 a 83 tokens por segundo reduce la latencia percibida en autocompletado y bucles de edicion de codigo.
- Despliegue con tensor parallel en infraestructura ROCm ya existente: el repositorio facilita un YAML de servicio (`ripple-65b-tp2.yaml`) y recetas por tier, lo que simplifica la puesta en produccion en nodos AMD sin escribir configuracion desde cero.
- Evaluacion controlada de fidelidad de cuantizacion: la escalera KLD medida sobre 40.638 posiciones de MT-Bench permite cuantificar el impacto de cada tier (0,000317 a 0,006562 de KLD medio) y elegir el minimo aceptable para la tarea.
- Aprovechamiento de un nodo de cuatro RX 9070 de 16 GB: los tiers de 25 a 40 GiB se reparten en cuatro tarjetas, una alternativa de coste menor que las R9700 y equivalente en VRAM agregada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Los datos que si aporta el autor son de fidelidad de cuantizacion frente a la referencia BF16 (PPL = 1,8793) medida sobre 160 documentos de MT-Bench (40.638 posiciones, vocabulario completo de 100.352 tokens) en R9700 con Radiance 2.7.0.

| Tier | Tamano `.rad` | KV | TP | KL medio | KL mediana | KL p99 | Top-1 | PPL |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| m600 | 48,28 GiB | bf16 | 2 | 0,000317 | 0,000041 | 0,00293 | 99,35 % | 1,8778 |
| m600 | 48,28 GiB | i8 | 2 | 0,000330 | 0,000044 | 0,00305 | 99,34 % | 1,8780 |
| m500 | 40,86 GiB | bf16 | 2 | 0,000645 | 0,000084 | 0,00614 | 99,08 % | 1,8785 |
| m500 | 40,86 GiB | i8 | 2 | 0,000660 | 0,000087 | 0,00634 | 99,07 % | no disponible |
| m450 | 37,14 GiB | bf16 | 2 | no disponible | no disponible | no disponible | 98,93 % | no disponible |
| m312 | 26,94 GiB | bf16 | 1 | 0,006562 | no disponible | no disponible | 97,14 % | no disponible |

Rendimiento reportado por el autor en BetterBench (`300 W`, R9700):

| Tier | Tokens por segundo | Condiciones |
|---|---:|---|
| m312 | 50,1 | 300 W, 1 GPU |
| m450 | 78,1 | 300 W, TP2 |
| m500 | 83,2 | 230 W, TP2 |
| m600 | 78,3 | 230 W, TP2 |

Datos de VRAM en servidor en vivo (Radiance 2.7.0 + ktq-2.7.0-r0.6.3, DFlash2 activo, KV `i8`, embeddings en RAM del host):

| Tier | VRAM estatica por GPU | Pool KV con DFlash2 |
|---|---:|---|
| m600 (TP2) | 23,87 GiB | 380k+ tokens en 2x32 GB; 1,9 M en 4x32 GB |
| m500 (TP2) | 20,16 GiB | 600k+ tokens en 2x32 GB |
| m450 (TP2) | 18,30 GiB | 524.288 tokens a `c=8`; maximo 715k+ |
| m412 (TP2) | 16,91 GiB | 800k+ tokens en 2x32 GB |
| m312 (TP1) | 25,97 GiB | 105.984 tokens en 1x32 GB (131k sin DFlash2) |
| m287 (TP1) | 24,12 GiB | 165.840 tokens en 1x32 GB (196k sin DFlash2) |

## Requisitos de hardware

- VRAM estimada: entre 25,08 GiB (m287) y 48,28 GiB (m600) de fichero de pesos; con `token_embd.weight` en RAM del host, la VRAM estatica por tarjeta va de 16,91 GiB (m412, TP2) a 25,97 GiB (m312, TP1).
- GPU recomendadas: Radeon AI PRO R9700 de 32 GB (una unidad para m312 o m287; dos unidades en TP2 para m412 a m600) y RX 9070 de 16 GB (dos en TP2 para m287 a 25,08 GiB; cuatro en TP4 para los tiers de 34 a 48 GiB).
- Compatibilidad con GPU de consumo: si, siempre que sean RDNA 4; el repositorio esta orientado a RX 9070 y R9700. No se documenta compatibilidad con NVIDIA en esta model card.
- Opciones de despliegue: runtime Radiance con el plugin `radiance-ktq` (version `ktq-2.9.0-r0.6.10` o superior). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50,1 tokens/s con una R9700 en m312; 78,1 tokens/s en m450 TP2; 83,2 tokens/s en m500 TP2; 78,3 tokens/s en m600 TP2. Con DFlash2 activado y ventana adaptativa; el drafter consume parte del pool de KV.
- Ahorro adicional: `token_embd.weight` se fija en RAM del host (980 MiB totales, 490 MiB por rango en TP2).

## Comparativa con modelos similares

No se dispone de informacion sobre cuantizaciones comparables del mismo modelo base realizadas con otras tecnicas (por ejemplo GPTQ, AWQ o EXL2 estandar), ni de listas de terceros que permitan comparar rendimiento entre modelos. En la informacion disponible solo figura la comparacion interna entre tiers KTQ-v1 y la referencia BF16 del modelo original.

| Modelo | Tamano | Contexto | Formato | Plataforma | Licencia |
|---|---|---|---|---|---|
| Ripple-65B-Preview (BF16 original) | ~130 GB | 2 M tokens | safetensors (segun uso habitual de HF, no confirmado en la ficha) | cualquier GPU con memoria suficiente | no disponible en la ficha |
| Ripple-65B-Preview KTQ-v1 m312 | 26,94 GiB | 2 M tokens (105.984 de KV en 1x32 GB) | `.rad` | RDNA 4 / ROCm | Apache 2.0 |
| Ripple-65B-Preview KTQ-v1 m600 | 48,28 GiB | 2 M tokens (1,9 M de KV en 4x32 GB) | `.rad` | RDNA 4 / ROCm | Apache 2.0 |

## Limitaciones y advertencias

- Restriccion de plataforma: la cuantizacion y el runtime estan disenados exclusivamente para AMD RDNA 4 con ROCm; no hay informacion de funcionamiento en NVIDIA, Apple Silicon ni CPU.
- Dependencia de un runtime concreto: requiere Radiance y el plugin `radiance-ktq`, con versiones minimas indicadas; no es un formato portable como GGUF o sLLM.
- Memoria del drafter: activar DFlash2 reduce el pool de KV disponible (por ejemplo, de 196k a 165.840 tokens en m287 en una sola tarjeta); en ventanas muy largas conviene valorar el modo sin drafter.
- Riesgo de alucinacion: el autor no publica evaluaciones de calidad generativa aparte de KLD y PPL frente a BF16; la cuantizacion preserva la distribucion de salida del modelo base, pero no corrige los sesgos ni las alucinaciones de este.
- Idiomas: no se declara que idiomas soporta el modelo; la model card no incluye esta informacion.
- Licencia: la model card declara Apache 2.0, pero la ficha del modelo base no esta disponible en la informacion proporcionada; conviene verificar las condiciones del modelo base antes de uso comercial.
- Sin informacion de entrenamiento: no se describen datos, numero de tokens ni alineamiento (RLHF/DPO), lo que impide evaluar sesgos por origen de datos.
- El aviso de la model card esta escrito en ingles y no incluye una declaracion de seguridad ni de uso aceptable mas alla de la licencia.
- Los valores de VRAM y throughput corresponden a configuraciones concretas (Radiance 2.7.0, ktq-2.7.0-r0.6.3, R9700, DFlash2 activado); pueden variar con versiones del runtime y con la carga.

## Enlaces

- [keptn/ripple-65b-preview-ktq en Hugging Face](https://huggingface.co/keptn/ripple-65b-preview-ktq)
- [Modelo base ricursiveAI/Ripple-65B-Preview](https://huggingface.co/ricursiveAI/Ripple-65B-Preview)
- [Drafter ricursiveAI/Ripple-65B-Preview-DFlash2](https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2)
- [Runtime Radiance (Codeberg)](https://codeberg.org/StillDeadcode/radiance)
- [Plugin radiance-ktq (Codeberg)](https://codeberg.org/keptn42/radiance-ktq)
- [Releases y guia de instalacion de radiance-ktq](https://codeberg.org/keptn42/radiance-ktq/releases)
- [YAML de servicio de ejemplo para Ripple-65B en TP2](https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ripple-65b-tp2.yaml)
