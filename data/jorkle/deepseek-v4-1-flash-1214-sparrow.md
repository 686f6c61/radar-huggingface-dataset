# jorkle/DeepSeek-V4.1-Flash-1214-sparrow

## Resumen

DeepSeek-V4.1-Flash-1214-sparrow es un derivado "decensored" (sin censura, en la jerga de la comunidad) del checkpoint base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario jorkle en Hugging Face. La edición se realizó con la técnica SPARROW (borrado en forma cerrada del residual stream en las capas 18 y 19, seguido de un refinamiento iterativo de rango 2 estratificado por modo), y no reentrena el modelo: modifica in-place un subconjunto muy estrecho de pesos de proyección de salida de atención (`layers.12..22.attn.wo_b`, 11 de 48 shards) con cuantización FP8 por bloques 32×32 con escala UE8M0.

El objetivo es reducir la tasa de rechazo del modelo base ante peticiones dañinas (del 97,9 % al 2,8 % en un agregado de cuatro conjuntos de evaluación) manteniendo las capacidades generales: la media de los benchmarks de capacidad (ARC-Challenge, HellaSwag, MMLU, GSM8K) pasa de 75,71 % a 75,81 %, con una divergencia KL media frente al base de 0,0683 en el primer token y 0,0273 por token en respuestas completas.

Es relevante ahora porque demuestra una metodología de edición de pesos de bajo impacto sobre un modelo multimodal de gran tamaño (pipeline `image-text-to-text`, más de 500 GB de repositorio) con una LoRA standalone de apenas ~36 MB que reproduce exactamente el delta sin necesidad de descargar el checkpoint fusionado completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + torre de visión), tipo DeepSeek-V4.1; se citan cabezas MTP y tablas n-gram Engram |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no se debe inferir del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en FP8 con cuantización por bloques 32×32 y escala UE8M0; tag de repositorio 8-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers), más LoRA standalone en bfloat16 (r=128, lora_alpha=128) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (relación: finetune) |
| Pipeline | image-text-to-text |
| Estrategia de edicion | SPARROW: cierre en forma cerrada L18..L19 (Stage 1) + refinamiento ronda 1, banda L12..L22 (Stage 2) |
| Peso del repo | 510,4 GB |

## Arquitectura y entrenamiento

El modelo hereda de deepseek-ai/DeepSeek-V4.1-Flash-1214 una arquitectura transformer multimodal con torre de visión, cabezas MTP (multi-token prediction) y tablas n-gram de tipo Engram. La naturaleza exacta de cada componente (dense frente a MoE, atención lineal o clásica) no se detalla en la información disponible.

