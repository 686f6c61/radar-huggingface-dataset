# madhavbiplov/laya-snake-mlx

## Resumen

Snake · balanced (multilingual) es un modelo de decisión tipada ("typed-decision") construido sobre la arquitectura Laya y publicado por el usuario madhavbiplov. No es un modelo generativo al uso: en lugar de producir tokens de texto, recibe un texto y un conjunto de preguntas con opciones predefinidas, y devuelve directamente la opción elegida para cada pregunta junto con una probabilidad calibrada, en un único forward pass y con cero tokens generados. El modelo es un fine-tune mediante LoRA del checkpoint base aac6fef/laya-multilingual-mlx, entrenado en una Mac con Apple Silicon en unos 18 minutos.

Su propósito concreto es resolver el problema de seleccionar el siguiente movimiento en el juego de la serpiente (Snake) sobre un tablero, eligiendo entre las opciones UP, DOWN, LEFT y RIGHT bajo las instrucciones de permanecer dentro del tablero, no chocar con la serpiente y tomar el camino más corto y seguro hacia la comida. Es relevante como ejemplo de una familia de modelos que sustituyen la generación autoregresiva por clasificación de decisiones con probabilidades calibradas, lo que reduce la latencia y facilita la integración en bucles de control o agentes.

El checkpoint se distribuye en formato safetensors con la librería laya-mlx para Apple Silicon, y según la model card los mismos ficheros pueden cargarse con el paquete PyTorch upstream laya en Linux y NVIDIA, además de poder exportarse a ONNX mediante LayaStudio. La licencia es Apache-2.0. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Laya (modelo de decisión tipada; no se detalla la arquitectura interna de la red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 durante el entrenamiento) |
| Idiomas soportados | no disponible (el nombre del checkpoint indica "multilingual") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,7 GB); exportación a ONNX disponible vía LayaStudio |

## Arquitectura y entrenamiento

El modelo se basa en Laya, un framework de decisión tipada desarrollado por Convai Innovations en el que la entrada combina el texto a clasificar con las instrucciones y los textos de las opciones de cada pregunta. La salida es una distribución de probabilidad sobre las opciones de cada pregunta, calibrada mediante un objetivo "proper" (probabilistic proper scoring rule), sin decodificación autoregresiva. La model card no especifica el número de capas, dimensión oculta ni el mecanismo de atención del backbone subyacente.

El fine-tune se realizó con LayaStudio sobre aac6fef/laya-multilingual-mlx mediante LoRA con rango 16, alpha 32, dropout 0,05 y 4 capas completas entrenadas, además de una cabeza de clasificación con dropout 0,1. Se usaron 4 épocas, batch size 8 con acumulación de gradiente 2, learning rate 2e-4 para el cuerpo y 1e-4 para la cabeza, weight decay 0,01, warmup del 6 %, recorte de norma de gradiente en 1,0, precisión bfloat16 y semilla 13, con parada temprana de paciencia 2 (mejor época: la 3). El conjunto de entrenamiento consta de 2.339 decisiones y el modelo aplica una temperatura de 1,3116 específica para preguntas de tipo elección con entre 3 y 5 opciones. El dataset tiene hash SHA-256 970a6be8b1b458204b95fa747c66b4c527512bdf373f549f88d97391243cd24a y el entrenamiento finalizó el 2026-09-23.

## Capacidades

- Clasificación de decisiones con opciones cerradas: responde a preguntas de tipo "choice" eligiendo una de las opciones definidas en el JSON de preguntas.
- Probabilidades calibradas: devuelve estimaciones de confianza con error de calibración (ECE) de 0,002 en el split de test.
- Inferencia en un único forward pass sin generación de tokens, lo que reduce la latencia frente a modelos generativos.
- Soporte multilingüe heredado del modelo base (según el nombre del checkpoint; no se detalla la lista de idiomas).
- Tarea específica de política de movimiento en Snake: evalúa el tablero descrito en el texto y selecciona UP, DOWN, LEFT o RIGHT.
- Integración con el ecosistema Laya: carga mediante laya-mlx en Apple Silicon y mediante el paquete PyTorch laya en Linux/NVIDIA; exportación a ONNX con LayaStudio.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Control de agentes en el juego Snake: el modelo actúa como política de decisión que, dado un estado del tablero en texto, elige el siguiente movimiento con una probabilidad asociada, adecuado por su baja latencia y su calibración para umbrales de confianza.
- Evaluación de frameworks de decisión tipada: sirve como caso de referencia para comparar Laya frente a enfoques generativos en tareas de clasificación con opciones, gracias a las métricas publicadas (exactitud, ECE, log loss, Brier).
- Prototipado en Apple Silicon: al entrenarse y ejecutarse con laya-mlx en una Mac, permite iterar rápidamente en flujos de investigación sin GPU dedicada.
- Integración en pipelines de decisión con umbrales: la calibración (ECE 0,002) permite usar la probabilidad de salida para derivar acciones o derivar a revisión humana cuando la confianza es baja.
- Despliegue en producción multiplataforma: los mismos pesos se cargan en PyTorch sobre Linux/NVIDIA o se exportan a ONNX, lo que facilita servir el modelo en infraestructura heterogénea.
- Docencia y demostración de fine-tuning eficiente: con 2.339 decisiones de entrenamiento y 18 minutos de cómputo en una Mac, es un ejemplo reproducible de adaptación LoRA con evaluación estadística rigurosa (intervalos de Wilson, test de McNemar).

