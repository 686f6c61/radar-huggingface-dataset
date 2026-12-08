# JiayiWuLeo/RobotZero

## Resumen

RobotZero es un modelo del mundo (world model) para robótica desarrollado por investigadores de la Universidad de Maryland (College Park), con Jiayi Wu como primer autor. Se distribuye como un adaptador LoRA sobre el modelo de difusión de vídeo NVIDIA Cosmos3-Nano y se ha post-entrenado exclusivamente con vídeos egocéntricos humanos, sin datos de interacción de robots reales. Su objetivo es predecir las consecuencias de una acción y el contacto físico resultante para distintos tipos de cuerpo (pinzas, manos diestras y plataformas humanoides) sin necesidad de reajustar parámetros por cada robot.

La innovación central es una representación de acción-contacto agnóstica al cuerpo: la Visual Geometry Action (VGA) describe el movimiento como normales de superficie densas en el marco de la cámara, y el Visual Contact Field (VCF) representa el contacto en ese mismo marco sin indexar dedos ni articulaciones concretas. Dado un historial de fotogramas RGB, la VGA de la acción a ejecutar y la trayectoria de cámara, el modelo predice conjuntamente el vídeo RGB futuro y el campo de contacto.

Es relevante porque aborda el problema de la transferencia entre morfologías (cross-embodiment) en modelos del mundo robóticos, que habitualmente dependen de interfaces de acción específicas de cada robot y de datos de manipulación recogidos en entornos controlados. El repositorio publicado es pequeño (0,1 GB) y contiene únicamente los adaptadores LoRA y la cabeza de lectura de contacto; requiere el modelo base Cosmos3-Nano para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre backbone de difusión de vídeo (NVIDIA Cosmos3-Nano); 36 capas de decoder |
| Parametros totales | no disponible (el repo solo contiene adaptadores LoRA y cabeza de contacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (robotzero.safetensors) + config.json |

## Arquitectura y entrenamiento

RobotZero se construye sobre un backbone de difusión de vídeo preentrenado (Cosmos3-Nano) y se post-entrena mediante LoRA de rango 64 y alpha 128 aplicado a las proyecciones query, key, value y output de la atención de generación en las 36 capas del decoder. Además de los adaptadores, el repositorio incluye una cabeza de lectura de contacto (`heat_head`), una capa lineal que proyecta el último estado oculto de cada token de vídeo generado a logits de contacto de 2×2, uno por cada bloque de 16×16 píxeles de un fotograma latente. El tokenizador de vídeo, el tokenizador de texto y el resto de pesos pertenecen al modelo base y no se incluyen.

El entrenamiento se realiza únicamente con vídeos egocéntricos humanos, sin datos de interacción de robots. La representación compartida entre cuerpos es la clave: la VGA codifica el movimiento como normales de superficie densas en el marco de la cámara y el VCF codifica el contacto en ese mismo marco sin indexación fija de dedos o articulaciones. El modelo predice de forma conjunta el RGB futuro y el contacto, leyendo el VCF directamente de las características de los tokens de vídeo, sin tokens de contacto adicionales ni entrada de contacto histórica. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de vídeo condicionada a imagen (image-to-video) con predicción del RGB futuro a partir de fotogramas históricos.
- Predicción de acción: interpreta la Visual Geometry Action (VGA) como descripción del movimiento a ejecutar en el marco de la cámara.
- Predicción de contacto: genera el Visual Contact Field (VCF) para pinzas, manos diestras y plataformas humanoides.
- Modelado del mundo agnóstico al cuerpo: no requiere actualizaciones de parámetros específicas por robot.
- Transferencia cross-embodiment a partir de vídeo humano egocéntrico.
- Condicionamiento por trayectoria de cámara además del historial RGB y la acción.
- Lectura de contacto directamente desde características de tokens de vídeo, sin tokens dedicados.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento.

## Casos de uso

- Planificación de manipulación con pinzas: dado un vídeo de observación y una VGA de la acción deseada, el modelo predice el resultado visual y el contacto esperado, lo que permite evaluar acciones candidatas antes de ejecutarlas en un brazo robótico real.
- Control de manos diestras: el VCF sin indexación fija de dedos permite estimar regiones de contacto para manos con muchas articulaciones sin reentrenar por morfología.
- Robótica humanoide: al ser agnóstico al cuerpo, el mismo adaptador sirve para predecir consecuencias de acciones en plataformas humanoides sin ajuste específico.
- Simulación y aumentación de datos: generar rollouts sintéticos de vídeo y contacto para entrenar políticas downstream o aumentar datasets de manipulación escasos.
- Evaluación de políticas sin hardware: usar el modelo como simulador neuronal para estimar el éxito de una política antes de desplegarla en un robot físico.
- Aprendizaje a partir de vídeo humano: aprovechar corpus egocéntricos humanos (más diversos que los de manipulación controlada) para post-entrenar modelos del mundo transferibles a robots.
- Investigación en representaciones de acción: banco de pruebas para estudiar representaciones de acción-contacto compartidas entre morfologías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 0,1 GB, pero requiere cargar el modelo base Cosmos3-Nano (peso no especificado en la información disponible).
- GPU recomendadas: no disponible. Al tratarse de un backbone de difusión de vídeo, se espera que requiera GPU de datacenter, pero no se confirma en la información.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no se documentan en la información disponible; el autor remite al repositorio de código para carga e inferencia. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (world models robóticos cross-embodiment) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene el modelo completo: solo adaptadores LoRA y la cabeza de contacto; es imprescindible descargar el modelo base NVIDIA Cosmos3-Nano.
- Entrenado exclusivamente con vídeo egocéntrico humano: el rendimiento en morfologías robóticas reales puede degradarse respecto a datos de robot y no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinación visual y de contacto: al ser un modelo generativo de difusión, las predicciones de vídeo y contacto pueden ser plausibles pero incorrectas, lo que es crítico en control físico.
- No se documentan sesgos conocidos, cobertura idiomática ni limitaciones de contexto en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Cosmos3-Nano deben verificarse por separado antes de producción.
- Proyecto de investigación con pocas descargas (47) y sin likes: madurez y soporte limitados; conviene validar en el repositorio de código antes de integrarlo.
- No se especifican requisitos de hardware ni opciones de despliegue, lo que dificulta estimar costes de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/JiayiWuLeo/RobotZero
- Página del proyecto: https://jiayi-wu-leo.github.io/robotzero/
- Paper (arXiv): https://arxiv.org/abs/2612.03019
- Código (GitHub): https://github.com/jiayi-wu-umd/RobotZero
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
