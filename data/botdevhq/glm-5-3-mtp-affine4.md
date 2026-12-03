# botdevhq/GLM-5.3-mtp-affine4

## Resumen

GLM-5.3-mtp-affine4 es un cabezal de borrador (draft head) de decodificacion especulativa por prediccion multi-token (MTP) extraido del modelo base zai-org/GLM-5.3, publicado por el usuario botdevhq. No es un modelo de lenguaje autonomo, sino un componente de 5,6 GB que se acopla al modelo completo de 744B parametros cuantizado a 4 bits para acelerar la inferencia mediante decodificacion especulativa exacta en Apple Silicon. El repositorio tiene un tamano total de 6,0 GB y esta pensado para usarse con el servidor de inferencia botdevhq/mlx-serve, un fork de mlx-serve de David Dalcu.

El draft head contiene los pesos de la capa 78 del modelo original (32 tensores, revision ba32f8c19c87), con los expertos enrutados cuantizados en affine 4 bits con group_size=64. La arquitectura subyacente es glm_moe_dsa (Mixture of Experts con atencion latente dispersa), y la libreria de ejecucion es MLX, orientada especificamente a Apple Silicon. Su relevancia radica en que permite ejecutar un modelo de 744B parametros en un unico Mac Studio de 512 GB con velocidades de decodificacion de 48-58 tok/s, frente a los 27 tok/s sin borrador, manteniendo fidelidad bit-exacta respecto a la decodificacion serial.

La licencia es la Z.AI GLM-5.3 License (etiquetada como "other" con license_name glm-5.3), heredada del modelo base. El modelo fue creado el 28 de noviembre de 2026 y actualizado el 1 de diciembre de 2026, con 283 descargas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (MoE con atencion latente dispersa), draft head MTP de la capa 78 |
| Parametros totales | 5,6 GB de pesos en el draft head (modelo base completo: 744B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado en el servidor de inferencia) |
| Tipos de cuantizacion | Affine 4 bits, group_size=64 (expertos enrutados); el modelo base acompanante es 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Z.AI GLM-5.3 License (license_name: glm-5.3, license: other) |
| Formato de pesos | safetensors (mtp-residents.safetensors, 32 tensores) |
| Libreria de ejecucion | MLX (Apple Silicon) |
| Modelo base | zai-org/GLM-5.3 (relacion: quantized) |
| Salida maxima | 32.768 tokens |
| Tamano del repositorio | 6,0 GB |

## Arquitectura y entrenamiento

El draft head es un componente MTP (Multi-Token Prediction) que predice varios tokens por paso de decodificacion, verificado de forma exacta contra el modelo objetivo. Se extrae de la capa 78 del GLM-5.3 original y contiene 32 tensores, con los expertos enrutados cuantizados en affine 4 bits con group_size=64. La arquitectura del modelo base es glm_moe_dsa, un Mixture of Experts con atencion latente dispersa y 75 capas MoE enrutadas (segun los datos de rendimiento del autor). El draft head se combina opcionalmente con un borrador paralelo de difusion por bloques (DFlash2, de incoai) para formar un modo hibrido de decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica principal es la decodificacion especulativa exacta: el autor reporta cero diferencias (0 diffs) entre la decodificacion con borrador y la decodificacion serial sin borrador, tanto en modo greedy T=0 como en muestreo estocastico con semilla, lo que garantiza fidelidad bit-exacta. El repositorio incluye un archivo SHA256SUMS para verificacion de integridad y un config.json con metadatos del hub.

## Capacidades

