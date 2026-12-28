# 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF es la conversion a formato GGUF del modelo cuantizado en 4 bits `4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo`, publicado por 4ltena (Altena Works) y derivado del modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4`. El problema que resuelve es la preservacion de la rejilla de cuantizacion original: en lugar de descomprimir a BF16 y recuantizar (procedimiento que degrada la perplejidad un 3,1 %-3,7 %), reempaqueta directamente los codigos 4-bit entrenados con QAT (`fractional_q4`, `group_size=256`) en bloques `Q4_1` de `ggml` (`group_size=32`), sin recuantizacion.

El artefacto contiene 731 tensores (418 en `Q4_1` y 313 en `F32`), pesa 16,23 GiB y corresponde solo a los shards 1-3 del backbone de lenguaje, excluyendo el codificador de vision opcional. El autor declara un contexto de 1M de tokens mediante un esquema de atencion hibrida SWA-2048 + Global NoPE, e incluye una plantilla de chat Jinja con soporte de esfuerzo de razonamiento. Se trata de un modelo conversacional multilingue con soporte declarado de ingles, japones y otros idiomas.

Es relevante porque demuestra un flujo de publicacion de pesos QAT nativos directamente consumibles por `llama.cpp`, evitando la perdida tipica del ciclo de-fragmentar/recuantizar, y porque permite ejecutar un modelo de 27.854.794.240 parametros en hardware de consumo con una degradacion controlada y verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida SWA-2048 + Global NoPE (inferida de la model card) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No aplica (no se declara MoE) |
| Longitud de contexto | 1.000.000 de tokens (metadatos del modelo); el ejemplo de despliegue usa `-c 16384` |
| Tipos de cuantizacion | `Q4_1` (rejilla QAT original, `group_size=32` en `ggml` derivada de `gs=256`); 313 tensores en `F32` |
| Idiomas soportados | Ingles, japones, multilingue |
| Licencia | `mitnc-1.0` (`LicenseRef-MITNC-1.0`) para la conversion GGUF y el paquete derivado de Altena Works; pesos base bajo Apache-2.0 y `USAGE_POLICY.md` |
| Formato de pesos | GGUF (`llama-cpp`) |

## Arquitectura y entrenamiento

El modelo upstream `Muse-Glimmer-1.5-30B-INT4` almacena las matrices lineales cuantizadas en formato asimetrico `fractional_q4` con `group_size = 256` y regla de descomposicion `w = (q + offset) * scale`, con `q` en el rango 0-15. Esta conversion GGUF repackea cada codigo 4-bit directamente desde el `low_nibble_even_col` original a los nibbles split-half de `Q4_1`, replicando por cada grupo de 256 pesos el valor `d = float16(scale)` y `m = float16(offset * scale)` en los 8 sub-bloques de 32 pesos de `ggml`. No hay recuantizacion intermedia.

Ademas de la reordenacion de pesos, la conversion aplica las transformaciones habituales de `muse-glimmer`: despermutacion de filas RoPE en `q_proj` y `k_proj` (`rotate_half` a intercalado de `ggml`), plegado `+1.0` en LayerNorm, sintesis de pesos QK-norm (`qk_scale_factor` / 1.0), tokenizer completo (`gpt2` / `llama4`) con `eot_token_id = 200008` y plantilla de chat Jinja incrustada con soporte de esfuerzo de razonamiento.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card si indica que el modelo se entreno con quantization-aware-training (QAT) sobre cuantizacion de 4 bits. La atencion hibrida combina ventana deslizante de 2048 tokens con capas globales sin posicionamiento explicitamente rotatorio (NoPE), lo que explica la ventana declarada de 1M de tokens con una cache KV de coste controlado.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla Jinja y soporte de `reasoning-effort` en el prompt de sistema.
- Razonamiento logico y matematico: el autor reporta pruebas verificadas de logica y aritmetica en japones (T2: paridad de divisores y filtro de primos, respuesta exacta 395).
- Seguimiento de instrucciones con salida JSON conforme a esquema en conversaciones de tres turnos y revision de estado en japones (T1 reportado como PASS).
- Planificacion de tareas y grafos: prueba T3 de planificador de tareas sobre DAG con prioridades (el detalle de resultados no aparece completo en la informacion disponible).
- Soporte declarado de tool calling y function calling: la plantilla Jinja y los tags de `llama.cpp` (`--jinja`) habilitan llamadas a funciones y agentes multi-paso.
- Capacidades multilingues con ingles y japones como idiomas explicitos.
- Modo de razonamiento mediante etiquetas think y control de esfuerzo de razonamiento en la plantilla de chat.
- Capacidad de vision disponible solo en el bundle SafeTensors (shard 4), no en este GGUF.
- Memoria jerarquica Strict Total-O(1) (Noesis-Halo) disponible en el runtime Python del bundle SafeTensors, no en `llama-cli`/`llama-server`.

