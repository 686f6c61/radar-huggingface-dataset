# Aadeshisdoingsomething/Qwen4-35B-A3B-HOPE

## Resumen

Qwen4-35B-A3B-HOPE es una variante podada del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario Aadeshisdoingsomething. El modelo aplica una técnica de poda de expertos denominada HOPE (tres máscaras de eliminación de expertos resueltas de forma independiente) sobre los pesos cuantizados GSQ-RCO de ISTA-DASLab a 3,25 BPW. El resultado es un modelo de 22.950 millones de parámetros totales con una columna vertebral de texto que ocupa entre 6,92 y 9,76 GiB según la variante, lo que permite ejecutarlo en hardware de consumo muy limitado.

La relevancia principal reside en la eficiencia: la variante recomendada P37.5 resuelve 119 de 175 problemas de LiveCodeBench v6 (68,00% pass@1) con una columna vertebral de 9,75 GiB, frente a los 125 resueltos por el modelo BF16 original con 65,26 GiB. El autor reporta haber ejecutado el benchmark completo en una GPU de portátil RTX 3060 con 6 GiB de VRAM y 16 GB de RAM de sistema, usando colocación de expertos CPU/GPU y PLE respaldado en SSD.

El modelo mantiene ocho expertos enrutados activos por token y conserva las filas de enrutamiento y las rebanadas de expertos empaquetadas byte a byte respecto a la fuente. La licencia es Apache 2.0 y el idioma declarado es inglés. Existen tres variantes (P37.5, P50 y P62.5) con diferentes ratios de retención de expertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con poda de expertos HOPE y cuantización GSQ-RCO |
| Parámetros totales | 22.950.147.200 |
| Parámetros activos | 8 expertos enrutados activos por token (no se especifica el número de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GSQ-RCO a 3,25 BPW (V2); V1 con Target-BPW a 3,0, 3,5 y 4,0 BPW; PLE en Q8; borrador MTP en Q4_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Expertos retenidos (P37.5) | 160 / 256 |
| Expertos retenidos (P50) | 128 / 256 |
| Expertos retenidos (P62.5) | 96 / 256 |
| Columna vertebral de texto (P37.5) | 9,76 GiB |
| Columna vertebral de texto (P50) | 8,34 GiB |
| Columna vertebral de texto (P62.5) | 6,92 GiB |
| Archivo PLE Q8 compartido | 20,27 GiB |
| Borrador MTP Q4 | 1,01 GiB (opcional) |
| Proyector de visión | 0,57 GiB (opcional) |
| Tamaño del repo | 272,6 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE transformer de Qwen con 256 expertos enrutados, de los cuales se mantienen ocho activos por token. La técnica HOPE resuelve de forma independiente tres máscaras de eliminación de expertos a partir del modelo BF16 original, usando 2.395.815 tokens de calibración distribuidos en 994 secuencias. La composición del conjunto de calibración por número de tokens es: 44,9% ingeniería de software agéntica, 30,1% código, 18,0% razonamiento técnico y 7,0% seguimiento de instrucciones en inglés.

La variante V2 aplica esas máscaras directamente sobre los pesos GSQ-RCO a 3,25 BPW publicados por ISTA-DASLab. Las rebanadas de expertos empaquetadas retenidas y sus filas de enrutador coinciden byte a byte con la fuente. El modelo requiere un archivo PLE (probablemente "Per-Layer Embeddings" o similar) en Q8 de 20,27 GiB para la generación de texto con los GGUF, además de un borrador MTP (multi-token prediction) Q4 opcional para decodificación especulativa y un proyector de visión opcional. No se detalla en la información disponible si hubo RLHF o DPO adicionales sobre esta variante podada.

## Capacidades

- Generación de texto y razonamiento técnico en inglés.
- Generación de código, incluyendo resolución de problemas de programación competitiva (evaluado en LiveCodeBench v6).
- Razonamiento multi-paso con modo de razonamiento (los recuentos de tokens incluyen razonamiento).
- Capacidad de visión mediante proyector opcional (0,57 GiB).
- Decodificación especulativa mediante borrador MTP Q4_0 opcional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: el conjunto de calibración incluye un 44,9% de ingeniería de software agéntica, lo que sugiere exposición a flujos agénticos, aunque no se documenta soporte explícito de agentes.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Asistencia de código en local con hardware limitado: la variante P37.5 (9,76 GiB de columna vertebral) permite ejecutar un MoE de 22.950 millones de parámetros en una GPU de portátil con 6 GiB de VRAM y 16 GB de RAM, usando colocación de expertos CPU/GPU y PLE en SSD, adecuado para entornos sin acceso a la nube.
- Resolución de problemas de programación competitiva: el modelo resuelve el 68,00% de LiveCodeBench v6 con 96.000 tokens de presupuesto, lo que lo hace útil para generación de soluciones en plataformas de evaluación automática.
- Generación de código en pipelines de CI/CD: con un peso de descarga de texto de 30,03 GiB (incluyendo PLE Q8) y licencia Apache 2.0, puede integrarse en flujos de revisión automática de código sin restricciones de uso comercial.
- Razonamiento técnico con presupuesto de tokens ajustado: a 32.000 tokens de salida resuelve 99 de 175 problemas, con 32,2K tokens por solución incluyendo fallos, lo que permite controlar coste computacional en producción.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes P50 (8,34 GiB) y P62.5 (6,92 GiB) permiten ajustar el equilibrio entre calidad y huella de memoria para GPUs con 8-12 GiB de VRAM.
- Prototipado de asistentes de código con visión: el proyector de visión opcional de 0,57 GiB añade capacidad multimodal sobre la misma columna vertebral, útil para tareas que combinan capturas de pantalla y código.
- Investigación sobre poda de expertos: las tres máscaras HOPE y los datos de calibración documentados permiten reproducir y comparar estrategias de poda en modelos MoE.

## Benchmarks y rendimiento

Resultados en LiveCodeBench v6 (175 problemas, presupuesto de 96.000 tokens de salida incluyendo razonamiento):

| Modelo | Columna vertebral | Resueltos a 96K | Pass@1 | Tokens totales | Tokens por solución |
|---|---:|---:|---:|---:|---:|
| HOPE V2 P37.5 | 9,75 GiB | 119/175 | 68,00% | 3,834M | 32,2K |
| HOPE V2 P50 | 8,33 GiB | 102/175 | 58,29% | 3,216M | 31,5K |
| Original BF16 | 65,26 GiB | 125/175 | 71,43% | 4,520M | 36,2K |
| TernaryNet T-Qwen4 | 8,58 GiB | 104/175 | 59,43% | 6,154M | 59,2K |
| Unsloth UD-IQ1_S | 8,62 GiB | 92/175 | 52,57% | 6,370M | 69,2K |

A 32.000 tokens de salida: P37.5 resuelve 99/175, BF16 resuelve 101/175, TernaryNet 83/175 y UD-IQ1_S 77/175. P37.5 resuelve 17 problemas más que P50 (incluyendo 10 más difíciles) por 1,42 GiB adicionales de columna vertebral. P37.5 genera un 37,7% menos de tokens que el modelo ternario de TernaryNet en todos los intentos.

## Requisitos de hardware

- VRAM estimada: la columna vertebral de texto de P37.5 ocupa 9,76 GiB; P50 8,34 GiB; P62.5 6,92 GiB. El archivo PLE Q8 compartido requiere 20,27 GiB adicionales, que el autor coloca en SSD.
- El autor ejecutó el benchmark completo en una RTX 3060 Laptop con 6 GiB de VRAM y 16 GB de RAM de sistema, usando colocación de expertos CPU/GPU y PLE respaldado en SSD.
- GPU recomendadas: no se especifican modelos concretos más allá de la RTX 3060 Laptop usada. Por el tamaño de la columna vertebral, GPUs de consumo con 8-12 GiB (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) son candidatas para las variantes P50 y P62.5.
- Cabe en GPU de consumo: sí, según la evidencia del autor con 6 GiB de VRAM.
- Opciones de despliegue: llama.cpp (se requiere una compilación CUDA compatible con Qwen4 y soporte de PLE externo). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que los recuentos de tokens miden la carga de generación y que la velocidad en tiempo real depende del runtime y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LiveCodeBench v6 (96K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HOPE V2 P37.5 | 22.950M (8 expertos activos) | no disponible | 68,00% (119/175) | Apache 2.0 | GGUF y safetensors en HF |
| Original BF16 Qwen4-35B-A3B | no disponible | no disponible | 71,43% (125/175) | no disponible | BF16 en HF |
| TernaryNet T-Qwen4 | no disponible | no disponible | 59,43% (104/175) | no disponible | GGUF en HF |
| Unsloth UD-IQ1_S | no disponible | no disponible | 52,57% (92/175) | no disponible | GGUF en HF |

HOPE V2 P37.5 ofrece el mejor equilibrio entre tamaño de columna vertebral y precisión entre las alternativas comparadas: supera a TernaryNet y Unsloth en pass@1 con un tamaño similar o menor, y se queda a 3,43 puntos porcentuales del BF16 original con una columna vertebral 6,7 veces menor.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; el rendimiento en castellano no está documentado.
- Longitud de contexto: no disponible en la información proporcionada.
- El modelo requiere un archivo PLE Q8 de 20,27 GiB adicional para la generación de texto, lo que eleva la huella total muy por encima de la columna vertebral.
- Requiere una compilación de llama.cpp compatible con Qwen4 y soporte de PLE externo; no se documentan otros runtimes.
- La poda de expertos implica pérdida de calidad: P37.5 resuelve 6 problemas menos que el BF16 original en LiveCodeBench v6.
- Riesgo de alucinación: no documentado específicamente, pero inherente a los modelos de lenguaje; los resultados de código se obtuvieron con un juez fijado de LiveCodeBench.
- Sesgos conocidos: no documentados en la información disponible.
- Los resultados de benchmarks dependen de muestreadores, runtimes y políticas de continuación; el autor advierte que las comparaciones con TernaryNet aplican la misma regla de contabilidad de forma retrospectiva sobre ejecuciones separadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que conviene verificar.
- El borrador MTP Q4_0 opcional usa pesos de Qwen del 7 de diciembre; los resultados del benchmark se obtuvieron con especulación desactivada.

## Enlaces

- [Hugging Face: Aadeshisdoingsomething/Qwen4-35B-A3B-HOPE](https://huggingface.co/Aadeshisdoingsomething/Qwen4-35B-A3B-HOPE)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [TernaryNet T-Qwen4-35B-A3B-GGUF](https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF)
- [Discusión y datos originales por problema de TernaryNet](https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF/discussions/1)
- [TernaryNet](https://ternarynet.com/)
- Referencia arXiv citada en los tags: arxiv:2609.18916 (no se proporciona URL directa)
