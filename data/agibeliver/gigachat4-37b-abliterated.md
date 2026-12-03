# agibeliver/GigaChat4-37B-Abliterated

## Resumen

GigaChat4-37B-Abliterated es una versión modificada del checkpoint ai-sage/GigaChat4-37B-A4B-bf16, publicado por el usuario agibeliver en Hugging Face. Se trata de un modelo de generación de texto conversacional con arquitectura de mezcla de expertos (MoE, por el sufijo A4B del modelo base) que activa aproximadamente 4 mil millones de parámetros sobre un total de 37 mil millones. El autor lo distribuye bajo licencia MIT, tanto en pesos BF16 completos para Transformers como en una revisión MLX cuantizada a 4 bits para Apple Silicon.

El modelo base procede de ai-sage (Sber) y está orientado a ruso e inglés. La modificación "abliterated" es una técnica de edición de pesos que elimina direcciones de activación asociadas a rechazos, de modo que el modelo deja de declinar peticiones que el original rechazaría. El autor menciona también el nombre interno "Trial9 v2" para esta variante.

La relevancia práctica de esta ficha es limitada: el repositorio tiene cero descargas en el momento de la consulta, no publica benchmarks, no documenta el proceso de abliteración ni los datos de entrenamiento, y requiere código de modelado personalizado con `trust_remote_code=True`. Es un artefacto de experimentación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida del sufijo A4B del modelo base; detalles no disponibles |
| Parametros totales | 37B (según nombre del modelo) |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (revisión `main`), MLX affine 4-bit (revisión `mlx-4bit`), NF4 en el export de origen |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (15 shards BF16, 33 shards MLX 4-bit) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de heredarla del modelo base ai-sage/GigaChat4-37B-A4B-bf16. El sufijo A4B indica un diseño de mezcla de expertos con aproximadamente 4 mil millones de parámetros activos por token sobre un total de 37 mil millones, patrón habitual en modelos eficientes de gran tamaño. No se especifican número de capas, dimensión oculta, número de expertos, tipo de atención ni vocabulario.

Tampoco hay información sobre el entrenamiento: ni tokens utilizados, ni composición del dataset, ni si hubo RLHF, DPO o fases de alineamiento. La modificación respecto al base es una abliteración, es decir, la sustracción de una dirección de activación que provoca el rechazo de peticiones; el autor no documenta la metodología, las capas intervenidas ni el impacto en capacidades. El repositorio incluye código de modelado personalizado (`gigachat4.py`) que debe copiarse manualmente al directorio de `mlx_lm.models` para la revisión MLX.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Plantilla de chat con soporte de un parámetro `reasoning` que activa o desactiva un modo de razonamiento explícito en la generación.
- Razonamiento aritmético básico (el ejemplo de la model card es `17 × 24`).
- Al estar abliterado, acepta peticiones que el modelo base rechazaría; esto no implica capacidades adicionales, solo menor tasa de rechazo.
- No hay evidencia documentada de tool calling, function calling, capacidades de agente, visión, audio ni otras modalidades.
- No se documenta soporte multilingüe más allá de ruso e inglés.

## Casos de uso

- Experimentación con técnicas de abliteración: el repositorio sirve para comparar el comportamiento del modelo base frente a la variante modificada en tareas de rechazo y seguridad, útil en investigación de alineamiento.
- Evaluación de modelos MoE en ruso: permite probar generación conversacional en ruso con una arquitectura de expertos de 37B y ~4B activos, aunque sin datos de calidad publicados.
- Pruebas de despliegue en Apple Silicon: la revisión MLX 4-bit (21,64 GB) permite ejecutar el modelo en Macs con memoria unificada suficiente mediante `mlx-lm` o LM Studio.
- Generación de texto creativo sin restricciones de contenido: escenario para el que la abliteración está pensada, con las advertencias legales y éticas correspondientes.
- Prototipado de asistentes conversacionales en ruso: usando la plantilla de chat con `reasoning=False` para respuestas directas.
- Investigación sobre edición de pesos: análisis de cómo la sustracción de direcciones de activación afecta a la coherencia, la factualidad y la tasa de rechazo en un MoE de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta MMLU, HumanEval, GSM8K ni ninguna otra métrica, ni para la versión BF16 ni para la MLX 4-bit.

## Requisitos de hardware

- Revisión BF16 (`main`): ~75 GB de pesos según la model card (el repositorio ocupa 71,6 GB); se necesitan aproximadamente 70 GiB de almacenamiento y VRAM adicional para caché de contexto e inferencia. En la práctica requiere GPUs de 80 GB (A100 80GB, H100) o configuración multi-GPU con `device_map="auto"`.
- Revisión MLX 4-bit: 21,64 GB de pesos, pensada para Apple Silicon con memoria unificada de al menos 24-32 GB (Mac Studio, MacBook Pro con M-series Pro/Max).
- No cabe en GPUs de consumo de 24 GB en BF16; la versión 4-bit MLX no es compatible con CUDA.
- Despliegue: Transformers 5.24.1 con PyTorch CUDA para BF16; `mlx-lm` 0.32.2 y MLX 0.32.5 para Apple Silicon; LM Studio con runtime MLX 1.15.2 (requiere instalar `gigachat4.py` en el runtime y fijar Max Concurrent Predictions a 1).
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, y el código de modelado personalizado complica su integración en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4-37B-Abliterated | 37B | ~4B (inferido) | no disponible | MIT | Hugging Face, 0 descargas |
| ai-sage/GigaChat4-37B-A4B-bf16 (base) | 37B | ~4B (inferido) | no disponible | no disponible en la información | Hugging Face |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo base: puede generar contenido dañino, ilegal o sexual sin filtros, lo que traslada toda la responsabilidad de moderación al integrador.
- No hay benchmarks ni evaluación de calidad; se desconoce si la edición de pesos ha degradado la coherencia, la factualidad o el rendimiento en ruso e inglés.
- Riesgo de alucinación no evaluado; sin datos de entrenamiento ni de alineamiento publicados.
- Solo se declaran ruso e inglés; el rendimiento en castellano no está documentado.
- Requiere `trust_remote_code=True` con código de modelado personalizado, lo que implica ejecutar código no auditado en el entorno de inferencia.
- La licencia MIT del repositorio no aclara la situación de los pesos base de ai-sage; conviene verificar los términos del modelo original antes de un uso comercial.
- Repositorio con cero descargas y sin mantenimiento comunitario aparente; no hay garantías de soporte ni de corrección de errores.
- La revisión MLX 4-bit requiere copiar manualmente `gigachat4.py` al paquete `mlx_lm.models` y limitar las predicciones concurrentes a 1 en LM Studio, lo que restringe el throughput.

## Enlaces

- Repositorio principal: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated
- Revisión MLX 4-bit: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated-MLX-4bit
- Pesos MLX 4-bit: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated/tree/mlx-4bit
- Pesos BF16: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated/tree/main
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16
- Guía de LM Studio: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated-MLX-4bit#lm-studio
