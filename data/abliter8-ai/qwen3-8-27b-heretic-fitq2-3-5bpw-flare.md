# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE

## Resumen
`Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE` es un paquete de cuantización de 3,5 bits por peso (bpw) del modelo Qwen 3.8 27B, publicado por abliter8-ai. El modelo original es de Qwen, con 27,36 mil millones de parámetros, entrada de texto e imagen y una ventana de contexto de 262.144 tokens; sobre él se aplicó la edición de rechazo "Heretic" de Umranz (ablación direccional) antes de esta cuantización.

El repositorio no contiene solo pesos: es un kit de integración Hyperflare/b12x para GPUs NVIDIA Blackwell (SM120/SM121a) que incluye los safetensors FITQ 2.0, kernels CUDA compilados (`.so`) y parches de cargador. La cuantización emplea codificación trellis (FITQ 2.0) con 400 matrices a una media de 3,5 bpw, y el autor reporta una perplejidad de 5,3442 frente a la referencia BF16 (5,3747) y un KLD medio de 0,0280.

Es relevante porque permite ejecutar un modelo multimodal de 27B en dos GPUs de 16 GB o en un DGX Spark, con métricas de calidad cercanas al modelo original, aunque el objetivo de ejecución es específico (Blackwell) y requiere el kit de kernels incluido o el paquete hermano `-BASALT` para un arranque en un solo comando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + atencion (modelo base Qwen 3.8 27B) |
| Parametros totales | 27,36 mil millones (modelo base); pesos completos del Hub: 7.570.140.160 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 (trellis), 3,5 bpw medio sobre 400 matrices; codigos `fitq_q4k6`, `fitq_q2k3p5`, `fitq_q3k4p5` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FITQ 2.0) + kernels CUDA `.so` + parches de cargador |

## Arquitectura y entrenamiento
El modelo base combina capas Gated DeltaNet (atención lineal con estado recurrente) con capas de atención estándar, lo que permite soportar una ventana de contexto de 262.144 tokens con un coste de caché menor que un transformer de atención completa equivalente. La cuantización FITQ 2.0 (Fewest-Instruction Trellis Quantisation, de Morrowmake) aplica codificación trellis en lugar de redondeo independiente por peso, con una asignación no uniforme de bits: 173 matrices en `fitq_q4k6`, 144 en `fitq_q2k3p5` y 134 en `fitq_q3k4p5`, según los códigos mayoritarios reportados por el autor.

La edición Heretic de Umranz es una ablación direccional aplicada para eliminar los mecanismos de rechazo del modelo original. El autor reporta 0,0 % de rechazo en 40 prompts dañinos y 0,0 % de sobrerrechazo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto y razonamiento multimodal: acepta texto e imagen como entrada (`image-text-to-text`).
- Razonamiento matemático y de código: el autor reporta MATH 10/10 y LCB 7/10 en su batería de evaluación.
- Cumplimiento de instrucciones: IFEval 9/10 según el autor.
- Conversación multiturno con contexto de 262.144 tokens.
- Eliminación de rechazos mediante la edición Heretic (ablación direccional).
- Integración con kernels CUDA específicos para NVIDIA Blackwell (SM120/SM121a) y kernels universales para SM86.
- Soporte de tool calling, agentes y procesamiento de audio: no disponible en la información proporcionada.

## Casos de uso
- Análisis de documentos largos con imágenes: el modelo puede ingerir informes, facturas o artículos con figuras en una única ventana de 262.144 tokens sin fragmentar el contexto.
- Asistencia a la investigación matemática: con MATH 10/10 reportado, es adecuado para resolución simbólica y verificación de derivaciones en entornos de cuaderno o pipelines de evaluación.
- Generación y revisión de código: útil en tareas de completado y depuración, con LCB 7/10 como referencia de calidad para código competitivo.
- Despliegue en estaciones de trabajo con dos GPUs de 16 GB: el reparto dual-16 GB reportado (39,45 tok/s en prosa y 63,13 tok/s en código) lo hace viable para asistentes locales en máquinas con 32 GB de VRAM.
- Inferencia en DGX Spark (GB10): el autor reporta 29,6–44,0 tok/s y 933 tokens/s de prefill, adecuado para prototipos de agentes en hardware compacto.
- Aplicaciones que requieren contenido sin rechazos: la edición Heretic permite usar el modelo en tareas creativas o de investigación sensible donde los filtros estándar resultan restrictivos, con la advertencia de los riesgos asociados.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de FITQ 2.0 a 3,5 bpw frente al modelo BF16 en un mismo conjunto de tareas.

## Benchmarks y rendimiento
El autor reporta las siguientes métricas para el modelo base cuantizado:

| Metrica | Valor reportado |
|---|---|
| Perplejidad (FITQ 2.0, 3,5 bpw) | 5,3442 |
| Perplejidad referencia BF16 | 5,3747 |
| KLD medio | 0,0280 |
| KLD mediana | 0,0128 |
| KLD p90 | 0,0646 |
| Bateria uniforme 4K | 90,0 % (36/40) |
| LiveCodeBench (LCB) | 7/10 |
| MATH | 10/10 |
| MMLU | 10/10 |
| IFEval | 9/10 |
| Rechazo en prompts dañinos | 0,0 % (0/40) |
| Sobrerrechazo | 0,0 % (0/40) |
| Rendimiento dual-16 GB | 39,45 tok/s (prosa) / 63,13 tok/s (codigo) |
| Rendimiento DGX Spark GB10 | 29,6 / 40,2 / 44,0 tok/s; C8 74,4 tok/s; 933 pp/s |
| Ancho de banda opt2 | 1.283,0 GB/s (RTX 5070 Ti) / 696,9 GB/s (RTX 5060 Ti) |
| Ancho de banda kernel | 678,1 GB/s (RTX 3090) / 495,9 GB/s (GB10) |

Nota: el autor indica que estas cifras proceden de una revisión anterior del repositorio y no se han re-medido para esta versión concreta. MMLU y MATH corresponden a baterías reducidas (10 preguntas), no a los conjuntos completos.

## Requisitos de hardware
- Tamaño de descarga: 14,15 GiB (15.193.262.725 bytes) en 6 archivos grandes; el repo completo ronda 15,2 GB. Es el tamaño de descarga, no el requisito de memoria: sobre él se suma la caché de contexto y los buffers del motor.
- GPUs NVIDIA Blackwell SM120 (RTX 5070 Ti, RTX 5060 Ti): destino principal, con kernels opt2 verificados en paridad.
- NVIDIA DGX Spark (GB10, SM121a): kernel ARM64 `aarch64_sm121a_opt.so` verificado, sin derrames de registros.
- NVIDIA RTX 3090 (SM86): kernel `universal_opt2.so` verificado.
- AMD Strix Halo: no usar este repositorio; requiere los paquetes hermanos `.faf` o `-STRATA`.
- Configuración dual-GPU de 16 GB: soportada, con las cifras de tok/s citadas arriba.
- Opciones de despliegue: motor Hyperflare/b12x con los parches de cargador incluidos. El autor indica que este repositorio no es un núcleo `.flare` autónomo y que para servir con un solo comando conviene el paquete hermano `-BASALT`.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: ver la tabla de benchmarks (cifras reportadas por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE | 27,36 B | 262.144 | FITQ 2.0, 3,5 bpw | Apache 2.0 | Kit Hyperflare/b12x para SM120/SM121a |
| Qwen3.8-27B-Heretic-FITQ2-3.5bpw | 27,36 B | 262.144 | FITQ 2.0, 3,5 bpw | Apache 2.0 | Modelo base directo del que deriva este kit; sin kernels incluidos |
| Qwen3.8-27B-heretic | 27,36 B | 262.144 | Peso completo (BF16) | Apache 2.0 | Edición Heretic original de Umranz; referencia de calidad |
| Paquetes hermanos -BASALT | 27,36 B | 262.144 | FITQ 2.0, 3,5 bpw | Apache 2.0 | Mismo modelo con arranque de servidor en un comando |

## Limitaciones y advertencias
- La edición Heretic elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro sin las salvaguardas del modelo original. El autor reporta 0 % de rechazo en prompts dañinos, lo que supone un riesgo directo en producción.
- El repositorio no tiene ejecuciones registradas en el registro del autor: las cifras de rendimiento proceden de una revisión anterior y no están re-medidas para esta versión.
- El formato FITQ 2.0 y los kernels incluidos son específicos de GPUs NVIDIA; en AMD o Apple las instrucciones remiten a otros paquetes.
- Las GPU de consumo antiguas (SM86 en adelante) requieren el kernel universal, no los opt2 de Blackwell.
- Las métricas de MMLU, MATH y LCB proceden de baterías reducidas (10 preguntas); no deben interpretarse como equivalentes a los benchmarks completos.
- La cuantización a 3,5 bpw introduce una degradación de calidad no nula (KLD medio 0,0280, p90 0,0646) frente al modelo BF16.
- No se proporciona información sobre idiomas soportados, licencias de los kernels binarios incluidos ni sobre la política de uso aceptable del modelo base.
- El propio autor advierte de que el tamaño de descarga no es el requisito de memoria: debe sumarse la caché de contexto de 262.144 tokens y los buffers del motor.

## Enlaces
- Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE
- Revisión concreta: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE/tree/24c62ed0d74aff152404ccf6240d02bf645c3638
- Modelo base de esta cuantización: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw
- Modelo original con edición Heretic: https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Colección FITQ2 · Qwen 3.8 & Inkling 2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Proyecto FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Ficha del modelo base: https://huggingface.co/aimodels/Qwen3.8-27B
