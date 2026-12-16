# florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt

## Resumen

Hy4-flash Hybrid Q5_K-Q4_K (Basalt) es una cuantización comunitaria del modelo multimodal `tencent/Hy4-flash` de Tencent, publicada por el usuario `florian862-art` para el motor de inferencia Basalt. Se trata de un empaquetado híbrido que combina cuantización K-quant de 5 bits (`Q5_K`) en 25 capas con una mezcla de `Q4_K`/`Q5_K` en 16 capas, pensado para ejecutar el modelo en estaciones de trabajo con 128–192 GB de RAM y GPUs de consumo de las series RTX 30/40/50.

El modelo base es un transformer MoE multimodal (entrada imagen-texto, salida texto) con capacidades en inglés y chino, distribuido bajo la licencia propietaria Tencent Hy v1.0. La aportación de este paquete no es el modelo en sí, sino una receta de cuantización que reduce el consumo de RAM en unos 9 GiB respecto al pack `25L-Q6_K / 16L-NVFP4`, aumenta el número de slots de expertos en VRAM (242 frente a 205) y mejora la fidelidad frente al checkpoint BF16 original (KLD medio de 0,14435 frente a 0,209 del NVFP4 oficial).

Es relevante porque demuestra que es posible servir un MoE multimodal de gran tamaño en hardware no profesional (dos RTX 5070 Ti de 16 GB más 192 GB de DDR5) sin depender de hardware Blackwell ni de kernels NVFP4, manteniendo una tasa de acierto Top-1 del 88,86% en la evaluación de KLD del motor Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (el modelo base es MoE, pero no se publica el número de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Híbrida: `Q5_K` en 25 capas y `Q4_K`/`Q5_K` en 16 capas; componente Engram en `F8_E4M3_RAW` sin pérdida (59,0 GiB, mapeado desde NVMe) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License v1.0 (`tencent-hy-license`, marcada como `other`) |
| Formato de pesos | Formato nativo de Basalt (repo de 171,4 GB en disco; 159,7 GiB de tamaño del pack) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4-flash` es un transformer con arquitectura Mixture-of-Experts y capacidad multimodal (procesa imagen y texto para generar texto). Incluye un componente denominado Engram almacenado en `F8_E4M3_RAW` que permanece mapeado en memoria desde SSD y no consume RAM. La model card del paquete cuantizado no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información corresponde al modelo original de Tencent y no está disponible en la información proporcionada.

La innovación técnica de este paquete reside en la cuantización híbrida y en las contribuciones al motor Basalt: soporte CUDA de down-projection `Q5_K` para MoE agrupado (PR #1239), kernels AVX2 multi-token para K-quant en CPU (PR #955), reparto multi-GPU con `--gpu-mode split` y balanceo dinámico ponderado por routing (PR #938), y corrección de un fallo de spill a SSD en modo split (PR #1225). La cuantización se generó directamente desde el checkpoint BF16 oficial de 148 shards con redondeo determinista y sin datos de calibración. El motor Basalt soporta además decodificación especulativa (`--spec 8`) y KV cache en FP8.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Razonamiento y generación de texto en inglés y chino.
- Componente de visión verificado con SigLIP2 (aceptación de draft del 77,2% en modo conversacional y 98,8% en modo estructurado).
- Decodificación especulativa con DFly2 verificada en el motor Basalt.
- Soporte de ejecución multi-GPU en modo split con balanceo ponderado por routing.
- KV cache cuantizada en FP8.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Inferencia multimodal en estación de trabajo: el pack está diseñado para cargarse en 128–192 GB de RAM con GPUs RTX 30/40/50, permitiendo consultas imagen-texto en local sin hardware de centro de datos.
- Despliegue en dos GPUs de consumo: con `--gpu-mode split` y dos RTX 5070 Ti de 16 GB se obtienen 242 slots de expertos en VRAM (75,9–82,6% de tasa de acierto), suficiente para servir el modelo con throughput de 54,1 t/s en modo conversacional.
- Evaluación de fidelidad de cuantizaciones: el pack sirve como referencia para comparar KLD frente al BF16 (0,14435 medio, 2,4083 en p99) y frente al NVFP4 oficial (0,209), útil en pipelines de investigación sobre cuantización de MoE.
- Procesamiento por lotes de documentos con imágenes: el modo estructurado alcanza 78,6 t/s de generación y 1.627 t/s de prefill con 16K de contexto, adecuado para extracción de información de capturas o formularios.
- Aplicaciones bilingües inglés-chino: atención al cliente o análisis de contenido en ambos idiomas, aprovechando que el modelo base está entrenado para en y zh.
- Prototipado de agentes multimodales en local: aunque no se documenta tool calling, el modelo puede integrarse en pipelines propios que gestionen el bucle de herramientas externamente.
- Investigación en motores de inferencia: el pack depende de Basalt > v0.6.2 y sirve para validar los kernels K-quant y el reparto multi-GPU en hardware no Blackwell.

## Benchmarks y rendimiento

Evaluación del motor Basalt (`basalt-bench --kld 100 --kld-t 1 --kv fp8`, 25.500 filas, perplejidad base 18,4162):

| Pack | Tamano en disco | RAM cargada (+ ~7,2 GiB GPU) | KLD medio ↓ | KLD p99 ↓ | Top-1 ↑ |
|---|---|---|---|---|---|
| `25L-Q6_K / 16L-NVFP4` | 169,6 GiB | 100,0 GiB (107,2 total) | 0,13973 | 2,4752 | 89,29% |
| **`25L-Q5_K / 16L-Q4_K-Q5_K` (este pack)** | **159,7 GiB** | **91,0 GiB (98,2 total)** | **0,14435** | **2,4083** | **88,86%** |
| `Hy4-flash-NVFP4` oficial | 147,8 GiB | 77,8 GiB (85,4 total) | 0,209 | ~3,21 | 86,14% |
| `25L-Q4_K / 16L-Q3_K` (compacto) | 139,7 GiB | 71,0 GiB (78,2 total) | 0,23735 | 3,7949 | 85,08% |

Rendimiento medido en 2× RTX 5070 Ti 16 GB + Intel Core Ultra 7 270K Plus + 192 GB DDR5 (`--gpu 1,0 --gpu-mode split --kv fp8 --spec 8`):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 25 s (98,2 GiB residentes, 0,0% de lecturas de fichero) |
| Slots de VRAM | 154 + 88 = 242 (tasa de acierto 75,9–82,6%) |
| Prefill (pp16384) | 1.627 t/s |
| Generación conversacional | 54,1 t/s |
| Generación estructurada | 78,6 t/s |
| Aceptación de draft (visión SigLIP2 / DFly2) | 77,2% conversacional / 98,8% estructurado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: 128–192 GB recomendados; el pack carga 91,0 GiB en RAM más unos 7,2 GiB en GPU (98,2 GiB totales). El componente Engram de 59,0 GiB se mapea desde NVMe y no consume RAM.
- VRAM: ~7,2 GiB de reserva base más los slots de expertos; con dos RTX 5070 Ti de 16 GB se alcanzan 242 slots (154 + 88).
- GPUs compatibles: RTX 30/40/50 (Ampere, Ada, Blackwell) sin dependencia de kernels NVFP4; el autor indica compatibilidad nativa con RTX 3090, 4090 y serie 50.
- No cabe en una única GPU de consumo: requiere reparto multi-GPU (`--gpu-mode split`) o un acelerador de gran VRAM.
- Despliegue: motor Basalt > v0.6.2 (con PR #1239 y PR #955 fusionadas en `jesdga95/basalt`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en 25 s; prefill 1.627 t/s a 16K de contexto; generación 54,1 t/s (conversacional) y 78,6 t/s (estructurada) en la configuración de dos RTX 5070 Ti.
- Alternativa para equipos más pequeños: el pack compacto `25L-Q4_K / 16L-Q3_K` requiere 96 GB de RAM y puede ejecutarse con 64 GB usando spill a NVMe, a costa de peor fidelidad (KLD 0,23735).

## Comparativa con modelos similares

| Modelo / pack | Parametros | Contexto | KLD medio | Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4-flash Hybrid Q5_K-Q4_K (este pack) | No disponible (MoE) | No disponible | 0,14435 | 88,86% | Tencent Hy v1.0 | Hugging Face, 361 descargas |
| Hy4-flash Hybrid Q6_K-NVFP4 | No disponible (MoE) | No disponible | 0,13973 | 89,29% | Tencent Hy v1.0 | Hugging Face, mismo autor |
| Hy4-flash-NVFP4 oficial (jesdga) | No disponible (MoE) | No disponible | 0,209 | 86,14% | Tencent Hy v1.0 | Hugging Face |
| Hy4-flash Hybrid Q4_K-Q3_K (compacto) | No disponible (MoE) | No disponible | 0,23735 | 85,08% | Tencent Hy v1.0 | Hugging Face, mismo autor |

No se dispone de datos de modelos de otros fabricantes para comparar en la información proporcionada.

## Limitaciones y advertencias

- Licencia propietaria Tencent Hy v1.0: es necesario revisar los términos de uso comercial en el enlace de licencia antes de desplegar en producción.
- Solo inglés y chino: no hay soporte declarado para castellano ni otros idiomas.
- Cuantización con pérdida: el KLD medio de 0,14435 implica degradación respecto al BF16; el p99 de 2,4083 indica colas de error más altas en casos atípicos.
- Requisitos de hardware elevados: 128–192 GB de RAM y reparto multi-GPU; no es viable en un portátil o en una única GPU de consumo.
- Dependencia estricta del motor Basalt > v0.6.2: sin las PR #1239 y #955 fusionadas, el pack no funciona correctamente.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- El repo ocupa 171,4 GB en disco, lo que exige almacenamiento NVMe de alta capacidad para el Engram mapeado.
- No se documentan capacidades de tool calling ni de agentes; cualquier uso en ese sentido requiere una capa externa.
- El número de descargas (361) y de likes (0) es bajo, por lo que la validación comunitaria del pack es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md#community-hybrid-packs
- Informe de precisión: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md#hybrid-k-quant-packs
- PR #1239 (soporte Q5_K down-projection): https://github.com/jesdga95/basalt/pull/1239
- PR #955 (kernels AVX2 K-quant): https://github.com/jesdga95/basalt/pull/955
- PR #938 (multi-GPU split): https://github.com/jesdga95/basalt/pull/938
- PR #1225 (fix spill SSD en split): https://github.com/jesdga95/basalt/pull/1225
- Perfil del autor: https://huggingface.co/florian862-art
- Pack Q6_K-NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Pack Q4_K-Q3_K compacto: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Pack NVFP4 oficial: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Ko-fi del autor: https://ko-fi.com/florian862art
