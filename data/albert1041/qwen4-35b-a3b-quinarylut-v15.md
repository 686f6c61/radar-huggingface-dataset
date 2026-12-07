# albert1041/Qwen4-35B-A3B-QuinaryLUT-v15

## Resumen

Qwen4-35B-A3B-QuinaryLUT-v15 es una cuantización extrema del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario albert1041 bajo el identificador QuinaryLUT. El autor describe el checkpoint como una compresión de 14,3 veces del modelo base BF16 (105,8 GiB) hasta 7,38 GiB, preservando los 256 expertos enrutados y un cabezal lm_head híbrido W8-Top32K. El objetivo declarado es ejecutar el modelo íntegramente en GPU de 8 GB de memoria de vídeo, sin descarga de expertos a CPU.

La propuesta técnica se apoya en una cuantización de tipo trellis (V4-Trellis) a aproximadamente 2 bits por peso, con kernels CUDA propios que realizan búsquedas directas en tablas LDS y decodificación especulativa EAGLE-3 bit-exacta. El autor reporta 303,8 tok/s en una L40S y 151,6 tok/s en una L4 de 8 GB, con modos de contexto largo basados en atención XNOR-ASDC hasta 128K tokens.

La relevancia del checkpoint es doble: por un lado, demuestra una técnica de cuantización agresiva aplicada a un MoE grande; por otro, la información disponible presenta inconsistencias importantes entre el número de parámetros declarado en la model card (57B) y el recuento real de safetensors (2.672.225.443 parámetros), así como una nomenclatura de modelo base (Qwen4) que no corresponde a ningún modelo publicado por Alibaba. Estos puntos se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4_moe), cuantizacion V4-Trellis con kernels CUDA propios |
| Parametros totales | 2.672.225.443 segun safetensors del repo; la model card declara 57B en el modelo base |
| Parametros activos | no disponible (el modelo base se describe como A3B, sin cifra verificable) |
| Longitud de contexto | hasta 128K tokens segun la model card (XNOR-ASDC, 131.453 tokens de prompt en la prueba reportada) |
| Tipos de cuantizacion | QuinaryLUT V4-Trellis (~2 BPW), Q2_K en GGUF, W8-Top32K en lm_head |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (espejo 1:1), GGUF (Q2_K), arena nativa .qlut15 |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos enrutados, según la model card. La cuantización emplea un esquema trellis de quinto orden (V4-Trellis) con codebooks continuos, escalas por bloque y parámetros Q_in_T, Q_out y HC-ANC optimizados mediante destilación KL contra los logits top-64 del profesor BF16. El autor indica que la destilación se realizó en una época sobre FineWeb-Edu más las particiones de entrenamiento de MBPP y GSM8K, con cero contaminación de evaluación declarada. El ajuste de asignación de bits sigue una cascada KL suave de 1,68 a 1,08 BPW, con Q_out bilateral en las capas L00-L19 y HC-ANC 4x4 por canal para evitar deriva residual en las 40 capas.

Los kernels propios (qlut_v151_hyper.cu) sustituyen el desempaquetado de bits en tiempo de ejecución por búsquedas LDS de un ciclo más instrucciones __dp4a, reduciendo la decodificación MoE de 40 capas a 1,91 ms con batch 1 en L40S. La decodificación especulativa usa un checkpoint EAGLE-3 (eagle3_mtp_v146.pt, 5,43 MiB) más un módulo MTP nativo a 2 BPW, que el autor declara bit-exacto al 100% frente a la decodificación greedy. Para contexto largo se emplea XNOR-ASDC con agrupación de bloques de zancada 4 y caché KV GC-FWHT-Q4. No se documenta el volumen total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto conversacional con plantilla de chat Qwen4 y modo thinking desactivable.
- Razonamiento matemático y científico: el autor reporta 9/10 en un conjunto de 10 problemas AIME/Olympiad y 11/12 en GPQA-Diamond/MMLU-Pro STEM.
- Generación de código con ejecución real: 15/15 en HumanEval-15 y 8/10 aserciones en un sistema de base de datos MVCC.
- Recuperación en contexto largo: 7/8 y 8/8 en pruebas de repositorio multifichero a 32K y 128K tokens respectivamente.
- Decodificación especulativa EAGLE-3 integrada con preservación bit-exacta.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistente de código en GPU de consumo: el checkpoint cabe en 7,38 GiB y el autor reporta 151,6 tok/s en una L4 de 8 GB, lo que permite autocompletado y refactorización local sin servicios en la nube.
- Revisión de repositorios multifichero: con contexto de hasta 128K tokens y el modo XNOR-ASDC, puede indexar y responder preguntas sobre varios archivos de un proyecto en una sola pasada.
- Razonamiento matemático asistido: los resultados reportados en AIME/Olympiad (9/10) lo hacen apto para tutores o verificadores de problemas con comprobación numérica exacta.
- Generación de pruebas unitarias en CI/CD: la velocidad de decodificación especulativa (hasta 378 tok/s en HumanEval según el autor) permite generar y validar tests dentro de pipelines con presupuesto de latencia ajustado.
- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar trellis quantization, decodificación especulativa bit-exacta y atención XNOR en modelos MoE.
- Despliegue en estaciones de trabajo con una sola GPU: al no requerir offload de expertos a CPU, encaja en entornos con 8-16 GB de VRAM y sin clúster multi-GPU.
- Prototipado de agentes de recuperación documental: el modo de contexto largo y la caché KV cuantizada permiten mantener conversaciones con documentos extensos en memoria.

