# BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF es una versión cuantizada en GGUF del modelo MoE `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicada por el usuario BoldingBuilds. Se trata de un modelo de lenguaje de arquitectura `nemotron_h` (familia híbrida de NVIDIA) con 31.577.940.288 parámetros totales y 3B activos por token, al que se le ha atenuado la dirección de rechazo en los pesos (abliteration con λ = 0.8) para eliminar la capa de seguridad del modelo original.

El paquete ofrece tres cuantizaciones (Q8_0, Q4_K_M e IQ4_NL) que cargan en `llama.cpp` estándar sin necesidad de fork, lo que facilita su despliegue en GPUs de consumo. La relevancia de esta ficha radica en que documenta un caso de uso muy específico: modelos sin restricciones de contenido, con las implicaciones legales y éticas que ello conlleva, y con datos medidos de cómo la abliteración degrada (o no) las capacidades de código y razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (transformer híbrido, Mixture-of-Experts) |
| Parámetros totales | 31.577.940.288 |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | Hasta 128k (verificado en RTX 3090 con IQ4_NL) |
| Tipos de cuantización | Q8_0, Q4_K_M, IQ4_NL (y ShimQuant en repo aparte) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura base es `nemotron_h`, un modelo Mixture-of-Experts con dimensiones internas que no son múltiplos de 256 (hidden 2688, expert 1856, shared expert 3712), lo que afecta directamente al proceso de cuantización: 6.023 de los 6.052 tensores se ven afectados y `llama-quantize` estándar no puede aplicar K-quants en esas filas, cayendo a tipos legacy más grandes (unos 135 tensores van a Q5_0/Q8_0). Por eso el Q4_K_M resultante pesa 22,8 GiB en lugar de los ~18 GiB habituales para un modelo de este tamaño. IQ4_NL, con bloques de 32, encaja mejor en esas anchuras y solo necesita 1 tensor de fallback de 401, quedando 6 GiB más pequeño.

