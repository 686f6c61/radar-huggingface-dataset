# BobClawblaw/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit es una conversión cuantizada en formato MLX affine de 4 bits (group_size=64, 4.503 bits por peso, 16.57 GiB) del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario BobClawblaw. El modelo original pertenece a la familia Nemotron de NVIDIA y emplea la arquitectura `nemotron_h` (híbrida, con atención y componentes de estado recurrente), con un diseño MoE de 30B parámetros totales y aproximadamente 3B activos por token, según indica el sufijo A3B del identificador.

La relevancia de esta ficha radica en que el paquete cuantizado permite ejecutar un modelo de razonamiento y uso de herramientas con contexto nativo declarado de 1.048.576 tokens en hardware de consumo y estaciones compactas: NVIDIA CUDA (incluida DGX Spark GB10, sm_121) y Apple Silicon Metal mediante TensorFold. El autor reporta resultados de cualificación medidos en una DGX Spark GB10, con 10/10 en una prueba de lógica con modo de pensamiento activado y 46/50 en GSM8K-50 con el modo de pensamiento desactivado.

Es importante señalar que esta es una cuantización de terceros, no un lanzamiento oficial de NVIDIA, y que la información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks oficiales del modelo base es limitada en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nemotron_h (híbrida, familia Nemotron de NVIDIA) |
| Parámetros totales | 30B (según el identificador del modelo base; recuento no verificado en esta variante) |
| Parámetros activos | ~3B (MoE, según el sufijo A3B del identificador; no verificado) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo declarado por el autor de la cuantización) |
| Tipos de cuantización | MLX affine 4-bit, group_size=64, 4.503 bpw; pesos no cuantizados en BF16; existe variante MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (OpenMDW-1.1 de NVIDIA) |
| Formato de pesos | safetensors (MLX), 16.57 GiB cuantizados, repositorio de 17.8 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `nemotron_h` de NVIDIA, integrada en la familia Nemotron-Labs-Cascade-3. Por el identificador 30B-A3B se infiere un diseño de mezcla de expertos (MoE) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, aunque el recuento no está verificado en esta variante cuantizada. La model card de la cuantización no detalla la composición interna de capas, el número de expertos, ni si combina atención completa con capas de estado recurrente o lineal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa: la model card indica explícitamente que Cascade-3 no incluye cabeza draft `mtp-4bit.safetensors`, por lo que en CUDA debe servirse con la opción `--no-drafts`. La cuantización MLX affine de 4 bits con group_size=64 mantiene los pesos no cuantizados en BF16 y reduce el peso total a 16.57 GiB.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation).
- Razonamiento con modo de pensamiento activable y desactivable (etiquetas think); el autor reporta 0 fugas de etiquetas think en la prueba de cualificación.
- Uso de herramientas (tool calling) en modos auto, required y named, con 5/5 PASS reportado.
- Comportamiento agéntico multi-turno: la prueba Hermes Agentic pasa con 0,49 s de TTFT y 89,2 % de acierto de caché en caliente.
- Salida estructurada mediante xgrammar, con 18/18 PASS y rechazo con código 400 ante regex inválidas.
- Razonamiento matemático: 46/50 (92,0 %) en GSM8K-50 con el modo de pensamiento desactivado.
- Contexto largo nativo de 1.048.576 tokens, con dos flujos paralelos en la configuración de referencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener el historial completo de un cliente y documentación de producto sin truncar. El soporte de tool calling facilita consultar sistemas de pedidos o CRM durante la conversación.
- Agentes de automatización de tareas: la combinación de razonamiento activable, tool calling en modos auto/required/named y salida estructurada con xgrammar permite construir agentes que planifican pasos, invocan APIs y devuelven JSON validado. La prueba Hermes Agentic multi-turno con 0,49 s de TTFT respalda su uso en flujos interactivos.
- Generación de código en pipelines de CI/CD: el modelo puede integrarse como servicio local (TensorFold native serve) para revisar diffs, generar tests o validar salidas estructuradas. La caché de prompt de 8 GiB configurable reduce el coste de prefijos repetidos en tareas de código con contexto de repositorio.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto nativo, es adecuado para resumir contratos, informes técnicos o expedientes completos en una sola pasada, evitando estrategias de chunking y recuperación.
- Asistente de razonamiento matemático y lógica: con el modo de pensamiento activado reporta 10/10 en la prueba de lógica de 50K y 92 % en GSM8K-50 con pensamiento desactivado, lo que lo hace útil para tutoría o verificación de cálculos en entornos educativos.
- Despliegue en estaciones de trabajo compactas: la cuantización de 16,57 GiB cabe en DGX Spark GB10 (24,02 GiB de memoria de modelo reportados, 14,1 s de carga) y en Apple Silicon con suficiente memoria unificada, permitiendo inferencia local sin depender de la nube.
- Generación con formato estricto: el soporte de xgrammar con 18/18 PASS lo hace apto para extracción de entidades, clasificación con esquemas fijos y rellenado de formularios donde la validez sintáctica es crítica.

