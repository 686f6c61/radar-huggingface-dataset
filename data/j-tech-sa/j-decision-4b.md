# J-Tech-sa/J-Decision-4B

## Resumen

J-Decision-4B es un modelo de decisión binaria bilingüe (inglés y árabe) desarrollado por J-Tech (Arabia Saudí) mediante un ajuste fino LoRA de 42 capas sobre `google/gemma-4-E4B-it`. Su propósito no es la generación de texto abierta, sino la clasificación de decisiones en una sola pasada de logits, con calibración de temperatura, predicción conformal y detección de valores atípicos (OOD) mediante `pca_residual`. Está orientado a despliegues soberanos en el borde ("edge") con cero tráfico WAN.

El modelo se distribuye en tres cuantizaciones GGUF (Q4_0, Q8_0 y F16) junto con artefactos JSON de calibración emparejados por cuantización, lo que permite mantener la coherencia numérica entre los umbrales conformales y el checkpoint utilizado. En modo decisión (`--cot-mode off`, valor por defecto) no emite tokens de salida y alcanza latencias P50 de entre 30 y 62 ms en CUDA y unos 42 ms en Vulkan1.

Su relevancia actual radica en que combina un footprint de VRAM de aproximadamente 3.123 MiB en proceso (Q4_0, Vulkan1) con garantías estadísticas de riesgo (conjuntos LAC a alpha = 0,10 y umbrales SAC@5%), lo que lo hace adecuado para entornos de borde con SLA de 8 GB donde la incertidumbre calibrada es un requisito operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `google/gemma-4-E4B-it`) con ajuste fino LoRA de 42/42 capas |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no inferir tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de lanzamiento usa `-c 4096`) |
| Tipos de cuantizacion | Q4_0, Q8_0, F16 (GGUF); LoRA F16/BF16 en safetensors |
| Idiomas soportados | Inglés (en) y árabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (merged), safetensors (PEFT LoRA), JSON (artefactos de calibración) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se ajusta mediante LoRA completo sobre las 42 capas del transformer base. La adaptación se orienta a una tarea de decisión binaria con etiquetas booleanas que admiten negación y matiz (`"type": "noul"` en los esquemas JSON, con `"type": "boolean"` como alias aceptado). El pipeline de entrenamiento no se detalla en la información disponible (número de tokens, composición del dataset o uso de RLHF/DPO no están especificados).

La innovación técnica principal reside en el ecosistema de incertidumbre que acompaña al checkpoint: calibración de temperatura por cuantización, cuantiles conformales (conjuntos LAC a alpha = 0,10) y un índice OOD basado en `pca_residual` de 64 dimensiones con umbrales tau específicos por idioma (por ejemplo, tau = 8,316 global, 7,744 EN y 7,815 AR para Q4_0). Además, se incluye un modo CoT experimental solo en inglés (`cotMaxTokens=1024`, `singletonThreshold = null`) para razonamiento de tipo System-2, que debe desplegarse con `--parallel 1`.

## Capacidades

- Clasificación de decisiones binarias en una sola pasada de logits, sin generación de tokens en modo por defecto (`--cot-mode off`).
- Cuantificación de incertidumbre mediante predicción conformal y umbrales de confianza calibrados por cuantización.
- Detección de entradas fuera de distribución (OOD) mediante `pca_residual` de 64 dimensiones con umbrales diferenciados por idioma.
- Modo de razonamiento en cadena de pensamiento (CoT) experimental, solo en inglés, con un máximo de 1024 tokens.
- Soporte bilingüe inglés-árabe con métricas de precisión reportadas por idioma (93,14% AR-EN y 92,86% AR en Q4_0; 94,00% AR-EN y 93,71% AR en Q8_0 y F16).
- Integración con `llama.cpp` y servidor HTTP compatible con endpoints (`llama-server-decisions`), con backends CPU, Vulkan y CUDA.
- No se documenta soporte de tool calling, function calling ni capacidades de visión o audio en la información disponible.

## Casos de uso