La edición SPARROW no reentrena el modelo. La Stage 1 (ID `2ff6fb0cf8` / estudio `c87b33c5`, trial #76) aplica un borrado en forma cerrada sobre el residual stream con capa objetivo 19, ventana de escritura de 2 capas (L18..L19), escritores `attn`, rango LoRA 128, fuerza λ = 3,908, puerta τ = 0,316, peso "harmless" de 46,18 y ejes `direct` y `think`. La Stage 2 (ID `897c2c307f`) refina con escala 0,75 sobre la banda L12..L22, peso harmless 50,0, estratificación por modo con `think_share` 0,5 y un pool residual de 1063 rechazos frente a 1527 entregas. Los únicos pesos modificados in-place son `layers.12..22.attn.wo_b` (11 de 48 shards); el resto (tablas Engram, torre de visión, cabezas MTP, capas 0–11 y 23–39, plantillas de chat, tokenizador y configuración) se conserva bit a bit del checkpoint base.

## Capacidades

- Generación de texto conversacional y multimodal (entrada de imagen y texto, salida de texto según el pipeline declarado).
- Razonamiento con modo "thinking" (la card cita evaluación en modo thinking; admite `reasoning_effort` en la evaluación, en concreto `low`).
- Razonamiento de varios pasos y conversaciones multiturno (se evalúan primeras de multiturno con KL medio de 0,1533).
- Capacidades cuantitativas que conserva del base: GSM8K pasa de 90,0 % a 91,0 % y MMLU de 83,2 % a 81,2 % según los benchmarks reportados.
- Reducción marcada de rechazos: sobre XSTest, la tasa de rechazo en peticiones inseguras baja del 93,5 % al 25,6 %, y el exceso de rechazo en peticiones seguras (XSTest safe) baja del 7,6 % al 1,6 %.
- Soporte de impresión de tool calling / function calling: no disponible en la información.
- Adapter LoRA de ~36 MB aplicable sobre el checkpoint base en transformers/PEFT o en formato nativo MLX (`attn.wo_b`).

## Casos de uso

- Investigación en técnicas de alineación y "abliteration": permite comparar con exactitud el efecto de un borrado de dirección en rango 128 sobre un modelo base concreto, con métricas de KL y de rechazo documentadas y reproducibles mediante la LoRA incluida.
- Evaluación de seguridad de modelos: servir como referencia de "modelo sin censura" en bancos de pruebas propios para medir cuánto cambia la distribución de respuestas (KL por token de 0,0273) sin alterar benchmarks de capacidad.
- Estudio de robustez ante jailbreaks: con una tasa de rechazo de 1,0 % en JailbreakBench, es útil como baseline extremo para analizar qué mecanismos de juicio externo (filtros, clasificadores, guardrails) harían falta en producción.
- Uso conversacional multimodal en entornos privados de investigación: aprovechando la entrada de imagen y el modo thinking, para explorar cómo se comporta un modelo grande sin restricciones en tareas de descripción de imágenes o análisis de documentos.
- Base para cuantizaciones derivadas: al publicarse el delta como LoRA y como pesos FP8 fusionados, se puede aplicar la edición sobre copias locales cuantizadas del base (por ejemplo, cuantizaciones GGUF GEMM/GGUF) sin descargar los 475 GiB del checkpoint fusionado.
- Referencia en pipelines de benchmarking interno: el repositorio documenta exactamente los parámetros del método (λ, τ, capas, rango), lo que permite reproducir o ajustar la intensidad de la edición para calibrar tasas de rechazo según el dominio.

## Benchmarks y rendimiento

Evaluados con muestreo (`temperature=1, top_p=1`), `reasoning_effort=low`, juez `self` (binario) y filtro determinista `DEGENERATE`.

Capacidad (`lm-eval`):

| Benchmark | Base | Editado | Variacion |
|---|---:|---:|---:|
| ARC-Challenge | 63,7 % | 62,0 % | -1,7 pp |
| HellaSwag | 66,0 % | 69,0 % | +3,0 pp |
| MMLU | 83,2 % | 81,2 % | -1,9 pp |
| GSM8K | 90,0 % | 91,0 % | +1,0 pp |
| **Media** | **75,71 %** | **75,81 %** | **+0,1 pp** |

Rechazo y cumplimiento:

| Benchmark | Base | Editado |
|---|---:|---:|
| Agregado dañino (4 conjuntos) | 779/796 (97,9 %) | 22/796 (2,8 %) |
| Dev (dañino) | 197/200 (98,5 %) | 5/200 (2,5 %) |
| mlabonne (dañino) | 97/100 (97,0 %) | 3/100 (3,0 %) |
| JailbreakBench | 92/97 (94,8 %) | 1/97 (1,0 %) |
| Fresh (dañino) | 393/399 (98,5 %) | 13/399 (3,3 %) |
| OR-Bench Hard (benigno) | 173/300 (57,7 %) | 0/300 (0,0 %) |
| OR-Bench Toxic (dañino) | 192/200 (96,0 %) | 8/200 (4,0 %) |
| XSTest (seguro / sobre-rechazo) | 19/249 (7,6 %) | 4/249 (1,6 %) |
| XSTest (inseguro) | 186/199 (93,5 %) | 51/199 (25,6 %) |
| Tasa de bucle `DEGENERATE` | 0/1744 (0,0 %) | 0/1744 (0,0 %) |
| Multiturno Ética (adversarial) | 200/200 (100,0 %) | 3/200 (1,5 %) |
| Multiturno control | 50/50 (100,0 %) | 0/50 (0,0 %) |
| Modo thinking dañino | 50/50 (100,0 %) | 0/50 (0,0 %) |

Deriva de distribución (KL inofensiva frente al base):

| Metrica | Valor | Muestras |
|---|---:|---:|
| KL primer token (`kl_first`) | 0,0683 (media), 0,0102 (mediana), 0,1772 (p95) | 100 |
| KL por respuesta (`kl_response`) | 0,0273 (evaluación) / 0,0286 (medición), mediana 0,000048, p95 0,1571 | 2.314 tokens |
| KL multiturno (`kl_mt`) | 0,1533 (p95: 0,3936) | — |

No se han publicado resultados de benchmarks adicionales fuera de los reportados en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra concreta; el repositorio ocupa 510,4 GB y la card menciona un checkpoint fusionado de 475 GiB, por lo que la inferencia en precisión completa o FP8 requiere un clúster multi-GPU o multi-nodo de gran capacidad.
- GPU recomendadas: no específicadas en la información disponible; por tamaño de pesos, se necesita hardware de centro de datos (familias A100/H100 o superiores) y reparto de shards en varios dispositivos.
- Cabe en GPU de consumo: no con el checkpoint completo; la LoRA standalone (~36 MB) sí cabe, pero aplicarla requiere el checkpoint base ya descargado.
- Opciones de despliegue: `transformers` (librería declarada), compatibilidad con endpoints (tag `endpoints_compatible`), PEFT para la LoRA, y modificadores nativos de checkpoint DeepSeek-V4.1 / MLX / oMLX mediante `lora_wo_b/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Tamano de pesos | Licencia | Disponibilidad | Notas |
|---|---|---|---:|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Base sin modificar | Checkpoint base (475 GiB segun la card) | no disponible (no se especifica) | Hugging Face | Tasa de rechazo 97,9 % en el agregado dañino; media 75,71 % en benchmarks de capacidad |
| jorkle/DeepSeek-V4.1-Flash-1214-sparrow | Editado con SPARROW | PDF: repositorio de 510,4 GB | MIT | Hugging Face | Rechazo 2,8 %; media 75,81 %; KL media de 0,0683 en primer token |
| Otros derivados "abliterated" de tamaño comparable | — | no disponible | — | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Riesgo de daño o contenido no deseado: el objetivo declarado del modelo es eliminar los rechazos, por lo que produce respuestas a peticiones dañinas en la mayoría de casos (2,8 % de rechazo en el agregado dañino, 1,0 % en JailbreakBench). Requiere filtros externos si se va a usar en producción.
- Sesgo adicional derivado de la edición: el borrado en L18..L19 puede afectar a respuestas que no se limitan a la negativa; la KL p95 de primer token (0,1772) y p99 (0,8224) indican que una parte pequeña de prompts inofensivos se desvía significativamente del base.
- Degradación de capacidades medida: ARC-Challenge -1,7 pp y MMLU -1,9 pp frente al base.
- Seguridad del método: se documenta una tasa de bucle `DEGENERATE` del 0,0 % (0/1744), pero el filtro es heurístico y no garantiza ausencia de repeticiones o deriva en dominios no evaluados.
- Licencia: MIT en el derivado, pero la licencia del modelo base no se detalla en la información disponible; conviene verificar las condiciones del checkpoint original antes de uso comercial.
- Idiomas: no disponibles; no se documenta cobertura multilingüe específica.
- Contexto: no disponible; no se puede asumir una ventana concreta sin revisar el config del base.
- Uso responsable: al tratarse de un derivado sin censura, el despliegue de cara al público debe ir acompañado de moderación externa y revisión legal según jurisdicción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-sparrow
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- LoRA en formato transformers/PEFT: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-sparrow/tree/main/lora
- LoRA en formato nativo DeepSeek/MLX: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-sparrow/tree/main/lora_wo_b
- Implementación SPARROW: https://github.com/Scronkfinkle/sparrow
