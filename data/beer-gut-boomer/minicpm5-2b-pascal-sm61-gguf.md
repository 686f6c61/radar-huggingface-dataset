# Beer-Gut-Boomer/MiniCPM5-2B-Pascal-sm61-GGUF

## Resumen

MiniCPM5-2B-Pascal-sm61-GGUF es una recuantización en formato GGUF del modelo base openbmb/MiniCPM5-2B, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". El objetivo declarado es ofrecer una variante optimizada específicamente para GPUs NVIDIA Pascal (arquitectura sm_61: GT 1030, GTX 1050 Ti, GTX 1060/1070/1080, GTX 1080 Ti, Tesla P40, Quadro P6000) y hosts x86 heredados con AVX1/F16C, empleando instrucciones dp4a para acelerar la inferencia de pesos cuantizados.

El modelo se distribuye en tres cuantizaciones lineales de ancho de bits par (Q4_K de 1,45 GiB, Q6_K de 2,05 GiB y Q8_0 de 2,50 GiB), todas en GGUF v3 estándar, lo que permite su uso directo en Ollama, llama.cpp y LM Studio sin formatos propietarios. El autor documenta un pipeline de cuatro etapas que combina un upcast sin pérdida a BF16, una adaptación QAT-LoRA con estimador de gradiente directo (STE) sobre ruido de cuantización Q4_K, calibración imatrix en BF16/FP64 y una pasada final de cuantización lineal para sm_61.

La relevancia de esta ficha radica en que el modelo base pertenece a la familia MiniCPM5 de OpenBMB (2B parámetros, licencia Apache 2.0) y esta variante busca hacerlo viable en hardware Pascal de segunda mano, un nicho con gran base instalada pero sin soporte nativo para formatos de cuantización modernos como IQ4_NL o FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-2B; la model card menciona estados SSM/Mamba-2 y routers, lo que sugiere arquitectura híbrida, pero no se detalla) |
| Parametros totales | no disponible (el recuento de parámetros del repo está sin verificar; no se debe inferir del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks se midieron con ctx=2048, pero no se declara la ventana máxima) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (con fallback automático a Q4_1/Q8_0 cuando ne[0] % 256 != 0 && ne[0] % 32 == 0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos base); el tooling del autor es GNU AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 estándar (sin tensores F64 en disco) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base MiniCPM5-2B más allá de referencias indirectas a "SSM/Mamba-2 states" y "routers" que el pipeline de cuantización mantiene en F32 o Q8_0. Esto sugiere una arquitectura híbrida con componentes de espacio de estados y posibles capas de mezcla tipo MoE, pero no se aporta confirmación explícita ni número de capas, dimensiones o cabezas de atención.

El proceso de entrenamiento y cuantización documentado por el autor consta de cuatro etapas: (1) upcast sin pérdida a BF16 desde el checkpoint base, deshaciendo posibles cuantizaciones NVFP4/MXFP4/FP8 con escalas en FP64 y sin intermedios F16; (2) adaptación QAT-LoRA con STE sobre ruido de cuantización Q4_K de grupo 32, con 40-64 pasos de SFT sobre datos de código y razonamiento, fusionada en FP64; (3) calibración imatrix en BF16/FP64 sobre un corpus de tres dominios (código, Python y general); y (4) cuantización lineal en una sola pasada para sm_61, manteniendo normas, routers, estados SSM y matrices ffn_down sensibles en F32 o Q8_0. El autor afirma que este proceso recupera precisión perdida en checkpoints upstream comprimidos en FP4/FP8.

## Capacidades

- Generación de texto conversacional y razonamiento, orientado a tareas de "sub-agente" y borrador rápido según el uso sugerido por el autor.
- Enrutamiento de herramientas en formato JSON (tool calling / function calling).
- Ejecución de agentes compactos con ventana de contexto moderada (los benchmarks usan 2048 tokens).
- Capacidad multilingüe: no disponible (no se declara).
- Modo de razonamiento extendido, visión o audio: no disponible (no se mencionan).
- Compatibilidad con endpoints estándar (tag "endpoints_compatible").

## Casos de uso

- Sub-agente ligero en pipelines multi-agente: el modelo cabe en 2-4 GB de VRAM, por lo que puede desplegarse como worker especializado en tareas acotadas (clasificación, extracción, resumen) junto a un modelo mayor que orquesta.
- Enrutamiento de herramientas JSON: la model card lo recomienda explícitamente para "JSON tool routing", encajando en arquitecturas de function calling donde el modelo solo decide qué herramienta invocar y con qué argumentos.
- Borrador rápido en estación local: con 42,63 tok/s de decodificación en Q4_K sobre una Quadro P6000, sirve para generar borradores que luego revisa un modelo mayor o un humano.
- Despliegue en portátiles y equipos de gama baja: la cuantización Q4_K de 1,45 GiB cabe en GT 1030 de 2 GB o MX150, habilitando asistentes locales en hardware muy limitado.
- Recuperación de GPUs Pascal de segunda mano: el proyecto apunta a GTX 1080 Ti, Tesla P40 y Quadro P6000, permitiendo reutilizar hardware de 2016-2017 en flujos de inferencia modernos con llama.cpp u Ollama.
- Prototipado de agentes en entornos con restricciones de red: al ser GGUF estándar, se ejecuta con Ollama o llama-cli sin dependencias propietarias, útil en entornos aislados o de laboratorio.

