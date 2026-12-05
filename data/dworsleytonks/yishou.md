# dworsleytonks/yishou

## Resumen

yishou es un perceptrón multicapa (MLP) de muy pequeño tamaño (17.293 parámetros) desarrollado por el usuario dworsleytonks que reconoce los gestos numéricos chinos realizados con una sola mano, del 1 al 10, a partir de los 21 puntos de referencia (landmarks) que produce MediaPipe sobre la mano detectada. El modelo no procesa imágenes directamente: consume un vector de 63 características (las coordenadas x, y, z de cada landmark, normalizadas por posición, escala, rotación en el plano y lateralidad de la mano) y devuelve una de 13 clases.

El modelo resuelve un problema acotado de clasificación de gestos con fines demostrativos e interactivos, y resulta relevante por su extrema ligereza y su enfoque de pipeline desacoplado: la parte pesada de visión (detección de mano y extracción de landmarks) recae en MediaPipe, mientras que yishou solo aprende la frontera de decisión entre formas de mano. Esto permite ejecutarlo en tiempo real incluso en hardware muy modesto.

La información disponible es escasa: se trata de un modelo pequeño orientado a una demo web (yishou.sparkup.dev) y a un repositorio de código, sin model card extensa ni resultados de benchmarks más allá de la precisión de validación reportada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) sobre landmarks de MediaPipe |
| Parametros totales | 17.293 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 63 features fijas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de gestos, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch, pytorch_model_hub_mixin) |

## Arquitectura y entrenamiento

yishou es un MLP que toma como entrada 63 valores (21 landmarks × 3 coordenadas) previamente normalizados para eliminar la dependencia de posición, escala, rotación en el plano y mano izquierda/derecha. La salida es una capa de 13 clases: los números del 1 al 10, la clase "none" (cualquier forma de mano que no sea un número) y dos clases adicionales ("rock" y "ok"). No se dispone de detalles sobre el número de capas, neuronas por capa ni función de activación en la información proporcionada.

El entrenamiento se realizó sobre 10.491 fotogramas de entrenamiento y se evaluó sobre 4.770 fotogramas de validación, con la particularidad de que los fotogramas de validación provienen de grabaciones completas reservadas (held out), lo que evita duplicados cercanos entre train y validación. Todos los datos fueron grabados por una única persona con una única webcam, lo que limita la generalización. No se menciona uso de RLHF, DPO ni innovaciones técnicas adicionales; la innovación principal es el desacoplamiento del pipeline (MediaPipe + clasificador ligero).

## Capacidades

- Clasificación de gestos numéricos chinos con una mano (1 a 10) a partir de landmarks.
- Detección de la clase "none" para formas de mano que no corresponden a ningún número.
- Dos clases adicionales ("rock" y "ok") como funcionalidades extra.
- Entrada basada en landmarks normalizados, lo que aporta invariancia a posición, escala, rotación en el plano y lateralidad.
- Inferencia en tiempo real apta para demos web interactivas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión directa ni capacidades multilingües de texto.

## Casos de uso

- Demo interactiva de reconocimiento de gestos numéricos: el modelo clasifica en tiempo real los gestos capturados por webcam, como en la demo oficial yishou.sparkup.dev, gracias a su tamaño mínimo y baja latencia.
- Interfaces de entrada sin contacto: control de aplicaciones o presentaciones mediante gestos numéricos, usando MediaPipe para los landmarks y yishou para la clasificación.
- Aplicaciones educativas de aprendizaje de números en chino: el modelo puede validar si el gesto del usuario corresponde al número esperado.
- Prototipado rápido de sistemas de interacción gestual: su licencia MIT y su reducido tamaño permiten integrarlo en prototipos sin coste de cómputo relevante.
- Juegos o experiencias lúdicas con gestos: las clases "rock" y "ok" permiten dinámicas simples de juego.
- Filtro o trigger en pipelines de visión: usar la clasificación de gestos como señal de activación para otras acciones en un sistema mayor.
- Evaluación de pipelines de landmarks: sirve como banco de pruebas para comparar extractores de landmarks o estrategias de normalización.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión de validación | 97,7% |
| Fotogramas de validación | 4.770 |
| Fotogramas de entrenamiento | 10.491 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; estos benchmarks no aplican a un clasificador de gestos.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; el modelo tiene 17.293 parámetros y el repo ocupa 0,0 GB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU consumer e incluso en dispositivos de bajos recursos; el cuello de botella real es MediaPipe para la extracción de landmarks.
- Opciones de despliegue: PyTorch con pytorch_model_hub_mixin; el repositorio de código ofrece el comando `yishou demo --model dworsleytonks/yishou`. No se documentan opciones como vLLM, llama.cpp u Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma numérica; por el tamaño del modelo se espera latencia mínima, dominada por la captura y el procesamiento de landmarks.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de clasificación de gestos a partir de landmarks de MediaPipe. Como referencia cualitativa, el modelo se sitúa en la categoría de clasificadores ligeros sobre features extraídas, frente a enfoques de extremo a extremo que procesan la imagen directamente con redes convolucionales o transformers de visión, para los que no se dispone de datos comparativos en esta ficha.

## Limitaciones y advertencias

- Los datos fueron grabados por una única persona con una única webcam; se espera una precisión menor en otras manos, cámaras e iluminaciones, tal como advierte el propio autor.
- La precisión del 97,7% corresponde a validación con grabaciones reservadas, pero no garantiza generalización a otros usuarios.
- Depende completamente de la calidad de los landmarks de MediaPipe; errores en la extracción degradan la clasificación.
- No procesa imágenes directamente ni texto; su alcance se limita a la clasificación de 13 clases de gestos.
- Riesgo de confusión entre gestos similares (por ejemplo, variantes de 10 o gestos con dedos cruzados), no cuantificado en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de MediaPipe, que es una dependencia separada del pipeline.
- No se documentan sesgos demográficos ni de otro tipo; la ausencia de diversidad en los datos de entrenamiento es en sí misma un riesgo de sesgo hacia la mano y cámara del autor.

## Enlaces

- Hugging Face: https://huggingface.co/dworsleytonks/yishou
- Demo en vivo: https://yishou.sparkup.dev/
- Código: https://github.com/sparkup/yishou
