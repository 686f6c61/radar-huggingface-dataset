# IteraCompute/Sage-NCP-Preview-9B-Agent-MXFP4

## Resumen

Sage-NCP-Preview-9B-Agent-MXFP4 es una cuantización de pesos en formato MXFP4 (OCP, E2M1 con escala de grupo de 32 y exponente E8M0) del modelo base internlm/Sage-NCP-Preview-9B-Agent, desarrollada por IteraCompute. El objetivo es reducir el peso en disco y en VRAM de 16,57 GiB (BF16) a 7,20 GiB, lo que supone un 56,6 % de reducción, para permitir su ejecución en una única GPU de consumo de 8-12 GB.

El modelo base pertenece a la familia Sage-NCP de InternLM, una arquitectura orientada a agentes que combina atención lineal con codebooks neuronales discretos y está diseñada para tareas de planificación y razonamiento multi-paso. La cuantización emplea el formato estándar compressed-tensors MXFP4 y está orientada a su uso con vLLM 0.8.5 o superior.

La relevancia de esta versión radica en que, según el autor, es la primera cuantización MXFP4 en compressed-tensors de este modelo en Hugging Face, lo que facilita el despliegue en hardware de consumo manteniendo en precisión nativa BF16/FP32 los módulos sensibles de visión, audio, gates de estado y embeddings. La licencia heredada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SageNCPForCausalLM (atención lineal + codebooks neuronales discretos) |
| Parametros totales | No disponible (el nombre del modelo indica 9B, sin verificar por descuento de pesos) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de despliegue usa --max-model-len 16384 |
| Tipos de cuantizacion | MXFP4 (OCP E2M1, grupo 32, escala exponente E8M0, búsqueda MSE de 3 candidatos); módulos sensibles en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (2 shards, 7,73 GB) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura SageNCPForCausalLM de InternLM, que combina mecanismos de atención lineal (con parámetros A_log, dt_bias y conv1d) con codebooks neuronales discretos (model.codebooks.*). Esta mezcla apunta a reducir el coste computacional en secuencias largas manteniendo capacidad de razonamiento y planificación, orientada a agentes.

La versión MXFP4 de IteraCompute no entrena el modelo: aplica una cuantización de pesos en grupos de 32 elementos con búsqueda de 3 candidatos MSE sobre 184 matrices lineales (3,39 GiB empaquetados), que totalizan 18,980 dB de SQNR medio de reconstrucción (mínimo 18,57 dB, equivalente a RMSE del 11,25 %). Los módulos sensibles —codebooks neuronales, gates de estado de atención (A_log, dt_bias, conv1d), embeddings, lm_head y normas— permanecen en BF16/FP32 nativos (3,80 GiB). No se especifican detalles de datos de entrenamiento, composición del dataset ni si hubo RLHF/DPO. La verificación de integridad incluye SHA256SUMS y comprobación de ausencia de NaN/Inf.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y planificación multi-paso orientada a agentes (la nomenclatura del modelo apunta a este perfil).
- Atención lineal con codebooks neuronales para manejo de secuencias largas con menor coste.
- Probable soporte de tool calling/funciones y bucles de agente, no confirmado explícitamente en la información disponible.
- No se documentan capacidades de visión ni audio en la ficha, aunque se protegen módulos de "visión/audio" en precisión nativa; su existencia no se confirma.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Agentes de planificación en tareas multi-paso: el modelo base está orientado a agentes y su arquitectura con atención lineal y codebooks puede ejecutar bucles de razonamiento, siempre que se integre con un framework de agentes y las herramientas pertinentes.
- Despliegue en portátil o servidor con una GPU de consumo de 8-12 GB: al reducirse a 7,20 GiB en MXFP4, permite inferencia local en una RTX 4090 o similar con vLLM y --max-model-len 16384.
- Prototipos de asistentes en inglés y chino: soporta ambos idiomas, útil para aplicaciones bilingües en mercados donde ambos coexisten.
- Evaluación de razonamiento y planificación en investigación: los pesos cuantizados facilitan experimentos repetibles en hardware local, comparables con el modelo base BF16.
- Servicios de generación de texto en backend con vLLM: el formato compressed-tensors MXFP4 es compatible con vLLM ≥0.8.5, lo que permite servir el modelo con W4A16 (Ampere/Hopper) o W4A4 en Blackwell.
- Integración en pipelines de CI/CD para prototipado de agentes: al caber en una sola GPU, reduce el coste de infraestructura de pruebas.
- Chat conversacional multilingüe: la etiqueta conversational y los idiomas en/zh permiten usarlo en chats con historial, sujeto a la longitud de contexto efectiva del modelo base.