## Benchmarks y rendimiento

El autor publica mediciones físicas en una Quadro P6000 (24 GB, sm_61), con Intel Xeon E5-2697 v2, CUDA 12.9, contexto 2048, max_tokens 32 y mediana de 3 pruebas:

| Cuantizacion | Prefill (t/s) | Decode (t/s) | Vatios medianos | Temp. pico | Top-1 Agreement | EDAC CE |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K | 71,94 | 42,63 | 133,89 W | 50 °C | 100,00 % | 0 |
| Q6_K | 54,77 | 35,73 | 142,39 W | 59 °C | 100,00 % | 0 |
| Q8_0 | 60,20 | 38,32 | 141,24 W | 60 °C | 100,00 % | 0 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica de fidelidad es "Top-1 Agreement" al 100 % frente a la referencia, sin detallar el conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada: 1,45 GiB (Q4_K), 2,05 GiB (Q6_K) y 2,50 GiB (Q8_0) para los pesos, más overhead de KV cache (no cuantificado en la model card).
- GPUs recomendadas por el autor: GT 1030 2 GB / MX150 / Quadro P600 para Q4_K; GTX 1050 Ti 4 GB / Quadro P1000 / P2000 para Q6_K y Q8_0; GTX 1080 Ti, Tesla P40 y Quadro P6000 para mayor margen y tensor-split en dual GPU.
- Cabe en GPU consumer: sí, en GTX 1050 Ti y superiores; Q4_K cabe incluso en GT 1030 de 2 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/Beer-Gut-Boomer/MiniCPM5-2B-Pascal-sm61-GGUF`), llama.cpp (`llama-cli -m ... -ngl 99`, con `-sm row -ts 1,1` para dual GTX 1080 Ti) y LM Studio; el autor menciona también su motor propio `pf-engine`.
- Throughput medido: 42,63 tok/s de decode en Q4_K sobre Quadro P6000; el autor cita un rango de 60-130+ tok/s en GTX 1080 Ti, P40 y P6000, aunque la tabla solo aporta datos de la P6000.
- Latencia: no disponible de forma explícita; el prefill medido es de 71,94 t/s en Q4_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pascal-sm61-GGUF | no disponible | no disponible | Apache 2.0 | GGUF (Q4_K/Q6_K/Q8_0) | Optimizado para Pascal sm_61 con dp4a |
| openbmb/MiniCPM5-2B (base) | no disponible | no disponible | Apache 2.0 | no disponible | Modelo original sin recuantizar |
| IQ4_NL stock (mencionado por el autor) | no disponible | no disponible | no disponible | GGUF | KL 3,2× peor que Q8_0 según el autor; 9 operaciones ALU por lookup en sm_61 |
| NVFP4 / MXFP4 (mencionados) | no disponible | no disponible | no disponible | FP4 | Solo 15 valores no nulos distintos; trade-off de precisión |

La comparativa se limita a las referencias que el propio autor cita en la model card; no se dispone de datos de modelos comparables de la misma categoría (2B) con benchmarks públicos en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio está sin verificar; no se deben inferir tamaño real ni requisitos de VRAM a partir de él.
- No se declaran idiomas soportados ni longitud máxima de contexto; los benchmarks usan 2048 tokens, pero no se confirma si es el límite.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) que respalden las afirmaciones de fidelidad del autor; "Top-1 Agreement 100 %" no especifica el conjunto de evaluación.
- El pipeline QAT-LoRA con STE y la calibración imatrix son afirmaciones del autor no auditadas de forma independiente.
- La licencia de los pesos base es Apache 2.0, pero el tooling del autor es AGPL-3.0-or-later; verificar compatibilidad si se integra en productos propietarios.
- El modelo está orientado a un nicho de hardware (Pascal sm_61); en GPUs más modernas puede no aprovechar las optimizaciones dp4a y rendir de forma distinta.
- Riesgo de alucinación y sesgos: no disponible (no se documentan).
- Los módulos preliminares mencionados para otros modelos (NemoChonk, Nemotron-3.5, Inkling-2-Mini, Muse-Glimmer-1.5) están marcados como "PRELIMINARY / UNTESTED" y no afectan a este repositorio, pero indican que el ecosistema del autor está en desarrollo.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/MiniCPM5-2B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
