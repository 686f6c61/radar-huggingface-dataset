# kingdonb/Nemotron-Labs-Cascade-3-30B-A3B-Q4G32-Strata

## Resumen

`kingdonb/Nemotron-Labs-Cascade-3-30B-A3B-Q4G32-Strata` es un paquete de cuantización nativa en formato `.c3q` (Q4G32, 4,50 bits por peso con agrupación de 32) del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, un transformer híbrido MoE con capas Mamba2 y atención, derivado a su vez de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`. Lo publica el usuario `kingdonb` como artefacto para su motor de inferencia hermano `strata-cascade3`, incluido en el repositorio `kingdonb/Strata`.

El paquete mantiene el tronco en BF16/FP32 (237 tensores FP32 y 118 tensores BF16) y cuantiza únicamente los 5.888 expertos enrutados a Q4G32, lo que reduce el peso total a 20.948.321.024 bytes (19,51 GiB). Está pensado para ejecutar un modelo MoE de 30B con 3B de parámetros activos en GPUs de consumo de 16 GB, algo relevante ahora porque permite inferencia local con contexto largo (131K) sin depender de hardware de centro de datos.

El interés práctico está en la combinación de cuantización agresiva de expertos, tronco en precisión nativa y un motor que gestiona los expertos por demanda desde VRAM/host. El autor reporta 32,85 tok/s de decodificación en una RTX 5060 Ti de 16 GB con contexto de 131K y una tasa de acierto de expertos en VRAM del 88,8%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas Mamba2 y atención (tag `nemotron_h`, `mamba2`, `nemotron-h-moe`) |
| Parametros totales | 30B (según el nombre del modelo base; no se detalla desglose en la información disponible) |
| Parametros activos | 3B (según el nombre del modelo base; no se detalla desglose en la información disponible) |
| Longitud de contexto | 131.072 tokens (configurado en la medición del autor con `--ctx 131072`) |
| Tipos de cuantizacion | Q4G32 (4,50 bpw, group-32) en expertos enrutados; tronco en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | `.c3q` (formato propio del motor `strata-cascade3`); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nemotron-H de NVIDIA, con una arquitectura híbrida que combina capas Mamba2 (modelo de espacio de estados) con capas de atención y una estructura MoE de 30B parámetros totales y 3B activos. El paquete de `kingdonb` no modifica la arquitectura: conserva 237 tensores en FP32 y 118 tensores del tronco en BF16, y cuantiza los 5.888 expertos enrutados a Q4G32 con agrupación de 32. El modelo base fue post-entrenado por NVIDIA a partir de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se detallan innovaciones de decodificación especulativa o atención lineal más allá de la propia arquitectura Mamba2. La innovación destacable de este paquete es la cuantización Q4G32 con tronco en precisión nativa y la gestión de expertos por demanda del motor `strata-cascade3`: en la medición del autor, 1.875 de 2.944 slots de expertos residen en VRAM (88,8% de acierto) con 83,02 MiB/token de transferencia H2D.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Nemotron-H MoE.
- Capacidad de código: el autor valida el motor con un prompt de programación de 256 tokens (`is_prime(n)`), aunque no se publican benchmarks de código del modelo.
- Soporte de contexto largo: 131.072 tokens configurados y medidos en inferencia.
- Estructura MoE con 3B parámetros activos, lo que reduce el coste computacional por token frente a un denso de 30B.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el paquete de 19,51 GiB cabe en una GPU de 16 GB gestionando los expertos por demanda desde host, como demuestra el autor con una RTX 5060 Ti a 32,85 tok/s. Adecuado para desarrolladores que quieren probar un MoE de 30B sin hardware de centro de datos.
- Procesamiento de documentos largos: con 131K tokens de contexto se pueden resumir o analizar contratos, informes o codebases completos en una sola pasada, aprovechando la ventana larga sin troceado agresivo.
- Asistente de programación en local: el modelo puede generar y revisar código en un entorno sin conexión, útil para entornos con requisitos de privacidad donde no se puede enviar código a APIs externas.
- Evaluación de cuantizaciones: el paquete sirve como referencia reproducible para comparar Q4G32 frente a otras cuantizaciones del mismo modelo base, con verificación de fidelidad numérica (el autor reporta `max_abs_diff = 1.740e-05` frente a referencia CPU en 6.700+ filas de kernel).
- Prototipado de motores de inferencia: desarrolladores que trabajan en motores propios pueden usar este `.c3q` y `strata-cascade3` como caso de prueba de gestión de expertos MoE fuera de VRAM.
- Despliegue en estaciones de trabajo con una sola GPU: para tareas de generación de texto interno (borradores, resúmenes, extracción de información) donde el throughput de ~33 tok/s es suficiente para uso interactivo individual.
- Investigación sobre arquitecturas híbridas SSM+atención: el modelo permite estudiar el comportamiento de Mamba2 combinado con MoE en contexto largo sin acceso a clústeres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de inferencia del motor:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion | 32,85 tok/s | RTX 5060 Ti 16 GB, `sm_120`, CUDA 13.0.88, PCIe Gen3 x8 |
| Prefill (25 tokens) | 893 ms | mismo entorno |
| Acierto de expertos en VRAM | 88,8% (1.875 / 2.944 slots) | mismo entorno |
| Transferencia H2D | 83,02 MiB/tok | mismo entorno |
| Fidelidad numerica | `max_abs_diff = 1.740e-05` vs referencia CPU | 6.700+ filas de kernel Q4G32, matriz 1856x2688 |
| Contexto en la medicion | 131.072 tokens | prompt de codigo de 256 tokens, greedy |

## Requisitos de hardware

- VRAM para inferencia: el paquete pesa 19,51 GiB en disco; en una GPU de 16 GB el motor mantiene parte de los expertos en host y los carga por demanda (88,8% de acierto en VRAM en la medición del autor). Para residente completo en VRAM se necesitarían más de 20 GB, es decir, GPUs de 24 GB o superiores.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida por el autor), RTX 4090/5090 (24/32 GB) para residente completo, A100/H100 para despliegue de mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB con gestión de expertos fuera de VRAM; con 24 GB o más se puede evitar el tráfico H2D.
- Opciones de despliegue: exclusivamente `strata-cascade3` del repositorio `kingdonb/Strata` (comando `strata-cascade3 --serve --pack cascade3-q4g32-bf16trunk.c3q --backend cuda --ctx 131072`). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.c3q` es propio.
- Latencia y throughput: 32,85 tok/s de decodificación y 893 ms de prefill para 25 tokens en RTX 5060 Ti 16 GB con contexto de 131K, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kingdonb/Nemotron-Labs-Cascade-3-30B-A3B-Q4G32-Strata` | 30B totales / 3B activos (MoE) | 131.072 | 32,85 tok/s en RTX 5060 Ti 16 GB (medición del autor); sin benchmarks de calidad | OpenMDW-1.1 | Hugging Face, formato `.c3q`, requiere `strata-cascade3` |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | 30B totales / 3B activos (MoE) | no disponible | no disponible | OpenMDW-1.1 | Hugging Face, pesos originales del modelo base |
| `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16` | 30B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face, modelo base pre-entrenado |

No se dispone de datos de benchmarks que permitan comparar la calidad de este paquete frente a otras cuantizaciones del mismo modelo ni frente a modelos de tamaño similar. La comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- El paquete está atado a un motor específico (`strata-cascade3`); no es utilizable en vLLM, llama.cpp, Ollama ni TGI sin conversión previa.
- El formato `.c3q` es propio y no está estandarizado; la portabilidad a otros motores no está garantizada.
- En GPUs de 16 GB los expertos se cargan por demanda, lo que introduce tráfico H2D (83,02 MiB/tok medido) y puede degradar el throughput si el conjunto de expertos activos es más disperso que en la medición del autor.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K); no hay evidencia pública en la información disponible de que la cuantización Q4G32 preserve la calidad del modelo base más allá de la fidelidad numérica de los kernels.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; el autor remite a las subcards de seguridad, explicabilidad, sesgo y privacidad de NVIDIA para el modelo base.
- Idiomas soportados: no disponibles; no se puede asumir multilingüismo sin verificación.
- Licencia OpenMDW-1.1: es una licencia con condiciones específicas; debe revisarse el texto completo en el repositorio antes de uso comercial. El autor incluye el archivo `LICENSE` con el texto íntegro y los avisos de origen.
- El autor declara no estar afiliado ni respaldado por NVIDIA.
- Repositorio con muy poca tracción (21 descargas, 1 like en el momento de la consulta); no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/kingdonb/Nemotron-Labs-Cascade-3-30B-A3B-Q4G32-Strata
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base pre-entrenado: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Motor Strata: https://github.com/kingdonb/Strata
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Subcard de seguridad del modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/blob/main/safety.md
- Subcard de explicabilidad: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/blob/main/explainability.md
- Subcard de sesgo: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/blob/main/bias.md
- Subcard de privacidad: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/blob/main/privacy.md
- Reporte de vulnerabilidades y problemas de IA de NVIDIA: https://www.nvidia.com/en-us/support/submit-security-vulnerability/
