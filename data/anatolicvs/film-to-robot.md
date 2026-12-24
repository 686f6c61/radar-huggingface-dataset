# anatolicvs/film-to-robot

## Resumen

Film to robot es un paquete de recursos asociado a un cuaderno de demostración que convierte una grabación de diez segundos realizada con un teléfono sobre una mesa en un entorno simulado donde un robot aprende a manipular objetos. El proyecto, publicado por el usuario anatolicvs, combina reconstrucción 3D mediante Gaussian Splatting, simulación física con MuJoCo y aprendizaje por imitación o refuerzo para lograr una política de control capaz de detectar una botella con sus cámaras, levantarla por fricción y depositarla dentro de un círculo verde.

El repositorio no contiene pesos de un modelo de lenguaje ni de un modelo fundacional al uso: incluye un vídeo de entrada, una reconstrucción del entorno en formato de Gaussian splats (`room.safetensors`), el script de entrenamiento, el modelo del robot TidyBot de MuJoCo Menagerie y datos de verificación de la cámara del teléfono. La relevancia actual radica en su enfoque real2sim2real con muy pocos datos de entrada (un solo vídeo de 314 fotogramas a 480 x 640 píxeles) y en que, según la model card, la política entrenada en simulación consigue 99 entregas correctas de 100 disposiciones nuevas, frente a 4 sin información visual.

La licencia es mixta: los ficheros propios (`room.safetensors` y `train_room.py`) se publican bajo Apache-2.0, mientras que el vídeo y los datos de cámara provienen de WildRGB-D bajo MIT y el robot TidyBot de MuJoCo Menagerie también bajo MIT. El tamaño del repositorio es de 0,0 GB según la ficha de Hugging Face, aunque el modelo card describe el contenido de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal fundacional; pipeline de Gaussian Splatting para la reconstrucción del entorno y política de control robótico entrenada en MuJoCo (simulación física) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Apache-2.0 para los ficheros propios; MIT para WildRGB-D y para el robot TidyBot |
| Formato de pesos | `room.safetensors` (escena de 300.000 blobs gaussianos con campos `place`, `axes`, `solid`, `colour` y `cams`); el modelo del robot en `robot/` de MuJoCo Menagerie |

## Arquitectura y entrenamiento

El sistema se compone de tres bloques. En primer lugar, un módulo de reconstrucción que procesa la grabación `film.mp4` (314 fotogramas de 480 x 640 píxeles correspondientes a la secuencia `banana/073` de WildRGB-D) y genera una representación del entorno como 300.000 Gaussian blobs en `room.safetensors`, con posiciones en metros, matrices de ejes 3 x 3 (rotación escalada por tamaño), valores de solidez y color en [0, 1] y las poses de cámara empleadas durante el entrenamiento. La mesa se fija en el plano z = 0 y la botella en el origen.

En segundo lugar, el script `train_room.py` entrena el entorno a partir de la salida del cuaderno. En tercer lugar, un modelo robótico de TidyBot de MuJoCo Menagerie opera dentro de la escena simulada con un objetivo: localizar la botella visualmente, sujetarla por fricción y llevarla a un círculo verde. La model card indica que el entrenamiento produce una política evaluada en 100 disposiciones nuevas con posición de botella y fricción distintas, obteniendo 99 aciertos con visión y 4 sin ella. No se detallan hiperparámetros, presupuesto de entrenamiento ni número de pasos de optimización.

## Capacidades

- Reconstrucción 3D de una escena de mesa a partir de un vídeo de móvil de diez segundos mediante Gaussian Splatting.
- Simulación física del entorno en MuJoCo con el robot TidyBot de Menagerie.
- Detección visual de un objeto (botella) usando las cámaras del robot.
- Manipulación por fricción con agarre y traslado de la botella hasta una zona objetivo (círculo verde).
- Evaluación en disposiciones nuevas con posición y fricción aleatorizadas.
- Comparativa interna entre política con visión y política ciega para cuantificar el valor de la percepción.
- Carga de la escena con los campos `place`, `axes`, `solid`, `colour` y `cams` para renderizar y usar el entorno desde el cuaderno.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes, multilingüismo, visión generalista ni audio.

## Casos de uso

