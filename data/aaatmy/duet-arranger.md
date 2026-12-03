# aaatmy/duet-arranger

## Resumen

Duet Arranger es un conjunto de dos modelos tabulares de clasificación de pequeña escala (chorus y switch) publicados por el usuario aaatmy bajo licencia MIT. No son modelos de lenguaje: son clasificadores de gradient boosting exportados a ONNX que estiman, a partir de la letra y de los tiempos de cada línea, dos probabilidades clave para convertir una canción en solitario en un dueto de dos cantantes para subtítulos de karaoke (KTV). El modelo `chorus.onnx` estima la probabilidad de que ambos cantantes interpreten una línea, mientras que `switch.onnx` estima la probabilidad de que el cantante activo cambie entre una línea y la siguiente.

La relevancia práctica reside en que resuelven una tarea de asignación de voces sin necesidad de audio: todas las características se calculan a partir del texto de la letra y de las marcas de tiempo. El repositorio incluye además el arranger completo (búsqueda por programación dinámica que equilibra la carga de ambos cantantes y aplica reglas), disponible tanto en Python como en JavaScript para el navegador (onnxruntime-web). Los modelos están entrenados sobre 350 duetos reales, mayoritariamente en mandarín con algo de japonés, y evaluados mediante validación cruzada de 5 particiones sobre 22 duetos revisados manualmente.

