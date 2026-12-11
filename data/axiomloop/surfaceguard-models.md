# Axiomloop/surfaceguard-models

## Resumen

SurfaceGuard Models (v4 Ensemble) es un conjunto de modelos de segmentación de imágenes orientado a la detección de anomalías en superficies industriales. Lo desarrolla Axiomloop, en el contexto de un proyecto vinculado al Indian Institute of Technology Madras, y se distribuye con licencia MIT. El repositorio agrupa tres arquitecturas complementarias que se combinan en un ensemble ponderado para producir máscaras de segmentación sobre imágenes de 128x800 píxeles con cuatro tipos de defecto.

El problema que aborda es el control de calidad visual en entornos de fabricación: identificar y localizar defectos superficiales (arañazos, manchas, grietas u otras anomalías) a nivel de píxel. Frente a un único modelo, el autor apuesta por un ensemble que combina una red entrenada desde cero (`ScratchResUNet` con bloques residuales y Squeeze-and-Excitation) con dos redes preentrenadas en ImageNet (`UnetPlusPlus` con encoder ResNet-34 y `FPN` con encoder ResNet-50), cada una con una cabeza auxiliar de clasificación.

La relevancia práctica del paquete reside en que no solo publica pesos, sino también la lógica de post-proceso: umbrales por clase, puerta de histéresis sobre la probabilidad máxima, área mínima y puerta de clasificación, todo almacenado en `ensemble_params.json`, además de Test-Time Augmentation con 4 volteos. Esto lo convierte en un artefacto de despliegue más que en un simple checkpoint. No es un modelo de lenguaje: no tiene parámetros en el sentido de un LLM ni ventana de contexto textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de segmentación: `ScratchResUNet` (residual + Squeeze-and-Excitation), `UnetPlusPlus` (encoder ResNet-34) y `FPN` (encoder ResNet-50) |
| Parametros totales | no disponible (tres redes; el repo ocupa 1,7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 128x800) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (visión; sin metadatos de idioma) |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch (repo de 1,7 GB); no se detalla safetensors ni GGUF |

## Arquitectura y entrenamiento

El ensemble integra tres ramas. La primera, `ScratchResUNet`, es una U-Net residual entrenada desde cero con bloques de Squeeze-and-Excitation y una cabeza auxiliar de clasificación. La segunda es `UnetPlusPlus` con encoder ResNet-34 preentrenado en ImageNet, también con cabeza auxiliar. La tercera es `FPN` con encoder ResNet-50 preentrenado en ImageNet y cabeza auxiliar. Las tres operan sobre imágenes de 128x800 píxeles y predicen máscaras para cuatro tipos de defecto.

La inferencia combina las salidas con pesos fijos (`0.20 * Scratch + 0.40 * UnetPlusPlus + 0.40 * FPN`) y aplica Test-Time Augmentation con 4 volteos. Sobre la probabilidad agregada se aplican umbrales por clase, una puerta de histéresis sobre el pico de probabilidad, un filtro de área mínima y una puerta de clasificación; todos estos parámetros se guardan en `ensemble_params.json`. La model card no detalla el volumen de tokens ni la composición del dataset de entrenamiento, ni menciona RLHF/DPO (no aplica a segmentación). El seguimiento de experimentos está publicado en un proyecto de Weights & Biases.

## Capacidades

- Segmentación semántica de defectos superficiales a nivel de píxel en imágenes industriales de 128x800.
- Clasificación auxiliar por imagen mediante las cabezas auxiliares de cada rama.
- Detección de cuatro tipos de defecto diferenciados (clases tratadas con umbrales independientes).
- Ensemble ponderado con TTA de 4 volteos para robustecer la predicción.
- Post-proceso configurable: umbral por clase, histéresis, área mínima y puerta de clasificación.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto: es exclusivamente visión.

## Casos de uso