- Reconstrucción de entornos reales para simulación: a partir de un vídeo de móvil de 314 fotogramas se obtiene una escena de 300.000 Gaussian blobs usable en MuJoCo, útil para iniciar proyectos de robot-learning sin acceso a CAD ni a escáneres 3D.
- Aprendizaje por imitación en interior: entrenar y evaluar políticas de manipulación (detección de botella, agarre y entrega en zona objetivo) en una copia virtual de una mesa real antes de tocar hardware.
- Validación de pipelines de percepción: la comparación entre 99 aciertos con visión y 4 sin ella permite demostrar de forma cuantificable si un componente de percepción aporta valor real a la política.
- Prototipado real2sim2real: el flujo vídeo → escena gaussiana → simulación MuJoCo → política permite iterar sobre escenas reales sin desplegar el robot físico, útil para laboratorios con presupuesto de hardware limitado.
- Docencia e investigación reproducible: el cuaderno `demo.ipynb` ejecutable en Kaggle o Colab con una sola GPU de 15 GB reduce la barrera de entrada para experimentar con Gaussian Splatting y control robótico en un mismo flujo.
- Evaluación de robustez al dominio de fricción: la variación simultánea de posición de botella y coeficiente de fricción en 100 episodios sirve para estudiar sensibilidad de políticas de agarre a incertidumbre física.
- Generación de activos de benchmark: `room.safetensors` (Geometría, color, cámaras) puede reutilizarse como escena de pruebas para otros algoritmos de simulación o de renderizado gaussiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica reportada en la model card es la tasa de éxito en 100 disposiciones nuevas: 99 entregas con visión y 4 sin visión. No se comparan contra otros métodos, ni se reportan métricas de reconstrucción (PSNR, SSIM), ni latencias o throughput.

## Requisitos de hardware

- GPU: el cuaderno `demo.ipynb` requiere una única GPU con 15 GB de memoria según la model card.
- No se especifica modelo concreto de GPU (A100, H100, RTX 4090, etc.) en la información disponible.
- No se documenta si la escena o los entrenamientos caben en GPU de consumo; el requisito publicado de 15 GB apunta a tarjetas consumer de gama alta como RTX 4080/4090 (16–24 GB) o a profesionales tipo A10/L4/A100 40 GB.
- Opciones de despliegue: el cuaderno puede ejecutarse en Kaggle, en Google Colab o en máquina propia. Los ficheros se descargan automáticamente.
- Formato de la escena: safetensors, cargable con librerías estándar de PyTorch/`safetensors`.
- Simulación: MuJoCo (TidyBot del paquete MuJoCo Menagerie).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se ofrecen referencias a otros proyectos de real2sim con Gaussian Splatting o políticas robóticas comparables, ni métricas que permitan comparar.

## Limitaciones y advertencias

- No se ha movido ningún robot real: todas las pruebas se han realizado en simulación, según la model card.
- La masa de la botella y el coeficiente de fricción son supuestos, no mediciones reales.
- La escena proviene de un único vídeo grabado con un teléfono; las zonas que la cámara nunca vio aparecen borrosas en la reconstrucción gaussiana.
- La política muestra alta dependencia de la información visual: 4 aciertos de 100 sin cámaras, por lo que fallos en la percepción pueden degradar gravemente el rendimiento.
- Licencia mixta: es necesario respetar por separado Apache-2.0 para los ficheros propios y MIT (con atribución correspondiente) para WildRGB-D y TidyBot. Consultar `LICENSE-WildRGB-D` y `robot/LICENSE`.
- Repositorio con 0 descargas y 0 likes en Hugging Face en el momento de la consulta: no hay evidencia pública de uso o validación por terceros.
- El tamaño reportado del repositorio es de 0,0 GB; conviene verificar la integridad de los ficheros descargados.
- No hay información sobre sesgos, idiomas ni rendimiento fuera del escenario de botella sobre mesa; el sistema no es un modelo de lenguaje y no admite prompts textuales.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/anatolicvs/film-to-robot
- Cuaderno de demostración: https://github.com/anatolicvs/intelligentmachinevision/blob/main/real2sim2real/demo.ipynb
- Licencia mixta (detalle): https://huggingface.co/anatolicvs/film-to-robot/blob/main/README.md#licenses
- Conjunto de datos WildRGB-D (Xia et al., CVPR 2024): referencia citada en la model card, sin enlace directo incluido
- MuJoCo Menagerie (robot TidyBot): referencia citada en la model card a través de la carpeta `robot/`, sin enlace directo incluido
