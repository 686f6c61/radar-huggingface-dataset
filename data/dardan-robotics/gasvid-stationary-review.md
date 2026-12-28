# dardan-robotics/gasvid-stationary-review

## Resumen
GasVid stationary review es un clasificador de vídeo para imagen óptica de gases (optical gas imaging, OGI) desarrollado por Dardan Robotics, Inc. Está pensado para revisar grabaciones de cámara estacionaria y señalar fragmentos que puedan contener una fuga de metano, de modo que un operador humano los inspeccione después. No es un modelo generativo: es un pipeline determinista de preprocesado (registro de píxeles, compensación de deriva de exposición) seguido de una red de clasificación de vídeo que emite un logit para cada ventana de cinco segundos.

La versión publicada combina en partes iguales el logit medio de tres redes de movimiento nuevas entrenadas sobre vídeo de cámaras GasVid y el checkpoint anterior `gasvid-motion-5s`, con un umbral de decisión de 0,643 calibrado sobre seis grabaciones de validación. El modelo está claramente marcado como candidato offline de investigación: los propios autores indican que las puntuaciones no están calibradas y que no deben emplearse para accionar un robot ni para certificar la ausencia de fuga.

Su relevancia es acotada y metodológica. El trabajo documenta de forma explícita las mejoras y las regresiones frente al checkpoint previo (la deriva de brillo y el desplazamiento de un píxel dejan de producir falsos positivos masivos) y publica un conjunto de auditoría reproducible. El repositorio de Hugging Face no contiene pesos visibles (tamaño de 0,0 GB) y no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de vídeo neuronal (red de movimiento) combinado con un checkpoint previo; no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de 5 s; agregación opcional de 15 s (tres lecturas consecutivas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (tarea de clasificación de vídeo, sin componente textual) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (`previous.safetensors` incluido como checkpoint anterior); inferencia con PyTorch |
| Pipeline | video-classification |
| Tamano del repositorio | 0,0 GB |
| Entrada | Vídeo de cámara estacionaria, con FFmpeg/FFprobe en el PATH |
| Umbral de decisión | 0,643 (cuatro redes, media de logits con ponderación 1:1) |

## Arquitectura y entrenamiento
El sistema consta de dos capas. La primera es un preprocesado determinista: un registro entero que busca desplazamientos de ±2 píxeles, una compensación de la deriva de luminancia mediante la mediana y un recorte al rango de intensidad compartido. Antes de puntuar se ejecutan pruebas de formato de entrada, rango bajo y congelación de imagen. Un rango de exposición superior a 26 niveles o un coste de movimiento ajustado superior a 12 disparan revisión manual. La segunda capa son tres redes de movimiento nuevas que, junto con el checkpoint anterior, forman un clasificador de cuatro redes cuya salida es la media de logits combinada en proporciones iguales.

El entrenamiento emplea 2.303 clips fuente, 30 épocas por red y un muestreo sesgado hacia la clase 1. La selección de validación usa 1.152 clips vistos de cuatro formas (limpio, deriva, traslación y ruido). Se compararon cinco pesos de logit y 999 umbrales por peso, tolerando como máximo dos falsas alarmas de referencia en validación, con el objetivo de minimizar las detecciones perdidas; el umbral intermedio de las tres redes está en `selection.json` y la política de investigación en `policy.json`. El pipeline completo se reproduce con `decode.py`, `build_variant_cache.py`, `fit.py`, `tune.py`, `evaluate.py` y `cpu_test.py`, y requiere alrededor de 30 GB para vídeo decodificado y caché. El reentrenamiento usa GPU CUDA con soporte de bfloat16 y puede variar entre versiones de hardware y librerías.

Las etiquetas provienen del calendario de liberaciones: la clase 0 corresponde a la referencia más baja registrada (5,3 g CH₄/h) y la clase 1 a 277,7 g/h. El propio autor advierte de que ni el rendimiento sin gas ni la selectividad frente a metano pueden establecerse con este diseño experimental.

## Capacidades
- Clasificación binaria de ventanas de vídeo de cinco segundos en dos clases (referencia baja frente a liberación por encima de la referencia) mediante un logit continuo.
- Agregación temporal a 15 segundos: tres lecturas consecutivas a pasos de cinco segundos dentro de un mismo nivel grabado; una puntuación alta aceptada persiste hasta salir de la ventana y tres resultados tipo referencia producen resultado tipo referencia, enviando el resto a revisión.
- Detección de condiciones de entrada defectuosas: pruebas de formato, rango bajo y congelación; 52 entradas dañadas devolvieron "sin decisión" en las pruebas publicadas.
- Flujo continuo con `continuous.py`, que informa de un positivo o de una revisión al arranque y calcula el resultado de tres clips cuando hay datos suficientes.
- Ejecución en CPU verificada contra GPU en 160 comprobaciones, incluida la decodificación directa de dos ventanas MP4.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Auditoría offline de grabaciones de cámara estacionaria: el modelo puntúa cada ventana de cinco segundos de un vídeo ya grabado y marca los fragmentos por encima de 0,643 para inspección humana, aprovechando que el flujo funciona íntegramente en CPU.
- Priorización de revisiones en grandes volúmenes de metraje: con 2.184 ventanas elevadas y 312 de referencia en el cohorte original, el clasificador reduce el número de clips que un revisor debe mirar, aunque con un coste medido de ventanas perdidas.
- Investigación reproducible sobre robustez a perturbaciones: el repositorio incluye los scripts y el conjunto de auditoría `gasvid-replay-audit` para repetir los experimentos de deriva de brillo, desplazamiento de un píxel y ruido añadido sobre los mismos clips reales.
- Evaluación de preprocesado: el registro de ±2 píxeles y la compensación de deriva de luminancia permiten estudiar cómo cambia la tasa de falsos positivos con y sin estabilización, comparando contra la ruta cruda del checkpoint anterior.
- Detección de problemas de captura: las pruebas de formato, rango bajo y congelación sirven para descartar alimentaciones defectuosas antes de puntuar, lo que resulta útil en pipelines de ingesta de vídeo de campo.
- Referencia metodológica para el diseño de umbrales: la política de selección (cinco pesos de logit por 999 umbrales, con límite de dos falsas alarmas de referencia) puede reutilizarse como plantilla para otros clasificadores con etiquetas escasas y desbalanceadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K). El autor sí publica resultados emparejados de detección sobre cohorts de grabaciones. Los recuentos son clips por encima de la referencia perdidos / clips de referencia marcados / clips enviados a revisión.