## Benchmarks y rendimiento

Resultados medidos por el autor en el split de test retenido (600 decisiones), comparando el modelo base con este fine-tune:

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Exactitud | 15,8 % | 98,8 % [97,6 %–99,4 %] |
| Error de calibración (ECE) | 0,246 | 0,002 |
| Log loss | 1,607 | 0,047 |
| Brier score | 0,865 | 0,021 |
| Decisiones evaluadas | 600 | 600 |

El fine-tune corrigió 500 decisiones de test que el modelo base fallaba y rompió 2 que acertaba (test exacto de McNemar, p < 0,001). Los intervalos de exactitud son intervalos de Wilson. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,7 GB, pero el recuento de parámetros no está verificado y no debe inferirse de ese dato.
- GPU recomendadas: no se especifican. El modelo está empaquetado para Apple Silicon (laya-mlx) y puede cargarse con el paquete PyTorch laya en Linux y NVIDIA.
- Compatibilidad con GPU de consumo: probable en Apple Silicon de consumo según el flujo de entrenamiento descrito (Mac con Apple Silicon, 18 minutos); no se detallan modelos concretos de GPU NVIDIA ni requisitos mínimos.
- Opciones de despliegue: laya-mlx (Apple Silicon), paquete PyTorch laya (Linux/NVIDIA), exportación a ONNX vía LayaStudio y distribución mediante systemonemodels (systemone pull biplov/snake-balanced-multilingual).
- Latencia y throughput: no disponibles; la model card destaca cero tokens generados y un único forward pass, pero no publica cifras de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de decisión tipada en la documentación proporcionada. La única comparación disponible es con su propio modelo base:

| Modelo | Parametros | Contexto | Exactitud (test) | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| laya-snake-mlx (este modelo) | no disponible | no disponible | 98,8 % | 0,002 | Apache-2.0 | Hugging Face, systemonemodels |
| aac6fef/laya-multilingual-mlx (base) | no disponible | no disponible | 15,8 % | 0,246 | Apache-2.0 (heredada) | Hugging Face |

## Limitaciones y advertencias

- Modelo de tarea única: está ajustado para responder exactamente a las preguntas definidas en questions.json (movimiento en Snake). Cambiar las instrucciones o los textos de las opciones altera la tarea para la que fue entrenado y degrada el rendimiento.
- No es un modelo generativo: no produce texto libre, código ni razonamiento en lenguaje natural; solo devuelve opciones de un conjunto cerrado.
- Sesgos conocidos: no documentados. Al entrenarse con 2.339 decisiones de un dominio concreto (Snake), puede no generalizar a variantes del juego, tamaños de tablero o convenciones distintas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la calibración medida (ECE 0,002) corresponde al split de test del autor y podría no trasladarse a distribuciones de entrada distintas.
- Idiomas: el checkpoint se etiqueta como multilingüe, pero no se detalla la cobertura ni se han publicado evaluaciones por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; la model card exige mantener la atribución a Convai Innovations por los pesos preentrenados de Laya.
- Cifras de rendimiento autopublicadas: las métricas proceden del autor y no han sido replicadas de forma independiente; el modelo tiene 0 descargas y 1 like en el momento de la consulta.
- Fecha de creación inusual (2026-09-22): conviene verificar la procedencia y la integridad de los ficheros antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madhavbiplov/laya-snake-mlx
- Modelo base: https://huggingface.co/aac6fef/laya-multilingual-mlx
- Repositorio de Laya: https://github.com/NandhaKishorM/laya
- LayaStudio: https://github.com/biplovgautam/LayaStudio
- LayaStudio (web): https://layastudio.biplovgautam.com.np/
- Distribución systemonemodels: https://systemonemodels.tech/biplov
