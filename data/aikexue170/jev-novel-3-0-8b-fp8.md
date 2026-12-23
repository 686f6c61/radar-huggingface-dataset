# aikexue170/jev-novel-3-0.8b-fp8

## Resumen

JEVnovel 3 · 0.8B (FP8) es un modelo de clasificación de texto en chino desarrollado por aikexue170, afinado a partir de Qwen/Qwen3.5-0.8B y diseñado específicamente para la revisión estilística de novelas web en chino ("去 AI 味", eliminación de marcas de estilo generado por IA). El modelo no genera texto de forma autorregresiva: realiza una única pasada hacia delante y produce, mediante dos cabezas lineales, una curva de "aspecto" por fragmento de frase y una puntuación de densidad informativa, combinando ambas señales para recomendar una acción de edición concreta (eliminar, reescribir o mantener).

La relevancia del modelo radica en su enfoque de destilación: la curva de aspecto se destila a partir de un modelo profesor de 27B de la misma familia, y la densidad informativa se anota con un modelo juez. Con 0,75B parámetros y cuantización FP8 W8A8 en un único archivo de aproximadamente 1,0 GB, está pensado como puntuador por frase en producción dentro de la serie de modelos de reescritura `rewrite4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone `qwen3_5_text`, hidden 1024, 24 capas) con dos cabezas lineales de clasificación |
| Parametros totales | 752.393.024 (0,75B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (incluyendo prompt fijo) |
| Tipos de cuantizacion | FP8 W8A8 (e4m3, pesos y activaciones cuantizados) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 W8A8, archivo único de ~1,0 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone `qwen3_5_text` de Qwen3.5-0.8B (hidden 1024, 24 capas) y añade dos cabezas `Linear(1024 -> 1)`: una cabeza de curva de aspecto que lee el token final de cada fragmento y una cabeza de densidad informativa que lee la media del fragmento. La inferencia es de una sola pasada, no autorregresiva, y requiere un script propio (`infer.py`) porque la arquitectura de doble cabeza no es compatible con `AutoModel`.

El entrenamiento combina destilación y anotación por modelo juez: la curva de aspecto del estudiante se destila a partir del modelo profesor de 27B de la misma serie (puntuando prefijo a prefijo), y la densidad informativa se anota mediante un modelo juez. La cuantización a FP8 W8A8 se realizó con ModelOpt. Los umbrales de decisión se congelaron en el conjunto de validación: sentencia completa ≥ 0,080; fragmento "malo" si Δλ ≥ 0,08 y λ ≥ 0,15, o si λ ≥ 0,9; frontera eliminar/reescribir en densidad 0,5.

## Capacidades

- Clasificación por frase de calidad estilística en chino con salida probabilística (`p_bad` y etiqueta `bad`).
- Localización por fragmentos a nivel de coma: curva de aspecto (`w`, `lam`, `delta_lam`) que identifica desde qué fragmento empeora la frase.
- Evaluación de densidad informativa por fragmento (`density`) para distinguir relleno de contenido sustantivo.
- Recomendación directa de acción de edición por fragmento: eliminar, reescribir o dejar vacío.
- Procesamiento por lotes mediante entrada JSONL y salida JSONL.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Puntuación por frase en pipelines de reescritura: integrado como puntuador por defecto de la serie `rewrite4`, el modelo evalúa cada frase candidata y devuelve una probabilidad de necesidad de cambio que filtra qué frases pasan a reescritura.
- Detección de relleno en novelas web: la cabeza de densidad permite marcar fragmentos con baja carga argumental (descripciones redundantes, muletillas) y sugerir su eliminación automática.
- Localización fina de defectos estilísticos: la curva de aspecto por fragmento señala el punto exacto de la frase donde empieza el problema, lo que permite reescribir solo ese fragmento en lugar de la frase completa.
- Control de calidad editorial por lotes: con 512 tokens de entrada y una sola pasada, puede puntuar miles de frases en JSONL para priorizar las que requieren revisión humana.
- A/B testing de estilos de escritura: comparar la distribución de `p_bad` entre versiones de un capítulo para medir si una reescritura reduce la percepción de texto generado por IA.
- Filtrado previo en entrenamiento de modelos de escritura: usar las etiquetas del modelo para depurar corpus de novelas y eliminar frases con alta probabilidad de estilo artificial.

## Benchmarks y rendimiento

| Modelo | Macro-F1 principal | Recuperación bad | Precisión bad | Falsos positivos en frases normales | Macro-F1 completo |
|---|---|---|---|---|---|
| `jev-novel-2-0.8b-bf16` (generación 2) | 0,7426 | 0,6790 | 0,7830 | 0,1910 | 0,6057 |
| `jev-novel-2.5-0.8b-bf16` (generación 2.5) | 0,730 | 0,734 | 0,732 | 0,273 | 0,607 |
| `jev-novel-3-0.8b-fp8` (este modelo) | 0,776 | 0,664 | 0,865 | 0,105 | 0,576 |

Comparación con la versión BF16 del mismo modelo bajo el mismo umbral congelado (0,080) sobre 4.254 ejemplos: Macro-F1 0,580 → 0,576, desviación media por frase 0,006 y solo 6 de 538 frases cambian de etiqueta en el conjunto principal.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB de pesos más overhead de activaciones; cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier NVIDIA con soporte BF16 (los pesos se cargan en FP8 W8A8, pero el entorno de ejecución requiere BF16).
- Cabe en GPU de consumo: sí, en cualquier tarjeta NVIDIA moderna (RTX 3060 o superior).
- Opciones de despliegue: script `infer.py` propio con PyTorch 2.13.0 y CUDA 13.0; no es compatible con `AutoModel`, vLLM, llama.cpp, Ollama ni TGI por su arquitectura de doble cabeza personalizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jev-novel-3-0.8b-fp8` (este modelo) | 0,75B | 512 tokens | 0,776 | Apache-2.0 | Hugging Face |
| `jev-novel-2-0.8b-bf16` | 0,8B | no disponible | 0,7426 | no disponible | Hugging Face |
| `jev-novel-2.5-0.8b-bf16` | 0,8B | no disponible | 0,730 | no disponible | Hugging Face |
| `jev-novel-3-0.8b-bf16` | 0,75B | 512 tokens | no disponible (equivalente al FP8) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en chino; no está entrenado ni evaluado para otros idiomas.
- La ventana de contexto está limitada a 512 tokens incluyendo el prompt fijo, lo que restringe el análisis a frases o fragmentos cortos, no a documentos completos.
- No es un modelo generativo: no puede reescribir texto, solo clasificarlo y recomendar acciones.
- La precisión de `bad` (0,865) es alta, pero la recuperación (0,664) implica que aproximadamente un tercio de las frases problemáticas no se detectan.
- No es compatible con `AutoModel` ni con servidores de inferencia estándar; requiere el script `infer.py` del repositorio.
- Los umbrales de decisión están congelados para el dominio de novelas web en chino; su transferencia a otros géneros o estilos no está validada.
- Riesgo de sesgo hacia el estilo de las novelas web utilizadas en el entrenamiento y de los modelos profesor y juez empleados en la destilación.
- Licencia Apache-2.0 con cláusulas heredadas del modelo base; revisar `LICENSE` y `NOTICE` antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aikexue170/jev-novel-3-0.8b-fp8
- Informe técnico: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8/blob/main/JEVnovel3%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.md
- Versión BF16: https://huggingface.co/beileng/jev-novel-3-0.8b-bf16
- Colección JEVnovel 3: https://huggingface.co/collections/beileng/jevnovel-3-6acb1ba8e431a8f2d595b4a3
- Modelo profesor 27B: https://huggingface.co/beileng/jev-novel-3-27b-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
