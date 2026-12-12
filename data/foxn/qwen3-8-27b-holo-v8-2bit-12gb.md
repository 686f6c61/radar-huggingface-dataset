# foxn/Qwen3.8-27B-Holo-V8-2bit-12GB

## Resumen

Holo-V8 es un pipeline de cuantización post-entrenamiento (PTQ) y un motor de inferencia ligero, publicado por el usuario independiente foxn, que permite ejecutar un modelo de la familia Qwen3 con 27.000 millones de parámetros dentro de una única GPU de consumo de 12 GB (RTX 3060). El repositorio no contiene pesos en formato estándar (safetensors o GGUF), sino un cache propietario de matrices cuantizadas a ~2,05 bits efectivos, escalas FP8 y un tokenizador nativo preextraído, empaquetado todo en 11,6 GB.

El problema que aborda es concreto: un modelo de 27B en BF16 ocupa más de 51 GB, lo que obliga a offloading por PCIe (1,5-3 tok/s) o a cuantizaciones extremas tipo Q2_K/IQ2_XXS que degradan severamente arquitecturas híbridas con capas recurrentes lineales (Gated DeltaNet). Holo-V8 combina rotación de Hadamard, cuantización vectorial 4D con codebooks de 2 bits y ramas dispersas FP8 para outliers, logrando 14,9-15,2 tok/s sostenidos sin tráfico de pesos por PCIe durante la generación.

