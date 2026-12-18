# JCFrags/Qwen4-35B-A3B-Swift-Uncensored-EXL3

## Resumen

Qwen4-35B-A3B-Swift-Uncensored-EXL3 es una cuantización en formato EXL3 (ExLlamaV3) de un modelo MoE derivado de la familia Qwen4, publicada por el usuario JCFrags. El modelo base, Qwen4-35B-A3B-Swift-Uncensored, combina los ajustes "Swift" y "Heretic v3" sobre un Qwen4-35B-A3B sin entrenamiento LoRA adicional, y esta versión lo empaqueta en pesos de 5,07 bpw (rama `main`) y 4,11 bpw (rama `4.11bpw`) para inferencia con ExLlamaV3.

La relevancia práctica de esta ficha está en la comparación cuantizada: el autor publica métricas de fidelidad (KL frente a BF16) y de uso de herramientas multi-turno (BFCL v4) para ambas variantes, además de mediciones de memoria en una RTX 4090 de 24 GB con contexto de hasta 32K. El paquete de 4,11 bpw cabe en una GPU de consumo con unos 3,4–4,6 GiB de margen estimado, a costa de perder 6 puntos porcentuales en la prueba de herramientas frente al de 5,07 bpw.

El repositorio ocupa 66,7 GB e incluye una tabla n-gram K8 de 20,8 GB que permanece en memoria host. Los metadatos del Hub declaran 12.440.772.224 parámetros de pesos completos, aunque la nomenclatura del modelo indica 35B totales con 3B activos; no hay datos adicionales que permitan reconciliar ambas cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención Gated DeltaNet y atención dispersa; soporte de predicción multi-token (MTP) |
| Parametros totales | 35B según nomenclatura del modelo; 12.440.772.224 según metadatos de pesos del Hub (no disponible la cifra oficial reconciliada) |
| Parametros activos | 3B (según nomenclatura "A3B") |
| Longitud de contexto | Hasta 32.768 tokens verificado en RTX 4090 con la variante 4,11 bpw; contexto máximo nativo no disponible |
| Tipos de cuantizacion | EXL3: expertos enrutados a 5 bits (main) o 4 bits (4.11bpw), atención Gated DeltaNet a 6 bits, atención dispersa y expertos compartidos a 8 bits, cabeza de salida a 6 bits, embeddings en BF16, visión en 8 bits (164 tensores) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 35B parámetros totales y 3B activos, e incorpora atención Gated DeltaNet (un mecanismo de estado recurrente lineal) junto con atención dispersa. El conversor de ExLlamaV3 v1.7.0 se ejecutó sobre ROCm con calibración por afinidad por experto: 1.020.373 tokens en 198 filas para la variante 5,07 bpw y 1.024.000 tokens en 260 filas para la 4,11 bpw. La cuantización usa codebook `mul1` y escalas automáticas, y mantiene una cabeza MTP con ajuste 5 y HQ 2 en precisión mixta, sin reentrenamiento de la cabeza de borrador.

El padre BF16 combina los ajustes Swift y Heretic v3 sin LoRA adicional. La tabla n-gram K8 de 20,8 GB se reutiliza sin cambios del repositorio `turboderp/Qwen4-35B-A3B-exl3` (Apache-2.0) y reside en memoria host. No se documentan en la información disponible el número total de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento (etiquetas think según los tags del repositorio).
- Uso de herramientas y function calling multi-turno, evaluado con BFCL v4.
- Capacidad multimodal de visión: el paquete incluye 164 tensores de visión cuantizados a 8 bits.
- Decodificación especulativa mediante predicción multi-token (MTP4), con divergencias observadas en ROCm.
- Capacidades multilingües: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcialmente evidenciado por la prueba BFCL multi-turno, sin documentación adicional.

## Casos de uso

- Agentes con uso de herramientas en producción: el modelo está evaluado específicamente en BFCL v4 multi-turno (121/200 en 5,07 bpw, 109/200 en 4,11 bpw), lo que lo hace adecuado para asistentes que encadenan llamadas a funciones con estado simulado.
- Despliegue en estación de trabajo con GPU de consumo: la variante 4,11 bpw cabe en una RTX 4090 de 24 GB con contexto de 32K y margen estimado de 3,4–4,6 GiB, útil para prototipos locales de agentes.
- Razonamiento de dominio científico: el padre BF16 obtiene 82,32% en GPQA Diamond, lo que respalda su uso en preguntas de nivel experto, aunque esas cifras no están verificadas sobre el paquete EXL3.
- Generación de código asistida: el padre BF16 alcanza 95,93% en HumanEval con pruebas de ejecución; el paquete cuantizado conserva la arquitectura, aunque no hay medición directa de HumanEval sobre EXL3.
- Seguimiento de instrucciones complejas: IFBench del padre BF16 en 49,05% con comprobaciones laxas por prompt, adecuado para tareas de formato estructurado con validación posterior.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 32K y torres de visión cuantizadas a 8 bits permite procesar capturas o páginas escaneadas junto a texto largo.
- Evaluación comparativa de cuantizaciones: el repositorio publica KL frente a BF16 y métricas de memoria, lo que lo convierte en referencia para estudiar el compromiso entre bpw y precisión en ExLlamaV3.

## Benchmarks y rendimiento

Métricas medidas sobre el paquete EXL3:

| Metrica | 5.07 bpw (main) | 4.11 bpw |
|---|---:|---:|
| Tamano de 23 archivos (GB decimales) | 45,782 | 41,756 |
| BFCL v4 multi-turno, éxito verificado | 121/200 (60,5%) | 109/200 (54,5%) |
| Respuestas malformadas | 0/1.975 | 0/1.961 |
| KL frente a BF16, 128 ventanas cortas | 0,05212 | 0,07702 |
| KL frente a BF16, 24 ventanas largas a 32K | 0,02287 | 0,03810 |
| RTX 4090 única, 8K y 32K, MTP off/on | No probado | Superó las cuatro |

Métricas del padre BF16 (no del paquete EXL3):

| Evaluacion | Muestras | Resultado |
|---|---:|---:|
| HumanEval, prompt de chat con pruebas de ejecución | 164 × 12 | 95,93% |
| GPQA Diamond, extracción de letra final | 198 × 7 | 82,32% |
| IFBench, comprobaciones laxas por prompt | 300 × 7 | 49,05% |
| BFCL multi-turno base, éxito verificado adaptado | 200 × 3 | 72,33% |

Memoria en una RTX 4090 de 24 GB con la variante 4,11 bpw (reserva separada de 2 GiB):

| Contexto total | Ajuste de borrador | Memoria libre muestreada con reserva | Margen estimado |
|---|---|---:|---:|
| 8.192 | Off | 2,57 GiB | 4,57 GiB |
| 8.192 | MTP4 | 1,97 GiB | 3,97 GiB |
| 32.768 | Off | 2,03 GiB | 4,03 GiB |
| 32.768 | MTP4 | 1,39 GiB | 3,39 GiB |

## Requisitos de hardware

- VRAM estimada: el paquete 4,11 bpw (41,756 GB en 23 archivos) cabe en 24 GB con contexto de 32K y margen de 3,4–4,6 GiB; el paquete 5,07 bpw (45,782 GB) no tiene medición de memoria publicada y previsiblemente requiere más de 24 GB o cuantización adicional de caché.
- GPU recomendadas: RTX 4090 de 24 GB verificada para 4,11 bpw; para 5,07 bpw no hay datos publicados, aunque por tamaño se necesitarían GPU de 48 GB o superiores (A6000, A100 80 GB, H100).
- Cabe en GPU de consumo: sí, la variante 4,11 bpw en RTX 4090; también se probó en AMD Radeon 8060S con ROCm, con divergencia de MTP4 respecto a no-draft en el token 18 de un prompt de código.
- Opciones de despliegue: ExLlamaV3 1.7.0 (lector compatible con Qwen4), con PyTorch 2.11.0+cu128 y driver 580.82.09 en las pruebas publicadas. No se documentan otros motores (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles; las pruebas usaron batch uno, KV en FP16, fragmentos de 1.024 tokens y 256 posiciones extra de caché.
- Memoria host adicional: la tabla n-gram K8 de 20,8 GB permanece en RAM del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL multi-turno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Swift-Uncensored-EXL3 (5.07 bpw) | 35B MoE / 3B activos | 32K verificado en 4.11 | 60,5% (121/200) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Swift-Uncensored-EXL3 (4.11 bpw) | 35B MoE / 3B activos | 32K verificado | 54,5% (109/200) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Swift-Uncensored (BF16) | 35B MoE / 3B activos | no disponible | 72,33% (adaptado) | Apache-2.0 | Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 | 35B MoE / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La variante 4,11 bpw pierde 6 puntos porcentuales en BFCL multi-turno frente a la 5,07 bpw, con cota inferior bootstrap del 95% de −10 puntos; no alcanzó el objetivo de −3 puntos fijado por el autor.
- Los desajustes de estado en la prueba de herramientas suben de 46 a 57 al bajar a 4,11 bpw, aunque ninguna de las dos variantes produjo llamadas malformadas.
- El KL frente a BF16 empeora al reducir bpw (+0,02490 en ventanas cortas y +0,01523 en largas), lo que indica mayor deriva en la distribución de tokens.
- Las métricas de HumanEval, GPQA Diamond, IFBench y BFCL del padre BF16 no están verificadas sobre el paquete EXL3.
- En AMD Radeon 8060S con ROCm, MTP4 diverge respecto a no-draft en el token 18 de un prompt de código; se recomienda desactivar MTP en ROCm.
- Una sola muestra por tarea no mide la variación entre ejecuciones; las cifras de BFCL tienen incertidumbre no cuantificada más allá de la cota bootstrap.
- Las mediciones de memoria corresponden a una configuración concreta (ExLlamaV3 1.7.0, batch uno, KV FP16, fragmentos de 1.024 tokens); otros lectores o cargas pueden consumir más memoria.
- El modelo es un ajuste "uncensored" derivado de Swift y Heretic v3: no se documentan evaluaciones de seguridad ni de sesgos, y su comportamiento en dominios sensibles no está caracterizado.
- Idiomas soportados no disponibles; no hay garantía documentada de cobertura multilingüe.
- La tabla n-gram K8 añade 20,8 GB de requisito de RAM host, relevante en entornos con memoria del sistema limitada.
- El repositorio tiene 78 descargas y 0 likes en el momento de la consulta, sin validación comunitaria amplia.

## Enlaces

- Hugging Face (rama main, 5.07 bpw): https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored-EXL3
- Rama 4.11 bpw: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored-EXL3/tree/4.11bpw
- Modelo base BF16: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored
- Model card del padre BF16: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored/blob/77258837e40d13c6f95986df6f3c416a0a4f3c1a/README.md
- Conversor ExLlamaV3 v1.7.0: https://github.com/turboderp-org/exllamav3/tree/56e52987512477e61531ea52b9faaf2b885b0f8f
- Tabla n-gram K8 de referencia: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/c8255d8730af5ab02f503ca81cad3c89b3f0d112