## Casos de uso

- Atencion al cliente automatizada en japones: el modelo puede sostener conversaciones multi-turno actualizando requisitos por turno y devolviendo JSON valido con esquema, como muestra la prueba T1, lo que encaja en backends de chat que necesitan campos estructurados (intencion, categoria, estado).
- Enrutado y extraccion estructurada en pipelines RAG: con tool calling y una plantilla Jinja apta para `llama-server`, el modelo puede clasificar consultas y emitir llamadas a funciones de recuperacion con parametros tipados, desplegable en un endpoint compatible con OpenAI.
- Agentes de planificacion de tareas: la prueba T3 de planificador sobre DAG con prioridades indica que puede ordenar tareas con dependencias, util en orquestadores internos donde se requieren planes verificables paso a paso.
- Asistente de codigo y automatizacion local en estacion de trabajo: un GGUF `Q4_1` de 16,23 GiB cabe en dos GPU de consumo (configuracion reportada de RTX 4080 + RTX 5070 Ti) con 43 tok/s de generacion, lo que permite integrarlo en un IDE o script CLI sin conexion.
- Procesamiento de documentos largos con contexto extendido: el metadato de 1M de tokens y la atencion hibrida SWA-2048 + Global NoPE permiten resumir contratos o expedientes prolongados, aunque la configuracion practica de servidor sugiere 16384 tokens.
- Evaluacion de cuantizacion y reproducibilidad: el paquete incluye `gguf_verification.json` con el SHA-256 de cada tensor, util para auditar que una reempaquetacion QAT->`Q4_1` no reintroduce deriva de cuantizacion en pipelines de investigacion.
- Despliegue local multilingue en entornos con restricciones de red: al ser un unico GGUF consumible por `llama-cli` o `llama-server` con `--jinja`, sirve como motor de chat completo en intranets.

## Benchmarks y rendimiento

La informacion disponible no incluye resultados de MMLU, HumanEval ni GSM8K. El autor publica en cambio pruebas de ejecucion end-to-end sin modificar `Altena-Works/llama.cpp-noesis` (CUDA `sm_89;sm_120`, doble GPU RTX 4080 + RTX 5070 Ti, `-ngl 99 -c 16384 -fa on --jinja`):

| Tarea | Categoria | Resultado | Velocidad de prompt | Velocidad de generacion | Detalle de verificacion |
|---|---|---|---|---|---|
| T1: revision de estado en japones, 3 turnos | Chat multi-turno y JSON | PASS | 381-1032 tok/s | 43,4-43,8 tok/s | Actualizo requisitos entre turnos y emitio JSON valido conforme a esquema (`finish=stop`) |
| T2: paridad de divisores y filtro de primos | Logica y matematicas en japones | PASS | 1471,4 tok/s | 43,8 tok/s | Respuesta exacta 395 (10 cuadrados y suma 385) |
| T3: planificador de tareas con DAG de prioridades | Planificacion y agentes | Dato no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |
| Degradacion de perplejidad | Calidad de cuantizacion | +3,1 % a +3,7 % para el flujo de recuantizacion evitado | No aplica | No aplica | Este paquete evita esa deriva mediante repack QAT directo |

## Requisitos de hardware

