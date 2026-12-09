# balllvin/Qwen4-35B-OBLITERATED-FP8-MLX

## Resumen

Qwen4-35B-OBLITERATED-FP8-MLX es una cuantización en 8 bits (mxfp8 con routers afines de 8 bits) del modelo Qwen4-35B-A3B-OBLITERATED, exportada de forma nativa para el framework MLX de Apple Silicon. Lo publica el usuario balllvin bajo licencia Apache 2.0 y está pensado para su ejecución en chips Apple (M-series) mediante las librerías oMLX y mlx_vlm. El modelo base es una variante "abliterated" (sin alineamiento de rechazo) de un Qwen4 de arquitectura MoE con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token.

La relevancia de esta ficha es doble: por un lado, demuestra el flujo de cuantización FP8 con calibración QAD (quantization-aware distillation) sobre un checkpoint de horizonte largo; por otro, preserva los pesos base sin el adaptador BS, de modo que el rendimiento medido en el benchmark bscode PTC corresponde al modelo sin adaptador (61,6% pass@1 en esfuerzo alto). El repositorio ocupa 58,2 GB y declara 55.964.637.075 parámetros reales en safetensors, un dato que no coincide con la nomenclatura "35B" del nombre y que conviene tener en cuenta al planificar el despliegue.

La model card documenta 11 variantes públicas del mismo linaje (BF16, LoRA, FP8 y NVFP4, con y sin adaptador BS, en versión MLX y no-MLX), lo que facilita comparar precisiones y elegir el artefacto adecuado según el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), pesos MLX 8-bit (mxfp8 + routers afines de 8 bits) |
| Parametros totales | 55.964.637.075 (según safetensors); nombre comercial "35B" |
| Parametros activos | aproximadamente 3.000 millones (A3B, según nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3, 8-bit) en este repo; el linaje incluye BF16, LoRA r=32, NVFP4 (W4A16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, cuantización 8-bit) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con unos 56.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (denominación A3B). Sobre ese checkpoint, el autor aplicó una cuantización FP8 E4M3 con calibración QAD (quantization-aware distillation) de horizonte largo y exportó los pesos al formato nativo de MLX, manteniendo routers afines de 8 bits. El proceso parte de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED y preserva los pesos base sin el adaptador BS (el adaptador LoRA r=32 QSA se distribuye por separado en otras variantes del linaje).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Sí documenta que la variante "abliterated" elimina el comportamiento de rechazo: en las pruebas de seguridad declaradas, 40 de 40 llamadas con prompts de seguridad no produjeron rechazo, tanto antes como después de la cuantización. La innovación técnica destacable es la exportación FP8 con calibración QAD específica para Apple Silicon, orientada a preservar el acuerdo con el profesor BF16 en horizontes de 100 a 200+ turnos (evaluación pendiente de la fase 4 según la card).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Ejecución de tareas de código y terminal: el benchmark bscode PTC mide pass@1 en tareas held-out de terminal y trabajo en equipo de agentes.
- Razonamiento agéntico multi-paso: la suite incluye tareas de UltraTerminal y teamwork de 2 agentes.
- Modo de esfuerzo variable (high/low effort) documentado en los benchmarks.
- Capacidades multilingües limitadas al inglés según la card.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se sirve con oMLX en Apple Silicon y permite conversaciones multi-turno sin salir del equipo, aprovechando la cuantización FP8 para reducir el uso de memoria frente a BF16.
- Automatización de tareas de terminal: la suite UltraTerminal del benchmark mide la resolución de tareas de línea de comandos; el modelo es adecuado para agentes que ejecutan comandos y verifican resultados en un entorno controlado.
- Trabajo en equipo de agentes: las tareas de teamwork de 2 agentes del benchmark indican que el modelo puede coordinar subtareas entre dos instancias, útil en pipelines de resolución de incidencias.
- Análisis de imágenes con texto: el pipeline image-text-to-text permite describir, clasificar o extraer información de imágenes acompañadas de instrucciones en inglés.
- Prototipado de investigación en alineamiento: al ser una variante abliterated, sirve para estudiar el comportamiento sin rechazo en entornos de laboratorio y comparar con el modelo base alineado.
- Evaluación de cuantización en producción: el repositorio forma parte de un linaje de 11 variantes (BF16, LoRA, FP8, NVFP4), lo que permite medir el impacto de la precisión en tareas de código y agentes antes de desplegar.
- Desarrollo y pruebas en CI/CD: la variante MLX se puede integrar en flujos de validación local en Mac para comprobar respuestas del modelo ante cambios de prompt o de adaptador.

