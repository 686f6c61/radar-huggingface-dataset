# bitlamas/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) dispersa desarrollado por Qwen, con capacidad para procesar texto e imágenes y una ventana de contexto nativa de 1.048.576 tokens. El modelo combina 35.000 millones de parámetros en el cuerpo, con 8 de 256 expertos enrutados más un experto compartido activos por token, una capa de predicción multi-token (MTP) de 0,86B y una tabla de embeddings por capa (PLE) de 20,5B valores. La arquitectura `qwen4exp` consta de 40 capas con atención completa en cada cuarta capa.

La ficha que nos ocupa es una cuantización GGUF realizada por bitlamas, orientada a equipos con memoria unificada (concretamente un AMD Strix Halo con 128 GB de DDR5 y GPU Radeon 8060S bajo Windows 11). El objetivo es ofrecer un rendimiento alto sin sacrificar la ventana de contexto de 1M de tokens, algo crítico en tareas agénticas y de análisis de documentos extensos.

Su relevancia radica en que demuestra que un modelo MoE de 35B con contexto de 1M y visión puede ejecutarse en hardware de consumo de gama alta con memoria unificada, mediante cuantizaciones optimizadas con matriz de importancia (imatrix) y despliegue con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (MoE dispersa, 40 capas, atención completa cada 4 capas) |
| Parametros totales | 35B en el cuerpo + 0,86B (capa MTP) + 20,5B valores en tabla PLE |
| Parametros activos | 8 de 256 expertos enrutados + 1 experto compartido por token |
| Longitud de contexto | 1.048.576 tokens nativa (KV cache de 25,0 KiB por token a f16; 25 GiB a 1M) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL y tres cuantizaciones más pequeñas; tabla PLE en Q8_0 (Q8_0/Q6_K_XL), Q5_1 (Q5_K_XL) o IQ4_NL (las tres menores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal `mmproj-Qwen4-35B-A3B-Q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos dispersa (`qwen4exp`) con 40 capas, donde la atención completa se aplica en cada cuarta capa. Cada token activa 8 de 256 expertos enrutados más un experto compartido, lo que mantiene un coste de cómputo reducido pese a los 35B parámetros totales. Incluye una capa de predicción multi-token (MTP) de 0,86B parámetros y una tabla de embeddings por capa (PLE) de 20,5B valores que llama.cpp mantiene en RAM del host. El modelo acepta texto e imágenes mediante un proyector multimodal (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`).

