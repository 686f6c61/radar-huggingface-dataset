# mseo3/klear8b-tplan-v4-sft2-lr2e6-e3

## Resumen

`mseo3/klear8b-tplan-v4-sft2-lr2e6-e3` es un checkpoint de ajuste supervisado (SFT, siglas inglesas de supervised fine-tuning) publicado por el usuario de Hugging Face mseo3 sobre la base `mseo3/klear8b-planswap-rl-v12-s40`, un modelo de ~8.190 millones de parámetros derivado de la familia Qwen3. Corresponde al paso global 369 (final de la época 3) de un entrenamiento centrado en un formato de análisis y planificación denominado "v4", en el que se entrenan conjuntamente el razonamiento (con sus partes de análisis y líneas de plan), la respuesta final y el token de fin.

El experimento persigue que el modelo interiorice un formato de resolución de problemas matemáticos duros en el que el plan se escribe explícitamente en puntos de planificación: en cada punto, el harness escribe los openers, un modelo estudiante (v12 s40) escribe la parte de estado (hasta 500 tokens), Qwen3.8-27B escribe las opciones y la línea de plan, y de nuevo el estudiante escribe el paso. El conjunto de datos procede de problemas difíciles de DAPO-Math y DeepMath con dificultad mayor o igual que 7.

