# kingjones777/Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF en formato ROCmFP4 (ftype 106) del modelo base `inclusionAI/Ling-3.0-flash`, publicada por el usuario kingjones777. Se trata de una build de investigación orientada a hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con 128 GB de memoria unificada) y pensada para ejecutarse con el motor de inferencia Super Roc, un fork de llama.cpp/ggml con soporte para los tipos de tensor ROCmFPX.

El modelo subyacente es un MoE de arquitectura `bailingmoe3` con 127.486.405.600 parámetros totales según los metadatos del Hub, 43 bloques y una ventana de contexto declarada de 262.144 tokens en el fichero GGUF. La particularidad de esta build "Research" no es el modelo en sí (es el mismo checkpoint alineado que la build de servicio del autor), sino la receta de cuantización: el tensor `output.weight` (la cabeza LM) se deja en 4 bits (`Q4_0_ROCMFP4_FAST`) en lugar de protegerlo en `Q6_K`, lo que permite medir el coste real de esa decisión.

Es relevante ahora porque documenta de forma explícita una práctica poco habitual: publicar builds de investigación emparejadas con builds de servicio para cuantificar el impacto de decisiones concretas de cuantización en calidad y velocidad. El autor advierte que la cabeza LM en 4 bits es un riesgo de calidad serio y que esta build no debe usarse para servir usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3 (MoE), 43 bloques, `nextn_predict_layers = 1` (cabeza MTP en `blk.42`) |
| Parametros totales | 127.486.405.600 (metadatos del Hub); 938 tensores en el GGUF |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en el GGUF; 131.072 cargados en las mediciones del autor |
| Tipos de cuantizacion | ROCmFP4 / ROCmFPX: `Q4_0_ROCMFP4_STRIX_LEAN` (ftype 106) para el cuerpo; `output.weight` en `Q4_0_ROCMFP4_FAST` (101); `token_embd.weight` en `Q5_K` (13); 4,27 BPW |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (68.020.249.248 bytes; repo de 68,0 GB) |

## Arquitectura y entrenamiento

El modelo base `inclusionAI/Ling-3.0-flash` emplea la arquitectura `bailingmoe3`, un transformer de mezcla de expertos con 43 bloques y una cabeza de predicción multi-token (MTP) adicional en el bloque 42 (`nextn_predict_layers = 1`), lo que habilita decodificación especulativa nativa si el motor la soporta. Los metadatos del GGUF indican 262.144 tokens de contexto máximo y 938 tensores en el fichero.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, la composición de datos ni si se aplicaron etapas de RLHF o DPO: la model card de esta build no cubre esos detalles y son atribuibles al modelo base, no al cuantizado. La innovación técnica destacable de esta publicación es la propia receta de cuantización: el autor ejecutó `llama-quantize` con el tipo `Q4_0_ROCMFP4_STRIX_LEAN` y sin `--output-tensor-type`, de modo que la cabeza de salida queda en 4 bits. El proceso parte de un GGUF BF16 de 255.091.083.232 bytes (938 tensores) generado desde `inclusionAI/Ling-3.0-flash` en el commit `42766a814ab117e75e2e61465d5e131b72d931a3`; el dry-run estimaba 64.862,93 MiB a 4,27 BPW y el fichero final difiere en +6,235 MiB.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Modo de razonamiento ("thinking") conmutable por petición mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo del autor se lanza desactivado (`--think off`).
- Tool calling / function calling: el autor reporta 7/8 en modo required y 7/8 en modo auto sobre su conjunto de pruebas.
- Caché de prompt: 6.972 de 6.996 tokens reutilizados en el segundo turno en sus mediciones.
- Contexto largo: hasta 131.072 tokens cargados en las pruebas del autor (el fichero declara 262.144).
- Generación de código: medida específica de 41,6 tok/s de media en dos prompts de código.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Estudio del impacto de la cuantización de la cabeza LM: el caso de uso principal declarado por el autor. Permite comparar esta build (cabeza en `Q4_0_ROCMFP4_FAST`) con la build de servicio (cabeza en `Q6_K`) y cuantificar el coste en calidad frente a los 1,3 tok/s y 116 MB de diferencia.
- Evaluación de formatos ROCmFP4/ROCmFPX en Strix Halo: sirve para validar el rendimiento de los tipos de tensor ROCmFP4 sobre gfx1151 (Ryzen AI Max+ 395) con llama.cpp modificado.
- Benchmarking de motores de inferencia en hardware AMD: con 453,3 tok/s de prompt processing (p1k) y 44,99 tok/s de generación (p1k) medidos en Super Roc 0.20.0, es una referencia útil para comparar forks de llama.cpp.
- Pruebas de tool calling en local: los 7/8 de acierto en required y auto permiten evaluar pipelines de function calling en un equipo de escritorio con 128 GB de memoria unificada, sin GPU dedicada.
- Experimentos de contexto largo en memoria unificada: cargar 131.072 tokens en un Ryzen AI Max+ 395 permite probar tareas de resumen o recuperación sobre documentos extensos en hardware de consumo.
- Integración con Lemonade: el autor documenta el flujo `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade` y `lemonade pull`/`lemonade chat`, útil para prototipar un asistente local conversacional.
- Referencia para investigación en cuantización de MoE: al publicar hashes, tipos exactos por tensor y cifras de dry-run, la build sirve como caso reproducible para estudiar recetas de cuantización en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de rendimiento de inferencia y de tool calling, medidas por el autor en un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0 (release candidate), una petición a la vez, el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 124 s |
| Prompt tok/s (p1k) | 453,3 |
| Prompt tok/s (p8k) | 203,8 |
| Generacion tok/s (p1k) | 44,99 |
| Generacion tok/s (p8k) | 40,0 |
| Generacion de codigo tok/s | 41,6 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 | 6.972 / 6.996 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | off |