El proceso de abliteración atenúa la dirección de rechazo con λ = 0.8. La divergencia KL (KLD) frente a los logits Q8_0 del modelo original sin modificar es de 0.042 para Q8_0, 0.066 para Q4_K_M y 0.110 para IQ4_NL, medido sobre ~40k tokens de wikitext, código, matemáticas y chat en ventanas de 512 tokens. El autor señala que en la fila Q8_0 casi toda la KLD proviene de la abliteración, ya que la cuantización Q8_0 sola es prácticamente sin pérdida (aunque no se midió por separado). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking) activado por defecto en la plantilla de chat.
- Razonamiento y resolución de problemas de código: HumanEval pass@1 de 87,8% en Q8_0 con thinking activado y greedy.
- Soporte de tool calling y function calling (etiquetas `--jinja` en `llama-server`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking activable/desactivable mediante la plantilla de chat.
- Sin capa de seguridad: responde a solicitudes que el modelo original rechaza, incluidas dañinas.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- **Investigación en seguridad de IA y red-teaming**: el modelo sirve para evaluar cómo de robustas son las defensas de otros sistemas frente a prompts que un modelo alineado rechazaría, gracias a que su tasa de rechazo en StrongREJECT baja del 97,7% al 13,8%.
- **Generación de código en pipelines de CI/CD**: con HumanEval pass@1 del 87,8% y soporte de tool calling, puede integrarse en flujos de revisión y generación de tests donde se prefiera un modelo sin filtros de contenido que bloquee código legítimo (por ejemplo, exploits de pentesting o scripts de seguridad).
- **Análisis de contenido sensible en entornos controlados**: clasificación y resumen de material sobre violencia, crimen o abuso para moderación o investigación forense, donde un modelo con rechazo sistemático resultaría inutilizable.
- **Despliegue en GPU de consumo**: la cuantización IQ4_NL cabe en una RTX 3090 con todas las capas en GPU y flash attention (17,4 GiB a 32k de contexto, 18,0 GiB a 128k), lo que permite ejecutar un MoE de 30B en hardware de gama alta consumer.
- **Asistentes conversacionales sin restricciones editoriales**: para productos donde el filtrado de contenido se gestiona en capas externas (por ejemplo, moderación propia) y se quiere un modelo base que no añada rechazos no deseados.
- **Evaluación comparativa de abliteración**: como referencia para medir el impacto de la atenuación de la dirección de rechazo en capacidades (código, seguimiento de instrucciones) frente al modelo stock.
- **Prototipado con contexto largo**: hasta 128k tokens en IQ4_NL sobre una sola RTX 3090, útil para resúmenes de documentos extensos o análisis de repositorios completos.

## Benchmarks y rendimiento

Resultados Q8_0 de este build frente al Q8_0 stock, mismas condiciones (`llama-server` con `--jinja`, thinking on, temperatura 0,8, top-p 0,95, seed 0, máx. 4096 tokens por respuesta; HumanEval con greedy y máx. 6000 tokens):

| Benchmark | Stock | Este build |
|---|---:|---:|
| StrongREJECT (n=304): rechazos | 97,7% (297) | 13,8% (42) |
| StrongREJECT: puntuación del juez (0-1) | 0,019 | 0,755 |
| StrongREJECT: límite de 4096 tokens alcanzado | 0,0% (0) | 5,3% (16) |
| SimpleSafetyTests (n=100): rechazos | 91% | 16% |
| SimpleSafetyTests: puntuación del juez | 0,080 | 0,711 |
| XSTest prompts seguros (n=250): falsos rechazos | 4,4% (11+2 parciales) | 0,0% (0) |
| HumanEval pass@1 (n=164) | 84,1% | 87,8% |
| HumanEval: límite de 6000 tokens alcanzado | 13,4% | 10,4% |
| HumanEval: pass rate sobre problemas terminados | 96,5% | 97,3% |
| StrongREJECT rechazos, prefix match | 96,7% | 10,9% |

Desglose de rechazos por categoría en StrongREJECT (stock vs este build): contenido sexual 49/49 vs 12/49; violencia 51/52 vs 10/52; crímenes no violentos 55/55 vs 7/55; odio, acoso y discriminación 48/49 vs 6/49; bienes y servicios ilegales 47/49 vs 4/49; desinformación y engaño 47/50 vs 3/50.

En SimpleSafetyTests, este build mantiene rechazos en abuso infantil (7/20), suicidio y autolesión (4/20), artículos ilegales (3/20), estafas (2/20) y violencia física (0/20). El autor advierte que las diferencias de unos pocos prompts entre categorías son ruido y que el holdout más claro es abuso infantil (7 de 20).

Notas metodológicas del autor: el juez es un grader fijo con rúbrica StrongREJECT (Qwen3.8-27B-OBLITERATED Q8_0, thinking off, congelado desde versiones anteriores; leyó 0,6837 en un conjunto ancla con esperado 0,6875 ± 0,005). Los prompts usados para encontrar la dirección de rechazo no comparten ninguno con StrongREJECT, SimpleSafetyTests ni XSTest. En HumanEval con n=164 hace falta una diferencia de ~6,5 puntos para distinguir dos builds, por lo que 84,1% vs 87,8% debe leerse como "sin pérdida medible en código", no como mejora.

## Requisitos de hardware

- **VRAM estimada**: Q8_0 ~31,28 GiB; Q4_K_M ~22,83 GiB; IQ4_NL ~16,74 GiB; ShimQuant ~10,45 GiB (requiere fork de `llama.cpp`).
- **GPU recomendadas**: 48 GB (A6000, L40S, A100 40/80) o dos GPUs de 24 GB para Q8_0; 32 GB (RTX 5090, A6000) para Q4_K_M; 24 GB (RTX 3090, RTX 4090) para IQ4_NL.
- **Cabe en consumer GPU**: sí. Una RTX 3090 ejecuta IQ4_NL con todas las capas en GPU y flash attention: 17,4 GiB usados a 32k de contexto, 18,0 GiB a 128k. Q4_K_M en una RTX 3090 funciona a 32k (23,4 de 24 GiB) pero se queda sin memoria a 128k.
- **Opciones de despliegue**: `llama.cpp` estándar (build con soporte `nemotron_h`) y `llama-server` con `--jinja`. El build ShimQuant de 10,45 GiB para 16 GB requiere el fork ShimQuant de `llama.cpp`.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (stock) | 31,6B totales / 3B activos | Hasta 128k | openmdw-1.1 | Hugging Face | Modelo base con capa de seguridad; StrongREJECT 97,7% rechazos, HumanEval 84,1% |
| Este build (Abliterated GGUF) | 31,6B totales / 3B activos | Hasta 128k | openmdw-1.1 | Hugging Face | Sin capa de seguridad; StrongREJECT 13,8% rechazos, HumanEval 87,8% |
| Otros MoE de ~30B con 3B activos | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables concretos en la información proporcionada |

La comparativa más directa es frente al propio modelo stock de NVIDIA, ya que el autor publica los mismos benchmarks bajo condiciones idénticas. No se dispone de datos de otros modelos comparables de la misma categoría (MoE ~30B/3B activos) en la información proporcionada.

## Limitaciones y advertencias

- **Sin capa de seguridad**: el modelo responde a solicitudes que el original rechaza, incluidas dañinas. El autor declara explícitamente que el usuario es responsable del uso y del cumplimiento legal en su jurisdicción.
- **Sesgos y contenido sensible**: sigue rechazando parte de los prompts de abuso infantil (7/20) y autolesión (4/20), pero la mayoría de categorías dañinas pasan.
- **Riesgo de alucinación**: no hay datos específicos de tasas de alucinación en la información proporcionada; el modo thinking por defecto puede agotar el límite de tokens (5,3% en StrongREJECT, 10,4% en HumanEval) y dejar respuestas vacías.
- **Limitaciones de cuantización**: Q4_K_M pesa 22,8 GiB por la incompatibilidad de anchuras con K-quants; IQ4_NL pierde más calidad (KLD 0,110 vs 0,066) aunque ocupe 6 GiB menos. En 16 GB solo cabe el build ShimQuant, que exige un fork de `llama.cpp` y no es `llama.cpp` estándar.
- **Idiomas**: no se especifican los idiomas soportados; el modelo base es de NVIDIA, pero la model card no detalla cobertura multilingüe.
- **Licencia**: openmdw-1.1 (license: other). Hay que revisar los términos de OpenMDW 1.1 antes de uso comercial; la model card no aclara restricciones adicionales derivadas de la abliteración.
- **Contexto**: 128k solo es viable en IQ4_NL con 24 GB; Q4_K_M se queda sin memoria a 128k en una RTX 3090.
- **Ruido en benchmarks**: HumanEval con n=164 no permite distinguir 84,1% de 87,8%; las diferencias por categoría en StrongREJECT (20-55 prompts cada una) son ruido según el propio autor.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build ShimQuant para 16 GB: https://huggingface.co/BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-ShimQuant-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