## Benchmarks y rendimiento

Resultados reportados por el autor (protocolo greedy determinista, comparación estricta):

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval-15 (ejecución real) | 15/15 (100,0%) | 378,3 tok/s en vivo |
| LiveCodeBench-Hard-4 | 0/4 | Ejecutado contra harness deterministas |
| MVCC Systems Database (10 aserciones) | 8/10 | 262,0 tok/s |
| Coding ejecutable total (20 tareas) | 15/20 (75,0%) | 15/15 HE + 8/10 MVCC |
| AIME/Olympiad-10 | 9/10 (90,0%) greedy y CBSC-5 | Coincidencia numérica exacta |
| GPQA-Diamond/MMLU-Pro STEM-12 | 11/12 (91,7%) | Física, CS, matemáticas, química y biología |
| Recuperación 32K multifichero | 7/8 a 195,8 tok/s (L40S); 8/8 a 94,9 tok/s (L4) | XNOR-ASDC |
| Recuperación 128K multifichero | 8/8 a 160,7 tok/s (L40S) | 131.453 tokens de prompt |

Throughput medido por el autor:

| Modo de decodificación | NVIDIA L4 (8 GB) | NVIDIA L40S | Bit-exacto |
|---|---|---|---|
| B=1 CUDA-Graph | 72,1 tok/s | 134,4 tok/s | Referencia |
| EAGLE-3 dk=3 | 151,6 tok/s (pico 165,1) | 300,5 tok/s (pico 317,5) | 100% exacto |
| EAGLE-3 dk=3 + PLD | 150,0 tok/s (pico 163,3) | 303,8 tok/s (pico 314,4) | 100% exacto |

No se han publicado resultados independientes que verifiquen estas cifras.

## Requisitos de hardware

- VRAM estimada: 7,38 GiB para el formato nativo .qlut15 y el espejo safetensors; el GGUF Q2_K ocupa 22,98 GiB.
- GPU recomendadas: L40S (864 GB/s) para máximo throughput; L4 o cualquier GPU de 8 GB para el modo de consumo.
- Cabe en GPU de consumo: sí, según el autor, en tarjetas de 8 GB (L4, RTX 3060 Ti/4060 Ti de 8 GB, RTX 3070/4060 de 8 GB) usando la arena nativa.
- Opciones de despliegue: runner propio run_local.py del repositorio quinarylut; llama.cpp a partir de la build b12969 (PR #33626) con el GGUF; el espejo safetensors requiere la librería quinarylut.
- Latencia y throughput: carga en frío de ~6,8 s para la arena .qlut15 y ~84,3 s para el modo arena completo; 0,00 GiB de RAM de CPU residente con ple_mode="mmap" según el autor.
- No requiere offload de expertos a CPU según la documentación del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QuinaryLUT-v15 | 2,67B según safetensors (57B declarados) | hasta 128K | V4-Trellis ~2 BPW, Q2_K GGUF | Apache-2.0 | Hugging Face, runner propio, GGUF |
| Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |
| QuinaryLUT v14 (mismo autor) | no disponible | no disponible | QuinaryLUT | Apache-2.0 | Hugging Face |

No se dispone de datos verificables de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Inconsistencia de parámetros: el recuento real de safetensors (2.672.225.443) no concuerda con los 57B declarados en la model card; conviene verificar el contenido del checkpoint antes de usarlo en producción.
- El modelo base citado (Qwen/Qwen4-35B-A3B) no corresponde a ningún modelo publicado por Alibaba en la información disponible; la nomenclatura y el identificador deben tratarse con cautela.
- Los benchmarks son autoinformados por el autor, con protocolos propios y sin replicación independiente; las cifras de velocidad y precisión no están verificadas por terceros.
- La librería quinarylut y los kernels CUDA son específicos del autor; el despliegue estándar (transformers, vLLM, TGI) no está documentado y puede no ser compatible con el formato .qlut15.
- La cuantización a ~2 BPW puede degradar tareas fuera de las evaluadas (LiveCodeBench-Hard obtuvo 0/4) y no se han publicado evaluaciones multilingües ni de sesgos.
- Riesgo de alucinación no cuantificado; la model card no incluye evaluaciones de seguridad, sesgo o toxicidad.
- La licencia Apache-2.0 permite uso comercial, pero el uso de los kernels y el runner propios puede estar sujeto a las condiciones del repositorio GitHub del autor.
- El GGUF Q2_K (22,98 GiB) no cabe en GPU de 8 GB y requiere hardware distinto al del formato nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/albert1041/Qwen4-35B-A3B-QuinaryLUT-v15
- Modelo base declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint estable v14: https://huggingface.co/albert1041/Qwen4-35B-A3B-QuinaryLUT-v14
- Repositorio GitHub (rama experimental v15): https://github.com/AlbertCodex/quinarylut/tree/experimental/v15
- GGUF Q2_K: https://huggingface.co/albert1041/Qwen4-35B-A3B-QuinaryLUT-v15/blob/main/gguf/Qwen4-35B-A3B-QuinaryLUT-v151-HYPER-Q2_K.gguf