- Peso del fichero: 16,23 GiB (`17.427.110.816` bytes), de los cuales 418 tensores estan en `Q4_1` y 313 en `F32`.
- VRAM estimada: aproximadamente 17-19 GB para el fichero completo con `-ngl 99` y contexto moderado; la cache KV crece con `-c`. En la configuracion verificada (`-c 16384`, `-fa on`) se ejecuto repartido en dos GPU de 16 GB.
- GPU recomendadas: H100 80 GB o A100 40 GB para holgura y contexto largo; RTX 4090 (24 GB) para el modelo completo en una sola tarjeta; configuracion de consumo verificada con RTX 4080 + RTX 5070 Ti.
- Una GPU de consumo de 16 GB no contiene el fichero completo, aunque puede parcializarse con offload por capas; una RTX 4090 o superior lo acomoda entero.
- Opciones de despliegue: `Altena-Works/llama.cpp-noesis` (`llama-cli`, `llama-server` con `--jinja` y `-fa on`), `llama.cpp` compatible, extraccion directa desde el Hub con `-hf 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF:Q4_1`.
- Latencia y throughput: 43,4-43,8 tok/s de generacion sostenida con `-c 16384` en la configuracion dual-GPU mencionada; velocidad de prefill entre 381 y 1471,4 tok/s segun la longitud y el test.
- Para la memoria jerarquica completa (Strict Total-O(1)) se requiere el bundle SafeTensors y el runtime Python `Noesis-Halo` (101,2 MiB fijos en GPU y 300-313 MiB en RAM del host segun la model card), no el GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este GGUF (`4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF`) | 27,85 mil millones | 1M declarado (16384 en pruebas) | 43 tok/s; T1 y T2 PASS; sin benchmarks publicados | `mitnc-1.0` para la conversion; base Apache-2.0 con politica de uso | Hugging Face, GGUF 16,23 GiB |
| `meta-models/Muse-Glimmer-1.5-30B-INT4` | 30B (INT4 QAT) | No disponible | No disponible | Apache-2.0 y politica de uso | Hugging Face, pesos SafeTensors |
| `4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo` | 27,85 mil millones | 1M declarado | No disponible | `mitnc-1.0` y Apache-2.0 | Hugging Face, SafeTensors; soporta memoria jerarquica Noesis-Halo y shard de vision opcional |
| Otros modelos de 30B en GGUF `Q4_1` | No disponible | No disponible | No disponible | No disponible | No se referencia ningun competidor en la informacion proporcionada |

Los datos comparativos de terceros no estan disponibles en la informacion proporcionada; la unica comparacion concreto documentada es el flujo de recuantizacion estandar, que sufre un 3,1 %-3,7 % mas de perplejidad frente al repack QAT directo de este paquete.

## Limitaciones y advertencias

- Licencia `mitnc-1.0` (`LicenseRef-MITNC-1.0`) no estandar sobre la conversion de Altena Works: hay que revisar `LICENSE` antes de uso comercial, ademas de la licencia Apache-2.0 y la `USAGE_POLICY.md` del modelo base, que prevalecen sobre los pesos subyacentes.
- El GGUF excluye el shard 4 del codificador de vision, por lo que no hay capacidades multimodales en este formato.
- El GGUF tampoco incorpora el bucle de memoria jerarquica Noesis-Halo: con `llama-cli` o `llama-server` se ejecuta el modelo puro con cache KV hibrida, y las cifras de ahorro de memoria de la model card no aplican a este despliegue.
- Los 313 tensores en `F32` no son cuantizables sin cambios adicionales; cualquier recuantizacion posterior destruye la garantia de rejilla QAT preservada.
- Riesgo de alucinacion estandar en modelos generativos: las pruebas publicadas verifican dos tareas concretas en japones, no un perfil amplio de fiabilidad.
- Cobertura de idiomas declarada explicita solo para ingles, japones y la etiqueta generica multilingue; el rendimiento en castellano no esta verificado.
- El contexto de 1M de tokens es un metadato; la configuracion validada por el autor es de 16384 tokens con `-fa on`, y ventanas mayores requieren validacion propia de memoria y calidad.
- Los resultados T1 y T2 son pruebas diseñadas por el autor del paquete, sin par de referencia independiente y con alcance limitado; no equivalen a benchmarks comparables entre modelos.
- El repositorio tiene 391 descargas y cero likes, con creacion el 25 de diciembre de 2026: el ecosistema de terceros que lo valida es minimo.
- El ejemplo de servidor debe ejecutarse con `--jinja` para activar la plantilla de chat y el modo de razonamiento; sin esa bandera el comportamiento conversacional se degrada.
- El detalle completo de la prueba T3 no esta en la informacion disponible, por lo que no puede confirmarse el rendimiento en planificacion de tareas.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF
- Modelo base de este GGUF (SafeTensors): https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo
- Modelo upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Licencia de la conversion: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/LICENSE
- Licencia upstream Apache-2.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/LICENSE-APACHE-2.0
- Politica de uso upstream: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/USAGE_POLICY.md
- Provenance y verificacion: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/gguf_verification.json
- Fichero de pesos: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/Muse-Glimmer-1.5-30B-INT4-noesis-halo-Q4_1.gguf
- Runtime Python Noesis-Halo: https://github.com/Altena-Works/Noesis-Halo
- Motor de inferencia C++17 y CUDA: https://github.com/Altena-Works/llama.cpp-noesis