La relevancia es metodológica y limitada: se trata de un experimento de investigación con 2.972 filas de entrenamiento (167 reservadas) y 32.517.577 tokens entrenados, con cero descargas y cero likes en el momento de la consulta. Los resultados de evaluación disponibles muestran que el ajuste no mejora de forma consistente al modelo de partida y en la evaluación de tipo "frame" lo degrada (0,546 frente a 0,619).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (según el tag `qwen3`; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponibles (se hereda el tokenizador y la plantilla de chat de v12 s40; no se especifican idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La ficha del Hub solo identifica la arquitectura como Qwen3, sin detallar capas, tipos de atención, número de cabezas ni contexto máximo. Los pesos completos suman 8.190.735.360 parámetros en bf16 y el repositorio ocupa 16,4 GB, coherente con un modelo denso de ~8B sin cuantizar. El tokenizador y la plantilla de chat no se han modificado respecto al checkpoint padre `mseo3/klear8b-planswap-rl-v12-s40`.

El ajuste se realiza sobre soluciones de profesor en el formato de análisis "v4" (brewster, 2026-12-26), con pérdida sobre la solución completa: el razonamiento (incluidas sus partes de análisis y líneas de plan), la respuesta y el token de fin. Los datos provienen del agregado v4 del dataset `mseo3/klear-hard-dapo-screen`, carpeta `v4_final_1226`: problemas duros de DAPO-Math y DeepMath con dificultad mayor o igual que 7. En cada punto de plan, el harness escribe los openers, el estudiante (v12 s40) escribe la parte de estado (como máximo 500 tokens), Qwen3.8-27B escribe la parte de opciones y la línea de plan, y el estudiante escribe el paso. Se usa una solución con respuesta final correcta por problema: 3.139 problemas, 2.972 filas de entrenamiento y 167 reservadas, con 32.517.577 tokens entrenados. Las 7.607 líneas de plan que solo indican al estudiante que termine no reciben pérdida, ni tampoco 290 partes de opciones marcadas por dos comprobaciones de datos.

Hiperparámetros: tasa de aprendizaje 2e-6 con 10 pasos de calentamiento y decaimiento coseno hasta 0,5x, AdamW, decaimiento de pesos 0,01, recorte de gradiente 1, lote de 24 filas, 5 épocas (615 pasos en total). Este checkpoint es el paso global 369, final de la época 3, con pérdida en el conjunto reservado de 0,1921. No se menciona RLHF ni DPO en este paso; el punto de partida sí es un modelo tras RL (v12 s40).

## Capacidades

- Generación de texto y razonamiento con formato estructurado de análisis y planificación en puntos de plan, con parte de estado y parte de opciones.
- Resolución de problemas matemáticos de dificultad alta, entrenados sobre DAPO-Math y DeepMath con dificultad mayor o igual que 7.
- Respeto de plantilla de chat y tokenizador heredados de Qwen3/v12 s40.
- No hay datos específicos sobre llamadas a herramientas, uso de agentes, capacidades multilingües, visión o audio; no disponibles.
- No se declara modo de pensamiento explícito ni etiquetas think gestionadas por el entrenamiento, más allá del formato "v4" descrito.

## Casos de uso

- Investigación en formatos de razonamiento planificado: servir como punto de control para estudiar si el SFT sobre soluciones de profesor con líneas de plan mejora la resolución de problemas frente a la línea base, reutilizando el harness y las métricas descritas (evaluación libre de 90 problemas por 8 muestras, T=0,6).
- Reproducción de experimentos de destilación parcial: al documentarse quién escribe cada segmento (harness, estudiante, Qwen3.8-27B), el checkpoint sirve para auditar el efecto de sustituir las partes de opciones por las de un profesor mayor.
- Análisis de estabilidad del ajuste: comparar las épocas 1, 3, 4 y 5 publicadas por separado para estudiar la variación de la pérdida reservada y de las métricas de evaluación.
- Depuración de datos de entrenamiento: las exclusiones documentadas (7.607 líneas de "finish" sin pérdida, 290 partes de opciones descartadas) permiten reproducir filtros y medir su impacto.
- Generación de soluciones matemáticas con estructura de plan explícita en entornos de investigación que requieran trazas auditables de razonamiento.
- No se recomienda su uso en producción: no hay licencia declarada, ni métricas de rendimiento generales, ni contexto especificado.

## Benchmarks y rendimiento

Evaluación libre: 90 problemas de test con 8 muestras por problema y temperatura 0,6. La línea base es el modelo de partida (v12 s40), con 0,6208.

| Checkpoint | Evaluacion libre | Evaluacion "frame" |
|---|---|---|
| Modelo de partida (v12 s40) | 0,6208 | 0,619 |
| Epoch 1 | 0,6472 | No disponible |
| Epoch 2 | 0,6500 | No disponible |
| Epoch 3 (este checkpoint) | 0,6250 | No disponible |
| Epoch 4 | 0,6417 | 0,546 |
| Epoch 5 | 0,6125 | No disponible |

Pérdida en el conjunto reservado (167 problemas) para este checkpoint: 0,1921. El autor señala que las diferencias en la evaluación libre están dentro del ruido del test (época 1 frente al modelo de partida, emparejado: +0,026, intervalo de confianza del 95 % de -0,006 a +0,056). En la evaluación "frame", la época 4 cae a 0,546 frente a 0,619 del modelo de partida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Parámetros: 8,19B en bf16, con un repositorio de 16,4 GB; la inferencia en bf16 requiere aproximadamente 16 GB solo para pesos, más caché KV y activaciones.
- No hay datos de cuantizaciones publicadas (GGUF, AWQ, GPTQ) en la información disponible.
- GPU recomendadas: no disponibles; por tamaño de pesos, el bf16 completo exige GPUs de 24 GB o más (por ejemplo, A10G, L4, RTX 4090) y, con contexto amplio, A100 u H100 para margen y throughput.
- Cabe en GPU de consumo solo si se cuantiza; el autor no publica versiones cuantizadas.
- Opciones de despliegue: no se indican; al ser safetensors y de la familia Qwen3, sería compatible en principio con servidores que soporten esa arquitectura, pero no está confirmado en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en evaluacion libre (90x8, T=0,6) | Licencia |
|---|---|---|---|---|
| klear8b-tplan-v4-sft2-lr2e6-e3 | 8,19B | No disponible | 0,6250 | No disponible |
| klear8b-planswap-rl-v12-s40 (modelo de partida) | ~8B (no especificado) | No disponible | 0,6208 | No disponible |
| klear8b-tplan-v4-sft2-lr2e6-e4 | ~8,19B | No disponible | 0,6417 | No disponible |
| klear8b-tplan-v4-sft2-lr2e6-e1 | ~8,19B | No disponible | 0,6472 | No disponible |

Comparativas con otras familias publicadas de tamaño ~8B: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial ni redistribución.
- Sin descargas ni likes y con fecha de publicación muy reciente (26 de diciembre de 2026): no hay validación independiente.
- El propio autor indica que la mejora en evaluación libre es indistinguible del ruido, y que en la evaluación "frame" la época 4 empeora más de 7 puntos frente al modelo de partida.
- El checkpoint corresponde al final de la época 3, que en evaluación libre (0,6250) es peor que las épocas 1 (0,6472), 2 (0,6500) y 4 (0,6417); no es el mejor punto de la serie para la métrica libre.
- Sin datos sobre longitud de contexto, idiomas soportados, sesgos o tasas de alucinación.
- El entrenamiento se restringe a problemas matemáticos de dificultad mayor o igual que 7 y a un formato de análisis "v4" muy específico; el modelo puede degradarse fuera de ese dominio o cuando el harness no suministra los openers y partes de plan esperados.
- No hay artefactos de cuantización ni guías de despliegue; el uso en producción requeriría validación propia.
- Advertencia sobre las etiquetas think: la model card no documenta un tratamiento explícito de estas etiquetas; el formato "v4" sustituye parte del razonamiento por secciones de análisis y plan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e3
- Modelo de partida: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s40
- Checkpoints de otras épocas: https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e1 , https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e4 , https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e5
- Dataset de entrenamiento: https://huggingface.co/datasets/mseo3/klear-hard-dapo-screen (carpeta `v4_final_1226`)
- Fichero de comprobación `MANIFEST.md5` en el repositorio del modelo
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada
