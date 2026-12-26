# mseo3/klear8b-tplan-v4-sft2-lr2e6-e4

## Resumen

`klear8b-tplan-v4-sft2-lr2e6-e4` es un ajuste fino supervisado (SFT) en precisión bf16 de un modelo base de la familia Qwen3, publicado por el usuario `mseo3` en Hugging Face. El entrenamiento parte de `mseo3/klear8b-planswap-rl-v12-s40` y se realiza sobre soluciones generadas por un profesor en el denominado formato de análisis "v4" (brewster, 2026-12-26), con pérdida aplicada a la solución completa: el bloque de razonamiento con sus partes de análisis y líneas de plan, la respuesta final y el token de fin. El repositorio tiene 8.190.735.360 parámetros según los metadatos del Hub y se distribuye en safetensors.

El objetivo del experimento es estudiar la compilación de planes de resolución: en cada punto de plan, el harness escribe los abridores, el estudiante (v12 s40) escribe la parte de estado (hasta 500 tokens), Qwen3.8-27B escribe las opciones y la línea de plan, y el estudiante completa el paso. Los datos provienen del agregado v4 (dataset `mseo3/klear-hard-dapo-screen`, carpeta `v4_final_1226`) con problemas difíciles de DAPO-Math y DeepMath (dificultad >= 7): 3.139 problemas, 2.972 filas de entrenamiento, 167 apartadas y 32.517.577 tokens entrenados.

El modelo corresponde al paso global 492 (final de la época 4) sobre un total de 615 pasos, con una pérdida en el conjunto apartado de 0.1950. Es relevante por ser un ejemplo documentado de destilación de planes desde un profesor mediante un estudiante intermedio y por incluir evaluaciones empíricas del efecto del SFT sobre el formato de análisis en tareas de matemáticas de competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (etiqueta `qwen3` en el Hub); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 (según metadatos del Hub) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos subidos están en bf16; el modelo base Qwen3 y la arquitectura permiten cuantización a GGUF/INT8/INT4 mediante herramientas estándar, pero el autor no documenta cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un modelo Qwen3 de 8.190 millones de parámetros (la etiqueta `qwen3` en el Hub y el tamaño coinciden con el estándar Qwen3-8B), pero la model card no describe en detalle la arquitectura interna ni innovaciones concretas del bloque. El tokenizador y el chat template se heredan sin cambios del modelo de partida `mseo3/klear8b-planswap-rl-v12-s40`.

El entrenamiento es un SFT sobre el formato de análisis "v4". Los datos son 3.139 problemas matemáticos difíciles de DAPO-Math y DeepMath (dificultad >= 7), con una única solución correcta por problema: 2.972 filas de entrenamiento, 167 apartadas y 32.517.577 tokens entrenados. En cada punto de plan se insertan abridores escritos por el harness, la parte de estado generada por el estudiante (máximo 500 tokens), las opciones y la línea de plan generadas por Qwen3.8-27B, y el paso generado por el estudiante. Se excluyen de la pérdida las 7.607 líneas de plan que solo piden al estudiante terminar y 290 partes de opciones marcadas por dos comprobaciones de datos. Hiperparámetros: lr 2e-6 con 10 pasos de warm-up y decaimiento coseno hasta 0.5x, AdamW, weight decay 0.01, clipping 1, batch de 24 filas, 5 épocas (615 pasos en total). El modelo publicado es el paso global 492 (final de la época 4), con pérdida en apartado de 0.1950.

## Capacidades

- Generación de texto y resolución de problemas matemáticos de alta dificultad (DAPO-Math y DeepMath, dificultad >= 7).
- Razonamiento por bloques con líneas de plan y partes de análisis en formato "v4", con estado del problema limitado a 500 tokens en cada punto de plan.
- Continuación de soluciones parciales: dado un prefijo de análisis, los abridores y una línea de plan, el modelo completa el paso de la solución.
- Razonamiento multi-paso con estado explícito, pensado para el harness de evaluación del autor.
- Tool calling / function calling: no disponible en la documentación; no debe asumirse como capacidad garantizada.
- Modo de visión, audio o thinking explícito: no disponible en la documentación.
- Idiomas: no disponible; no se documenta cobertura multilingüe ni en el modelo card ni en el entrada del Hub.

## Casos de uso

- Evaluación de métodos de destilación de planes: el modelo sirve como estudiante SFT en el experimento del autor para medir si aprender el formato de análisis "v4" mejora sobre el estudiante base v12 s40 en la evaluación libre (90 problemas x 8 muestras, T 0.6) y en la evaluación en marco con abridores impuestos por el harness.
- Investigación en razonamiento matemático de competición: es adecuado para estudios controlados con problemas de dificultad >= 7 donde se necesitan soluciones en formato de plan estructurado y métricas de exactitud por época.
- Generación de datos sintéticos de matemáticas: el modelo puede producir soluciones completas en formato v4 (análisis + plan + paso + respuesta) a partir de problemas duros, aprovechables como corpus de entrenamiento o para filtrar soluciones con respuesta final correcta.
- Entrenamiento con currículo y comparación entre épocas: existen checkpoints separados de las épocas 1, 3, 4 y 5 en el mismo espacio de nombres, lo que permite estudiar el sobreajuste en el formato de análisis a lo largo del entrenamiento.
- Reproducción de harness de evaluación: permite replicar la evaluación libre y la evaluación en marco del autor para verificar resultados antes de usar el modelo en un pipeline más amplio.
- Análisis de fallos en pasos intermedios: al conservar la separación entre estado (estudiante), opciones y plan (profesor) y paso (estudiante), el modelo facilita auditar dónde se rompe el razonamiento en problemas de competición.