| Cohorte | Por encima / referencia | Anterior 5 s | Reentrenado 5 s | Reentrenado 15 s |
|---|---:|---:|---:|---:|
| Original | 2184 / 312 | 33 / 1 / 0 | 37 / 1 / 4 | 7 / 3 / 0 |
| Deriva de brillo | 2184 / 312 | 7 / 204 / 0 | 38 / 1 / 6 | 7 / 3 / 0 |
| Desplazamiento de 1 px | 2184 / 312 | 98 / 44 / 0 | 37 / 1 / 4 | 7 / 3 / 0 |
| Ambas perturbaciones | 2184 / 312 | 16 / 210 / 0 | 38 / 1 / 6 | 7 / 3 / 0 |
| Ruido añadido | 2184 / 312 | 32 / 6 / 0 | 67 / 1 / 0 | 16 / 3 / 0 |
| Anterior 15 s | 273 / 39 | 6 / 0 / 0 | 7 / 0 / 2 | 1 / 0 / 0 |
| Posterior 25 s | 455 / 65 | 11 / 0 / 0 | 12 / 0 / 0 | 4 / 0 / 0 |

Cada condición principal contiene 2.002 ventanas elevadas y 286 de referencia; los clips anteriores tienen 91 y 13, y los posteriores 273 y 39. Las ventanas se solapan, el análisis excluye los límites de evento y no mide el tiempo hasta la alarma. Una marca puede persistir diez segundos después de un transitorio. Con la misma regla de 15 segundos, el clasificador anterior perdió 9 de 2.002 ventanas elevadas (dato truncado en la model card).

## Requisitos de hardware
- Inferencia en CPU verificada: 160 comprobaciones coincidieron con la GPU, incluyendo la decodificación directa de dos ventanas MP4. No se especifica el número de hilos ni el modelo de CPU empleado.
- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB, por lo que no constan pesos publicados que permitan estimarla).
- GPU recomendadas: no disponible para inferencia; para entrenamiento se indica una GPU CUDA con soporte de bfloat16.
- Almacenamiento: alrededor de 30 GB para vídeo decodificado y caché, más las 31 grabaciones MOV autorizadas.
- Dependencias: Python 3.12 aislado, FFmpeg y FFprobe en el PATH, PyTorch, NumPy y safetensors.
- Opciones de despliegue: scripts propios (`review.py` para una ventana, `continuous.py` para flujo continuo, `test_history.py` para reproducir la auditoría). No hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto o ventana | Licencia | Estado de publicación |
|---|---|---|---|---|---|
| gasvid-stationary-review (este) | Clasificador de vídeo OGI, 4 redes | no disponible | 5 s por ventana, agregación de 15 s | cc-by-4.0 | Repo de 0,0 GB, 0 descargas, 0 likes |
| gasvid-motion-5s | Checkpoint anterior del mismo autor | no disponible | 5 s | no disponible en la información | Enlazado desde la model card |
| gasvid-camera-windows | Conjunto de datos asociado | no aplica | Ventanas de cámara | no disponible en la información | Dataset en Dardan Robotics |
| gasvid-replay-audit | Conjunto de auditoría (puntuaciones, ejemplos, verificación) | no aplica | Ventanas de 5 s | no disponible en la información | Dataset en Dardan Robotics |

No constan modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias
- Sesgos y selectividad: el autor declara que ni el comportamiento sin gas ni la selectividad frente a metano pueden establecerse con este diseño; la puntuación no verifica un obturador ni una liberación detenida.
- Riesgo de falsos positivos y negativos: los umbrales de calidad pueden retrasar clips que contienen liberaciones reales. En el cohorte original se pierden 37 ventanas elevadas (reentrenado a 5 s) frente a 33 del modelo anterior; con ruido añadido las pérdidas suben a 67 (o 16 con la regla de 15 s).
- Puntuaciones sin calibrar: la salida es un logit agregado sin calibración probabilística; el umbral de 0,643 proviene solo de seis grabaciones de validación.
- Modos de fallo conocidos: ruido de sensor añadido, penachos débiles y movimiento de la cámara que recorre toda la escena.
- Requisitos de captura: una única cámara estacionaria, con histórico reiniciado tras cortes, reconexiones o intervalos temporales, y con supervisión independiente del estado de la cámara.
- Persistencia de alarmas: una marca puede mantenerse hasta diez segundos después de un transitorio, lo que puede inflar el número de ventanas señaladas.
- Alcance experimental: la experimentación se limita a grabaciones propias; el movimiento de cámara, el ruido de sensor, el viento, el vapor y emplazamientos no vistos requieren pruebas separadas.
- Prohibición explícita de uso operativo: el modelo no incorpora enclavamientos de robot, estimación de concentración ni autoridad para declarar una zona libre de fuga. Las puntuaciones de este estudio no deben determinar nunca la acción de un robot; el uso queda restringido a investigación offline.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero no exime de las restricciones técnicas y de alcance que impone el autor.
- Reproducibilidad: el reentrenamiento puede variar entre hardware y versiones de librerías, y el experimento completo exige acceso a 31 grabaciones MOV autorizadas que no se distribuyen en el repositorio.
- Estado del repositorio: tamaño de 0,0 GB, sin descargas ni valoraciones; los pesos de inferencia no están confirmados en el material disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dardan-robotics/gasvid-stationary-review
- Checkpoint anterior: https://huggingface.co/dardan-robotics/gasvid-motion-5s
- Conjunto de auditoría (puntuaciones, ejemplos y verificación): https://huggingface.co/datasets/dardan-robotics/gasvid-replay-audit
- Conjunto de datos de ventanas de cámara: dataset `dardan-robotics/gasvid-camera-windows` (referenciado en las etiquetas y la model card)
