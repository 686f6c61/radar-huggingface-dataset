# JunYoungLee/ut-depth-probe-artifacts

## Resumen

Este repositorio no contiene un modelo entrenado, sino artefactos de investigación sobre el modelo `ByteDance/Ouro-1.4B`, un transformer con recurrencia en profundidad (weight-tied) que reaplica sus 24 capas decoder sobre el mismo stream residual un número configurable de veces por token. El autor, JunYoungLee, publica las activaciones internas y los registros de evaluación generados al forzar el modelo a operar con profundidades de recurrencia entre 1 y 20, muy por encima de las 4 con las que fue entrenado.

El hallazgo central es que la precisión en GSM8K alcanza su máximo en el bucle 4 (0,7900 de exact match) y decae de forma monótona a partir de ahí, hasta 0,0167 en el bucle 20, donde las generaciones dejan de terminar y degeneran en repetición. La misma forma de curva aparece en MATH-500, con pico en el bucle 4 (0,7320). La conclusión metodológica es que más recurrencia no equivale a más razonamiento.

El interés del repositorio es de interpretabilidad mecanicista: permite inspeccionar los estados ocultos intermedios de cada bucle y reproducir el barrido profundidad-precisión. Ocupa 311,4 GB y está organizado en tres grupos con sus propios scripts y resultados, con un protocolo fijado (revisión del modelo, commit de lm-eval, dtype, presupuesto de generación) que determina qué ficheros son comparables entre sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con recurrencia en profundidad (weight-tied, universal transformer); 24 capas aplicadas repetidamente |
| Parametros totales | no disponible (el modelo evaluado es `ByteDance/Ouro-1.4B`, 1,4B según su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los artefactos se generaron en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (artefactos); el modelo base no se redistribuye aquí |

## Arquitectura y entrenamiento

El modelo subyacente es `ByteDance/Ouro-1.4B`, un transformer decoder de 24 capas que se aplica de forma recurrente sobre el mismo stream residual. El número de aplicaciones por token se controla con el parámetro `total_ut_steps`, fijado en 4 durante el entrenamiento. Al compartir pesos entre iteraciones, el coste paramétrico no crece con la profundidad efectiva, pero sí el coste computacional por token.

Este repositorio no entrena nada: ejecuta el modelo con `total_ut_steps` entre 1 y 20 y registra las activaciones de cada bucle. El protocolo está fijado y documentado: revisión `e3b1e0993b1231a51d6069a870476dda4162c00a` del modelo, bfloat16, decodificación greedy con temperatura 0, commit `64f3d0924fc695efd6d776a5ac91f97138085516` de lm-eval, sin prefix caching, y presupuestos de generación de 1024 tokens para GSM8K, 2048 para MATH-500 y 4096 para AIME24. Cualquier profundidad superior a 4 constituye extrapolación respecto al régimen de entrenamiento.

Los artefactos se organizan en tres grupos: `loopedtransformer_probe/` (estados ocultos por bucle, horas de GPU), `loopedtransformer_forced_depth/` (barrido profundidad-precisión, minutos por profundidad) y `loopedtransformer_analysis/` (registros de preflight y smoke tests en CPU). Cada tensor se almacena una sola vez en la carpeta canónica de su benchmark; las carpetas por lotes se conservan bajo `results/shards/` con sus registros de prompt y corrección.

## Capacidades

- Generación de texto y razonamiento matemático en el modelo base, evaluado en GSM8K, MATH-500 y AIME24.
- Exposición de estados ocultos intermedios por cada bucle de recurrencia, aptos para análisis de representaciones.
- Reproducción del barrido profundidad-precisión con scripts incluidos en cada grupo.
- Registro de corrección por documento y por prompt, lo que permite analizar fallos a nivel de ejemplo.
- Trazabilidad de procedencia: cada grupo incluye los scripts que generaron sus resultados.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Estudio de extrapolación en profundidad: comparar la curva de precisión frente a `total_ut_steps` para caracterizar hasta qué punto un modelo weight-tied tolera más bucles de los entrenados.
- Interpretabilidad mecanicista: analizar los estados ocultos de cada bucle para localizar en qué iteración se consolida la representación de la respuesta y en cuál se degrada.
- Diagnóstico de degeneración: usar los registros de generación del bucle 16 y 20 para estudiar el fallo de terminación y la repetición, con presupuesto de tokens fijado.
- Validación de pipelines de evaluación: los scripts y los pins de lm-eval sirven como referencia reproducible para montar evaluaciones con decodificación greedy y sin prefix caching.
- Diseño de políticas de cómputo adaptativo: los datos sugieren que aumentar la profundidad recurrente más allá del régimen de entrenamiento no mejora el resultado, lo que informa decisiones sobre asignación de cómputo en inferencia.
- Auditoría de artefactos de investigación: el repositorio documenta ficheros corruptos conocidos (`probe-math500-100-loops6-full/tensors/doc94.npz` y `probe-aime24-loops6-full/tensors/doc3.npz`) y cómo detectarlos, útil como caso de estudio de robustez en el manejo de datos.

## Benchmarks y rendimiento

Precisión frente a profundidad de recurrencia forzada, splits completos, sin prefix caching:

| Bucles | GSM8K (exact_match, flexible-extract) | MATH-500 (math_verify, none) | AIME24 (exact_match, none) |
|---|---|---|---|
| 1 | 0,2032 | 0,2440 | 0,0000 |
| 2 | 0,6346 | 0,6120 | 0,0000 |
| 3 | 0,7589 | 0,7120 | 0,1000 |
| 4 | 0,7900 | 0,7320 | 0,1000 |
| 5 | 0,7756 | 0,7160 | 0,0333 |
| 6 | 0,7415 | 0,7200 | 0,0667 |
| 7 | 0,7293 | 0,6900 | 0,1000 |
| 8 | 0,7074 | 0,6700 | 0,0667 |
| 9 | 0,6717 | 0,6280 | 0,0333 |
| 10 | 0,5914 | 0,5340 | 0,0333 |
| 11 | 0,5133 | 0,4060 | 0,0000 |
| 12 | 0,4253 | 0,2860 | 0,0000 |
| 14 | 0,2555 | 0,1480 | 0,0000 |
| 16 | 0,1077 | no disponible | 0,0000 |
| 20 | 0,0167 | no disponible | 0,0000 |

El pico se sitúa en el bucle 4, la profundidad de entrenamiento, en GSM8K y MATH-500. AIME24 tiene solo 30 documentos y su curva es mayoritariamente de ceros, por lo que aporta poca señal.

## Requisitos de hardware

- Los artefactos ocupan 311,4 GB en disco; el almacenamiento es el requisito dominante, no la VRAM.
- La generación de los tensores de sonda requirió horas de GPU según el autor; el barrido de profundidad, minutos por profundidad.
- El modelo base es de 1,4B parámetros en bfloat16, por lo que la inferencia cabe en GPU de consumo con holgura (aproximadamente 3 GB de pesos más caché de activaciones y KV).
- GPU recomendadas para regenerar los artefactos: no disponible en detalle; el autor solo indica GPU y horas/minutos.
- Opciones de despliegue para el modelo base: no documentadas en este repositorio; los artefactos no incluyen pesos desplegables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recurrencia en profundidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ByteDance/Ouro-1.4B` (objeto de estudio) | 1,4B | no disponible | Sí, `total_ut_steps` configurable, entrenado a 4 | no disponible | Hugging Face |
| `JunYoungLee/ut-depth-probe-artifacts` (este repo) | no aplica (artefactos) | no disponible | Barrido de 1 a 20 | other | Hugging Face, 311,4 GB |
| Universal Transformer (original) | no disponible | no disponible | Sí, weight-tied | no disponible | Literatura |

No se dispone de datos de benchmarks comparables de otros modelos en la información proporcionada, por lo que no se establece comparación de rendimiento.

## Limitaciones y advertencias

- No es un modelo: es un conjunto de artefactos de investigación publicado tal cual, sin curaduría de release.
- Todas las profundidades superiores a 4 son extrapolación respecto al régimen de entrenamiento; los resultados en esos bucles no reflejan el comportamiento previsto del modelo.
- Los resultados solo son comparables si coinciden revisión del modelo, commit de lm-eval, dtype, decodificación y presupuesto de generación; ejecuciones con presupuestos distintos no son comparables.
- AIME24 tiene 30 documentos, insuficiente para extraer conclusiones robustas de su curva.
- Existen ficheros corruptos conocidos en la colección anterior de bucles=6, fuera de este repositorio; el código de análisis debe detectarlos y reportar el `n` reducido, ya que envolver solo `numpy.load` en un `try` no captura el fallo de CRC.
- La licencia es `other`; no se especifican condiciones de uso comercial, por lo que deben consultarse los términos del autor y los del modelo base `ByteDance/Ouro-1.4B` antes de cualquier uso en producción.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos.
- El tamaño de 311,4 GB y el coste en horas de GPU de la sonda limitan su reproducción a entornos con recursos considerables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JunYoungLee/ut-depth-probe-artifacts
- Modelo base evaluado: https://huggingface.co/ByteDance/Ouro-1.4B
- Commit de lm-eval fijado: `64f3d0924fc695efd6d776a5ac91f97138085516`
- Revisión del modelo fijada: `e3b1e0993b1231a51d6069a870476dda4162c00a`
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
