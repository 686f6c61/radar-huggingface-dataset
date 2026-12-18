# hf-intelligence-index/resnet-cifar10-claims

## Resumen

`resnet-cifar10-claims` es un artefacto de investigación publicado por el usuario `hf-intelligence-index` que reproduce a pequeña escala tres afirmaciones del artículo de He et al., "Deep Residual Learning for Image Recognition" (arXiv 1512.03385), sobre CIFAR-10. No es un modelo de lenguaje ni un modelo entrenado para uso en producción: es un paquete de resultados experimentales (redes ResNet y plain de 20, 56 y 110 capas) que verifica empíricamente si las conclusiones del artículo original se sostienen bajo un presupuesto de entrenamiento reducido.

El experimento entrena las redes durante 30 épocas (redes residuales) y 8 épocas (redes plain) sobre 50.000 imágenes con el optimizador AdamW, frente a las 164 épocas sobre 45.000 imágenes del artículo original. Con esa reducción de cómputo, dos de las tres afirmaciones se sostienen en las tres semillas evaluadas y una tercera queda como "no concluyente".

Su relevancia es metodológica: sirve como ejemplo de reproducibilidad a escala reducida y de cómo declarar veredictos explícitos ("holds", "cannot tell") cuando el presupuesto experimental no permite confirmar una afirmación del paper original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet y red plain (convolucional residual) para CIFAR-10 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio describe un script `reproduce.py`, no pesos publicados) |

## Arquitectura y entrenamiento

Se evalúan cinco configuraciones de red convolucional sobre CIFAR-10: `plain20`, `plain56`, `resnet20`, `resnet56` y `resnet110`. Las redes "plain" son convolucionales sin conexiones residuales; las "resnet" incorporan los bloques residuales del artículo de He et al. No se detalla en la información disponible el número exacto de parámetros, la composición del dataset más allá de las 50.000 imágenes de CIFAR-10 ni si hubo aumentación de datos.

El entrenamiento usa AdamW con 30 épocas para las redes residuales y 8 épocas para las plain, frente a las 164 épocas sobre 45.000 imágenes del artículo original. Se ejecutan tres semillas por configuración (`--seed 1`, etc.) mediante `uv run reproduce.py`. La innovación destacable no es arquitectónica sino metodológica: el autor define un criterio explícito de veredicto por afirmación ("holds" si todas las semillas muestran la dirección esperada por al menos un punto; "cannot tell" en caso contrario).

## Capacidades

- Clasificación de imágenes de 32x32 píxeles en las 10 clases de CIFAR-10.
- Reproducción experimental de afirmaciones de un artículo científico bajo un presupuesto de entrenamiento reducido.
- Evaluación multi-semilla con criterio de veredicto explícito por afirmación.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües: es un artefacto de visión por computador de dominio muy restringido.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Reproducibilidad de investigación: ejecutar `uv run reproduce.py --seed 1` para verificar de forma independiente los números publicados en la model card y comprobar la solidez de los veredictos ante cambios de semilla.
- Docencia en aprendizaje profundo: usar la comparación plain frente a ResNet para ilustrar empíricamente el problema de degradación en redes profundas y cómo las conexiones residuales lo mitigan.
- Validación de pipelines de entrenamiento: servir como test de integración de un entorno de entrenamiento (AdamW, CIFAR-10, tres semillas) antes de escalar a experimentos mayores.
- Estudio de presupuestos de cómputo: analizar cómo la reducción de 164 a 30 épocas afecta a la conclusión sobre la superioridad de `resnet110` frente a `resnet56`, que aquí queda como "cannot tell".
- Metodología de evaluación: ejemplo de diseño de criterios de veredicto ("holds" / "cannot tell") aplicables a otros experimentos de reproducción.
- Referencia para auditoría de claims: útil para equipos que revisan afirmaciones de artículos y necesitan una plantilla de cómo declarar resultados no concluyentes en lugar de forzar una conclusión.

## Benchmarks y rendimiento

Precisión de test en CIFAR-10 (un valor por semilla, en %) frente al artículo original:

| Red | Precisión aquí (3 semillas) | Artículo (%) |
|---|---|---|
| plain20 | 79.4, 79.8, 79.8 | 90.5 |
| plain56 | 46.8, 43.2, 46.6 | 86.5 |
| resnet20 | 89.2, 89.3, 88.8 | 91.2 |
| resnet56 | 90.8, 91.1, 90.9 | 93.0 |
| resnet110 | 91.6, 91.1, 91.5 | 93.6 |

Veredicto de las afirmaciones a esta escala:

| Afirmación | Veredicto |
|---|---|
| `plain56_worse_than_plain20` | holds |
| `resnet56_better_than_resnet20` | holds |
| `resnet110_better_than_resnet56` | cannot tell |

Todos los números son inferiores a los del artículo porque el entrenamiento cubre una fracción de su calendario; el veredicto aplica a esta escala y no al artículo original.

## Requisitos de hardware

- No se especifican requisitos de hardware en la información disponible.
- Por el tamaño de las redes (20 a 110 capas convolucionales sobre imágenes de 32x32) y el presupuesto de 30 épocas sobre 50.000 imágenes, el entrenamiento es viable en una única GPU de consumo; no se dispone de cifras concretas de VRAM ni de tiempos.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) ni opciones de despliegue (vLLM, llama.cpp, Ollama, TGI).
- No se publican latencias ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros artefactos de reproducción comparables ni datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Los resultados corresponden a un régimen de entrenamiento muy reducido (30 y 8 épocas frente a 164) y no deben extrapolarse a las conclusiones del artículo original.
- La afirmación `resnet110_better_than_resnet56` queda como "cannot tell": no hay evidencia suficiente a esta escala para confirmarla ni para refutarla.
- No se publican pesos del modelo, solo el procedimiento de reproducción; el artefacto no es directamente utilizable para inferencia sin reentrenar.
- No se especifica licencia, lo que impide determinar las condiciones de uso comercial o de redistribución.
- No se detallan hiperparámetros completos (tasa de aprendizaje, weight decay, aumentación de datos), lo que limita la reproducibilidad exacta.
- El dominio de aplicación es exclusivamente CIFAR-10; no hay capacidades de lenguaje, visión general ni multilingües.
- No se han documentado sesgos ni riesgos de alucinación, aunque el uso del artefacto fuera de su contexto experimental invalidaría cualquier conclusión.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/resnet-cifar10-claims
- Artículo de referencia: He et al., "Deep Residual Learning for Image Recognition", arXiv 1512.03385 (https://arxiv.org/abs/1512.03385)
- Dataset CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html
