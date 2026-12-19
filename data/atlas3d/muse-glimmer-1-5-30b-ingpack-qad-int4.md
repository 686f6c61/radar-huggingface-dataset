# Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-QAD-INT4

## Resumen

Muse-Glimmer-1.5-30B-INGPACK-QAD-INT4 es una distribucion cuantizada del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, empaquetada por Atlas3D para su motor de inferencia `atlas-ingine`. El paquete contiene el backbone de texto en cuantizacion QAD `fractional_q4` con grupo de 256, un codificador de vision ViT-G/14 de 50 capas y un borrador especulativo DFlash-2 incluido como asistente. Todo se distribuye en un contenedor plano con alineacion de 2 MiB (`model.ingpack`, 15,38 GiB) pensado para carga por mmap.

La relevancia tecnica del paquete reside en su invariante de "cero recuantizacion": conserva la rejilla de cuantizacion QAD original de Meta bit a bit en lugar de recuantizar desde pesos descuantizados, evitando la regresion de perplejidad del +3,1 % al +3,7 % documentada en la especificacion de cuantizacion upstream. Ademas, incorpora decodificacion especulativa DFlash-2 y politicas hibridas de cache KV que reducen el uso de VRAM de la cache de 132,44 MiB (bf16 denso) a 41,39 MiB (q4 global y local).

El modelo base es un modelo imagen-texto-a-texto de 30B con licencia Apache 2.0, orientado a inferencia conversacional y multimodal. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de texto + ViT-G/14 de 50 capas) con borrador especulativo DFlash-2 |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAD fractional_q4 (grupo 256) en el backbone; KV cache con politicas bf16 denso, q4 global + bf16 local, q4 global + q4 local, q4 local + bf16 global |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta ademas a `USAGE_POLICY.md` del modelo upstream) |
| Formato de pesos | INGPACK1 (contenedor plano alineado a 2 MiB, mmap); safetensors fragmentados disponibles como alternativa; GGUF Q4_K como companero |
| Tamano del repositorio | 18,3 GB |
| Tamano del backbone | `model.ingpack`: 15,38 GiB |
| Tamano del asistente | `assistant/model.ingpack`: 1,67 GiB |
| Tokenizer | `tokenizer.json`: 26,83 MiB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal compuesta por un backbone de lenguaje de 30B y un codificador visual ViT-G/14 de 50 capas. El paquete de Atlas3D no reentrena ni modifica los pesos: empaqueta el checkpoint ya cuantizado `meta-models/Muse-Glimmer-1.5-30B-INT4` (revision `a40eef960bfb`) en un contenedor INGPACK1 con alineacion de 2 MiB, optimizado para carga mediante mmap y para su uso con el motor `atlas-ingine`.

La innovacion principal es la preservacion exacta de la rejilla QAD `fractional_q4` con grupo de 256. Segun la model card, recuantizar desde pesos descuantizados introduce una regresion de perplejidad del +3,1 % al +3,7 % respecto al checkpoint original, tal como se documenta en `qat_quantization_spec.json`; este paquete evita esa recuantizacion. Ademas se incluye un borrador especulativo DFlash-2 (`assistant/model.ingpack`, revision `1966a87abdb3`) para decodificacion especulativa, y se documentan ganchos LoRA (`lora_plato_hooks` con 6 taps PLATO) y politicas hibridas de KV cache. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Comprension de imagenes mediante el codificador ViT-G/14 de 50 capas.
- Razonamiento con presupuesto configurable: el servidor acepta `--reasoning-budget` (por ejemplo, 2048), lo que indica soporte de modo de razonamiento extendido.
- Decodificacion especulativa con borrador DFlash-2 integrado, con paridad exacta en el primer token (`exact_t0_parity: true`) respecto a la decodificacion plana.
- Cache KV hibrida configurable por politica (q4/bf16 combinando capas globales y locales).
- Soporte de adaptadores LoRA en tiempo de inferencia mediante ganchos PLATO (verificados con diferencia maxima absoluta de 0,0 sin LoRA activo y 0,36-0,47 con LoRA activo).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal conversacional en produccion: el modelo acepta entradas de imagen y texto y puede desplegarse con `ingine-serve` exponiendo un endpoint HTTP en el puerto 8003, con presupuesto de razonamiento ajustable segun la tarea.
- Analisis de documentos e imagenes en flujos internos: el codificador ViT-G/14 permite procesar capturas, diagramas o documentos escaneados junto con instrucciones en texto, sin necesidad de un pipeline OCR separado.
- Despliegue en GPUs de gama alta con VRAM limitada: la cuantizacion fractional_q4 reduce el backbone a 13,7 GiB de VRAM en V100 (sm_70) y 14,9 GiB en RTX 4090 (sm_89), lo que permite servir un modelo de 30B en una unica GPU de 24 GB.
- Aceleracion de inferencia con decodificacion especulativa: en RTX 4090 el borrador DFlash-2 eleva el throughput de 34,83 tok/s a 63,89 tok/s (factor 1,83) con una tasa de aceptacion del 40,82 %, adecuado para cargas interactivas con requisitos de latencia estrictos.
- Servicio con cache KV comprimida para contextos largos: la politica `global_q4_local_q4` reduce la cache KV de 132,44 MiB a 41,39 MiB manteniendo el top-1 identico al denso (KL de 0,0062), util para servir muchas sesiones concurrentes en la misma GPU.
- Personalizacion por cliente con LoRA: los ganchos PLATO permiten activar y desactivar adaptadores LoRA en caliente con restauracion exacta (diferencia maxima absoluta de 0,0 al desactivar), lo que facilita servir variantes por dominio sobre una unica copia de los pesos base.
- Integracion en pipelines de investigacion con `atlas-ingine`: el formato INGPACK1 con mmap y telemetria de preflight (`preflight_telemetry.json`) facilita la carga rapida (3,5 s en RTX 4090, 10,9 s en V100) y la verificacion de integridad mediante SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye verificaciones de hardware medidas con `atlas-ingine`:

| Escenario | Dispositivo | Carga (ms) | VRAM backbone (MiB) | VRAM KV (MiB) | Prefill (s) | Decode plano (tok/s) | Decode DFlash-2 (tok/s) | Aceleracion | Aceptacion |
|---|---|---|---|---|---|---|---|---|---|
| INGPACK1 | V100 (sm_70) | 10855,5 | 13701,9 | 96,7 | 0,506 | 17,29 | 16,63 | 0,96x | 37,26 % |
| Safetensors W4A16 | V100 (sm_70) | 11362,2 | 13701,9 | 96,7 | 0,505 | 17,31 | 16,62 | 0,96x | 37,26 % |
| GGUF Q4_K | RTX 4090 (sm_89, 24 GB) | 3540,3 | 14947,1 | 96,7 | 0,137 | 34,83 | 63,89 | 1,83x | 40,82 % |
| GGUF Q4_K | V100 (sm_70) | 7564,7 | 14947,1 | 96,7 | 0,34 | 20,26 | 25,98 | 1,28x | 40,82 % |

Politicas de KV cache medidas en RTX 4090 (4 configuraciones, prueba PVFT):

| Politica KV | VRAM KV (MiB) | Top-1 igual al denso | KL vs denso |
|---|---|---|---|
| Denso bf16 | 132,44 | si | 0,0 |
| Global q4 + local bf16 | 96,69 | si | 0,0045976 |
| Global q4 + local q4 | 41,39 | si | 0,0061574 |
| Local q4 + global bf16 | 77,14 | si | 0,0027415 |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,7 GiB de backbone en V100 (sm_70) con INGPACK1; 14,9 GiB en RTX 4090 (sm_89) con GGUF Q4_K; la cache KV anade entre 41,39 MiB y 132,44 MiB segun politica.
- GPU recomendadas: V100 (sm_70) verificada, RTX 4090 (sm_89, 24 GB) verificada. No hay datos para A100 ni H100 en la informacion proporcionada.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB (14,9 GiB de backbone mas cache KV).
- Opciones de despliegue: `atlas-ingine` mediante `ingine-serve` con `--kv-hybrid-policy`, `--draft-speculative-dflash2` y `--reasoning-budget`; tambien existen variantes en safetensors W4A16 y GGUF Q4_K como companeras. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: prefill de 0,137 s en RTX 4090 y 0,505-0,506 s en V100; decodificacion plana de 34,83 tok/s en RTX 4090 y 17,29-17,31 tok/s en V100; con DFlash-2, 63,89 tok/s en RTX 4090 y 16,63-25,98 tok/s en V100.
- Carga del modelo: 3,54 s en RTX 4090 (GGUF Q4_K), 7,56 s en V100 (GGUF Q4_K) y 10,86-11,36 s en V100 (INGPACK1 y safetensors).
- Nota: en V100 con INGPACK1 y safetensors, DFlash-2 no aporta aceleracion (0,96x) pese a una tasa de aceptacion del 37,26 %; la aceleracion solo se observa con GGUF Q4_K (1,28x en V100, 1,83x en RTX 4090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-QAD-INT4 | 30B | no disponible | INGPACK1, safetensors, GGUF Q4_K | Apache 2.0 | Paquete cuantizado QAD fractional_q4 con DFlash-2 y KV hibrida; 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | Apache 2.0 (con `USAGE_POLICY.md`) | Modelo base sin cuantizar; referencia upstream |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | no disponible | no disponible | Apache 2.0 (con `USAGE_POLICY.md`) | Checkpoint INT4 original de Meta; fuente de la rejilla QAD preservada |
| Otros modelos multimodales de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un modelo conversacional multimodal de 30B, se recomienda validacion en dominios sensibles.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la ficha; no se puede asumir cobertura multilingue.
- Restricciones de licencia: el paquete es Apache 2.0, pero los artefactos del modelo siguen sujetos al `USAGE_POLICY.md` del upstream de Meta Superintelligence Labs; es obligatorio revisar ambas antes de uso comercial.
- Dependencia de motor: el formato INGPACK1 esta disenado para `atlas-ingine`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para el contenedor principal.
- Decodificacion especulativa: DFlash-2 no acelera en V100 (0,96x), por lo que su uso debe evaluarse por hardware; la aceleracion aparece con GGUF Q4_K.
- Politicas KV q4: aunque el top-1 coincide con el denso en las cuatro configuraciones medidas, las politicas q4 introducen divergencia KL no nula (hasta 0,0062), relevante en tareas de alta precision.
- Madurez del repositorio: 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion por terceros.
- Verificacion de integridad: se recomienda comprobar los SHA-256 con `SHA256SUMS.txt` antes de desplegar.
- La seccion de verificacion de hardware de la model card aparece truncada en la informacion proporcionada (el campo `compute_sanitizer` esta incompleto: "4/4 tools (memcheck, initcheck, syncch").

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-QAD-INT4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base cuantizado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Motor de inferencia atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
- Sumas de verificacion: https://huggingface.co/Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-QAD-INT4/blob/main/SHA256SUMS.txt