- Decodificacion especulativa exacta: acelera la generacion del modelo base GLM-5.3 de 744B sin alterar la salida (0 diffs verificados frente a decodificacion serial).
- Prediccion multi-token (MTP) con profundidad configurable (mtp_depth=3 en la configuracion medida).
- Modo hibrido MTP + DFlash2: combina el borrador MTP con un borrador de difusion por bloques para maximizar el throughput.
- Decodificacion concurrente por lotes (batched spec): soporta hasta 4 slots concurrentes con verificacion bit-exacta.
- Reutilizacion de prefijos en cache: reutiliza prefijos calidos en conversaciones alternas (TTFT de 0,13 s frente a 0,79 s en frio).
- Generacion con esquema JSON y modo think: soporta response_format con esquemas estrictos y json_object bajo decodificacion especulativa restringida.
- Prefill de prompt en frio: hasta 982 tok/s exactos y 1.030 tok/s con INT8 opt-in en prompts de 8K, y 961 tok/s en 32K.
- No es un modelo autonomo: no genera texto por si mismo; requiere el modelo base de 744B y el servidor mlx-serve.

## Casos de uso

- Aceleracion de inferencia de GLM-5.3 en Apple Silicon: desplegar el modelo completo de 744B en un Mac Studio de 512 GB usando este draft head para pasar de 27 tok/s a 48-58 tok/s en decodificacion de un solo usuario, sin perder fidelidad en la salida.
- Servicio de chat multi-turno con concurrencia: configurar max_slots=4 y kv_pool_gib=24 para atender hasta 4 conversaciones simultaneas con decodificacion especulativa por lotes, alcanzando 52,7-62,2 tok/s agregados y reutilizando prefijos calidos para reducir el TTFT a 0,13 s en conversaciones alternas.
- Generacion de codigo estructurado: aprovechar el pico de 58 tok/s en codigo estructurado y el soporte de esquemas JSON estrictos (46,6 tok/s con esquema estricto) para pipelines de generacion de codigo con formato garantizado.
- Salidas con formato JSON garantizado: usar response_format con json_object (55,2 tok/s, 1,81x) para integraciones que requieren respuestas parseables por maquina, como APIs o sistemas de extraccion de datos.
- Razonamiento con modo think: emplear la decodificacion especulativa restringida con etiquetas think (41,5-43,3 tok/s agregados, 1,37-1,43x) en tareas que requieren cadenas de razonamiento largas.
- Procesamiento de documentos de contexto largo: con una ventana de 262.144 tokens y prefill de 961-1.030 tok/s en prompts de 32K, procesar documentos extensos o bases de codigo completas en una sola pasada.
- Investigacion en decodificacion especulativa: usar el repositorio como referencia reproducible para estudiar tecnicas MTP, verificacion exacta y decodificacion hibrida con borradores de difusion.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M5 Ultra (512 GB) con el modelo base mlx-community/GLM-5.3-4bit completo y mlx-serve v26.11.4-botdev.5, greedy T=0:

| Metrica | Metodo | Resultado medido |
|---|---|---|
| Decodificacion de un usuario (con borrador, hibrido MTP Q4 + DFlash2 Q4) | mtp_depth=3, mtp_quant4=true, dflash_bits=4, dflash_block_size=8, hybrid_drafter=true | 48-58 tok/s (hasta 58 en codigo estructurado) |
| Decodificacion de un usuario (sin borrador) | Mismo pack 744B, drafting off | 27 tok/s |
| Decodificacion especulativa por lotes (N=2 / N=3 / N=4) | max_slots=4, kv_pool_gib=24, max-concurrent 4 | 52,7 / 58,3 / 61,8-62,2 tok/s agregados (2,3x) |
| Esquema JSON y modo think | Argmax-first constrained spec | 41,5-43,3 tok/s agregados (1,37-1,43x); 46,6 esquema estricto; 55,2 json_object (1,81x) |
| Reutilizacion de prefijo calido (4 chats alternos) | 4 chats de ~550 tokens, parked-slot reuse | 0,13 s TTFT (0,79 s en frio) |
| Prefill de prompt en frio (8K exacto / 8K INT8 / 32K) | Resident NAX MoE prefill + MLA dequantizado, 0% cacheado | 982 tok/s / 1.030 tok/s / 961 tok/s |
| Fidelidad de salida | Verificacion exacta por filas frente a decodificacion serial | 0 diffs (bit-exacto greedy, solo, por lotes y JSON) |
| Huella de memoria | Contexto 262.144, salida 32.768, pool KV de 24 GiB, 75 capas MoE + MTP Q4 + DFlash2 Q4 residentes | ~407-409 GiB pico (bajo el techo seguro de 444 GiB en 512 GB) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor reporta una huella pico de ~407-409 GiB con contexto de 262.144 tokens, salida de 32.768 y pool KV de 24 GiB para 4 slots, bajo un techo seguro de 444 GiB en un equipo de 512 GB.
- Hardware medido: Apple M5 Ultra con 512 GB de RAM unificada (Mac Studio). Requiere macOS 26.2 o superior y Xcode 26.2 o superior con Metal Toolchain.
- GPU dedicadas: no disponible; el modelo esta disenado exclusivamente para Apple Silicon mediante MLX, no para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo; requiere un Mac con memoria unificada de al menos ~448 GB para la configuracion medida.
- Despliegue: botdevhq/mlx-serve (fork MIT de ddalcu/mlx-serve), con compilacion via Zig (ReleaseFast) y scripts de empaquetado (glm53_pack.py snapshot) para construir el snapbank de copia cero (~41 s en SSD de Mac Studio, pack residente de 9,9 GB y manifiesto de 4,6 MB).
- Throughput y latencia: 48-58 tok/s en decodificacion individual, 52,7-62,2 tok/s agregados con 2-4 slots concurrentes, 961-1.030 tok/s de prefill en 8K-32K, TTFT de 0,13 s con prefijo calido.
- Componentes adicionales: modelo base mlx-community/GLM-5.3-4bit (rev 81ad9b73c618) y, opcionalmente, el borrador DFlash2 de incoai (rev 8f02251dc71a).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El modelo mas directamente relacionado es su base zai-org/GLM-5.3 (744B), del que este repositorio es una cuantizacion parcial de la capa MTP, pero no se han facilitado datos de rendimiento de otros draft heads o modelos comparables para establecer una tabla de comparacion con cifras verificables.

## Limitaciones y advertencias

- No es un modelo autonomo: es un draft head de 5,6 GB que solo funciona acoplado al modelo base GLM-5.3 de 744B y al servidor mlx-serve; no puede usarse para generar texto por si solo.
- Dependencia de hardware: exclusivo para Apple Silicon con MLX; no es compatible con CUDA, GPUs dedicadas ni despliegues en la nube basados en NVIDIA.
- Requisitos de memoria extremos: la configuracion medida necesita ~407-409 GiB de RAM unificada, lo que limita su uso a equipos de 512 GB.
- Dependencia de versiones concretas: los datos de rendimiento se midieron con revisiones especificas del modelo base (81ad9b73c618), del borrador DFlash2 (8f02251dc71a) y de mlx-serve (v26.11.4-botdev.5); otras versiones pueden no reproducir los resultados.
- Licencia: la Z.AI GLM-5.3 License (license: other) puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de cualquier despliegue en produccion.
- Idiomas soportados: no disponible; no se ha publicado informacion sobre cobertura linguistica en este repositorio.
- Sesgos y alucinacion: no disponible; no se han publicado evaluaciones de sesgo ni tasas de alucinacion, y al heredar el comportamiento del modelo base, los riesgos de este se trasladan al uso conjunto.
- Fidelidad condicionada: la garantia de 0 diffs esta vinculada al modo de verificacion exacta del servidor mlx-serve; otras implementaciones de decodificacion especulativa no ofrecen esa garantia.
- Repositorio con bajo soporte comunitario: 0 likes y 283 descargas, mantenido por un unico autor (botdevhq); no hay garantias de mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/botdevhq/GLM-5.3-mtp-affine4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Modelo base cuantizado 4 bits: https://huggingface.co/mlx-community/GLM-5.3-4bit
- Borrador DFlash2 opcional: https://huggingface.co/incoai/GLM-5.3-DFlash2
- Servidor de inferencia: https://github.com/botdevhq/mlx-serve
- Fork original de mlx-serve: https://github.com/ddalcu/mlx-serve
