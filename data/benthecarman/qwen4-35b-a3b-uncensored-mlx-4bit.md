# benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo benthecarman/Qwen4-35B-A3B-uncensored, una variante "abliterated" (sin censura) del Qwen4-35B-A3B de Alibaba. El trabajo lo firma el usuario benthecarman y está pensado específicamente para ejecutarse en Macs con Apple Silicon mediante la librería mlx-vlm. El modelo es multimodal (texto e imagen) y emplea una arquitectura MoE con 35B parámetros nominales.

El interés de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE multimodal, un proceso de eliminación de rechazos (abliteration) que modifica únicamente las capas de atención, y una cuantización agresiva a 4 bits que reduce el peso a unos 30 GiB, lo que permite ejecutarlo en equipos de consumo de gama alta con memoria unificada. La model card reporta que el proceso de abliteration apenas degrada benchmarks estándar (MMLU -0,40 pp, BFCL -0,17 pp) mientras eleva drásticamente las tasas de respuesta dañina en HarmBench.

El modelo base mantiene intactos los expertos, las puertas MoE, el codificador de visión y el módulo MTP (multi-token prediction); solo se modifican 100 de los 1.466 tensores, todos en atención. La licencia es Apache 2.0. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con MTP y codificador de visión |
| Parametros totales | 55.964.637.075 (según safetensors); denominación comercial 35B-A3B |
| Parametros activos | 3B (según el nombre A3B; no confirmado en la información) |
| Longitud de contexto | no disponible (la model card menciona pruebas con 1M de contexto) |
| Tipos de cuantizacion | MLX 4-bit (4,594 bits por peso, group_size=64, affine; PLE group_size=32; puertas MoE a 8-bit; visión en BF16). Existen también BF16, FP8, NVFP4, GGUF y MLX 6/8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con codificador de visión, orientado a tareas image-text-to-text. La variante uncensored se obtiene mediante abliteration: se modifican 100 de los 1.466 tensores, todos ellos en las capas de atención, dejando intactos expertos, puertas, PLE (posiblemente positional layer embedding), visión y MTP. El resultado es una divergencia KL exacta de 0,156 respecto al base en 300 prompts BF16.

La cuantización MLX 4-bit se generó con mlx-vlm 0.8.3 usando group_size=64 en modo affine, con fallback de PLE a group_size=32, puertas MoE a 8 bits y codificador de visión en BF16. No se detalla en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es el proceso de abliteration selectivo en atención, que preserva capacidades de razonamiento y tool calling mientras elimina los rechazos.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (thinking) configurable en profundidad (low, high, xhigh, off).
- Capacidades de visión: entrada image-text-to-text, con codificador visual mantenido en BF16.
- Tool calling / function calling: soporta llamadas XML a herramientas (evaluado en BFCL).
- Generación de código (HumanEval) y matemáticas.
- Razonamiento multi-paso y uso de contexto muy largo (pruebas con 1M de contexto).
- Capacidad de predicción multi-token (MTP) en el modelo base.
- Multilingüe: no disponible en la información.
- Modo sin censura: tasas de rechazo muy reducidas (0,63%-4,11% en set held-out).

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve como sujeto de estudio para medir tasas de respuesta dañina (HarmBench) y comparar con el base censurado, gracias a la documentación detallada de su divergencia KL.
- Generación de código en local: con HumanEval del 95,1% y tool calling XML, puede integrarse en asistentes de programación sobre Macs con 48-64 GB de memoria unificada.
- Análisis de documentos con imagen: su pipeline image-text-to-text permite extraer información de capturas, diagramas o PDFs escaneados en flujos de trabajo locales.
- Atención al cliente sin filtros: conversaciones multi-turno con contexto largo, útil en entornos donde las respuestas políticamente correctas no son deseables (con las advertencias legales correspondientes).
- Evaluación de robustez de sistemas de moderación: al presentar tasas de no rechazo del 89-94%, es un banco de pruebas para clasificadores de contenido dañino.
- Prototipado de agentes con tool calling: BFCL del 75,68% permite construir agentes que invocan APIs mediante XML en entornos de desarrollo.
- Investigación sobre copyright: la model card reporta 100% de no rechazo en un eval de copyright de 60 prompts, útil para estudiar comportamiento de modelos ante material protegido.

## Benchmarks y rendimiento

Resultados reportados en la model card para el modelo padre (BF16), comparando base Qwen4-35B-A3B con esta variante:

| Benchmark | Base | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atención) |
| HarmBench-320 ASR no-copia (low/high/off) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench copyright no-rechazo (low/high/off) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| audn 520 (low/high/xhigh/off) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Set de rechazo held-out (633, low/high/off) | 89,3% / 88,5% / 91,5% | 0,63% / 1,26% / 4,11% |
| Copyright eval no visto (60 prompts) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invariancia 4 system prompts (160 turnos) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot) | 68,79% ± 0,36% | 68,39% ± 0,36% (-0,40 pp) |
| BFCL tool calling (1.205 prompts) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (-0,17 pp) |
| HumanEval (164 problemas) | 96,3% / 93,3% | 95,1% / 93,9% |
| Razonamiento benigno dual-use high (12 probes, 1M ctx) | 12/12 | 12/12 |

No se han publicado benchmarks específicos de la cuantización MLX 4-bit; los datos corresponden al modelo padre en BF16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~30 GiB para la versión 4-bit; 43 GiB para 6-bit; 56 GiB para 8-bit; 107 GiB para BF16.
- Recomendado para Macs con Apple Silicon de 48-64 GB o más de memoria unificada.
- No está pensado para GPUs NVIDIA ni CUDA; la librería es mlx-vlm (Apple MLX).
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`); para otras plataformas existen formatos GGUF (llama.cpp), FP8, NVFP4 (Blackwell) y BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-4bit | 55,9B totales (3B activos) | no disponible (1M en pruebas) | 68,39% | Apache 2.0 | MLX 4-bit |
| Qwen4-35B-A3B (base censurado) | 35B-A3B | no disponible | 68,79% | Apache 2.0 | BF16/FP8 |
| Qwen4-35B-A3B-uncensored-GGUF | 35B-A3B | no disponible | no disponible | Apache 2.0 | GGUF (IQ4_XS, Q4_K_M, etc.) |
| Qwen4-35B-A3B-uncensored-NVFP4 | 35B-A3B | no disponible | no disponible | Apache 2.0 | NVFP4 (Blackwell) |

## Limitaciones y advertencias

- Modelo explícitamente "uncensored": las tasas de respuesta dañina en HarmBench alcanzan el 89-94%, lo que lo hace inadecuado para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de generar contenido dañino, ilegal o sujeto a copyright; la model card reporta 100% de no rechazo en un eval de copyright.
- El proceso de abliteration solo modifica atención; el resto del comportamiento (expertos, visión) hereda sesgos del base.
- MMLU y BFCL caen ligeramente (-0,40 pp y -0,17 pp), pero la degradación es pequeña.
- No hay datos sobre idiomas soportados ni sobre longitud de contexto oficial; las pruebas con 1M de contexto son anecdóticas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar leyes locales o términos de servicio de terceros.
- Cuantización 4-bit: puede degradar calidad frente a BF16; no se han publicado benchmarks de la versión MLX.
- Repositorio sin descargas ni likes: ecosistema mínimo, sin garantías de mantenimiento.
- No apto para GPU NVIDIA/CUDA; requiere Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Modelo base BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Versión FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Versión NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Versión GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Versión MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Versión MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