## Benchmarks y rendimiento

| Evaluacion | Epoch 1 | Epoch 2 | Epoch 3 | Epoch 4 (modelo publicado) | Epoch 5 | Modelo de partida (v12 s40) |
|---|---|---|---|---|---|---|
| Evaluación libre (90 problemas x 8, T 0.6) | 0.6472 | 0.6500 | 0.6250 | 0.6417 | 0.6125 | 0.6208 |
| Evaluación en marco (harness escribe abridores) | no disponible | no disponible | no disponible | 0.546 | no disponible | 0.619 |

Notas del autor: las diferencias en evaluación libre están dentro del ruido del test; la comparación pareada entre época 1 y el modelo de partida da +0.026 con intervalo del 95 % de -0.006 a +0.056. En evaluación en marco, la época 4 obtuvo 0.546 frente a 0.619 del modelo de partida. La pérdida en el conjunto apartado (167 problemas) es 0.1950 en este checkpoint.

## Requisitos de hardware

- VRAM estimada: con 8.190.735.360 parámetros en bf16, aproximadamente 16,4 GB solo de pesos, más estado KV y activaciones; para inferencia práctica se recomienda al menos 24 GB de VRAM en bf16.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), L40S (48 GB) o RTX 4090 (24 GB) en bf16. Con cuantización a 8 bits o 4 bits (no documentada por el autor) cabría en GPU de consumo de 16-24 GB.
- GPU de consumo: cabe en RTX 4090 de 24 GB en bf16 con contexto moderado; no es seguro que quepa en tarjetas de 16 GB sin cuantizar.
- Opciones de despliegue: al estar en safetensors y heredar tokenizador y chat template de Qwen3, es desplegable con vLLM, TGI, SGLang o transformers; llama.cpp y Ollama requerirían conversión a GGUF por parte del usuario, no documentada. No hay configuración de despliegue documentada en el model card.
- Latencia y throughput: no disponibles; el autor no publica medidas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en la evaluación del autor |
|---|---|---|---|---|
| `mseo3/klear8b-tplan-v4-sft2-lr2e6-e4` (este modelo) | 8,19 mil M | No disponible | No disponible | Libre 0.6417; marco 0.546 |
| `mseo3/klear8b-planswap-rl-v12-s40` (modelo de partida) | ~8 mil M (no confirmado) | No disponible | No disponible | Libre 0.6208; marco 0.619 |
| Qwen3.8-27B (profesor en el harness) | 27 mil M (según el model card, no confirmado) | No disponible | No disponible | No evaluado como estudiante |
| Qwen3-8B (familia base) | 8 mil M | No disponible en la documentación | No disponible aquí | No comparable directamente (formato distinto) |

La comparación solo es fiable en la evaluación del propio autor: el modelo publicado supera al modelo de partida en evaluación libre (0.6417 frente a 0.6208, dentro del ruido) pero queda muy por debajo en la evaluación en marco (0.546 frente a 0.619). No hay datos comparativos externos ni de modelos de la misma familia entrenados con el mismo formato.

## Limitaciones y advertencias

- Sesgos: no se documentan, pero el entrenamiento se limita a problemas matemáticos de DAPO-Math y DeepMath, por lo que el comportamiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación: alto en tareas fuera del formato v4; el modelo no ha sido evaluado en generación abierta más allá de los 90 problemas de la evaluación libre.
- Idiomas: no disponibles; no se garantiza calidad fuera del inglés o de los idiomas que el modelo base soporte.
- Licencia: no disponible en el Hub ni en la model card; no debe usarse en producción comercial hasta aclarar la licencia y la del modelo base Qwen3.
- Formato de entrenamiento: el modelo depende de abridores, partes de estado limitadas a 500 tokens y líneas de plan que escribe el harness; fuera de ese marco el comportamiento puede degradarse, como indica la caída en la evaluación en marco (0.546).
- Sobreajuste al formato: la evaluación libre no mejora de forma significativa respecto al modelo de partida (+0.026 con intervalo que incluye el cero) y la evaluación en marco empeora; el checkpoint es experimental y no se recomienda su uso en producción sin validación propia.
- Descargas y likes: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso ni validación por terceros.
- Cuantizaciones: no se proporcionan pesos cuantizados; cualquier uso en hardware limitado requiere conversión propia y no está validado.
- El model card cita un modelo "Qwen3.8-27B" no identificado en el Hub consultado; no se dispone de enlace ni confirmación de su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e4
- Modelo de partida: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s40
- Dataset: https://huggingface.co/datasets/mseo3/klear-hard-dapo-screen (carpeta `v4_final_1226`)
- Checkpoints por época: https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e1, https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e3, https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e4, https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e5
- Repositorio del perfil del autor: https://huggingface.co/mseo3