- Control de calidad en línea de producción: el ensemble segmenta defectos en imágenes de 128x800 capturadas por cámaras industriales y devuelve máscaras por clase, lo que permite descartar piezas automáticamente.
- Inspección de superficies metálicas: la rama FPN con ResNet-50 aporta buena sensibilidad a texturas, y el post-proceso con área mínima filtra falsos positivos por ruido.
- Detección de arañazos y grietas en componentes: los umbrales por clase permiten ajustar la sensibilidad de cada tipo de defecto sin reentrenar.
- Integración en pipelines de visión existentes: al ser PyTorch puro con licencia MIT, se puede envolver en un servicio de inferencia y desplegar en GPU o CPU.
- Análisis offline de lotes históricos: el ensemble con TTA es adecuado para revisar imágenes ya almacenadas donde la latencia no es crítica.
- Prototipado e investigación: el repositorio incluye los parámetros de post-proceso y el registro de experimentos, lo que facilita reproducir y comparar variantes.
- Clasificación previa a la segmentación: la puerta de clasificación permite descartar imágenes sin defecto antes de ejecutar la segmentación completa.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (score, global_score, dice, f1_macro, pixel_acc). Se muestran las filas más representativas:

| Run | Score | Global score | Dice | F1 macro | Pixel acc |
|---|---|---|---|---|---|
| v4-3-fpn-resnet50 | 0,6896 | 0,7108 | 0,5480 | 0,7002 | 0,9955 |
| v4-1-scratch-resunet | 0,6742 | 0,6904 | 0,5495 | 0,6158 | 0,9944 |
| v3-B-unet-resnet34-up2 | 0,6732 | no disponible | 0,5654 | 0,5187 | 0,9943 |
| v4-ensemble-3models-tuned | 0,6650 | no disponible | 0,5324 | 0,7594 | no disponible |
| v4-2-unetpp-resnet34 | 0,6392 | 0,6882 | 0,4329 | 0,5622 | 0,9955 |
| v2-ensemble-tuned | 0,6483 | no disponible | 0,5172 | 0,5038 | no disponible |

El ensemble ajustado alcanza el mayor F1 macro (0,7594) pese a un Dice inferior al de la rama FPN individual, lo que sugiere un mejor equilibrio entre clases. La precisión por píxel es muy alta en todas las variantes (en torno a 0,99), un comportamiento típico en segmentación con fuerte desbalance de clases.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con tres redes de tamaño moderado (ResNet-34, ResNet-50 y una U-Net propia) y entradas de 128x800, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB, como RTX 3060/4060 o superiores; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 en adelante; con TTA de 4 volteos el coste se multiplica por cuatro.
- Despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a visión). Se puede servir con TorchServe, FastAPI o Triton.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Contexto/idioma | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard v4 Ensemble | Ensemble segmentación (ResUNet + Unet++ + FPN) | 128x800 | MIT | no aplica | Hugging Face |
| U-Net con encoder ResNet (genérico) | Segmentación | variable | según implementación | no aplica | amplia |
| FPN con ResNet-50 (torchvision) | Detección/segmentación | variable | BSD-3 | no aplica | torchvision |
| Segment Anything (SAM) | Segmentación promptable | variable | Apache 2.0 | no aplica | Meta |

No se dispone de comparativas cuantitativas frente a estos modelos en la información proporcionada; la comparación es estructural, no de rendimiento.

## Limitaciones y advertencias

- Entrenado para cuatro tipos de defecto concretos; no generaliza a otras clases sin reentrenamiento.
- Resolución de entrada fija de 128x800; otras resoluciones requieren redimensionado y pueden degradar la precisión.
- El Dice global es moderado (en torno a 0,53-0,57), lo que indica dificultad en la delimitación fina de defectos pequeños.
- Riesgo de falsos positivos y negativos según el umbral; el post-proceso depende de `ensemble_params.json` y debe calibrarse por dominio.
- No hay información sobre sesgos del dataset ni sobre su composición, lo que limita la evaluación de robustez.
- Licencia MIT permite uso comercial, pero conviene verificar la procedencia de los pesos preentrenados en ImageNet de las ramas Unet++ y FPN.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación externa ni comunidad.
- No es un modelo de lenguaje; cualquier expectativa de generación de texto, tool calling o agentes es inaplicable.

## Enlaces

- Hugging Face: https://huggingface.co/Axiomloop/surfaceguard-models
- Proyecto W&B: https://wandb.ai/axiomloops-indian-institute-of-technology-madras/24f3002363-t32026
