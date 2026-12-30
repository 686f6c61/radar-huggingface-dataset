# fengpeisheng1/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-REAP-48exp-Q5_K_M

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-REAP-48exp-Q5_K_M es una cuantización GGUF en formato Q5_K_M de un derivado podado de un modelo MoE de la familia Qwen4. El modelo base, publicado como `dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF`, se ha reducido mediante un proceso de pruning de expertos (REAP) que recorta de 256 a 48 expertos por capa MoE en tres etapas (256 -> 128 -> 96 -> 48), empleando puntuación por norma L2 del router. El resultado conserva 29.328.569.472 parámetros en pesos y ocupa 28,6 GB en el repositorio.

El autor del repositorio, `fengpeisheng1`, publica el fichero como material de solo subida y advierte explícitamente de que no ha ejecutado ninguna prueba de humo ni evaluación sobre él. El aviso de contenido NSFW ("not-for-all-audiences") indica que el modelo ajustado está orientado a conversación con contenido para adultos. La quantización Q5_K_M se mantiene del fichero original (no hay re-cuantización) y se incluye el tensor PLE IQ4_NL dentro del GGUF (21.760.487.424 bytes).

Se trata de un modelo de reciente creación (30 de diciembre de 2026) sin descargas ni "me gusta" al momento de la ficha, lo que lo convierte en una opción experimental para investigación, no para producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basado en Qwen4-35B-A3B, podado con REAP) |
| Parametros totales | 29.328.569.472 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF); incluye tensor PLE en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (28.592.061.408 bytes) |
| Expertos por capa MoE | 48 (podados desde 256) |
| Vision tower | Excluida |
| MTP (blk.40) | Excluido |
| Etiqueta de contenido | not-for-all-audiences (NSFW) |
| Estado de validación | Untested - upload only (sin smoke test ni evaluación) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con un total de 256 expertos por capa originalmente. Sobre ese base se aplica una poda de expertos mediante REAP en tres fases progresivas: 256 -> 128 -> 96 -> 48 expertos por capa MoE, seleccionando qué expertos eliminar mediante puntuación basada en la norma L2 del router. Cada fase se validó con el parámetro `--verify`. El resultado mantiene 48 expertos por capa MoE en el modelo final GGUF.

El repositorio original corresponde a un ajuste fino NSFW de un modelo Qwen4-35B-A3B cuantizado a Q5_K_M con un fichero de importance matrix (imatrix). El GGUF publicado aquí conserva la cuantización Q5_K_M sin re-cuantificar e incluye el tensor PLE en formato IQ4_NL. Se excluyen la torre de visión y el módulo MTP identificado como blk.40. No se dispone de información sobre composición del dataset, número de tokens de entrenamiento, uso de RLHF/DPO ni detalles del ajuste NSFW.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline declarado: conversational).
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- Capacidad de razonamiento y respuesta en modo chat; no se documenta un modo "thinking" con etiquetas think.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en la ficha del Hub).
- Capacidades de visión: excluidas (visión tower eliminada del fichero).
- Multi-step reasoning y agentes: no documentados.
- Tool calling / function calling: no documentado en la model card.

## Casos de uso

- Experimentación con poda de expertos MoE: el modelo sirve como caso práctico para validar técnicas REAP (poda 256 -> 48) sobre modelos Qwen4-35B-A3B y comparar la degradación de calidad frente al modelo completo.
- Investigación de cuantizaciones GGUF con tensores PLE en IQ4_NL: el GGUF incluye un tensor PLE de 21,7 GB en IQ4_NL, útil para estudiar el impacto de esa combinación de cuantizaciones en el tamaño final y la calidad.
- Evaluación local en entornos con llama.cpp u Ollama: al ser un GGUF único de 28,6 GB, puede cargarse en estaciones de trabajo con suficiente memoria para medir latencia y throughput antes de decidir si merece la pena integrarlo.
- Conversación con contenido para adultos (NSFW): el ajuste está orientado a ese dominio; debe usarse únicamente con usuarios adultos y en entornos controlados.
- Benchmark interno de modelos podados: el tamaño de 29,3 B parámetros en pesos y 28,6 GB de fichero permite incluirlo en comparativas de modelos MoE podados sin depender de APIs externas.
- Base para futuras re-cuantizaciones: al conservar la estructura GGUF y el tensor PLE, puede re-cuantizarse a Q4_K_M u otras variantes para reducir la huella de memoria antes de desplegarlo en entornos con GPU limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ha ejecutado ningún smoke test ni evaluación sobre este fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~29-32 GB para cargar el GGUF Q5_K_M completo (28,6 GB de fichero más overhead de contexto y KV cache). Con contexto largo, la VRAM necesaria sube proporcionalmente.
- GPU recomendadas: una A100 40 GB o H100 80 GB permiten cargar el modelo completo con margen; una RTX 4090 (24 GB) no puede cargar el fichero Q5_K_M completo en VRAM, pero puede usarse en modo offload o con una re-cuantización a Q4_K_M de menor tamaño.
- Cabe en consumer GPU: no en Q5_K_M completo en una sola GPU de 24 GB; sí en configuraciones con dos RTX 4090 (48 GB) o en una RTX 5090 (32 GB) si se reduce el contexto.
- Opciones de despliegue: llama.cpp y Ollama son las rutas naturales por ser GGUF; también puede servirse con servidores compatibles con endpoints (tag `endpoints_compatible`). vLLM y TGI no se mencionan como soportados para este fichero.
- Latencia y throughput: no disponibles (no se han ejecutado pruebas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-REAP-48exp-Q5_K_M (este) | 29.328.569.472 | no disponible | Q5_K_M | no disponible | Solo subida, sin evaluar |
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q5_K_M-imatrix (base) | no disponible | no disponible | Q5_K_M + imatrix | no disponible | Referencia usada para la poda |
| Qwen4-35B-A3B (familia) | ~35 B (A3B) | no disponible | múltiples | no disponible en la ficha | Modelo base de la familia |

No se dispone de datos comparativos de rendimiento para los tres modelos; la comparativa se limita a parámetros, formato y estado de validación.

## Limitaciones y advertencias

- El fichero está declarado como "Untested - upload only": el autor no ejecutó ningún smoke test ni evaluación, por lo que no hay garantía de que el modelo genere texto coherente tras la poda.
- Al tratarse de un modelo NSFW ("not-for-all-audiences"), no es apto para uso con menores ni en productos de consumo general sin filtrado adicional.
- La poda agresiva (256 -> 48 expertos por capa, reducción de ~81 %) puede degradar significativamente la calidad respecto al modelo original; no hay datos para cuantificar la pérdida.
- La torre de visión y el módulo MTP (blk.40) están excluidos: no hay capacidades multimodales ni decodificación especulativa con MTP.
- Sin licencia declarada en la ficha del Hub: no se puede asumir permiso para uso comercial; es necesario consultar con el autor o el repositorio base antes de producciones.
- Sin idiomas declarados: no se puede garantizar el rendimiento multilingüe más allá del dominio de conversación observado en pruebas manuales.
- Riesgo de alucinación estándar en modelos conversacionales, acrecentado por la poda de expertos y por la falta de validación.
- No se dispone de información sobre sesgos, contexto máximo efectivo ni datos de entrenamiento.

## Enlaces

- Fichero en Hugging Face: https://huggingface.co/fengpeisheng1/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-REAP-48exp-Q5_K_M
- Repositorio base referenciado en la model card: `dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF` (no se proporciona URL directa en la información disponible)
