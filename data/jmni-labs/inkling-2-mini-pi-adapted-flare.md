# JMNI-Labs/Inkling-2-Mini-pi-adapted-FLARE

## Resumen

Inkling 2 Mini `pi-adapted` FLARE es un paquete de inferencia optimizado, publicado por JMNI-Labs, que sirve el modelo multimodal `thinkingmachines/Inkling-2-Mini` con un adaptador LoRA de agente de codigo (RL) ya fusionado. El paquete esta empaquetado para el motor de inferencia NVIDIA HyperFlare y esta afinado especificamente para una unica GPU RTX 5090 (arquitectura GB202, SM120, 32 GiB de VRAM), preservando la precision del checkpoint original en BF16 y MXFP8/NVFP4.

El modelo subyacente es un transformer con mezcla de expertos (MoE) de tipo "looped-transformer", con capacidades de razonamiento, codigo, agentes y vision (pipeline `image-text-to-text`). El paquete incorpora decodificacion especulativa mediante un drafter de difusion por bloques de 5 capas (IncoAI DFlash2) que genera 7 tokens borrador por ronda, ademas de kernels especificos para SM120 (atencion relativa 4D-TMA, Split-K QKV, `situ_moe`).

La relevancia de este lanzamiento es practica: demuestra que un modelo MoE multimodal con contexto de hasta 1M tokens puede servirse en una GPU de consumo con cuantizacion NVFP4 de pesos y de cache KV, alcanzando mas de 1.500 tok/s agregados a concurrencia 16. El repositorio ocupa 20 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con "looped-transformer" (modelo base Inkling-2-Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | BF16 (lm_head sin perdida), MXFP8 (capas L20-23), NVFP4 (expertos y cache KV `nvfp4_4o6k`), NVFP4 para el drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete Flare (checkpoint con pesos BF16/MXFP8/NVFP4); no se indica GGUF ni safetensors sueltos |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y una variante "looped-transformer", segun las etiquetas del repositorio. Sobre el se ha fusionado un adaptador LoRA de agente de codigo entrenado con RL (`harness-hub/Inkling-2-Mini-pi-adapted`), con rango `r=32`, `alpha=64` y escala `2.0`, que afecta a 96 proyecciones de atencion y deja 1.148 tensores intactos; el delta relativo L2 maximo es de `0.002017` y el medio de `0.001525`, lo que indica una modificacion muy contenida del modelo original.

El paquete FLARE anade optimizaciones de inferencia para SM120: kernels `b12x.moe.situ_moe` con escalas CSF inline sin perdida, atencion relativa 4D-TMA, decodificacion Split-K QKV en Tensor Cores, `VecResidualMixKernel`, commit de verificacion por lotes y poda de cubins. La decodificacion especulativa corre a cargo de un drafter de difusion por bloques de 5 capas (`incoai/Inkling-2-Mini-DFlash2`) que propone 7 tokens por ronda, con cuantizacion NVFP4 de la cabeza del drafter. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo modo de razonamiento en streaming (segun la suite de pruebas del servidor).
- Generacion de codigo, con un adaptador especifico de agente de codigo fusionado.
- Matematicas: verificado con GSM8K (190/200) y MATH20/HARD10 (30/30).
- Vision: pipeline `image-text-to-text`, con soporte de hasta 4 imagenes en el paquete.
- Tool calling / function calling: probado en la suite del servidor Flare (5/5 PASS).
- Capacidades de agente: adaptador `pi-adapted` orientado a agentes de codigo.
- Contexto largo: recuperacion exacta tipo needle-in-a-haystack hasta 766K tokens.
- Concurrencia: hasta 16 sesiones simultaneas con aislamiento verificado (8/8 PASS, 0 fugas).
- Multilingue: no disponible.

## Casos de uso

- Agente de codigo en produccion: el adaptador LoRA de agente de codigo fusionado y el soporte de tool calling permiten integrar el modelo en pipelines de CI/CD para generar parches, revisar diffs o resolver tareas de refactorizacion de forma autonoma.
- Asistente de programacion interactivo en estacion de trabajo: con 505 tok/s medianos en modo Coding Peak sobre una RTX 5090, es viable como copiloto local de baja latencia sin depender de la nube.
- Analisis de repositorios completos: la ventana de 1M tokens y la recuperacion exacta hasta 766K permiten cargar arboles de codigo o documentacion extensa y hacer preguntas sobre ellos en una sola pasada.
- Atencion al cliente multimodal: el pipeline `image-text-to-text` y la concurrencia de 16 sesiones con aislamiento permiten gestionar conversaciones multi-turno con capturas o imagenes adjuntas.
- Procesamiento por lotes de documentos largos: el prefill de 20.000-23.000 tok/s en contextos de 32K-64K hace rentable el resumen y la extraccion de informacion de contratos, informes o expedientes extensos.
- Razonamiento matematico verificado: los resultados de 30/30 en MATH20/HARD10 y 95% en GSM8K lo hacen adecuado para tutoria o generacion de soluciones paso a paso con verificacion.
- Despliegue en hardware de consumo: al caber en una RTX 5090 con 18,6 GiB de pesos y 9,77 GiB de cache KV, permite prototipar agentes multimodales en una sola maquina.

## Benchmarks y rendimiento

Rendimiento de decodificacion agregado (tok/s, LIL Bench 0.8.0, RTX 5090, contexto KV de 917.504 tokens):

| Contexto \ Concurrencia | C=1 | C=4 | C=8 | C=16 |
|---|---:|---:|---:|---:|
| 0 | 258,6 | 678,7 | 1.068,4 | 1.590,0 |
| 8k | 267,9 | 669,1 | 1.061,5 | 1.507,3 |
| 32k | 252,7 | 639,9 | 994,2 | 1.385,4 |

Coding Peak (5 ejecuciones secuenciales C=1): mediana 505,2 tok/s, media 504,9 tok/s, maximo 530,4 tok/s, minimo 481,9 tok/s, 0 ejecuciones con salida CJK espuria.

Prefill (peticiones Scout):

| Contexto | Tokens | TTFT (s) | Prefill cliente (tok/s) |
|---|---:|---:|---:|
| 8k | 8.191 | 0,50 | 16.298 (23.400 en caliente) |
| 32k | 32.291 | 1,51 | 21.436 (22.916 en caliente) |
| 64k | 64.433 | 3,16 | 20.418 |

Calidad y cualificacion:

| Prueba | Resultado | Notas |
|---|---|---|
| GSM8K emparejado 200 items (t=0, C=16) | 190/200 (95,0%) | +1,5 pp frente a control FP8 KV; 2.033,8 tok/s agregados |
| MATH20 / HARD10 | 30/30 (100%) | Verificacion exacta greedy |
| Needle-in-a-Haystack (8K-766K) | 21/21 PASS | Recuperacion exacta hasta 766K tokens |
| Aislamiento entre sesiones (C=8) | 8/8 PASS | 0 fugas |
| Suite de servidor y vision | 5/5 PASS | Concurrencia, streaming, reuso de prefijo, tool use, vision |

## Requisitos de hardware

- VRAM: 21,02 GiB cargados (18,6 GiB de pesos) mas 9,77 GiB de cache KV para 917.504 tokens; el conjunto cabe en los 32 GiB de una RTX 5090.
- GPU recomendada: NVIDIA RTX 5090 (GB202, SM120); los kernels estan compilados para SM120, por lo que otras arquitecturas no estan soportadas por este paquete.
- GPU de consumo: si, en RTX 5090. En tarjetas con menos de 32 GiB no cabria con el contexto maximo configurado.
- Despliegue: motor NVIDIA HyperFlare (`flare run`), con revision `gb202-tp1`; incluye verificacion de firma del publicador JMNI-Labs.
- Arranque en frio: 5,35 s.
- Latencia y throughput: TTFT de 0,50 s a 8K y 3,16 s a 64K; decodificacion de 258,6 tok/s (C=1) a 1.590 tok/s (C=16).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Paquete ligado a hardware: los kernels y la configuracion estan afinados exclusivamente para SM120 (RTX 5090, GB202); no es portable a otras GPU sin recompilacion.
- Firma de publicador: en ejecucion no interactiva es necesario aceptar explicitamente la clave del publicador JMNI-Labs, lo que anade un paso de configuracion.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- Riesgo de alucinacion inherente a los modelos generativos; los benchmarks de matematicas no eliminan este riesgo en dominios abiertos.
- El adaptador LoRA fusionado esta orientado a agentes de codigo; su efecto sobre otras tareas no esta medido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del drafter por si imponen restricciones adicionales.
- El contexto maximo de 1M tokens consume 9,77 GiB de cache KV; reducirlo es necesario si se comparte la GPU con otros procesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JMNI-Labs/Inkling-2-Mini-pi-adapted-FLARE
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA fusionado: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor de inferencia HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
