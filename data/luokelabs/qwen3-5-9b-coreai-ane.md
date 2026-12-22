# luokelabs/Qwen3.5-9B-CoreAI-ANE

## Resumen

Qwen3.5-9B-CoreAI-ANE es una conversión experimental de Qwen3.5-9B (Alibaba Cloud / Qwen team) para ejecutarse en la Apple Neural Engine (ANE) mediante Core AI en macOS 27. Desarrollada por Luoke Labs como release de investigación, cuantiza los pesos del modelo objetivo con GPTQ LUT4 y añade dos drafters especulativos (DFlash y el MTP nativo de Qwen3.5) para acelerar la decodificación en chips Apple silicon.

El modelo resuelve un problema concreto de despliegue en local: conseguir latencias competitivas y menor consumo energético por token en Mac frente a la inferencia en GPU con MLX. Según los datos del autor, en un Mac mini M6 el decodificado tras prompts de 8K–16K alcanza 137–148 tok/s, aproximadamente 2,2 veces la velocidad de GPU MLX 4-bit con DFlash, con un 72–80 % menos de energía por token. Mantiene el contexto de 16K y el rendimiento en CMMLU (81,5 % en M6, 80,3 % en M4) respecto al modelo base en bf16.

Es relevante ahora porque demuestra que la ANE puede ser una alternativa viable a la GPU para inferencia de LLM en local con contexto largo y salida estructurada, aunque el soporte se limita a macOS 27 y a los chips probados (M4 y M6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con DeltaNet; compilado a paquetes Core AI para Apple Neural Engine |
| Parametros totales | 9B (según nombre del modelo base Qwen/Qwen3.5-9B; no verificado en el repo) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | 16K (paquetes de 8K y 16K incluidos) |
| Tipos de cuantizacion | GPTQ LUT4 (tabla de 16 entradas por matriz + escala por fila, base Hadamard online), capas 8–15 en INT8 por canal (LUT6 en target_m4), drafter LUT4 |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, paquetes Core AI, .npy (embeddings fp16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y no se reentrena: se cuantiza y se compila para la ANE. La cuantización es GPTQ LUT4 con una tabla de 16 entradas por matriz y escala por fila sobre una base Hadamard online; las capas 8–15 usan INT8 por canal (en el target M4 se sustituyen por LUT6 y se elimina FP8). El repositorio se divide en `target_m6/` (8 chunks de 4 capas + LM head, 4,8 GB), `target_m4/` (4,5 GB), `dflash/` (drafter DFlash de bloque 16, destilado por conocimiento desde este mismo target, 0,8 GB), `mtp/` (cabeza MTP nativa de Qwen3.5, 0,2 GB), `gh_packed/` (capas 16–31 empaquetadas para prefill pipeline ANE+GPU, 1,6 GB) y `embed_tokens_fp16.npy` (2,0 GB).

Las innovaciones destacables son la decodificación especulativa con dos drafters (DFlash y MTP) cuyas cabezas se restringen a subconjuntos de vocabulario (98.304 y 32.768 filas), el prefill pipeline entre ANE y GPU (desactivable con `PP=0`, que ahorra unos 6,5 GB de memoria) y la compilación a Core AI con caché persistente. El drafter DFlash se destiló sobre las salidas de este target concreto, por lo que la salida greedy coincide con la del objetivo.

## Capacidades

- Generación de texto en chino e inglés con modo thinking activable (los benchmarks principales se midieron con thinking desactivado).
- Razonamiento y conversación multi-turno con ventana de 16K tokens.
- Generación de código y salida JSON estructurada, donde el modelo rinde especialmente bien en ANE (135–160 tok/s en M6, 72,9–78,8 tok/s en M4 con prompts cortos).
- Decodificación especulativa integrada mediante DFlash y MTP para reducir latencia.
- Prefill pipeline ANE + GPU opcional para contextos largos.
- Servidor con API compatible con OpenAI (`runtime/serve_q9.sh`, puerto 8775).
- No se mencionan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Asistente conversacional local en chino: el modelo mantiene conversaciones multi-turno con 16K de contexto y un consumo de 0,47 J/token en M6, adecuado para uso continuado en portátil o Mac mini sin ventilador.
- Generación de código y JSON en pipelines locales: con 135–160 tok/s en prompts cortos en M6, sirve para autocompletado, extracción estructurada y validación de esquemas en herramientas de desarrollo que corren íntegramente en el Mac.
- Procesamiento de documentos largos: el decodificado tras prompts de 8K–16K se mantiene en 137–148 tok/s en M6 (2,2× la GPU MLX), lo que permite resumir o analizar contratos, informes o logs extensos sin degradación severa.
- Servidor de inferencia privado en macOS: el script de servicio expone una API compatible con OpenAI en localhost, útil para prototipos y aplicaciones internas que no pueden enviar datos a la nube.
- Evaluación de cuantización y decodificación especulativa: el repo incluye recetas, patches y resultados completos, por lo que es una base para investigar compilación a ANE y drafters destilados.
- Despliegue en Mac mini M4 de 24 GB: con `target_m4/` y 4,5 GB de pesos, cabe en equipos de gama media y ofrece 68 tok/s en decodificado con 8K de contexto y 0,21 J/token.
- Benchmarking energético: los datos de J/token permiten comparar eficiencia de ANE frente a GPU en cargas reales de chat y código.

## Benchmarks y rendimiento

Datos publicados por el autor (greedy, thinking off, mismo harness OpenAI-style):

| Metrica | ANE (este modelo) | GPU MLX 4-bit + DFlash | GPU MLX 4-bit |
|---|---|---|---|
| M6, chat chino (40 prompts), tok/s | 40,7 | 38,3 | 30,8 |
| M6, chat chino, J/token (equipo completo) | 0,47 | 1,10 | 0,78 |
| M6, code / JSON, prompts cortos, tok/s | 135 / 160 | 96 / 103 | ~32 |
| M6, prosa inglesa, prompts cortos, tok/s | 37,3 | 46,3 | ~32 |
| M6, decode tras 8K / 16K, tok/s | 143–148 / 137–141 | 65–76 / 56–66 | 29,5 / 27,9 |
| M6, prefill 8K / 16K, tok/s | 1157 / 1127 | 1130 / 1050 | 1027 / 996 |
| M6, CMMLU (335 preguntas) | 81,5 % | 81,5 % | 81,5 % (bf16: 81,5 %) |
| M4, chat chino (40 prompts), tok/s | 18,8 | 23,3 | 21,3 |
| M4, code / JSON, prompts cortos, tok/s | 72,9 / 78,8 | 62,4 / 64,0 | ~21,5 |
| M4, decode tras 8K / 16K, tok/s | 68,2 / 67,0 | 44,2 / 32,5 | 20,1 / 19,2 |
| M4, decode tras 8K, J/token | 0,21 | 0,75 | 1,52 |
| M4, prefill 8K / 16K, tok/s | 419 / 416 | 223 / 209 | 223 / 209 |
| M4, CMMLU (335 preguntas, ANE) | 80,3 % | 81,5 % | 81,5 % |

El autor indica que hay resultados adicionales de IFEval, HumanEval+ y límites en `RESULTS.md` del repositorio, no incluidos en la información disponible.

## Requisitos de hardware

- Apple silicon con macOS 27 (Core AI); probado en Mac mini M6 (32 GB) con `target_m6/` y Mac mini M4 (24 GB) con `target_m4/`; otros chips no verificados.
- Pesos: 4,8 GB (`target_m6/`), 4,5 GB (`target_m4/`), más 0,8 GB de DFlash, 0,2 GB de MTP, 2,0 GB de embeddings y 1,6 GB de `gh_packed/` si se activa el prefill pipeline.
- Memoria: con `PP=0` se ahorran unos 6,5 GB al no cargar pesos en GPU.
- No aplica a GPU NVIDIA/AMD ni a CUDA; el despliegue es exclusivamente vía Core AI y el runtime del repositorio (`serve_q9.sh`), no vLLM, llama.cpp, Ollama ni TGI.
- Primera carga: compilación de paquetes para el Mac (varios minutos); cargas posteriores desde la caché de Core AI.
- Throughput y latencia: ver tabla de benchmarks (hasta 160 tok/s en JSON en M6; 137–148 tok/s en decodificado 8K–16K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-CoreAI-ANE | 9B | 16K | CMMLU 81,5 % (M6), 137–148 tok/s decode 8K–16K | Apache-2.0 | Hugging Face, solo macOS 27 / Apple silicon |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | CMMLU bf16 81,5 % | Apache-2.0 | Hugging Face, multiplataforma |
| Qwen3.5-9B en GPU MLX 4-bit + DFlash | 9B | 16K (en el harness) | CMMLU 81,5 %, 56–76 tok/s decode 8K–16K | Apache-2.0 | Local en Mac vía MLX |
| z-lab/Qwen3.5-9B-DFlash | drafter | no disponible | Acelera decodificación del base | Apache-2.0 | Hugging Face |

La comparativa directa del autor muestra que la ANE gana en contexto largo, salida estructurada y eficiencia energética, mientras que la GPU MLX es más rápida en chat chino corto y prosa inglesa.

## Limitaciones y advertencias

- Release de investigación: el autor declara que no es un modelo usado en sus productos y que no hay garantías de soporte ni actualizaciones.
- Solo funciona en Apple silicon con macOS 27 (Core AI); no hay soporte para otras plataformas ni para versiones anteriores de macOS.
- Solo se han probado M4 y M6; otros chips quedan sin verificar.
- Idiomas limitados a chino e inglés; no hay datos de rendimiento en castellano.
- La cuantización GPTQ LUT4/INT8 puede degradar ligeramente la calidad frente a bf16; en M4 el CMMLU baja de 81,5 % a 80,3 %.
- La salida greedy coincide con el objetivo, pero el modo sampling y thinking no están cubiertos por los benchmarks principales.
- El drafter DFlash está destilado sobre este target concreto; sustituirlo o modificarlo puede invalidar la aceleración.
- La primera carga requiere compilar paquetes (varios minutos) y el prefill pipeline consume memoria adicional de GPU.
- Licencia Apache-2.0 con atribuciones a Qwen (Alibaba Cloud), Z-Lab/Modal (DFlash) y Anemll (anemll-forge); revisar `NOTICE` y `LICENSE` antes de uso comercial.
- Riesgo de alucinación estándar de un LLM de 9B; no hay evaluación de seguridad ni de sesgos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/Qwen3.5-9B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio con código, receta y resultados: https://github.com/luokelabs/qwen3.5-9b-ane
- Resultados detallados: https://github.com/luokelabs/qwen3.5-9b-ane/blob/main/RESULTS.md
- Drafter DFlash original: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Herramienta de conversión anemll-forge: https://github.com/Anemll/anemll-forge
