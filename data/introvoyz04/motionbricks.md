# introvoyz04/MotionBricks

## Resumen

MotionBricks es un sistema de generación de movimiento en tiempo real para robots humanoides y personajes humanos, desarrollado por NVIDIA (NVlabs). El modelo toma como entrada las poses recientes de un personaje y las poses objetivo que debe alcanzar, y genera la trayectoria de movimiento que las conecta. La innovación principal son las "Smart Primitives", que convierten poses objetivo en bloques reutilizables para navegación e interacción con objetos sin necesidad de reentrenar el modelo.

El repositorio contiene pesos pretrained en formato SafeTensors para dos familias de modelos: SOMA (movimiento humano sobre el esqueleto SOMA) y Unitree G1 (movimiento para el robot humanoide Unitree G1). Cada familia emplea tres redes que trabajan conjuntamente. No se trata de un modelo Transformer estándar de `from_pretrained`, sino de un paquete de pesos e inferencia con metadatos, orientado a despliegue mediante exportación a ONNX y ejecución con TensorRT (requiere GPU NVIDIA).

Es relevante ahora porque aborda la generación de movimiento condicionada por pose con latencia de tiempo real, un requisito crítico para animación procedural y control de robots humanoides. El software acompañante incluye demos para SOMA y Unitree G1 construidas con Newton y Warp, además de herramientas para crear primitivas y escenas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de generación de movimiento condicionada por pose (tres redes por familia); no es un Transformer estándar |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionada por poses recientes y poses objetivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | NVIDIA Open Model Agreement (pesos); Apache 2.0 (software); NVIDIA Sample Data Evaluation License (muestras de movimiento) |
| Formato de pesos | SafeTensors (exportable a ONNX) |

## Arquitectura y entrenamiento

Cada familia de modelos (SOMA y G1) utiliza tres redes que operan conjuntamente para generar el movimiento que conecta las poses recientes con las poses objetivo. El sistema se apoya en "Smart Primitives", un mecanismo que transforma poses objetivo en bloques reutilizables para navegación e interacción con objetos sin reentrenamiento. El repositorio no incluye el pipeline de entrenamiento ni el dataset completo; los paquetes contienen únicamente pesos y metadatos de inferencia, no el estado del optimizador ni del bucle de entrenamiento necesario para reanudar los entrenamientos originales.

No se dispone de información sobre el número de tokens o datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. El software acompañante está construido con Newton y Warp, y el runtime de demostración con TensorRT requiere una GPU NVIDIA. El paquete G1 no incluye el banco de movimiento de demostración original (`out/G1-clip.ckpt`).

## Capacidades

- Generación de movimiento en tiempo real para robots humanoides y personajes humanos.
- Generación condicionada por pose: conecta poses recientes con poses objetivo.
- Smart Primitives: conversión de poses objetivo en bloques reutilizables para navegación e interacción con objetos sin reentrenar.
- Soporte para dos familias de modelos: SOMA (esqueleto humano) y Unitree G1 (robot humanoide).
- Herramientas para crear primitivas y escenas propias.
- Exportación a ONNX y ejecución con TensorRT en GPU NVIDIA.
- No es un modelo de lenguaje: no dispone de generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Animación procedural de personajes: el modelo genera el movimiento intermedio entre poses clave sobre el esqueleto SOMA, útil para animación en tiempo real sin captura de movimiento adicional.
- Control de robots humanoides Unitree G1: genera las trayectorias de movimiento que el robot debe seguir, que luego se ejecutan mediante un controlador de seguimiento separado.
- Navegación de robots: las Smart Primitives permiten construir trayectorias de navegación reutilizables a partir de poses objetivo sin reentrenar el modelo.
- Interacción con objetos: las primitivas permiten representar poses de interacción (alcanzar, agarrar) reutilizables en distintas escenas.
- Prototipado de escenas y demos: el software incluye demos con Newton y Warp y herramientas para crear escenas propias, adecuado para experimentación e investigación.
- Investigación en generación de movimiento: los pesos pretrained y la exportación a ONNX permiten integrar el modelo en pipelines de investigación sobre animación y robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 1,6 GB, lo que da una cota inferior orientativa del espacio en disco de los pesos, pero no se especifica el consumo de VRAM en inferencia.
- GPU recomendadas: no disponible. El runtime de demostración con TensorRT requiere una GPU NVIDIA.
- Compatibilidad con GPU de consumo: no disponible; depende de la GPU NVIDIA concreta y del runtime TensorRT.
- Opciones de despliegue: exportación a ONNX y ejecución con TensorRT; el software incluye modelos ONNX listos para usar en las demos.
- Latencia y throughput: se indica generación de movimiento en tiempo real, sin cifras concretas de latencia o throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. MotionBricks pertenece a la categoría de generación de movimiento condicionada por pose para animación y robótica, pero no se han facilitado datos de alternativas para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- MotionBricks genera movimiento, no un controlador para un robot físico. Ejecutarlo en hardware requiere un controlador de seguimiento separado, comprobaciones de límites del robot y validación de seguridad.
- Los pesos SOMA y G1 no son intercambiables; cada familia requiere su carpeta correspondiente.
- Los paquetes no son modelos `from_pretrained` de Transformers y no incluyen pipeline de entrenamiento ni el dataset completo.
- El paquete G1 no incluye el banco de movimiento de demostración original (`out/G1-clip.ckpt`).
- El repositorio no incluye las muestras de movimiento ni el dataset de entrenamiento.
- La licencia de los pesos (NVIDIA Open Model Agreement) permite uso comercial y redistribución de modelos modificados sujeto a sus términos, pero no sustituye los términos del software, los datos de muestra ni los activos de terceros.
- Las muestras de movimiento BONES y sus derivados usan la NVIDIA Sample Data Evaluation License, restringida a evaluación y prueba internas de tecnologías NVIDIA.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica a un modelo de generación de movimiento) ni limitaciones de idioma.
- No se dispone de información sobre el número de parámetros ni sobre el consumo de recursos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/introvoyz04/MotionBricks
- Página del proyecto: https://nvlabs.github.io/motionbricks/
- Paper: https://arxiv.org/abs/2604.24833
- Software MotionBricks: https://github.com/NVlabs/motionbricks
- Licencia del software: https://github.com/NVlabs/motionbricks/blob/main/LICENSE
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Licencia de muestras de movimiento: https://github.com/NVlabs/motionbricks/blob/main/assets/motions/LICENSE.txt
- Aviso de muestras: https://github.com/NVlabs/motionbricks/blob/main/assets/motions/README.md
- Manifest SOMA: https://huggingface.co/nvidia/MotionBricks/blob/main/soma/manifest.json
- Checksums SOMA: https://huggingface.co/nvidia/MotionBricks/blob/main/soma/SHA256SUMS
- Manifest G1: https://huggingface.co/nvidia/MotionBricks/blob/main/g1/manifest.json
- Checksums G1: https://huggingface.co/nvidia/MotionBricks/blob/main/g1/SHA256SUMS