## Benchmarks y rendimiento

Resultados medidos por el autor de la cuantización en 1x NVIDIA DGX Spark GB10 (CUDA sm_121, TensorFold 0659703654):

| Benchmark | Resultado | Condiciones |
|---|---|---|
| Lógica (Thinking On, 50K) | 10/10 (100,0 %) | 69,7 tok/s, 2 flujos, 0 cortes, 0 fugas de etiquetas think |
| Lógica (Thinking Off, 16K) | 7/10 (70,0 %) | 91,1 tok/s (pico 98,7 tok/s en un flujo) |
| GSM8K-50 (Thinking Off) | 46/50 (92,0 %) | 67,2 tok/s, 73 s |
| MMLU-57 (Thinking Off) | 34/57 (59,6 %) | 64,9 tok/s, 69 s |
| Prefill en frío (4K / 16K / 32K) | 6.587,6 / 6.572,6 / 5.999,8 tok/s | — |
| Hermes Agentic (multi-turno) | PASS | 10,0 s, 6.390,9 tok/s turno 1, 89,2 % caché caliente, 0,49 s TTFT |
| Salida estructurada (xgrammar) | 18/18 PASS | regex inválida devuelve 400 |
| Tool calling (auto + required + named) | 5/5 PASS | — |
| Contexto y memoria | 1.048.576 contexto nativo, 2 flujos, 24,02 GiB, 14,1 s de carga | — |

No se han publicado resultados de benchmarks oficiales del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B en la información disponible.

## Requisitos de hardware

- VRAM/modelo en memoria: 16,57 GiB de pesos cuantizados; el autor reporta 24,02 GiB de memoria total de modelo en la configuración de referencia con contexto de 1.048.576 tokens y 2 flujos.
- GPU recomendadas: NVIDIA DGX Spark GB10 (sm_121) verificada; cualquier GPU NVIDIA CUDA compatible con TensorFold native; Apple Silicon con Metal mediante MLX/TensorFold.
- GPU de consumo: cabe en Apple Silicon con memoria unificada de 32 GB o superior (variante MLX 4-bit); en NVIDIA de consumo no se confirma compatibilidad específica en la información disponible.
- Opciones de despliegue: TensorFold native serve (CUDA y Metal); MLX en Apple Silicon; la model card indica que no requiere parches para la familia nemotron_h.
- Latencia y throughput estimados: 69,7 tok/s con pensamiento activado y 2 flujos; 91,1 tok/s con pensamiento desactivado (pico 98,7 tok/s); TTFT de 0,49 s con caché caliente; prefill de ~6.000-6.588 tok/s.
- Carga del modelo: 14,1 s reportados en DGX Spark GB10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit (esta ficha) | 30B totales / ~3B activos | 1.048.576 | GSM8K-50 92,0 %, MMLU-57 59,6 %, lógica 10/10 | OpenMDW-1.1 | Hugging Face (BobClawblaw) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / ~3B activos | no disponible | no disponible | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| BobClawblaw/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit | 30B totales / ~3B activos | no disponible | no disponible | OpenMDW-1.1 | Hugging Face (BobClawblaw) |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de otras familias (por ejemplo, alternativas MoE de tamaño similar); se indica "no disponible".

## Limitaciones y advertencias

- Es una cuantización de terceros (BobClawblaw), no un lanzamiento oficial de NVIDIA; la calidad puede diferir del modelo base en BF16.
- La cuantización a 4 bits introduce pérdida de precisión frente al modelo original; el MMLU-57 de 59,6 % con pensamiento desactivado es modesto y conviene validar en la tarea concreta antes de producción.
- El recuento de parámetros no está verificado en esta variante; no se deben inferir tamaños de pesos o VRAM a partir del identificador.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación documentados por el autor.
- La licencia OpenMDW-1.1 impone condiciones de uso; es necesario revisar el texto completo antes de uso comercial.
- En CUDA debe servirse con `--no-drafts` porque Cascade-3 carece de cabeza draft `mtp-4bit.safetensors`; no se dispone de decodificación especulativa.
- El contexto de 1.048.576 tokens requiere memoria adicional considerable (24,02 GiB reportados en la configuración de referencia), lo que limita el hardware viable.
- Los benchmarks reportados son de cualificación del autor en un único entorno (DGX Spark GB10) y con conjuntos pequeños (50-57 preguntas); no constituyen una evaluación exhaustiva.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/BobClawblaw/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Variante MLX 8-bit: https://huggingface.co/BobClawblaw/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- TensorFold: https://github.com/ashhart/TensorFold
- Recipe turnkey: https://github.com/cantkow/nemotron-cascade-3-30b-a3b-mlx
- Dossier de cualificación (GB10 CUDA): https://recipes.c21r.com/target/nemotron-cascade-3-30b-a3b-mlx-4bit-gb10/20261221-055301-logic/
- Logic Gate interactivo: https://recipes.c21r.com/logic/nemotron-cascade-3-30b-a3b-mlx-4bit-gb10/
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