- Enrutamiento de decisiones en el borde sin conectividad: el modelo clasifica solicitudes binarias localmente con 3.123 MiB de VRAM en proceso (Q4_0, Vulkan1), lo que permite operar dentro de un SLA de 8 GB sin tráfico WAN y con latencias P50 de 42 ms.
- Filtrado con garantías de riesgo en producción: usando los artefactos conformales emparejados y `--min-allow-confidence 0.98` (o 0.90 en Q8_0/F16), se pueden imponer cotas de error SAC@5% (maxError = 0,05) sobre las decisiones aceptadas.
- Moderación o aprobación bilingüe inglés-árabe: el modelo reporta precisión del 93,71% en árabe con Q8_0, lo que lo hace adecuado para clasificar contenido o solicitudes en ambos idiomas con umbrales calibrados por idioma.
- Detección de entradas anómalas antes de inferencia: el índice OOD `pca_residual` con tau = 8,316 (global) permite rechazar entradas fuera de distribución antes de emitir una decisión, evitando respuestas poco fiables.
- Sistemas de decisión con abstención: el `DecisionRiskGate` con `minAllowConfidence = 0,85` por defecto permite que el sistema derive a revisión humana las decisiones de baja confianza en lugar de forzar una respuesta.
- Despliegue en estaciones de trabajo híbridas Intel/NVIDIA: con `--device Vulkan1` y `-ngl 99`, el modelo se ejecuta en VRAM discreta en lugar de memoria compartida integrada, útil en entornos de desarrollo y pruebas locales.
- Análisis de razonamiento en inglés (experimental): el modo CoT con `cotMaxTokens=1024` permite obtener trazas de razonamiento para auditoría en inglés, desplegado con `--parallel 1` para evitar contención.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son las métricas de precisión por cuantización reportadas en la model card:

| Cuantizacion | Precision AR-EN | Precision AR | VRAM proceso (Vulkan1) | VRAM proceso (CUDA sm_120) |
|---|---|---|---|---|
| Q4_0 | 93,14% | 92,86% | 3.123 MiB | 3.446–3.466 MiB |
| Q8_0 | 94,00% | 93,71% | No disponible | 5.476 MiB |
| F16 | 94,00% | 93,71% | No disponible | 9.602 MiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 3.123 MiB en proceso (3.462 MiB en dispositivo) para Q4_0 en Vulkan1; 3.446–3.466 MiB en proceso (3.771–3.791 MiB en dispositivo) para Q4_0 en CUDA sm_120; 5.476 MiB en proceso para Q8_0 en CUDA; 9.602 MiB en proceso para F16 en CUDA.
- GPU recomendadas: el modelo está diseñado para caber en un SLA de borde de 8 GB (<= 7.702 MiB); se mencionan explícitamente CUDA `sm_120` (Blackwell) y Vulkan1 en estaciones híbridas Intel/NVIDIA. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en el rango de 8 GB para Q4_0; Q8_0 y F16 requieren más VRAM (5,5 GB y 9,6 GB en proceso, respectivamente).
- Opciones de despliegue: `llama.cpp` mediante el binario `llama-server-decisions` (backends CPU, Vulkan y CUDA) y el servidor `@j-tech-sa/decision-cli serve` con `--backend llama`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: P50 de aproximadamente 30–62 ms en CUDA y unos 42 ms en Vulkan1 en modo decisión (`--cot-mode off`, 0 tokens de salida). El modo CoT experimental debe ejecutarse con `--parallel 1`.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos de la misma categoría en la información proporcionada. El modelo base `google/gemma-4-E4B-it` es la referencia natural, pero no se han publicado métricas comparativas directas en la documentación disponible.

| Modelo | Parametros | Contexto | Precision AR-EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J-Decision-4B (Q4_0) | No disponible | No disponible | 93,14% | Apache-2.0 | Hugging Face, GGUF + artefactos |
| google/gemma-4-E4B-it | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Alternativas de decision bilingue | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir del nombre "4B".
- El modelo está especializado en clasificación binaria de decisiones; no es un modelo de generación de texto abierta y su uso fuera de esa tarea no está documentado.
- El modo CoT es experimental, solo en inglés y requiere `--parallel 1`; no debe considerarse una capacidad estable de producción.
- Los artefactos de calibración, conformales y OOD deben emparejarse exactamente con la cuantización del checkpoint; una combinación incorrecta invalida las garantías numéricas.
- Los umbrales por defecto (`minAllowConfidence = 0,85`) no aplican las cotas SAC@5%; para imponerlas es necesario ajustar `--min-allow-confidence` a 0,98 (0,90 en Q8_0/F16).
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas de contexto o idioma más allá de la cobertura inglés-árabe.
- La licencia Apache-2.0 permite uso comercial, pero la procedencia de dependencias debe verificarse según la propia model card (se declara "zero copyleft dependencies").
- En hosts híbridos Intel/NVIDIA es necesario pasar `--device Vulkan1` para evitar ejecutar en memoria compartida integrada; en CUDA con problemas de captura de grafos, usar `GGML_CUDA_DISABLE_GRAPHS=1`.

## Enlaces

- Hugging Face: https://huggingface.co/J-Tech-sa/J-Decision-4B
- Organización J-Tech: https://starify.thej.sa/
- GitHub: https://github.com/J-Tech-sa/J-Decision
- Discusiones: https://github.com/J-Tech-sa/J-Decision/discussions
- Release v1.1.0 (binarios `llama-server-decisions`): https://github.com/J-Tech-sa/J-Decision/releases/tag/v1.1.0
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