El bloque "Receipts" de la model card añade una medición de decode de 32,0 tok/s con prompt de 103,4 tok/s, y compara con la build de servicio: 32,0 tok/s frente a 30,7 tok/s, con 68.020.249.248 bytes frente a 68.136.565.408 bytes.

## Requisitos de hardware

- VRAM/memoria: el fichero pesa 68.020.249.248 bytes (unos 63,3 GiB); con 131.072 tokens de contexto cargados se necesita un equipo con al menos 128 GB de memoria unificada, como el Ryzen AI Max+ 395 usado por el autor.
- GPU recomendadas: AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). No hay datos de funcionamiento en A100, H100 ni RTX 4090; los tipos ROCmFP4 son específicos de ROCm/AMD.
- GPU de consumo: no cabe en GPUs de consumo con 16-24 GB de VRAM por el tamaño del fichero; requiere memoria unificada de gran capacidad o varias GPU.
- Despliegue: Super Roc (motor del autor, fork de llama.cpp/ggml), con integración documentada en Lemonade. No es compatible con llama.cpp mainline, Ollama ni LM Studio, porque los tipos de tensor ROCmFPX no están en mainline.
- Latencia y throughput: 453,3 tok/s de prompt a p1k y 44,99 tok/s de generación a p1k; 203,8 tok/s de prompt y 40,0 tok/s de generación a p8k; 124 s de carga.
- Comando de ejemplo: `superroc serve --host 127.0.0.1 --port 8080 llm --model Ling-3.0-flash-I-Research-ROCmFP4-STRIX_LEAN.gguf --served-model-name ling-3.0-flash-research --context 131072 -t 0 --presence-penalty 0 --think off`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Esta build (Research, ftype 106) | 127,5 B totales (MoE) | 262.144 en GGUF; 131.072 cargados | MIT | GGUF ROCmFP4; Super Roc | Cabeza LM en 4 bits; 32,0 tok/s decode; 68.020.249.248 bytes |
| Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF (build de servicio del mismo autor) | 127,5 B totales (MoE) | no disponible | MIT | GGUF ROCmFP4; Super Roc | Cabeza LM en `Q6_K`; 30,7 tok/s decode; 68.136.565.408 bytes |
| inclusionAI/Ling-3.0-flash (BF16) | 127,5 B totales (MoE) | 262.144 (según GGUF derivado) | no disponible | BF16 GGUF de 255.091.083.232 bytes | Punto de partida de ambas builds |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- La cabeza LM en 4 bits (`Q4_0_ROCMFP4_FAST`) es un riesgo de calidad real en esta arquitectura; el autor afirma haber visto cabezas sin proteger degradar un modelo de 4/5 a 1/5 en sus propias evaluaciones. Esta build es para estudiar ese efecto, no para servir usuarios.
- Requiere una build de llama.cpp con soporte ROCmFPX; llama.cpp mainline, Ollama y LM Studio no cargan estos tipos de tensor.
- El autor recomienda usar `Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF` como build de servicio en lugar de esta.
- "Research" en el nombre se refiere a la receta de cuantización, no a un modelo modificado: es el mismo checkpoint alineado de `inclusionAI/Ling-3.0-flash`, sin ablación ni desalineación.
- No hay datos publicados de benchmarks de calidad ni de sesgos conocidos en la información disponible.
- No hay información sobre idiomas soportados; la model card no detalla cobertura multilingüe.
- Las métricas de rendimiento proceden de un único equipo (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 release candidate) y de una sola petición simultánea; no son extrapolables a otros entornos.
- La licencia MIT del repositorio de cuantización no necesariamente cubre los términos del modelo base `inclusionAI/Ling-3.0-flash`, cuya licencia no se detalla en la información proporcionada; conviene verificarla antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF
- Build de servicio del mismo autor: https://huggingface.co/kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Perfiles citados en la model card: https://github.com/charlie12345 y https://github.com/kyuz0