## Benchmarks y rendimiento

El model-index oficial no incluye resultados de benchmarks ("results": []). No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento técnico publicado es la calidad de reconstrucción de pesos tras la cuantización: SQNR medio de 18,980 dB (mínimo 18,57 dB, RMSE equivalente 11,25 %) medido sobre 1.145 tensores de salida frente al modelo base internlm/Sage-NCP-Preview-9B-Agent@95298e17. No se aportan puntuaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el repo pesa 7,20 GiB en pesos MXFP4; en inferencia con vLLM y --gpu-memory-utilization 0.90 se necesita al menos 8 GB de VRAM, y cómodo en 10-12 GB.
- GPU recomendadas: NVIDIA Ampere/Hopper con W4A16 Marlin, Blackwell con W4A4, y ROCm en AMD; una RTX 4090 (24 GB) ofrece margen amplio.
- GPU de consumo: sí, es el objetivo principal (1x 8-12 GB).
- Opciones de despliegue: vLLM ≥0.8.5 con compressed-tensors (instrucción del autor); llama.cpp/Ollama no se mencionan como compatibles con este formato MXFP4.
- Latencia y throughput: no disponibles.
- Requiere trust_remote_code=True y librerías transformers ≥4.53.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Agent-MXFP4 (esta ficha) | 9B (según nombre, sin verificar) | No disponible (ejemplo 16384) | MXFP4 compressed-tensors, 7,20 GiB | Apache-2.0 | Disponible |
| internlm/Sage-NCP-Preview-9B-Agent (BF16) | 9B (según nombre) | No disponible | BF16, 16,57 GiB | Apache-2.0 | Disponible |
| Sage-NCP-Preview-9B-Agent-NVFP4 (IteraCompute) | 9B (según nombre) | No disponible | NVFP4 | Apache-2.0 | Disponible |

Comparativa detallada con alternativas de otros autores no disponible en la información proporcionada.

## Limitaciones y advertencias

- Cuantización de solo pesos: el autor no declara mejoras ni garantiza precisión a nivel de tarea; recomienda evaluar en el hardware y cargas objetivo antes de producción.
- SQNR de reconstrucción de 18,980 dB indica pérdida no trivial en pesos cuantizados; el impacto en tareas concretas no está medido.
- Solo inglés y chino: no hay soporte declarado para español ni otros idiomas.
- Contexto efectivo no documentado; el ejemplo de vLLM usa 16384 tokens.
- Requiere trust_remote_code=True y código de modelado upstream, con el riesgo de seguridad que implica.
- Formato MXFP4/compressed-tensors no compatible con llama.cpp/Ollama según la información disponible; limitado a vLLM y entornos con compressed-tensors.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantías de rendimiento ni soporte.
- Repositorio con 0 descargas y 0 likes, lo que sugiere ausencia de validación comunitaria.
- La denominación "World's first" es una declaración del autor no verificada.
- No se aportan datos de sesgos, alucinación o evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Sage-NCP-Preview-9B-Agent-MXFP4
- Modelo base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Edición NVFP4: https://huggingface.co/IteraCompute/Sage-NCP-Preview-9B-Agent-NVFP4
- Perfil de IteraCompute: https://huggingface.co/IteraCompute
- Colecciones: https://huggingface.co/IteraCompute/collections
- Web del autor: https://iteracompute.com/
- Modelos del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Microsoft Store (IteraBot): https://apps.microsoft.com/detail/9MT45W3LQC6N
- compressed-tensors (GitHub): https://github.com/vllm-project/compressed-tensors
- Imagen de portada: https://huggingface.co/IteraCompute/Sage-NCP-Preview-9B-Agent-MXFP4/resolve/main/assets/iteracompute-cover.png