La relevancia actual es doble: por un lado, demuestra que es posible servir un modelo de 27B con 16K de contexto en hardware de gama media; por otro, publica un rastro de auditoría completo (telemetría GPU, informes por problema, estados JSON) que permite reproducir cada cifra. La licencia es Apache 2.0 y los idiomas declarados son inglés, español y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (48 capas recurrentes lineales) + Full GQA (16 capas de atención) |
| Parametros totales | 27.000 millones (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (modo servidor) / 8.192 tokens (modo escritorio) |
| Tipos de cuantizacion | ~2,05 bits efectivos: codebooks 4D Walsh-Hadamard empaquetados (4 pesos por byte uint8), ramas dispersas FP8 para outliers (TOPK 768 a 128), metadatos de escala por bloque de 64 |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Cache propietario Holo-V8 (matrices 2-bit + escalas FP8 + `tokenizer_vocab.pt`); no safetensors ni GGUF estándar |
| KV-Cache | `float8_e4m3fn` en las 16 capas GQA |
| VRAM (16K contexto) | ~10,95 GB |
| VRAM (8K contexto) | ~10,48 GB |
| Velocidad sostenida | 14,9-15,2 tok/s |
| Consumo / temperatura | 159,1 W medios / 67,0 °C medios (4.833 muestras) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de la familia Qwen3 que combina 48 capas de Gated DeltaNet (recurrencia lineal, sin atención cuadrática) con 16 capas de atención completa con GQA. Esta mezcla reduce el coste de atención en contextos largos, pero es precisamente la que sufre con cuantizaciones de 2 bits convencionales, que provocan colapso sintáctico y degradación de perplejidad.

Holo-V8 no reentrena el modelo: aplica un pipeline PTQ en dos pasos. El primero (`quantize_step1_awq_hessian.py`) calcula las Hessianas de activación E[x²] y construye el cache protegido por AWQ a partir del GGUF original. El segundo (`quantize_step2_vram_slim.py`) optimiza el TOPK de outliers en las proyecciones internas para liberar 1,52 GB de VRAM y habilitar el contexto de 16K. La innovación técnica central es la rotación de Hadamard combinada con cuantización vectorial 4D: cuatro pesos se empaquetan en un único byte uint8, con ramas FP8 dispersas para los valores atípicos y escalas por bloque de 64. El motor de inferencia usa kernels Triton propios y un `CUDAGraph` monolítico que elimina por completo el tráfico de pesos por PCIe durante la decodificación. No se documentan datos de entrenamiento ni fases de RLHF/DPO, ya que el autor parte del modelo preentrenado.

## Capacidades

- Generación de texto en inglés, español y chino.
- Razonamiento matemático con cadena de pensamiento nativa (etiquetas think), evaluado en GSM8K y GPQA Diamond.
- Generación de código Python (HumanEval, MBPP) con ejecución de tests unitarios zero-shot.
- Razonamiento multidisciplinar y científico (MMLU, ARC-Challenge, GPQA).
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`) con prefix caching, integrable en OpenWebUI.
- Modo CLI interactivo para chat directo.
- Tokenizador nativo de 248.000 entradas cargado en ~0,1 s, independiente del contenedor GGUF.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Servicio de chat local en una RTX 3060: el motor arranca un servidor compatible con la API de OpenAI y sirve conversaciones multi-turno con 8K de contexto, dejando ~1,5 GB libres para el compositor de escritorio y el navegador.
- Asistente de programación en estación de trabajo: con 85,37% en HumanEval y 78,50% en MBPP, el modelo puede generar y validar funciones Python dentro de un flujo de edición local sin depender de la nube.
- Razonamiento matemático con CoT: el modo de etiquetas think con hasta 3.072 tokens permite resolver problemas de GSM8K (97,33%) en un portátil o torre con GPU de 12 GB.
- Despliegue headless en servidor doméstico: con `--ctx 16384` y 10,95 GB de VRAM, el modelo queda como servicio persistente en una máquina virtual Proxmox con passthrough PCIe.
- Evaluación y auditoría de cuantizaciones: el repositorio incluye `benchmark_suite_core.py` y `benchmarks_audit/`, lo que permite reproducir cada métrica y comparar variantes del pipeline (V1 a V9).
- Prototipado de agentes con contexto largo: los 16K tokens de ventana FP8 permiten mantener historiales extensos o documentos de referencia sin offloading.
- Investigación sobre arquitecturas híbridas: sirve como banco de pruebas para estudiar cómo afectan las cuantizaciones agresivas a capas Gated DeltaNet frente a atención completa.

## Benchmarks y rendimiento

| Benchmark | Holo-V7 (2-bit uniforme) | Holo-V8 (AWQ-Hessian ~2,05-bit) | Protocolo |
|---|---|---|---|
| WikiText-2-Raw-v1 PPL | 10,3420 | 8,2363 | Test split completo (20 bloques × 512 tokens) |
| HumanEval pass@1 | 80,49% (132/164) | 85,37% (140/164) | n=164, zero-shot |
| MBPP Sanitized pass@1 | no disponible | 78,50% (157/200) | n=200, zero-shot |
| GSM8K | 86,00% (129/150) | 97,33% (146/150) | Subconjunto estratificado n=150, max_tokens=1280 |
| ARC-Challenge | 88,67% (266/300) | 93,00% (279/300) | Subconjunto estratificado n=300, log-likelihood directa |
| MMLU | 70,00% (210/300) | 74,33% (223/300) | Subconjunto estratificado n=300 |
| GPQA Diamond | 33,33% (66/198, 0-shot) | 87,50% (35/40) | Subconjunto PhD n=40 con CoT, max_tokens=3072 |
| VRAM | 9,74 GB (4K) | 10,48 GB (8K) / 10,95 GB (16K) | KV-Cache FP8 en 16 capas GQA |
| Velocidad | 14,8 tok/s | 14,9-15,2 tok/s | CUDAGraph monolítico, 0 bytes PCIe |

Advertencia: varias métricas se calculan sobre subconjuntos estratificados reducidos (n=40 a n=300), no sobre los splits oficiales completos, por lo que no son directamente comparables con cifras publicadas de otros modelos. El salto en GPQA Diamond (33,33% a 87,50%) se explica en parte por el cambio de protocolo (0-shot directo frente a CoT con 3.072 tokens).

## Requisitos de hardware

- VRAM: 10,95 GB con contexto de 16K; 10,48 GB con contexto de 8K; 9,74 GB con 4K en la variante V7.
- GPU objetivo: NVIDIA RTX 3060 12 GB (probado en silicio GA104, 3.584 CUDA cores, bus de 192 bits, TDP 170 W).
- Otras GPU de 12 GB (RTX 3060, RTX 4070, RTX 5070) son candidatas por capacidad de VRAM, pero no se han validado en la información disponible.
- GPU de datacenter (A100, H100): no evaluadas; el motor está optimizado para un único dispositivo de consumo.
- Cabe en GPU de consumo de 12 GB; no cabe en tarjetas de 8 GB.
- Despliegue: motor propio `holocell_v8_qwen38_engine.py` con kernels Triton y CUDAGraph; servidor `holocell_v8_openai_server.py` (CLI y API OpenAI). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,9-15,2 tok/s sostenidos; 159,1 W y 67,0 °C medios en 4.833 muestras de telemetría.
- Entorno de referencia: Proxmox VE con passthrough PCIe, 32 GB de RAM de sistema.
- Verificación rápida: `verify_install.py` comprueba detección de GPU, VRAM, velocidad y generación determinista en ~30 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Holo-V8 Qwen3.8 27B | 27B | 16K | ~2,05 bits (propietaria) | Apache 2.0 | Hugging Face + GitHub |
| Qwen3 27B (base, BF16) | 27B | no disponible en esta ficha | BF16 | Apache 2.0 (según familia Qwen3) | Hugging Face |
| Cuantizaciones GGUF Q2_K / IQ2_XXS del mismo modelo | 27B | según implementación | 2 bits estándar | Apache 2.0 | llama.cpp / Hugging Face |

La comparación directa con otras alternativas de 27B cuantizadas a 2 bits no está disponible con datos verificables en la información proporcionada. El propio autor reporta que las cuantizaciones estándar Q2_K e IQ2_XXS sufren colapso sintáctico en esta arquitectura híbrida, pero no publica cifras comparativas de esas variantes.

## Limitaciones y advertencias

- Formato propietario: los pesos no están en safetensors ni GGUF estándar, lo que impide usarlos con vLLM, llama.cpp, Ollama o TGI sin adaptación.
- Motor de inferencia propio: requiere Python y Triton, y está validado únicamente en una RTX 3060 12 GB concreta; el soporte para otras GPU no está documentado.
- Benchmarks sobre subconjuntos reducidos: MMLU (n=300), ARC (n=300), GSM8K (n=150) y GPQA (n=40) no son splits oficiales completos, lo que limita la comparabilidad.
- Cambio de protocolo entre V7 y V8 en GPQA (0-shot frente a CoT), que infla la mejora aparente.
- Riesgo de alucinación: inherente a un modelo de 27B cuantizado a ~2 bits; la perplejidad en WikiText-2 (8,2363) es notablemente superior a la de un modelo en BF16.
- Idiomas: solo se declaran en, es y zh; el rendimiento en español no se ha evaluado de forma específica en la información disponible.
- Sesgos: no se documenta ninguna evaluación de sesgos o toxicidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del pipeline de cuantización ni sobre el modelo base.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: proyecto independiente sin validación externa por parte de la comunidad.
- El contexto máximo real es de 16K tokens; no se debe asumir ventana mayor aunque el modelo base la soporte.

## Enlaces

- Hugging Face: https://huggingface.co/foxn/Qwen3.8-27B-Holo-V8-2bit-12GB
- GitHub (motor, kernels Triton y auditoría): https://github.com/FOXN123/Holo-V8-Qwen3.8-27B-12GB
- Notas técnicas (Hadamard, cuantización vectorial 4D, ablación V1-V9): `TECHNICAL_NOTES.md` en el repositorio de GitHub
- Rastro de auditoría de benchmarks: carpeta `benchmarks_audit/` en el repositorio de GitHub
