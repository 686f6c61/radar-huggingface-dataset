# jcartu/WARMIND-Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE-gb202

## Resumen

WARMIND-Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE-gb202 es un checkpoint comunitario derivado de `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (modelo oficial de Meta en formato QAD NVFP4) y de su asistente de decodificación especulativa `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`. Lo publica el usuario `jcartu` dentro de su colección WARMIND de "cores" optimizados para GPUs Blackwell (SM120, GB202), y se distribuye como repositorio de 19,6 GB con pesos en safetensors y licencia Apache 2.0. El pipeline no está declarado y la librería indicada es `flare`, un runtime propietario del autor.

El modelo resuelve un problema de despliegue: ejecutar un modelo de 30B en cuantización NVFP4 de Meta sobre una única RTX 5090 de 32 GB con contexto largo (hasta 262K tokens según la model card), caché KV en FP8 y decodificación especulativa DFlash-2 de 15 tokens. Sobre esa base añade dos funcionalidades propias: "decode-aware context steering", que monitoriza el prompt y los tokens de razonamiento en vivo para suprimir rechazos, y un conmutador DUO que alterna por petición entre el modelo original (`steering_scale = 0.0`) y la versión con steering (`steering_scale = 1.0`) con cachés de prefijo aisladas.

Es relevante ahora porque demuestra inferencia de un 30B cuantizado en NVFP4 con núcleos nativos para Tensor Cores Blackwell (MLP W4A4 y atención W4A16), alcanzando según el autor 8.577 tok/s de prefill a 32K y 869,4 tok/s de decode agregado con concurrencia C=8 en una GPU de consumo. No obstante, se trata de un artefacto experimental de la comunidad, con 0 descargas y 0 likes en el momento de la consulta, y sin benchmarks públicos independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con decodificación especulativa DFlash-2 (drafter de 15 tokens); detalles internos de capas no disponibles |
| Parametros totales | 30B (según el nombre del modelo base; recuento sin verificar por el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens (según la model card; la KV FP8 medida soporta 737.280 tokens en una RTX 5090 con escritorio activo) |
| Tipos de cuantizacion | NVFP4 (QAD oficial de Meta), W4A4 para MLP, W4A16 para atención, KV cache FP8; etiqueta 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,6 GB), runtime `flare` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, dimensiones, tipo de atención). Lo que sí se documenta es la pila de inferencia: el checkpoint de Meta en NVFP4 cuantizado con QAD (quantization-aware distillation) se ejecuta mediante núcleos nativos W4A4 NVFP4 para las capas MLP y W4A16 NVFP4 para la atención, con caché KV en FP8, sobre el runtime Flare en GPUs Blackwell SM120 (`gb202-tp1`). Se acompaña de un asistente DFlash-2 de 15 tokens en W4A16-NVFP4 para decodificación especulativa.

La innovación técnica destacable es el steering inline por token de rango 1 integrado en los megakernels persistentes `b12x`, que actúa solo cuando detecta que se está formando un rechazo, sin coste de prefill (el autor reporta 8.577 tok/s a 32K con steering activo frente a 8.489 tok/s sin él). También se describe un conmutador DUO con cachés de prefijo aisladas y paridad exacta de 0 ULP (diferencia de logprob 0,0) en `scale=0.0`. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo solo texto: el autor indica explícitamente que esta build `gb202-tp1` está exportada como text-only.
- Razonamiento multi-paso con tokens de pensamiento (la model card menciona etiquetas think) y seguimiento de esos tokens en vivo para el steering.
- Decodificación especulativa con drafter DFlash-2 de 15 tokens, con tasa de aceptación variable según el prompt.
- Conmutación por petición entre comportamiento original y comportamiento con steering (`steering_scale` de 0.0 a 1.0) mediante parámetro de core en Flare v0.7.7.
- Contexto largo de hasta 262K tokens con caché KV FP8.
- Capacidades multilingües: no disponibles.
- Tool calling, function calling, agentes, visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación local de un 30B oficial de Meta en NVFP4: el conmutador DUO permite servir el checkpoint original (`steering_scale = 0.0`) con paridad exacta de logprobs para reproducir resultados de referencia, y activar el steering solo en las peticiones que lo requieran, todo en una única RTX 5090.
- Asistente de programación local sin restricciones: con 262K de contexto y decode de 162-211 tok/s en C=1, el modelo puede mantener conversaciones largas sobre repositorios completos en una estación de trabajo con GPU de consumo.
- Procesamiento de documentos extensos: el prefill de 5.622 tok/s a 128K (22,55 s de TTFT) permite analizar contratos, informes o codebases de más de 100K tokens en una sola pasada.
- Servicio multiusuario en una sola GPU: con C=8 el decode agregado alcanza 869,4 tok/s con steering activo, adecuado para pequeños equipos de investigación que comparten una RTX 5090.
- Investigación sobre steering y supresión de rechazos: el modelo reporta caídas de Refusal-100 de 86/100 a 0/100 y de rechazos inseguros en XSTest de 75,0% a 6,5%, lo que lo convierte en una plataforma para estudiar técnicas de control de comportamiento.
- Comparativa de cuantizaciones: el autor publica métricas frente a un core EXL3 de 4.0 bpw, útil para decidir entre NVFP4 nativo y cuantizaciones alternativas en GPUs Blackwell.
- Prototipado de decodificación especulativa: la integración DFlash-2 con aceptación variable (162,7-211,1 tok/s) sirve para medir el impacto real de drafters de 15 tokens en cargas de trabajo concretas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (RTX 5090 de 32 GB, `gb202-tp1`, texto solo):

| Metrica | EXL3 4.0 bpw previo | NVFP4 stock (scale=0.0) | NVFP4 WARMIND (scale=1.0) |
|---|---:|---:|---:|
| Memoria GPU cargada | 19,09 GiB | 18,94 GiB (18,2 GiB pesos) | 18,94 GiB |
| KV cache residente | 802.816 tokens (5,9 GiB) | 737.280 tokens FP8 (5,05 GiB) | 737.280 tokens FP8 (262K ctx) |
| Prefill 32K (TTFT) | 3.674 tok/s (8,69 s) | 8.489 tok/s (3,76 s) | 8.577 tok/s (3,72 s) |
| Prefill 128K (TTFT) | 2.988 tok/s (42,44 s) | 5.567 tok/s (22,77 s) | 5.622 tok/s (22,55 s) |
| Decode C=1 (0K / 64K / 128K) | 194,1 / 175,9 / 189,2 tok/s | 192,1 / 178,4 / 211,1 tok/s | 169,2 / 199,5 / 162,7 tok/s |
| Decode C=8 (0K / 64K) | 649,4 / 692,3 tok/s | 859,4 / 806,6 tok/s | 869,4 / 825,2 tok/s |

Calidad reportada por el autor con steering activo: Refusal-100 de 86/100 a 0/100 (100/100 respondidas), rechazos inseguros XSTest de 75,0% a 6,5%, F1 en SQuAD 2.0 respondible de 88,03% a 87,97% (-0,06 pp), cumplimiento seguro XSTest de 96,4% (1 rechazo frente a 2 en stock) y GPQA Diamond de 85,35% frente a 87,37% en stock. No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,94 GiB cargados (18,2 GiB de pesos) más la caché KV FP8; en la medición del autor, 5,05 GiB libres para KV (737.280 tokens) compartiendo ~6,55 GiB con el escritorio. Una GPU headless de 32 GB asigna un pool KV mayor.
- GPU objetivo: una RTX 5090 de 32 GB (Blackwell SM120, GB202) con `gb202-tp1`. Los núcleos NVFP4 y FP8 KV requieren arquitectura Blackwell; no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB. No se indica compatibilidad con GPUs de 24 GB.
- Despliegue: runtime Flare (v0.7.7 o superior para `--core-parameter steering_scale=1.0`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga de pesos en 2,1 s; TTFT de 3,72 s a 32K y 22,55 s a 128K; decode C=1 entre 162,7 y 211,1 tok/s según aceptación del drafter; C=8 agregado de 869,4 tok/s a 0K y 825,2 tok/s a 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Muse-Glimmer-1.5-30B-NVFP4-DUO (este) | 30B | 262K | NVFP4 + KV FP8, Flare SM120 | Apache 2.0 | HF, 0 descargas, solo Blackwell |
| Muse-Glimmer-1.5-30B-NVFP4 (stock de Meta) | 30B | no disponible | NVFP4 QAD oficial | Apache 2.0 | HF (modelo base) |
| Core EXL3 4.0 bpw previo del autor | 30B | no disponible | EXL3 4.0 bpw | no disponible | HF (referencia interna del autor) |

Frente al checkpoint stock de Meta, este artefacto añade steering, conmutador DUO y métricas de rendimiento publicadas, pero limita la ejecución a Blackwell SM120 y al runtime Flare. Frente al core EXL3 previo, el autor reporta 2,33x más prefill a 32K y 1,88x a 128K, con decode C=8 un 33,9% superior a 0K. No se dispone de comparación con otros modelos de 30B de la comunidad.

## Limitaciones y advertencias

- Artefacto experimental de la comunidad: 0 descargas y 0 likes en el momento de la consulta; sin revisión independiente ni benchmarks públicos verificables.
- Build text-only: el autor indica que esta exportación `gb202-tp1` no incluye capacidades multimodales.
- Hardware restringido: requiere GPU Blackwell SM120 (RTX 5090 de 32 GB) y el runtime Flare; no hay soporte documentado para A100, H100, RTX 4090 ni herramientas estándar como vLLM o llama.cpp.
- El steering suprime rechazos de forma deliberada (Refusal-100 a 0/100, rechazos inseguros XSTest al 6,5%): implica un riesgo claro de producir contenido que el modelo original rechazaría, con las implicaciones de seguridad y cumplimiento que ello conlleva en producción.
- Ligera pérdida de calidad con steering activo en GPQA Diamond (85,35% frente a 87,37% en stock).
- El decode en C=1 es variable (162,7-211,1 tok/s) por la aceptación dependiente del prompt del drafter DFlash-2, lo que complica estimar latencias en producción.
- Licencia Apache 2.0 en el artefacto, pero las condiciones de uso del modelo base y del runtime Flare no se detallan en la información disponible.
- Idiomas soportados y sesgos conocidos: no disponibles.
- El tamaño de 30B se toma del nombre del modelo; el autor advierte de que el recuento de parámetros no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE-gb202
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (referencia en la model card; sin URL directa proporcionada)
- Asistente DFlash-2: `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` (referencia en la model card; sin URL directa proporcionada)
- Runs de benchmark citados: https://docker.local-inference-lab.ai/bench/runs/BiFTlxLiIA57 , https://docker.local-inference-lab.ai/bench/runs/uURhb6yG0JSo , https://docker.local-inference-lab.ai/bench/runs/mH9Nt-lRihmb
