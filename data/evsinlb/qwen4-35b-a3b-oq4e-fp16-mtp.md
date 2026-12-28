# evsinlb/Qwen4-35B-A3B-oQ4e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-fp16-mtp es una cuantizacion MLX de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario evsinlb. Se trata de un modelo de lenguaje multimodal (image-text-to-text) con arquitectura MoE (qwen4_moe, Qwen4MoeForConditionalGeneration) de 35.000 millones de parametros totales y 3.000 millones activos, disenado para ejecutarse en Apple Silicon de primera y segunda generacion (M1/M2), donde fp16 es nativo pero bf16 no.

La cuantizacion emplea el metodo oQ (oMLX 0.8.6rc1) con calibracion por imatrix (oQe), manteniendo en float16 los tensores no cuantizados y preservando el cabezal MTP (multi-token prediction) y el codificador de vision. El resultado ocupa 33,63 GiB en disco repartidos en 8 shards, con una ventana de contexto nativa de 1.048.576 tokens y una cache KV muy reducida (20 KiB por token en fp16) gracias a que solo 10 de las 40 capas usan atencion completa.

Es relevante porque ofrece una alternativa de precision mixta optimizada para prefill en chips M1/M2, con velocidades medidas de 1.530-1.790 tok/s en prefill y 129-138 tok/s en decodificacion con MTP sobre un M2 Ultra de 128 GB, y un rendimiento en uso de herramientas (tool-eval-bench) de 93 puntos, equivalente al de la variante de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (30 capas de atencion lineal + 10 de atencion completa), 40 capas, hidden size 2048, 256 expertos con top-8 routing mas experto compartido, PLE n-gram embedding, cabezal MTP de 1 capa, vision nativa |
| Parametros totales | 35B (etiqueta del modelo; recuento no verificado) |
| Parametros activos | 3B (etiqueta A3B del modelo; recuento no verificado) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Mixta: 4-bit affine (grupo 64, 32 en 128 tensores) para expertos enrutados y tabla PLE; 8-bit para 624 tensores sensibles (experto compartido, proyecciones de atencion y atencion lineal, pesos hyper-connection); 1 tensor en 6-bit; tensores no cuantizados en float16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8 shards, 33,63 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE multimodal con 40 capas, hidden size 2048 y 256 expertos con routing top-8 mas un experto compartido. La atencion es hibrida: 30 capas de atencion lineal y 10 de atencion completa (2 KV heads, head dim 256), lo que reduce drasticamente el coste de la cache KV (20 KiB por token en fp16). Incluye un PLE n-gram embedding, un cabezal MTP de una capa para decodificacion especulativa (Lightning MTP) y un codificador de vision nativo.

La cuantizacion oQe se realizo con oMLX 0.8.6rc1 sobre el checkpoint de Qwen del 2026-12-07 con los pesos MTP actualizados. La calibracion imatrix uso el corpus oqe_code_multilingual con 512 tokens por muestra, extendido adaptivamente a 1.024 muestras, con el cabezal MTP incluido en la calibracion (785 entradas). La cobertura de expertos fue de 31.476 sobre 31.488 (99,96%); los 12 slots no cubiertos caen a oQ estandar. Una pasada de refinamiento sobre 722 tensores redujo el error ponderado por Hessian un 8,4%. Los datos de entrenamiento originales del modelo base (numero de tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) con vision nativa integrada.
- Razonamiento con modo thinking (etiquetas think) y decodificacion especulativa mediante cabezal MTP.
- Uso de herramientas (tool calling / function calling): puntuacion de 93 en tool-eval-bench (69 escenarios).
- Copia fiable de resultados de herramientas: 5 de 5 ejecuciones superaron la prueba TC-66 sin alterar datos.
- Razonamiento multi-paso y flujos agenticos, con la salvedad de que el modelo a veces actua antes de recibir el resultado de la herramienta.
- Contexto largo nativo de 1.048.576 tokens con cache KV de bajo coste.
- Capacidades multilingues: no disponibles como dato explicito, aunque el corpus de calibracion se denomina oqe_code_multilingual.
- Soporte de batching continuo en oMLX (138,5 tok/s a 2x, 203,1 a 4x, 279,1 a 8x en pp1K/tg128).

## Casos de uso

- Agentes de codigo en local sobre Mac: el modelo combina tool calling con 93 puntos en tool-eval-bench y decodificacion de ~130 tok/s con MTP en M2 Ultra, lo que permite ciclos iterativos de edicion y ejecucion de herramientas sin salir del equipo.
- Analisis de repositorios extensos: con 1.048.576 tokens de contexto y cache KV de 20 KiB/token, se pueden cargar arboles de codigo completos (hasta 200K tokens con pico medido de 41,9 GB) para tareas de refactorizacion o auditoria.
- Asistentes multimodales con imagenes: el pipeline image-text-to-text y el codificador de vision incluido (1,66 GiB) permiten describir capturas, diagramas o interfaces en flujos de documentacion tecnica.
- Atencion al cliente o soporte tecnico multi-turno: el contexto largo y el bajo coste de cache permiten mantener conversaciones extensas con historial completo en un unico Mac Studio de 128 GB.
- Procesamiento de documentos largos (contratos, informes, expedientes): el prefill sostenido de 1.530-1.790 tok/s hasta 200K tokens hace viable ingerir documentos extensos en segundos.
- Pipelines de CI/CD con verificacion automatica: el modelo puede invocarse via oMLX con batching continuo (hasta 279 tok/s a 8x) para revisiones de codigo o generacion de pruebas en lotes.
- Prototipado de investigacion en IA: al ser Apache 2.0 y ejecutable en Apple Silicon, sirve para experimentar con MoE hibrido, MTP y cuantizacion mixta sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento medidos por el autor son los siguientes:

| Metrica | Valor |
|---|---|
| Prefill a 1K tokens | 1.473,8 tok/s (pico 35,0 GB) |
| Prefill a 4K tokens | 1.723,6 tok/s (pico 35,3 GB) |
| Prefill a 8K tokens | 1.785,3 tok/s (pico 35,6 GB) |
| Prefill a 16K tokens | 1.756,3 tok/s (pico 36,0 GB) |
| Prefill a 32K tokens | 1.729,3 tok/s (pico 36,5 GB) |
| Prefill a 64K tokens | 1.659,5 tok/s (pico 37,5 GB) |
| Prefill a 131K tokens | 1.591,4 tok/s (pico 39,5 GB) |
| Prefill a 200K tokens | 1.534,0 tok/s (pico 41,9 GB) |
| Decode ~1K tokens (temp 1.0/top_p 0.95/top_k 20) | 137,9 tok/s (aceptacion MTP 76%) |
| Decode ~1K tokens (greedy) | 138,2 tok/s (aceptacion MTP 75%) |
| Decode ~16K tokens (temp 1.0/top_p 0.95/top_k 20) | 129,0 tok/s (aceptacion MTP 82%) |
| Decode ~16K tokens (greedy) | 133,7 tok/s (aceptacion MTP 84%) |
| Batching continuo pp1K/tg128 | 138,5 tok/s a 2x; 203,1 a 4x; 279,1 a 8x |
| tool-eval-bench (69 escenarios) | 93 (deployability 89) en M2 Ultra y M5 Ultra |

Medido en un Mac Studio M2 Ultra de 128 GB con oMLX 0.8.6rc1, MTP activo, PLE residente, ANE prefill desactivado y thinking activo.

## Requisitos de hardware

- Peso en disco: 33,63 GiB (8 shards). Pico de memoria medido de 41,9 GB a 200K tokens de contexto en un M2 Ultra.
- Encaje en memoria: el autor indica que deberia caber en un M1/M2 Max de 64 GB, aunque no lo ha probado. En M2 Ultra de 128 GB funciona con margen amplio.
- GPU recomendadas: Apple Silicon M1/M2 (fp16 nativo). Para M3/M4/M5 el autor recomienda usar una build bf16 en su lugar.
- No esta disenado para GPU NVIDIA ni CUDA; el formato es MLX safetensors y la libreria es mlx.
- Opciones de despliegue: oMLX 0.8.6 o superior (carga con "Trust Remote Code" desactivado, reconociendo los ficheros de tokenizer por hash); versiones anteriores, incluidas las release candidates de 0.8.6, requieren activar trust_remote_code. Otras herramientas pueden necesitar trust_remote_code=True.
- Latencia y throughput: prefill 1.473,8-1.785,3 tok/s entre 1K y 8K tokens; decodificacion 129-138 tok/s con MTP; batching continuo hasta 279,1 tok/s a 8x (con MTP desactivado parcialmente a partir de 4x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-fp16-mtp (este) | 35B totales / 3B activos | 1.048.576 | 4-bit mixta (oQe), fp16 no cuantizado, 33,63 GiB | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-oQ8e-fp16-mtp | 35B totales / 3B activos | 1.048.576 | 8-bit (oQe), fp16, 58,6 GiB | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Pesos originales del modelo base | Apache 2.0 | Hugging Face |

Frente a la variante de 8 bits del mismo autor, la build de 4 bits ocupa 25 GiB menos, decodifica entre un 3% y un 14% mas rapido con MTP, mantiene el mismo prefill en M2 Ultra (dentro del 1%) y obtiene 93 puntos en tool-eval-bench frente a los 90 de la de 8 bits (93 en su primera release). La build bf16 mencionada por el autor como alternativa para M3/M4/M5 no aparece identificada con enlace en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o alucinacion en la informacion disponible.
- Comportamiento agentico: el autor advierte de que, como en otros modelos Qwen probados, el modelo a veces ejecuta una accion antes de recibir el resultado de la herramienta del que depende; si puede enviar mensajes o realizar acciones irreversibles, debe anadirse un paso de confirmacion.
- Restriccion de plataforma: la cuantizacion fp16 esta pensada para M1/M2; en M3/M4/M5 el autor recomienda una build bf16. No es ejecutable en GPU NVIDIA con este formato.
- Carga con codigo remoto: el tokenizer y los ficheros de procesado son codigo personalizado incluido en el repo; oMLX 0.8.6+ los reconoce por hash, pero versiones anteriores y otras herramientas pueden requerir trust_remote_code=True.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue concreta.
- Recuento de parametros sin verificar: los 35B totales y 3B activos provienen de la etiqueta del modelo, no de un recuento verificado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B.
- Throughput variable: la decodificacion depende de la aceptacion de borradores MTP, que varia con el texto; el propio autor descarta las cifras de decode de 128 tokens del benchmark integrado por oscilar entre 72 y 112 tok/s.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/evsinlb/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 8 bits: https://huggingface.co/evsinlb/Qwen4-35B-A3B-oQ8e-fp16-mtp
- Repositorio oQ (oMLX): https://github.com/jundot/omlx
- Herramienta de evaluacion de tool use: https://github.com/SeraphimSerapis/tool-eval-bench
