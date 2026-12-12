# LiZesheng/ReadRec-Qwen2.5-1.5B-Instruments

## Resumen

ReadRec-Qwen2.5-1.5B-Instruments es un ajuste fino de Qwen2.5-1.5B orientado a recomendación de siguiente ítem (next-item recommendation) en el dominio de instrumentos musicales. Lo desarrolla LiZesheng como parte del proyecto ReadRec, una línea de investigación que propone el uso de lecturas latentes (latent readouts) sobre un decoder LLM para producir rankings de recomendación. El checkpoint incluye el decoder completo ajustado más cuatro cabezas de lectura independientes que suman 6.144 parámetros adicionales.

El modelo resuelve el problema de generar recomendaciones personalizadas a partir de un catálogo y un prompt de título, reutilizando la capacidad de modelado de lenguaje de Qwen2.5-1.5B en lugar de entrenar un recomendador desde cero. Es relevante para investigadores que quieran reproducir o extender el enfoque ReadRec, ya que publica los pesos exactos seleccionados por validación, junto con artefactos de procedencia y checksums.

Con 1.543.308.800 parámetros y pesos en BF16 (repo de 3,1 GB), se trata de un modelo pequeño que cabe en GPU de consumo. La evaluación se realiza sobre un split de Amazon 2018 dentro del dominio Musical_Instruments, con una única semilla, y los resultados de ranking son modestos (Recall@10 en torno al 0,127), lo que lo sitúa como herramienta de investigación más que como sistema de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2) con cuatro cabezas de lectura latente adicionales |
| Parametros totales | 1.543.308.800 (decoder) + 6.144 (readouts) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B soporta 32.768 tokens, pero el ajuste no lo especifica) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 (se incluye la licencia del modelo base en LICENSE) |
| Formato de pesos | Safetensors (dos shards) + model.py con custom_code |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder denso, y le añade cuatro readouts independientes en la cola que aportan 6.144 parámetros. La predicción de título entrena conjuntamente el decoder y los readouts. La decodificación B y D reutiliza estos mismos pesos, de modo que no hay checkpoints separados por estrategia de decodificación.

El entrenamiento se realizó con ajuste fino de todos los parámetros en BF16, microbatch 2, acumulación 64, optimizador AdamW con tasa de aprendizaje 3e-4, 20 pasos de warmup, schedule lineal, hasta tres épocas y paciencia de una época sobre la pérdida de validación. La época seleccionada fue la 2.0 (update 1098), con una entropía cruzada de validación sobre títulos de 0,37857589. El dominio de datos es Musical_Instruments y la evaluación se hace sobre el split de Amazon 2018 registrado en el repositorio. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Recomendación de siguiente ítem en el dominio de instrumentos musicales mediante predicción de título y ranking.
- Decodificación con dos variantes documentadas (B y D) que comparten los mismos pesos.
- Integración con el paquete público ReadRec a través de `readrec.runtime.load_checkpoint`.
- Carga alternativa con `AutoModelForCausalLM` y `trust_remote_code=True` mediante el `model.py` incluido.
- Generación de texto propia del modelo base Qwen2.5-1.5B (herencia no validada específicamente en este ajuste).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos ReadRec: cargar el checkpoint con `readrec.runtime.load_checkpoint` para replicar los resultados de Recall y NDCG publicados sobre el split de Amazon 2018 en Musical_Instruments.
- Investigación sobre latent readouts: usar las cuatro cabezas de lectura como punto de partida para estudiar cómo se comportan representaciones latentes de un LLM pequeño en tareas de ranking.
- Evaluación comparativa de decodificación: comparar las variantes B y D con los mismos pesos para medir el efecto de la estrategia de decodificación en Recall@5, Recall@10, NDCG@5 y NDCG@10.
- Baseline para recomendadores de dominio: emplear el modelo como referencia de un recomendador basado en LLM de 1,5B parámetros frente a arquitecturas clásicas de filtrado colaborativo.
- Prototipado en GPU de consumo: al ocupar aproximadamente 3,1 GB en BF16, permite iterar en una única GPU consumer sin infraestructura dedicada.
- Estudio de transferencia de dominio: ajustar o evaluar el mismo esquema ReadRec sobre otros catálogos de Amazon 2018 para analizar la generalización del enfoque.

## Benchmarks y rendimiento

Resultados de test publicados en la model card (split de Amazon 2018, dominio Musical_Instruments, una sola semilla):

| Decodificacion | Recall@5 | NDCG@5 | Recall@10 | NDCG@10 |
|---|---:|---:|---:|---:|
| B | 0,105119 | 0,090552 | 0,124957 | 0,097046 |
| D | 0,107171 | 0,092402 | 0,126781 | 0,098750 |

No se han publicado en la información disponible comparaciones con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 3,1 GB solo para pesos, más memoria para activaciones y el catálogo; cómodo en GPUs con 8 GB o más.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para experimentos por lotes; cualquier GPU consumer con al menos 8 GB para inferencia individual.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB en adelante con pesos BF16; con cuantización a 8 bits o 4 bits (no documentada oficialmente) cabría en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` 4.53.3 (versión de los experimentos), paquete ReadRec, y `AutoModelForCausalLM` con `trust_remote_code=True`. El tag `text-generation-inference` sugiere compatibilidad con TGI, aunque no se detalla la configuración.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReadRec-Qwen2.5-1.5B-Instruments | 1,54B + 6.144 | No disponible | Recomendación next-item (instrumentos) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B (base) | 1,54B | 32.768 tokens (modelo base) | Generación de texto general | Apache-2.0 | Hugging Face |
| Alternativas de recomendación basadas en LLM de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros checkpoints ReadRec en dominios distintos ni sobre comparaciones directas con recomendadores clásicos en el mismo split.

## Limitaciones y advertencias

- Resultados de ranking modestos: Recall@10 en torno a 0,127 y NDCG@10 en torno a 0,099, insuficientes para uso en producción sin validación adicional.
- Entrenado y evaluado con una única semilla; la model card advierte que los experimentos usan una sola semilla, lo que limita la robustez estadística de las conclusiones.
- Sesgo de popularidad y cobertura: la propia model card señala que las salidas de ranking pueden reflejar la popularidad y cobertura de los datos de entrenamiento.
- Dominio restringido a Musical_Instruments y al split de Amazon 2018; no hay evidencia de generalización a otros catálogos o dominios.
- Idioma limitado al inglés según la model card.
- Requiere el paquete ReadRec o `trust_remote_code=True`; no es un checkpoint estándar de `transformers` sin código personalizado.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que complica el despliegue en entornos con restricciones de memoria.
- Aunque la licencia es Apache-2.0, conviene revisar la licencia del modelo base incluida en LICENSE antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/LiZesheng/ReadRec-Qwen2.5-1.5B-Instruments
- Repositorio de código y reproducción: https://github.com/LIZESHENG13/ReadRec
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