Las cuantizaciones de esta ficha se generaron con llama.cpp release b13017 y b13323, a partir del GGUF BF16 de bartowski, aplicando una matriz de importancia propia y una receta de tipos de tensor que mantiene los tensores no-expertos en Q8_0 o superior. Se incorporó la capa MTP de unsloth. El autor aplicó un parche que hace que los productos matriciales por lotes acumulen en FP32 y desactiva la ruta int8 de matrices cooperativas. Los datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` en `chat_template_kwargs`: `xhigh`, `high` (por defecto), `low` u `off`.
- Procesamiento de imágenes y texto (pipeline `image-text-to-text`).
- Codificación y trabajo agéntico con herramientas y archivos, según las pruebas del autor.
- Soporte de tool calling / function calling (etiqueta `tool-calling`).
- Contexto largo nativo de 1M de tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa mediante `ngram-mod` drafting, y opción de drafting con la capa MTP (`draft-mtp` de llama.cpp, probado con 128 tokens en las cinco cuantizaciones menores).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir un codebase extenso y responder preguntas sobre arquitectura, dependencias o refactorizaciones sin fragmentar el contexto.
- Asistentes de programación agénticos: el soporte de tool calling y el modo de razonamiento configurable permiten integrarlo en bucles de edición de archivos, ejecución de tests y corrección iterativa.
- Procesamiento de documentos largos con imágenes: informes, contratos o papers con figuras y tablas pueden analizarse en una sola pasada gracias a la ventana de 1M y al proyector multimodal.
- Atención al cliente multi-turno: la ventana de 1M tokens permite mantener historiales de conversación muy largos sin truncamiento, con niveles de razonamiento ajustables según la complejidad de la consulta.
- Despliegue local en estaciones de trabajo con memoria unificada: las cuantizaciones Q4_K_XL y Q5_K_XL caben en un Strix Halo de 128 GB con contexto completo, lo que permite ejecutar el modelo en local sin GPU dedicada de datacenter.
- Extracción estructurada y agentes de automatización: el tool calling y el modo `reasoning_effort` permiten orquestar llamadas a APIs y pipelines de datos con control del coste de razonamiento.
- Evaluación comparativa de cuantizaciones: el repo incluye métricas KLD frente a BF16 y ratios de velocidad, útil para equipos que necesitan elegir el equilibrio calidad/memoria/velocidad en su hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor proporciona métricas de calidad de cuantización (KLD frente a BF16 en wikitext-2 y transcripciones agénticas) y de rendimiento en su hardware (Strix Halo, Windows 11):

| Metrica | Valor |
|---|---|
| Prefill 64k tokens (Q8_0, arranque limpio) | 986–990 tok/s |
| Prefill 64k tokens (Q8_0, tras 5,6 días encendido) | 689–721 tok/s |
| Decode (Q8_0, prompt de 600 tokens) | 39,7–40,0 tok/s |
| Llenado de 1.044.527 tokens (Q8_0) | 426 tok/s de media |
| Memoria GPU Q8_0 a 1M tras llenado completo | 66,2 GiB |
| KV cache a f16 | 25,0 KiB por token (25 GiB a 1M) |
| Q8_0 con matrices hyper-connection en F16 | 0,916 (prefill) y 0,920 (decode) respecto a Q8_0 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: Q8_0 a 1M requiere 66,2 GiB en GPU tras llenado completo; Q6_K_XL y Q4_K_XL cargan a 1M o como cuatro slots de 262k en un heap de 82,56 GiB (modo dinámico) o 96 GiB (carve-out fijo).
- GPU recomendadas: el autor probó en AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S, 128 GB DDR5). No hay datos para A100, H100 ni RTX 4090 en la información proporcionada.
- Cabe en GPU de consumo: sí, en equipos con memoria unificada de 128 GB (Strix Halo). Para RTX 4090 (24 GB) no hay datos; por tamaño de las cuantizaciones (repo de 104,3 GB) no cabría a contexto completo.
- Opciones de despliegue: llama.cpp (b13017 y b13323 medidos), con `llama-server -hf`; compatible con endpoints. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: ver tabla de benchmarks (decode ~40 tok/s en Q8_0, prefill ~990 tok/s en arranque limpio).
- Notas de memoria en Windows: con asignación dinámica (123 GB) un proceso obtiene 82,56 GiB de heap de dispositivo y los cargados empiezan a fallar por encima de ~79,9 GiB; con carve-out fijo de 96 GB quedan 31,6 GiB para Windows. En Linux con GTT no existe esta división y se dimensiona solo por RAM.
- Flags recomendados: `-lm none` (carga pesos en GPU en lugar de mapear archivo), `-lzm on` (tabla PLE en disco leída bajo demanda), `-ub 1024` a 1M (buffer de cómputo host de 567 MiB; `-ub 2048` reserva 3,2 GiB), `-fa on`, `-ctk f16 -ctv f16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta cuantización) | 35B cuerpo + 0,86B MTP + 20,5B PLE | 1.048.576 | Apache 2.0 | GGUF en HF (bitlamas) | Cuantizaciones con imatrix propia; métricas KLD y velocidad publicadas |
| Qwen/Qwen4-35B-A3B (original) | 35B cuerpo + 0,86B MTP + 20,5B PLE | 1.048.576 | Apache 2.0 | Pesos originales en HF | Modelo base; referencia BF16 para las métricas KLD |
| Cuantizaciones de unsloth (UD-Q6_K_XL y similares) | Mismo modelo base | 1.048.576 | Apache 2.0 | GGUF en HF | El autor indica que Q6_K_XL mide KLD menor que UD-Q6_K_XL; desde Q5_K_XL, las de unsloth miden menor o empatan |
| Cuantizaciones de ggml-org | Mismo modelo base | 1.048.576 | Apache 2.0 | GGUF en HF | Usadas como referencia en las comparativas KLD del autor |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; el modo `reasoning_effort` puede mitigar o agravar según configuración.
- Limitaciones de contexto o idioma: la ventana es de 1M tokens, pero el KV cache consume 25 GiB a f16 a plena ocupación, lo que condiciona el hardware; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; verificar términos del modelo base Qwen/Qwen4-35B-A3B.
- Caveats para producción: el autor solo ha medido en Windows 11 sobre Strix Halo; Linux y Mac no están probados. La decodificación especulativa `draft-mtp` solo se probó con 128 tokens y no se midió su velocidad ni tasa de aceptación. El flag `-hf` de llama.cpp no se ha probado en este repo. La tabla PLE reside en el shard 2 de cada cuantización y su tipo varía según el quant. El parche del autor (acumulación FP32 en productos matriciales, desactivación de int8 cooperativo) es necesario para reproducir sus cifras.
- El rendimiento absoluto de prefill varía con el tiempo desde el arranque (986–990 tok/s en limpio frente a 689–721 tok/s tras 5,6 días).
- El repo ocupa 104,3 GB, lo que exige espacio en disco considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bitlamas/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Harness gatto (C#): https://github.com/bitlamas/gatto
- Documentación técnica del repo: TECHNICAL.md (referenciado en la model card)
- Logs de medición: carpeta `method/` del repositorio