El tamaño del repositorio es de 0,0 GB (modelos muy pequeños) y la librería declarada es ONNX. La fecha de creación indicada es 2026-12-01. La licencia MIT permite uso comercial y modificación sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (scikit-learn `HistGradientBoostingClassifier`) exportado a ONNX con skl2onnx, opset 15, `ai.onnx.ml` TreeEnsembleClassifier |
| Parametros totales | no disponible (modelos de árboles; no se publica recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada tabular de `[n_lines, 23]` (chorus) y `[n_lines - 1, 70]` (switch) |
| Tipos de cuantizacion | no disponible (los modelos son ya de tamaño reducido; no se documentan cuantizaciones) |
| Idiomas soportados | chino (zh) y japones (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (`chorus.onnx`, `switch.onnx`) mas `config.json` |

## Arquitectura y entrenamiento

Cada modelo es un `HistGradientBoostingClassifier` de scikit-learn convertido a ONNX mediante skl2onnx (opset 15) y expuesto como `TreeEnsembleClassifier`. El modelo `chorus` recibe una matriz float32 de forma `[n_lines, 23]` y devuelve la probabilidad de que ambos cantantes canten la línea; el modelo `switch` recibe `[n_lines - 1, 70]` y devuelve la probabilidad de cambio de cantante entre líneas consecutivas. Los valores NaN marcan tiempos ausentes. Las características se calculan exclusivamente a partir de la letra y de los tiempos de línea, sin audio; el orden de las características y parámetros auxiliares (tasa media de cambio, caracteres por segundo para letras sin tiempos, resultados de validación cruzada) se recogen en `config.json`.

Los datos de entrenamiento son 350 duetos reales, mayoritariamente en mandarín con algo de japonés. Las etiquetas de línea (A / B / AB) provienen de un pipeline automático de audio: separación vocal, clustering de hablantes, detección de coro y revisión por LLM; aproximadamente el 84 % de estas etiquetas son correctas según comprobación manual. El 30 % de las canciones se incluye también sin tiempos. La evaluación se realiza con validación cruzada de 5 particiones sobre 22 duetos con líneas revisadas a mano, sin que las canciones de test aparezcan en entrenamiento. No se distribuyen letras, audio ni datos de entrenamiento con los modelos.

## Capacidades

- Clasificación binaria tabular: probabilidad de coro conjunto (`chorus`) y de cambio de cantante (`switch`) por línea.
- Funcionamiento solo con letra y tiempos, o solo con letra (los modelos toleran tiempos ausentes mediante NaN y hay variantes entrenadas sin tiempos).
- Integración en el arranger completo: búsqueda por programación dinámica que equilibra la carga entre los dos cantantes y aplica reglas.
- Lectura y escritura de subtítulos en formatos `.lrc`, `.srt`, `.ass`, `.txt` y `.json` a través de `python/arrange.py`.
- Inferencia en navegador mediante onnxruntime-web, sin backend.
- Idiomas de trabajo: chino (mandarín) y japonés.
- No incluye generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni modo de razonamiento.

## Casos de uso

- Generación de subtítulos KTV de dueto a partir de una canción en solitario: el arranger usa `chorus` y `switch` para decidir qué líneas canta cada cantante y cuáles ambos, produciendo un archivo `.ass` con estilos por cantante.
- Aplicación web sin instalación: el modelo se ejecuta en el navegador con onnxruntime-web cargando `chorus.onnx` y `switch.onnx`, lo que permite al usuario arrastrar un `.lrc` y obtener el dueto sin enviar datos a un servidor.
- Preprocesado en pipelines de karaoke: integración en Python (`python/arrange.py run song.lrc -o song.duet.ass`) para procesar lotes de canciones en un servicio de generación de contenido.
- Herramienta de autoría para creadores de contenido: propuesta automática de reparto de voces que el usuario puede revisar y ajustar después, reduciendo el trabajo manual de asignación línea a línea.
- Investigación sobre asignación de hablantes sin audio: los modelos sirven como referencia de hasta qué punto la letra y los tiempos bastan para predecir cambios de cantante (switch AUC 0,692 con tiempos frente a 0,607 de las reglas fijas que sustituye).
- Experimentación educativa en despliegue ONNX: ejemplo compacto de exportación de scikit-learn a ONNX y de inferencia en Python y JavaScript con `TreeEnsembleClassifier`.

## Benchmarks y rendimiento

Resultados de validación cruzada de 5 particiones sobre 22 duetos revisados a mano (test nunca en entrenamiento):

| Modelo | Letra + tiempos | Solo letra |
|---|---|---|
| chorus AUC | 0,804 | 0,801 |
| switch AUC | 0,692 | 0,652 |
| switch AUC de las reglas fijas sustituidas | 0,607 | 0,500 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: mínima; los modelos son clasificadores de árboles de tamaño muy reducido (repositorio de 0,0 GB) y caben en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se requieren; cualquier GPU compatible con onnxruntime o ejecución en CPU es suficiente. A100, H100 o RTX 4090 no aportan ventaja relevante para esta carga.
- Cabe en GPU consumer: sí, en cualquier modelo; también en CPU y en navegador.
- Opciones de despliegue: onnxruntime (Python), onnxruntime-web (navegador), y el arranger Python incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI porque no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamaño y la naturaleza tabular se espera latencia muy baja, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoría (clasificadores tabulares para asignación de voces en duetos a partir de letra y tiempos). Las reglas fijas que el modelo `switch` sustituye se reportan como referencia interna (AUC 0,607 con tiempos y 0,500 solo con letra), pero no son un modelo publicado comparable.

## Limitaciones y advertencias

- Entrenado sobre 350 duetos, mayoritariamente en mandarín con algo de japonés; el rendimiento en otros idiomas o estilos musicales no está validado.
- Las etiquetas de entrenamiento provienen de un pipeline automático con aproximadamente un 84 % de acierto en canciones comprobadas a mano, lo que introduce ruido en el aprendizaje.
- El modelo `switch` tiene un AUC moderado (0,692 con tiempos, 0,652 solo con letra); los errores de asignación de cantante son esperables y requieren revisión.
- Depende de la calidad de la letra y de los tiempos; con tiempos ausentes el rendimiento baja (chorus 0,801, switch 0,652).
- No procesa audio: no puede corregir errores derivados de una letra mal transcrita o de marcas de tiempo incorrectas.
- No se distribuyen letras, audio ni datos de entrenamiento; la reproducibilidad completa del entrenamiento no es posible con lo publicado.
- Licencia MIT: permite uso comercial, modificación y redistribución con la obligación habitual de conservar el aviso de copyright; no se documentan restricciones adicionales.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/aaatmy/duet-arranger
- Space: https://huggingface.co/spaces/aaatmy/duet-arranger
- Aplicación web: https://hikari-tsai.github.io/duet-arranger/
- Repositorio GitHub: https://github.com/Hikari-Tsai/duet-arranger
- Código de características en JavaScript: https://github.com/Hikari-Tsai/duet-arranger/blob/main/web/arranger.js
- Experimentos: https://github.com/Hikari-Tsai/duet-arranger/blob/main/EXPERIMENTS.md
