# dxchester/swift-qwen4-35b-a3b-ninfer

## Resumen

Swift Qwen4-35B-A3B — NInfer v3 es un artefacto de servicio (`.ninfer`) derivado del ajuste fino de razonamiento `ukisai/Swift-Qwen4-35B-A3B`, que a su vez parte de `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `dxchester` y su proposito es permitir la inferencia de un modelo MoE de 35B parametros totales en una GPU Tesla V100 de 32 GB (arquitectura Volta, `sm_70`), hardware que no dispone de tensor cores FP8 y que queda fuera del soporte de motores modernos como vLLM o SGLang.

El artefacto no es un checkpoint de Transformers: es un contenedor binario de 31,9 GiB con 1361 objetos que solo consume el motor `drcain1/ninfer-volta`. Incluye el modelo de texto (40 capas MoE con 256 expertos y top-8), un frontend de vision, un modulo nativo de prediccion multi-token (MTP) y un modelo borrador DFlash2 de 5 capas para decodificacion especulativa, ademas de una cabeza de propuesta Q4 de dominio completo.

Su relevancia es practica: demuestra que un MoE de 35B con contexto declarado de 262 144 tokens puede servirse en GPUs Volta de segunda mano mediante cuantizacion NVFP4 en los expertos, proyecciones FP8 con escalado por fila y una tabla PLE en NF4 ubicada en RAM de host. La licencia es Apache-2.0 en todos los pesos de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE), 40 capas, 256 expertos, top-8 |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | no disponible (top-8 sobre 256 expertos, ratio exacto no publicado) |
| Longitud de contexto | 262 144 tokens (`max_context` en la configuracion de ejemplo) |
| Tipos de cuantizacion | Expertos NVFP4, proyecciones FP8 row-scaled, tabla PLE NF4; computo FP16 en V100 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (artefacto NInfer v3, un unico fichero de 31,9 GiB); no compatible con safetensors, GGUF ni Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de 40 capas con 256 expertos y enrutamiento top-8, segun la model card del artefacto. El ajuste fino `ukisai/Swift-Qwen4-35B-A3B` esta orientado a razonamiento y conserva la capacidad de vision del modelo base. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO en el ajuste.

La innovacion tecnica del artefacto esta en el pipeline de conversion y servicio: receta `qwen4_35b_a3b_a16` con mapeo `qwen4_moe_v1` y `stored_scale_mse = g16_fp64_exhaustive_e4m3fn_v1`, que cuantiza los expertos a NVFP4 y las proyecciones a FP8 con escala por fila, mientras que la tabla PLE (embedding posicional lineal) se almacena en NF4 y se coloca en RAM de host (10,7 GiB). La decodificacion especulativa usa un borrador DFlash2 de 5 capas con ventana de 7 tokens y una cabeza de propuesta Q4 de dominio completo; como alternativa se incluye el modulo MTP nativo. En Volta no hay tensor cores FP8, por lo que el motor ejecuta pesos FP8 con computo FP16.

## Capacidades

- Generacion de texto y razonamiento: las peticiones con razonamiento activado producen tokens de razonamiento y respuestas coherentes, segun la verificacion del autor.
- Codigo y matematicas: capacidades heredadas del modelo base Qwen4, aunque no se aportan benchmarks especificos en la informacion disponible.
- Vision: incluye frontend de vision con un presupuesto de memoria configurable de 1 GiB.
- Prediccion multi-token: modulo MTP nativo y borrador DFlash2 para decodificacion especulativa.
- Contexto largo: ventana declarada de 262 144 tokens con cache KV en FP8 (unos 891 289 tokens de capacidad KV en el arranque de ejemplo).
- Multilingue: no disponible.
- Tool calling y uso agentico: no se documenta soporte explicito en la informacion proporcionada.

## Casos de uso

- Razonamiento sobre documentos largos: con 262 144 tokens de contexto, el modelo puede procesar contratos, informes tecnicos o expedientes completos en una sola pasada, evitando estrategias de troceado y recuperacion.
- Analisis de imagenes tecnicas: el frontend de vision permite extraer texto y estructura de diagramas, capturas de pantalla o documentacion escaneada, con un presupuesto de 1 GiB de memoria controlado por configuracion.
- Reutilizacion de infraestructura Volta: organizaciones con clústeres de V100 de 32 GB pueden desplegar un MoE de 35B sin migrar a A100 o H100, amortizando hardware ya instalado.
- Asistencia a desarrolladores en entornos con GPU antigua: generacion y explicacion de codigo servida localmente mediante la API compatible con `/v1/models` del motor NInfer.
- Prototipado de agentes con decodificacion especulativa: el borrador DFlash2 con ventana de 7 tokens acelera la generacion en tareas de muchos turnos cortos, con tasas de aceptacion medidas entre el 29 % y el 75 %.
- Investigacion sobre cuantizacion extrema: el artefacto sirve como referencia reproducible de NVFP4 en expertos y NF4 en PLE sobre hardware sin tensor cores FP8, con ficheros de procedencia y conversion auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento son las pruebas de humo del autor:

| Metrica | Valor |
|---|---|
| Throughput en prompts cortos (temperatura 0) | 157–358 tok/s |
| Aceptacion de DFlash2 | 29 %–75 % segun longitud de salida |
| Tiempo de arranque | ~1 minuto |
| Capacidad KV en configuracion de ejemplo | ~891 289 tokens |

## Requisitos de hardware

- GPU: Tesla V100 de 32 GB (`sm_70`) exclusivamente; el artefacto esta compilado para Volta.
- VRAM: los pesos ocupan aproximadamente 31,9 GiB en disco; el despliegue requiere que quepan en los 32 GB de la V100 junto con la cache KV en FP8.
- RAM de host: unos 11 GiB adicionales para la tabla PLE; minimo 64 GiB de RAM de sistema, recomendado 128 GiB.
- Software: CUDA 12.8 o 12.9 (CUDA 13 no compila `sm_70`); el motor se construye con `cmake --preset v100-release`.
- Despliegue: solo mediante `ninfer-serve` del repositorio `drcain1/ninfer-volta`, rama `volta`. No es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Concurrencia: `max_concurrency = 4` en la configuracion de referencia, con `prefill_chunk = 4096` y CUDA graphs activados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| swift-qwen4-35b-a3b-ninfer (este) | 35B MoE, top-8 | 262 144 | `.ninfer` | V100 32 GB (`sm_70`) | Apache-2.0 |
| yyrgzn/Swift-Qwen4-35B-A3B-FP8-ninfer-v3 | 35B MoE | no disponible | `.ninfer` v3 | `sm_89` (Ada, RTX 4090) | Apache-2.0 |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE | no disponible | safetensors (checkpoint original) | GPUs con soporte de Transformers | Apache-2.0 |

La comparativa se limita a los artefactos y el modelo base citados en la model card; no se dispone de datos de rendimiento comparativos entre ellos.

## Limitaciones y advertencias

- El artefacto solo funciona con el motor NInfer en GPUs Volta; no es portable a otros runtimes ni a arquitecturas posteriores sin reconversion.
- La V100 carece de tensor cores FP8: los pesos FP8 se ejecutan con computo FP16, lo que limita el rendimiento frente a GPUs Ada o Hopper.
- La aceptacion de DFlash2 puede degradarse porque el borrador procede del modelo base y no del ajuste fino; el autor recomienda cambiar a `backend = "mtp"` con `draft_tokens = 3` si la decodificacion es lenta.
- El ajuste fino Swift produce a veces rechazos enlatados ante instrucciones del tipo "responde exactamente con..."; es comportamiento del modelo, no un defecto de conversion.
- No se documentan sesgos conocidos, tasas de alucinacion ni cobertura idiomatica; estos datos no estan disponibles.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de los pesos originales siguen siendo de Qwen, UkisAI y RadixArk, y el artefacto es una obra derivada sin aval de dichos autores.
- Al ser un artefacto binario unico, la verificacion de integridad depende del SHA-256 publicado; conviene comprobarlo antes del despliegue.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/dxchester/swift-qwen4-35b-a3b-ninfer
- Modelo base del ajuste fino: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Companero DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor de inferencia: https://github.com/drcain1/ninfer-volta
- Artefacto alternativo para Ada (`sm_89`): https://huggingface.co/yyrgzn/Swift-Qwen4-35B-A3B-FP8-ninfer-v3
