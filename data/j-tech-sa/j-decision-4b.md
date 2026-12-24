# J-Tech-sa/J-Decision-4B

## Resumen
J-Decision-4B es un modelo de decisión bilingüe (inglés y árabe) para despliegue en el borde, desarrollado por J-Tech (Arabia Saudí). Se construye sobre google/gemma-4-E4B-it mediante ajuste fino con LoRA en las 42 capas y se distribuye con artefactos de calibración, predicción conformal y detección de fuera de distribución (OOD) adaptados a cada cuantización.

El modelo resuelve la clasificación de decisiones en una sola pasada de logits con control de incertidumbre (predicción conformal LAC) y umbrales de riesgo, sin generar tokens de salida en el modo por defecto (cot-mode off). Está pensado para entornos con requisitos de soberanía de datos y sin egreso WAN, con un consumo de VRAM de proceso de 3.123 MiB en Vulkan1 y 3.446 MiB en CUDA sm_120 con Q4_0.

Su relevancia actual radica en combinar un modelo base de 4B con garantías estadísticas de calibración y umbrales ajustados por cuantización, lo que permite desplegarlo en GPU de consumo con un SLA de 8 GB y latencias P50 de 30-62 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E4B-it) con LoRA en 42/42 capas |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa -c 4096) |
| Tipos de cuantizacion | Q4_0, Q8_0, F16 (GGUF) y LoRA F16/BF16 |
| Idiomas soportados | en, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), GGUF |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-E4B-it y aplica un ajuste fino LoRA sobre las 42 capas completas del transformer. Se distribuye tanto en adaptadores sin fusionar (LoRA F16/BF16 y safetensors) como en checkpoints GGUF fusionados en Q4_0, Q8_0 y F16.

Junto a los pesos se publican artefactos JSON por cuantización: calibrador de temperatura, cuantiles conformales (LAC con alpha = 0.10) y umbrales OOD basados en pca_residual de 64 dimensiones (tau de 8,316 global en Q4_0; 7,744 EN; 7,815 AR). También se incluye un modo experimental opcional de razonamiento encadenado (Cot) solo en inglés, con cotMaxTokens = 1024, ajustado sobre 243 elementos que no alcanzaron el límite de tokens.

El entrenamiento se apoya en un corpus de vista previa bilingüe de 10.000 filas (5.000 EN + 5.000 AR) bajo Apache-2.0, con 0 filas de MASSIVE y 0 solapamiento léxico frente a 21.012 elementos de evaluación. La model card no detalla el número total de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades
- Clasificación de decisiones en una sola pasada de logits con salida de 0 tokens en modo por defecto.
- Control de incertidumbre mediante predicción conformal y puertas de riesgo (DecisionRiskGate).
- Detección de fuera de distribución (OOD) con pca_residual de 64 dimensiones.
- Etiquetado booleano con negación/matiz (tipo "noul": yes/no).
- Soporte bilingüe inglés árabe.
- Modo experimental opcional de razonamiento encadenado (Cot) solo en inglés.
- Servidor compatible con endpoints (endpoints_compatible) y despliegue con llama.cpp.

## Casos de uso
- Clasificación de solicitudes en atención al cliente: el modelo decide en una sola pasada si una consulta requiere intervención humana, usando la puerta de riesgo para rechazar casos de baja confianza.
- Filtrado de contenido en árabe e inglés: clasificación binaria con umbral conformal ajustado al riesgo máximo permitido (SAC@5%).
- Enrutamiento de tickets en sistemas internos: asignación a colas según etiquetas booleanas con negación, sin egreso WAN gracias al empaquetado completo de artefactos.
- Detección de anomalías en datos de entrada: el umbral OOD pca_residual descarta entradas fuera de dominio antes de tomar decisiones.
- Despliegue en borde soberano: ejecución con llama-server-decisions en GPU discretas Vulkan o CUDA con un SLA de 8 GB de VRAM.
- Validación previa a modelos generativos: gating de confianza conformal para decidir si una petición debe pasar a un modelo mayor.
- Evaluación de riesgo en flujos con latencia crítica: 30-62 ms P50 en CUDA y ~42 ms en Vulkan1 sin generación de tokens.

## Benchmarks y rendimiento

| Checkpoint | AR-EN | AR | VRAM proceso (CUDA) |
|---|---|---|---|
| Q4_0 | 93,14% | 92,86% | 3.446 MiB |
| Q8_0 | 94,00% | 93,71% | 5.476 MiB |
| F16 | 94,00% | 93,71% | 9.602 MiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores corresponden a precisión de decisión reportada por el autor para el par de idiomas y el árabe.

## Requisitos de hardware
- VRAM estimada: 3.123 MiB de proceso (3.462 MiB de dispositivo) con Q4_0 en Vulkan1; 3.446-3.466 MiB de proceso (3.771-3.791 MiB de dispositivo) con Q4_0 en CUDA sm_120.
- Q8_0 requiere 5.476 MiB de proceso en CUDA; F16 requiere 9.602 MiB de proceso en CUDA.
- Cabe en GPU de consumo de 8 GB (<= 7.702 MiB de SLA) con Q4_0.
- En hosts híbridos Intel/NVIDIA con Vulkan, usar --device Vulkan1 para forzar la GPU discreta.
- En CUDA Ampere/Blackwell con problemas de captura de grafos, definir GGML_CUDA_DISABLE_GRAPHS=1.
- Despliegue con llama-server-decisions (compilaciones CPU, Vulkan o CUDA) y el CLI @j-tech-sa/decision-cli.
- Latencia: ~30-62 ms P50 en CUDA y ~42 ms en Vulkan1 en modo cot-mode off.
- El modo experimental Cot en inglés requiere --parallel 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| J-Decision-4B | no disponible (base 4B) | no disponible | Apache-2.0 | Clasificación calibrada EN/AR con artefactos conformales |
| google/gemma-4-E4B-it | no disponible | no disponible | Apache-2.0 | Modelo base generalista, sin artefactos de calibración |
| Otros clasificadores bilingües EN/AR | no disponible | no disponible | no disponible | No se han identificado comparables en la información disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: bajo en modo de clasificación con logits, pero el modo Cot experimental puede generar texto libre y requiere validación.
- El modo Cot solo está disponible en inglés y es experimental.
- Los umbrales conformales deben coincidir con la cuantización usada; mezclar checkpoint y artefactos invalida las garantías.
- El umbral por defecto de DecisionRiskGate (0,85) no aplica el SLA sellado SAC@5%; hay que pasar --min-allow-confidence 0,98 (0,90 en Q8_0/F16) para exigirlo.
- El recuento de parámetros publicado no está verificado; no debe usarse para estimar tamaño ni VRAM.
- Licencia Apache-2.0 permisiva, apta para uso comercial sin dependencias copyleft, según el autor.
- El tamaño del repositorio (29,0 GB) incluye todos los checkpoints y artefactos, no solo un único modelo.

## Enlaces
- Hugging Face: https://huggingface.co/J-Tech-sa/J-Decision-4B
- Organización: https://starify.thej.sa/
- GitHub: https://github.com/J-Tech-sa/J-Decision
- Discusiones: https://github.com/J-Tech-sa/J-Decision/discussions
- Release v1.1.0: https://github.com/J-Tech-sa/J-Decision/releases/tag/v1.1.0
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
