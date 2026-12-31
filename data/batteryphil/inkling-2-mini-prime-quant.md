# batteryphil/Inkling-2-Mini-PRIME-Quant

## Resumen

Inkling-2-Mini PRIME-Quant es una cuantizacion experimental del modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE de 26,4 mil millones de parametros con arquitectura de "looped transformer" de tres pasadas. El trabajo lo publica el usuario batteryphil en Hugging Face bajo licencia Apache 2.0, e incluye el runtime de inferencia PRIME-Quant, kernels Triton y varios checkpoints cuantizados en 2 y 4 bits.

El objetivo principal es permitir ejecutar el modelo completo (100 % residente) en una unica GPU de consumo de 12 GB o 16 GB, tanto en NVIDIA CUDA como en AMD ROCm, sin offload a CPU. Frente al checkpoint oficial del modelo base, que ocupa 20,16 GB en NVFP4+MXFP8 y recomienda 32 GB o mas de VRAM, PRIME-Quant reduce el almacenamiento hasta 8,83 GB con variantes de 2 bits y hasta 11,97 GB con variantes de 3 o 4 bits, manteniendo una calidad medida cercana al modelo base en tareas de codigo.

Es relevante ahora porque demuestra que modelos MoE de escala 26B pueden desplegarse localmente en tarjetas de gama media con ventanas de contexto de hasta 16K tokens y una velocidad de decodificacion de 52 a 57 tok/s (hasta 82,8 tok/s en la variante optimizada), todo con una API compatible con OpenAI y soporte nativo de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con looped-transformer de 3 pasadas (Inkling-2) |
| Parametros totales | 26,39B (modelo base); 26,35B cuantizados (99,85 %) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 16K en 16 GB de VRAM; 4K recomendado en 12 GB |
| Tipos de cuantizacion | 2-bit (2,50 bpw) y 4-bit (4,50 bpw) con escalas con signo; variantes p3_loop12, loop_top8, maxcomp_v2 y maxcomp |
| Idiomas soportados | Ingles y multilingue (segun tags del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors + FastKAN bridge (.pt) + runtime Python/Triton |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repo | 40,5 GB |
| Descargas / likes | 395 / 4 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una innovacion estructural clave: un nucleo bucleado de 12 capas ejecutado en tres pasadas (looped-transformer), lo que introduce el equivalente a una profundidad efectiva mayor sin aumentar el numero de parametros. La cuantizacion PRIME-Quant comprime el 99,85 % de los parametros del modelo base (26,35B de 26,39B) usando formatos de 2 bits a 2,50 bpw y de 4 bits a 4,50 bpw con escalas con signo.

El runtime esta implementado en Triton puro con un motor de ejecucion unico basado en grafos HIP o CUDA, e incluye un "KAN Bridge" opcional (FastKAN de 7 MB en la variante p3_loop12) para reforzar el razonamiento. En cuanto a datos de entrenamiento (numero de tokens, composicion del dataset, RLHF o DPO), la informacion disponible no detalla estos extremos; solo se describe la cuantizacion y el runtime. El checkpoint oficial del base se distribuye en NVFP4+MXFP8 (20,16 GB), y PRIME-Quant reempaqueta esos pesos en los formatos de menor bit depth descritos.

## Capacidades

- Generacion de texto conversacional y multilingue (ingles principal y soporte multilingue declarado).
- Razonamiento potenciado mediante el KAN Bridge opcional y etiquetas think para modo de pensamiento.
- Generacion de codigo, con calidad verificada en Python y C++ (97,5 % Top-1 en Python en la variante loop_top8).
- Tool calling y function calling nativo en formato OpenAI (finish_reason "tool_calls", normalizacion de historial con role "tool").
- Soporte de agentes multi-paso, validado en un harness de codigo tipo SWE proxy (16 tareas, 84,38 % en p3_loop12).
- Servidor API compatible con OpenAI: /v1/models y /v1/chat/completions con stream SSE y campo reasoning_content.
- Vision textual (tags image-text-to-text en el repo), aunque la model card se centra en texto y codigo.
- Ejecucion en 12 GB y 16 GB de VRAM sin offload a CPU, en CUDA y ROCm.

## Casos de uso

- Agente de programacion local: servir el modelo con --serve y conectarlo a Pi, Cursor, Cline, Continue u Open WebUI mediante la API compatible con OpenAI; el soporte nativo de tool_calls permite ciclos de edicion y ejecucion de codigo sin servicios externos.
- Autocompletado y generacion de codigo en editor: la variante loop_top8 logra 97,5 % de Top-1 en Python con 10,87 GB, lo que cabe en una GPU de 16 GB y ofrece baja latencia para flujos interactivos.
- Asistente de atencion al cliente multilingue: la ventana de 16K tokens en 16 GB permite conversaciones multi-turno largas con historial completo y role tool para consultas a bases de datos mediante function calling.
- Despliegue en estacion de trabajo de 12 GB: la variante maxcomp_v2 (8,83 GB, 56,6 tok/s) cabe en tarjetas como RTX 3060 12 GB o RX 6700 XT, habilitando inferencia local para prototipado y demos.
- Evaluacion de agentes de codigo en entornos aislados: el harness incluido y el KAN Bridge permiten reproducir tareas SWE-proxy en local sin depender de APIs de nube.
- Replicacion de investigacion en cuantizacion: al publicarse el codigo de PRIME-Quant en GitHub, investigadores pueden reproducir las metricas KLD, PPL y concordancia Top-1 comparando variantes 2-bit y 4-bit.
- Chat local en el terminal: el modo --interactive ofrece un cliente de consola util para pruebas rapidas de prompts y depuracion de comportamiento del modelo.

## Benchmarks y rendimiento

Los datos provienen de mediciones del autor en una AMD Radeon RX 9060 XT de 16 GB (ROCm 7.2, PyTorch 2.14), comparando su cuantizacion con el checkpoint BF16 del modelo base.

| Variante | Disk / VRAM | Compresion vs BF16 | KLD medio | PPL (ref 2,1416) | Top-1 (Global / Python) | Decode (4K / 16K) |
|---|---|---|---|---|---|---|
| BF16 oficial (hibrido CPU+GPU) | 52,8 GB | 1,00x | 0,0000 | 2,1416 | 100 % | 2,62 tok/s (offload) |
| NVFP4+MXFP8 oficial | 20,16 GB | 2,62x | no disponible | no disponible | no disponible | OOM en 16 GB |
| p3_loop12 (16 GB flagship) | 11,97 GB | 4,41x | no disponible | 1,324 (codigo) | 84,38 % (16 tareas SWE proxy) | 82,8 tok/s (Part 1) / 52,1-56,5 base |
| p2_looptop8 (16 GB) | 10,87 GB | 4,86x | 0,0542 | 2,1542 (+0,0059) | 93,35 % / 97,5 % | no disponible |
| p2_v4_maxcomp (12 GB) | 8,83 GB | no disponible | no disponible | no disponible | no disponible | 56,6 tok/s |

En el caso de p3_loop12, el SNR de los blobs MoE reportado es de 17,18 dB y 17,72 dB, y en el harness de agentes con tool calling se comprobo que una decodificacion greedy (temperatura 0,0) supera en 6,24 puntos finales a la configuracion temp=1,0, min_p=0,0, ademas de ser 6,8 minutos mas rapida.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,83 GB (2 bits maxcomp_v2), 10,87 GB (2 bits loop_top8) y 11,97 GB (p3_loop12 + KAN bridge de 7 MB).
- GPU recomendadas: Radeon RX 9060 XT 16 GB (medicion de referencia); cualquier RTX, RTX Pro o Radeon con 12 GB o 16 GB y soporte CUDA o ROCm; modelos tipo A100, H100 o RTX 4090 tambien son compatibles.
- Cabe en GPU de consumo en tarjetas de 12 GB (maxcomp_v2) y 16 GB (loop_top8 y p3_loop12); el checkpoint oficial NVFP4+MXFP8 provoca OOM en 16 GB.
- Opciones de despliegue: servidor propio de PRIME-Quant (--serve, compatible con OpenAI) sobre PyTorch y Triton; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 52 a 57 tok/s base y hasta 82,8 tok/s en la pila rapida de p3_loop12 (RX 9060 XT 16 GB); 56,6 tok/s en maxcomp_v2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini PRIME-Quant (variantes 2/3/4 bit) | 26,39B (99,85 % cuantizado) | Hasta 16K | Apache 2.0 | Hugging Face, runtime propio |
| Inkling-2-Mini NVFP4+MXFP8 (oficial) | 26,39B | no disponible | no disponible en esta ficha | Hugging Face |
| Inkling-2-Mini BF16 (oficial) | 26,39B | no disponible | no disponible en esta ficha | Hugging Face (52,8 GB) |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada; las tres filas corresponden al propio modelo base y sus variantes de cuantizacion.

## Limitaciones y advertencias

- La cuantizacion de 2 bits implica perdidas medidas (KLD 0,0542 y PPL +0,0059 en loop_top8); para tareas sensibles a precision conviene preferir la variante p3_loop12 o el modelo BF16.
- Los benchmarks publicados se han medido en una unica GPU AMD Radeon RX 9060 XT 16 GB con ROCm 7.2; los rendimientos en CUDA o en otras arquitecturas pueden variar.
- La model card recomienda decodificacion greedy (temperatura 0,0) para tool calling agentico, ya que otras configuraciones empeoran 6,24 puntos finales.
- Riesgo de alucinacion comun en modelos de 3 bits o menos; conviene activar verificacion con tool calling.
- El repositorio ocupa 40,5 GB en total, pero solo se descarga el checkpoint seleccionado mediante el flag --include de huggingface-cli.
- El modelo base, la mayoria del contenido esta en ingles y no hay metricas publicadas para lenguas distintas del ingles en tierras distintas del ingles.
- Se requiere transformers 5.24.0 o superior y dependencias Triton; el KAN Bridge es opcional y puede desactivarse con --no-kan-bridge.
- No se dispone de informacion detallada sobre sesgos del modelo base ni sobre datos de entrenamiento o alineacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batteryphil/Inkling-2-Mini-PRIME-Quant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de codigo PRIME-Quant: https://github.com/batteryphil/PRIME-Quant
- Configuracion de ejemplo para Pi (dentro del repo): benchmarks/pi-models-prime-quant.json
