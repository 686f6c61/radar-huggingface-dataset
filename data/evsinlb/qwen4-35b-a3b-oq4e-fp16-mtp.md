# evsinlb/Qwen4-35B-A3B-oQ4e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-fp16-mtp es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y cuantizado por el usuario evsinlb mediante la herramienta oMLX (oQ) en su version 0.8.6rc1. El objetivo es ofrecer una version ejecutable en Apple Silicon de generacion M1/M2, que carece de soporte nativo para bf16, manteniendo los tensores no cuantizados en float16 para no penalizar la velocidad de prefill en esas maquinas.

El modelo base es un transformer MoE hibrido con 40 capas, atencion mixta (30 capas de atencion lineal y 10 de atencion completa), 256 expertos con enrutado top-8 mas un experto compartido, vision nativa y una ventana de contexto nativa de 1.048.576 tokens. La cuantizacion conserva la cabeza MTP (multi-token prediction) y el codificador visual, de modo que las capacidades de decodificacion especulativa y de procesamiento de imagen se mantienen tras la compresion.

La relevancia de esta ficha radica en que demuestra que un modelo MoE multimodal de gran contexto puede ejecutarse en un unico Mac Studio con 128 GB de memoria unificada a velocidades de decodificacion de 129-138 tok/s y prefill de 1.500-1.800 tok/s, con una puntuacion de 93 sobre 100 en pruebas de uso de herramientas. Es, por tanto, una opcion practica para desarrollo local de agentes y prototipado multimodal sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (`qwen4_moe`, `Qwen4MoeForConditionalGeneration`), 40 capas, atencion mixta (30 lineales + 10 completas), 256 expertos con top-8 y experto compartido, embedding PLE n-gram, cabeza MTP de 1 capa, vision nativa |
| Parametros totales | 56.823.261.843 (56,8 mil millones, segun safetensors) |
| Parametros activos | No disponible (el nombre del modelo sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Mixta: expertos enrutados y tabla PLE n-gram a 4 bits afines (grupo 64, 32 en 128 tensores); 624 tensores sensibles a 8 bits (experto compartido, proyecciones de atencion y atencion lineal, pesos de hiperconexion); un tensor a 6 bits; tensores no cuantizados en float16 |
| Idiomas soportados | No disponible (la model card no los enumera; la calibracion usa un corpus `oqe_code_multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8 shards, 33,63 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida con 40 capas: 30 capas de atencion lineal y 10 de atencion completa, lo que reduce drasticamente el coste de la cache KV. Con solo 10 capas de atencion completa (2 cabezas KV, dimension de cabeza 256), la cache KV en fp16 ocupa 20 KiB por token, es decir, 2,5 GiB a 131K tokens y 5 GiB a 262K. Cada capa contiene 256 expertos con enrutado top-8 mas un experto compartido, y el modelo incorpora un embedding PLE n-gram de gran tamano (11,94 GiB en esta cuantizacion) y una cabeza MTP de una capa que habilita decodificacion especulativa tipo Lightning MTP.

El proceso de cuantizacion oQe parte del checkpoint de Qwen del 7 de diciembre de 2026 con los pesos MTP actualizados. Se uso una matriz de importancia (imatrix) derivada del corpus `oqe_code_multilingual`, con 512 tokens por muestra extendidos adaptativamente a 1.024 muestras y 785 entradas, incluyendo la cabeza MTP en la calibracion. La cobertura de expertos alcanzo 31.476 de 31.488 (99,96%); los 12 slots no cubiertos por el corpus recurren al oQ estandar. Una pasada de refinamiento sobre 722 tensores redujo el error ponderado por Hessiano un 8,4%. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (por defecto) y no-thinking, con parametros de muestreo recomendados distintos para cada modo.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador visual incluido en la cuantizacion (1,66 GiB).
- Generacion de codigo, con rendimiento medido en prompts de tipo "Code (Python)" en el benchmark interno.
- Uso de herramientas (tool calling / function calling): puntuacion de 93 sobre 100 en tool-eval-bench con 69 escenarios.
- Capacidad de copiar fielmente resultados de herramientas sin alterarlos (5 de 5 ejecuciones superadas en la prueba TC-66).
- Razonamiento multi-paso y comportamiento agentico, con la advertencia de que a veces actua antes de recibir el resultado de la herramienta.
- Decodificacion especulativa mediante MTP, con tasas de aceptacion de borradores del 75-84% segun la profundidad de contexto.
- Capacidades multilingues: no disponibles de forma explicita, aunque la calibracion usa un corpus multilingue de codigo.
- Soporte de contexto muy largo (hasta 1.048.576 tokens nativos) con cache KV reducida.

## Casos de uso

- Desarrollo de agentes locales en Mac: el modelo puede gestionar bucles de razonamiento multi-paso con tool calling (puntuacion 93/100) y contexto largo, lo que permite construir asistentes que consultan APIs, leen ficheros y ejecutan acciones en una maquina de sobremesa Apple Silicon sin GPU dedicada.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo y una cache KV de solo 20 KiB por token, es viable procesar libros completos, expedientes o bases de codigo en una sola pasada, manteniendo un consumo de memoria de aproximadamente 5 GiB de cache a 262K tokens.
- Generacion y revision de codigo en local: el modelo rinde bien en prompts de codigo y soporta tool calling, por lo que puede integrarse en flujos de edicion asistida, generacion de tests o revision de parches dentro de un IDE o pipeline de CI/CD ejecutado en el propio Mac.
- Prototipado multimodal: al conservar el codificador visual, permite experimentar con tareas de imagen-texto (descripcion, extraccion de datos de capturas, respuesta a preguntas sobre imagenes) sin salir del entorno local.
- Servicio de inferencia con batching continuo: las mediciones muestran 138,5 tok/s con 2 peticiones concurrentes, 203,1 con 4 y 279,1 con 8, lo que permite montar un pequeno endpoint interno para un equipo de desarrollo sobre un unico M2 Ultra.
- Evaluacion y comparacion de cuantizaciones: al existir un hermano de 8 bits (58,6 GiB) con el mismo rendimiento de prefill, este build sirve para medir el impacto real de la cuantizacion 4-bit en tareas de tool use y fidelidad de resultados.
- Investigacion sobre decodificacion especulativa: la cabeza MTP preservada y las tasas de aceptacion medidas (76-84%) lo convierten en un banco de pruebas para estudiar el equilibrio entre velocidad de decodificacion y precision del borrador.

## Benchmarks y rendimiento

Rendimiento medido en un Mac Studio M2 Ultra de 128 GB con oMLX 0.8.6rc1, MTP activado, PLE residente, prefill en ANE desactivado y thinking activado.

Prefill (benchmark interno, prompt "Code (Python)", cache de prefijo en frio):

| Profundidad del prompt | Prefill (tok/s) | Pico de memoria |
|---|---:|---:|
| 1K | 1.473,8 | 35,0 GB |
| 4K | 1.723,6 | 35,3 GB |
| 8K | 1.785,3 | 35,6 GB |
| 16K | 1.756,3 | 36,0 GB |
| 32K | 1.729,3 | 36,5 GB |
| 64K | 1.659,5 | 37,5 GB |
| 131K | 1.591,4 | 39,5 GB |
| 200K | 1.534,0 | 41,9 GB |

Decodificacion (1.024 tokens generados, media de 5 ejecuciones, MTP activado):

| Prompt | temp 1.0 / top_p 0.95 / top_k 20 | Greedy | Aceptacion de borradores MTP |
|---|---:|---:|---:|
| ~1K tokens | 137,9 tok/s | 138,2 tok/s | 76% / 75% |
| ~16K tokens | 129,0 tok/s | 133,7 tok/s | 82% / 84% |

Batching continuo a pp1K/tg128: 138,5 tok/s con 2 peticiones, 203,1 con 4 y 279,1 con 8 (a partir de 4 peticiones oMLX desactiva MTP a mitad de ejecucion).

Tool use (tool-eval-bench, 69 escenarios): puntuacion de 93 sobre 100 en M2 Ultra (desplegabilidad 89, unos 5 minutos) y 93 tambien en M5 Ultra. El hermano de 8 bits obtuvo 90 en la misma prueba.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 33,63 GiB de pesos en disco; pico medido de 41,9 GB de memoria a 200K tokens de contexto, incluyendo scratch de prefill.
- GPU recomendadas: Apple Silicon con memoria unificada. Medido en Mac Studio M2 Ultra de 128 GB; segun el autor, deberia caber en un M1/M2 Max de 64 GB, aunque no se ha probado.
- Compatibilidad de precision: disenado para chips M1/M2 por su soporte nativo de fp16; en M3/M4/M5 se recomienda usar un build bf16.
- Cabida en GPU de consumo: no aplica a GPUs NVIDIA/AMD; es un build exclusivo para MLX en Apple Silicon.
- Opciones de despliegue: oMLX 0.8.6rc1 o superior, con `trust_remote_code=True` obligatorio (el tokenizer es codigo personalizado incluido en el repo). No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: prefill de 1.534-1.785 tok/s entre 1K y 200K tokens; decodificacion de 129-138 tok/s con MTP; batching continuo de hasta 279,1 tok/s con 8 peticiones.
- Cache KV: 20 KiB por token en fp16; 2,5 GiB a 131K y 5 GiB a 262K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Rendimiento medido |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-fp16-mtp (este) | 56,8 mil millones | 1.048.576 | 4 bits mixta + fp16 | Apache 2.0 | MLX safetensors | 33,63 GiB; 129-138 tok/s decodificacion; tool-eval 93 |
| Qwen4-35B-A3B-oQ8e-fp16-mtp (hermano) | 56,8 mil millones | 1.048.576 | 8 bits + fp16 | Apache 2.0 | MLX safetensors | 58,6 GiB; prefill igual, decodificacion algo mas lenta; tool-eval 90 |
| Qwen/Qwen4-35B-A3B (base) | 56,8 mil millones | 1.048.576 | Sin cuantizar | Apache 2.0 | Safetensors | No disponible en la informacion |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: el formato MLX y la eleccion de fp16 lo hacen inutilizable en GPUs NVIDIA, AMD o en entornos cloud x86 convencionales.
- Requiere `trust_remote_code=True`: el tokenizer y el procesador son codigo personalizado incluido en el repo; sin esa opcion el modelo no carga en oMLX 0.8.6rc1.
- Comportamiento agentico arriesgado: como otros modelos Qwen probados, a veces ejecuta una accion antes de recibir el resultado de la herramienta del que depende. Si el modelo puede enviar mensajes o realizar acciones irreversibles, debe anadirse un paso de confirmacion.
- Cuantizacion de 4 bits: aunque la prueba de fidelidad de resultados de herramientas paso 5 de 5, una cuantizacion anterior de 6 bits del mismo modelo fallo 0 de 5 en esa misma prueba, lo que indica sensibilidad del comportamiento a la compresion.
- 12 slots de expertos no cubiertos por la calibracion recurren al oQ estandar, lo que puede introducir degradacion localizada no medida.
- Rendimiento de decodificacion variable: depende de la tasa de aceptacion de borradores MTP, que fluctua con el texto; las cifras de decodificacion de 128 tokens del benchmark interno oscilan entre 72 y 112 tok/s.
- A partir de 4 peticiones concurrentes oMLX desactiva MTP a mitad de ejecucion, por lo que el throughput de batching no refleja decodificacion especulativa.
- Sin datos publicados de benchmarks academicos ni de sesgos conocidos, alucinacion o cobertura idiomatica; la model card no los detalla.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B y del corpus de calibracion.
- Repo con 0 descargas y creado el 7 de diciembre de 2026: ecosistema de validacion muy limitado fuera de las pruebas del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/evsinlb/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano de 8 bits: https://huggingface.co/evsinlb/Qwen4-35B-A3B-oQ8e-fp16-mtp
- Herramienta de cuantizacion oQ/oMLX: https://github.com/jundot/omlx
- Benchmark de tool use: https://github.com/SeraphimSerapis/tool-eval-bench
