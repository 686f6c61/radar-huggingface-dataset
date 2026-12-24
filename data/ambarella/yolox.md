# Ambarella/YOLOX

## Resumen

Ambarella/YOLOX es un repositorio de Hugging Face que publica la variante pequeña YOLOX-S de un detector de objetos de una sola etapa, en formato binario optimizado para los SoC vision de Ambarella (N1-655, X7, CV7, CV72 y CV75), junto con los pesos PyTorch de referencia. El modelo original YOLOX lo desarrolló Megvii-BaseDetection y se describe en el paper "YOLOX: Exceeding YOLO Series in 2021" (arXiv:2107.08430), entrenado sobre COCO 2017 con resolución de entrada 3x640x640.

YOLOX moderniza la detección de objetos one-stage con un diseño anchor-free y cabezas desacopladas de clasificación y regresión, lo que mejora la precisión y la velocidad de convergencia frente a las generaciones anteriores de YOLO. La variante Small está pensada para inferencia en tiempo real de baja latencia en videovigilancia, robótica y despliegue en el borde.

Su relevancia actual para desarrolladores e investigadores es práctica: permite descargar pesos de detección listos para los aceleradores de Ambarella (SDK Cooper 3.0.0 y Cooper Foundry 3.0) sin pasar por el entrenamiento, y usar la implementación de referencia de Megvii para reevaluar o reentrenar el modelo. No es un modelo de lenguaje ni un modelo multimodal: es un detector de objetos puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-S: detector de objetos one-stage, anchor-free, con cabezas desacopladas de clasificación y regresión (backbone y neck no detallados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 3x640x640 píxeles) |
| Tipos de cuantizacion | no disponible; el repo ofrece dos variantes por SoC: "Amba_optimized" y "Activation_fp16" (binarios propietarios) |
| Idiomas soportados | no aplica (detección de objetos, sin procesamiento de lenguaje) |
| Licencia | no disponible (la model card no indica licencia del repo; la implementación de referencia de Megvii-BaseDetection tiene licencia Apache-2.0) |
| Formato de pesos | binarios propietarios por SoC (.bin) y pesos PyTorch originales (.pth) enlazados externamente |

## Arquitectura y entrenamiento

YOLOX-S es un detector de una sola etapa sin anchors. En lugar de predefinir cajas ancla, asigna directamente cada ubicación a un objetivo, y separa la predicción de clase de la regresión de coordenadas en cabezas independientes, lo que reduce la interferencia entre ambas tareas y acelera la convergencia. La card no detalla la arquitectura interna del backbone ni el número de capas.

El entrenamiento se realizó sobre el conjunto COCO 2017 (detección), con entrada de 3x640x640. La card no informa del número de épocas, la composición del dataset, el uso de RLHF/DPO (no aplica a un detector) ni innovaciones adicionales como decodificación especulativa o atención lineal, que no tienen sentido en este tipo de modelo. Las variantes publicadas para Ambarella son conversiones de los pesos originales (yolox_s.pth) a binarios optimizados para cada SoC, con dos modos de compresión ("Amba_optimized" y activaciones en fp16).

## Capacidades

- Detección de objetos de 80 categorías de COCO en imágenes y fotogramas de vídeo.
- Inferencia de baja latencia orientada a tiempo real, con entrada 3x640x640.
- Ejecución en hardware especifico de Ambarella (SoC N1-655, X7, CV7, CV72 y CV75) mediante SDK Cooper 3.0.0 y Cooper Foundry 3.0.
- Dos modos de despliegue por dispositivo: binario "Amba_optimized" y binario con activaciones en fp16 ("Activation_fp16").
- No dispone de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, modo "thinking", visión multimodal, audio ni generación de texto.

## Casos de uso

- Videovigilancia en camera IP con SoC Ambarella: el detector procesa fotogramas de 640x640 en el propio dispositivo, sin subir la imagen a la nube, usando el binario correspondiente a N1-655, X7, CV7, CV72 o CV75.
- Dash cams y camaras de accion: las variantes ligeras YOLOX-S se pueden ejecutar en los SoC consumer de Ambarella con latencia reducida para detectar vehiculos, peatones o senales.
- Robotica de bajo coste: deteccion de obstaculos y objetos sobre un modulo de vision integrado, aprovechando el modelo anchor-free para no depender de cajas ancla especificas del entorno.
- Analisis de aforo y conteo de personas: detección de personas por fotograma en sistemas de contabilidad de ocupacion, con procesado en el borde para cumplir requisitos de privacidad.
- Automatizacion industrial: inspeccion visual y localizacion de piezas en lineas de produccion con un detector ligero y reproducible sobre hardware dedicado.
- Investigacion comparativa de detectores: uso de la implementación de referencia Megvii y de los pesos yolox_s.pth para reproducir experimentos o reentrenar sobre un dataset propio antes de exportar a Ambarella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La deployment principal es sobre SoC Ambarella N1-655, X7, CV7, CV72 y CV75 con los binarios del repositorio; no se indica el consumo de memoria ni las metricas de latencia.
- VRAM estimada para ejecutar la variante PyTorch YOLOX-S en GPU: no disponible en la información proporcionada.
- GPUs recomendadas: no disponible; al ser un detector ligero, en la práctica puede ejecutarse en GPU consumer (RTX 4090, etc.) con la implementación de Megvii, pero el repo no documenta los requisitos.
- Cabe en GPU consumer: no confirmado por la información disponible.
- Opciones de despliegue: Cooper SDK 3.0.0 y Cooper Foundry 3.0 para hardware Ambarella; implementación de referencia PyTorch de Megvii-BaseDetection para entrenamiento e inferencia en GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ambarella/YOLOX (YOLOX-S) | Detector one-stage anchor-free | 3x640x640 | No disponible en la card | Hugging Face y binarios Ambarella |
| YOLOX original (Megvii) | Detector one-stage anchor-free | 3x640x640 (misma familia) | Apache-2.0 (repo) | GitHub Megvii y release yolox_s.pth |
| YOLOv5 | Detector one-stage anchor-based | Entrada configurable | No disponible en la info | No disponible (no presente en la informacion) |
| no disponible | - | - | - | - |

El único benchmark comparativo citable de la informacion disponible es la afirmacion del paper YOLOX sobre superar a la serie YOLO en 2021; no hay numeros concretos en la info proporcionada. La diferencia clave frente a "YOLOX original" es la conversion a binarios propietarios para los SoC Ambarella.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: cualquier evaluacion como tal no aplica.
- La licencia no está declarada en la model card; antes de un uso comercial hay que verificar la licencia del repo Ambarella/YOLOX y la del código de referencia de Megvii (Apache-2.0).
- Los binarios .bin solo funcionan en los SoC Ambarella indicados (N1-655, X7, CV7, CV72, CV75) con las versiones de SDK Cooper 3.0.0 / Cooper Foundry 3.0; no son portables a otra plataforma.
- No se informan métricas de precisión, latencia ni consumo; el despliegue en producción requiere medir y validar en el hardware final.
- Al ser un detector entrenado sobre COCO, las clases están limitadas a las 80 categorías del dataset; no se documenta el rendimiento en escenarios fuera de dominio.
- Riesgo de falsos positivos y negativos propio de cualquier detector one-stage, no cuantificado en la información disponible.
- No hay pipeline declarado en Hugging Face ni idiomas; no existe una API estándar de transformers para carga directa.
- Los pesos PyTorch se enlazan a un release externo de GitHub; la trazabilidad de integridad depende de ese enlace.

## Enlaces

- Hugging Face: https://huggingface.co/Ambarella/YOLOX
- Paper YOLOX: https://arxiv.org/abs/2107.08430
- Repositorio de referencia: https://github.com/Megvii-BaseDetection/YOLOX
- Pesos originales YOLOX-S: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_s.pth
- Dataset COCO: https://cocodataset.org/#home
- Web de Ambarella: https://www.ambarella.com/
- Wikipedia de Ambarella: https://en.wikipedia.org/wiki/Ambarella_Inc.
- Investor relations de Ambarella: https://investor.ambarella.com/