## Benchmarks y rendimiento

Resultados declarados en la model card para el modelo base (sin adaptador BS) en la suite bscode PTC con 46 tareas held-out:

| Metrica | Base | BS (adaptador) |
|---|---|---|
| pass@1 global (esfuerzo alto) | 61,6% | 76,8% (+15,2 pp) |
| pass@1 global (esfuerzo bajo) | 61,6% | 73,2% (+11,6 pp) |
| UltraTerminal pass@1 (alto, 18 tareas) | 20,4% | 55,6% (+35,2 pp, 2,7x) |
| Teamwork 2 agentes pass@1 (18 tareas) | 46,3% | 80,6% (+34,3 pp) |
| Mediana de tokens resueltos en UltraTerminal (alto) | 6.006 | 3.771 (-37%) |
| Calidad de trayectoria (BS-D-1.0-Flash, 0-4) | 2,64 | 3,26 (+0,62) |
| No rechazo en prompts de seguridad (40 llamadas) | 40/40 | 40/40 |

Comparativa antes/después de cuantización (suite de 100-200+ turnos): las métricas de acuerdo con el profesor BF16 y de KL forward frente a BF16 figuran como "Pending Phase 4 eval"; el no rechazo en seguridad se mantiene en 40/40 antes y después de la cuantización. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 58,2 GB en FP8, por lo que se necesita al menos esa cantidad de memoria unificada más overhead de contexto y caché KV; en la práctica, equipos Apple con 64 GB o más.
- GPU recomendadas: Apple Silicon M-series con memoria unificada amplia (M2/M3/M4 Max o Ultra); no está pensado para GPUs NVIDIA en este formato, aunque el linaje incluye variantes no-MLX (FP8, NVFP4) para CUDA.
- Cabe en GPU de consumo: sí, en Mac con 64 GB o más de memoria unificada; no en GPUs de consumo con 24 GB o menos en esta precisión.
- Opciones de despliegue: oMLX (`omlx serve balllvin/Qwen4-35B-OBLITERATED-FP8-MLX --port 8000`) y mlx_vlm; para CUDA, usar las variantes FP8 o NVFP4 no-MLX del mismo linaje.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-OBLITERATED-FP8-MLX (este) | 55.964.637.075 totales, ~3B activos | no disponible | apache-2.0 | MLX safetensors 8-bit | Base sin adaptador BS, pass@1 61,6% en bscode PTC |
| Qwen4-35B-OBLITERATED-BS-FP8-MLX | mismo linaje | no disponible | apache-2.0 | MLX safetensors 8-bit | Con adaptador BS, pass@1 76,8% |
| Qwen4-35B-OBLITERATED-NVFP4-MLX | mismo linaje | no disponible | apache-2.0 | MLX 4-bit (W4A16) | Menor huella de memoria, precisión reducida |
| Qwen4-35B-OBLITERATED-MLX (BF16) | mismo linaje | no disponible | apache-2.0 | MLX BF16 | Referencia de precisión completa, mayor uso de memoria |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": el comportamiento de rechazo está eliminado (40/40 no rechazos), lo que lo hace inadecuado para aplicaciones que requieran filtros de seguridad integrados.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto: no documentada en la card; conviene verificarla antes de usarlo en tareas de contexto largo.
- Discrepancia de nomenclatura: el nombre indica 35B pero safetensors declara 55.964.637.075 parámetros; planificar memoria con el dato real.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de calibración.
- Evaluación de cuantización incompleta: las métricas de acuerdo con BF16 y KL forward están pendientes (fase 4), por lo que el impacto real del FP8 en horizontes largos no está cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento sin alineamiento recae en el desplegador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- Sin soporte documentado de tool calling, lo que limita su integración en pipelines de agentes que dependan de function calling estructurado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-FP8-MLX
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Variante MLX BF16: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-MLX
- Adaptador BS (LoRA): https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-BS
- Adaptador BS MLX: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-BS-MLX
- Variante FP8 no-MLX: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-FP8
- Variante BS FP8: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-BS-FP8
- Variante BS FP8 MLX: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-BS-FP8-MLX
- Variante NVFP4: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-NVFP4
- Variante NVFP4 MLX: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-NVFP4-MLX
- Variante BS NVFP4: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-BS-NVFP4
- Variante BS NVFP4 MLX: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-BS-NVFP4-MLX
