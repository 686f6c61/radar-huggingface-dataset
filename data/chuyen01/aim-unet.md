# chuyen01/AIM-UNet

## Resumen

AIM-UNet (Adaptive Inception U-Net with Selective Kernel Consistency) es un modelo de segmentación de imágenes médicas desarrollado por el autor de Hugging Face `chuyen01` (MT-Chuyen), orientado a la segmentación binaria de lesiones en ecografías de mama. Se trata de una red U-Net modificada que incorpora módulos AIM (Adaptive Inception Module) en las tres primeras etapas del encoder y un mecanismo de Selective Kernel adaptativo, entrenada sobre el dataset público BUSI (Breast Ultrasound Images).

El modelo resuelve una tarea concreta: delimitar la región de una lesión mamaria en una imagen de ecografía, produciendo una máscara binaria. Es relevante como referencia reproducible para investigación en segmentación médica, ya que publica resultados con validación cruzada de 5 folds (Dice 0,8314 ± 0,0125; IoU 0,7495 ± 0,0106) y libera pesos, código y demo en Colab bajo licencia MIT.

No es un modelo de lenguaje ni un modelo generativo: es una red convolucional de segmentación de imágenes. No dispone de parámetros de contexto, cuantización ni soporte multilingüe en el sentido habitual; su ámbito es exclusivamente la visión por computador aplicada a imagen médica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AIM-UNet (U-Net con Adaptive Inception Module en etapas 0-2 y Selective Kernel adaptativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (no aplica; tarea de visión) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch), distribuidos en GitHub Releases (`aimunet_busi_skc_fold{0-4}.pth`) |

## Arquitectura y entrenamiento

AIM-UNet es una variante de U-Net para segmentación binaria. Introduce módulos AIM (Adaptive Inception Module) en las etapas 0, 1 y 2 del encoder, combinados con un mecanismo Selective Kernel adaptativo que permite al modelo ponderar dinámicamente distintas escalas de recepción. La inicialización del backbone se realiza con pesos preentrenados en ImageNet.

El entrenamiento utiliza una función de pérdida compuesta por BCE (Binary Cross-Entropy) + Dice + SKC (Selective Kernel Consistency), con un peso `λ_α = 0.10` para el término SKC. El dataset de entrenamiento y evaluación es BUSI (Breast Ultrasound Images), y los resultados se reportan mediante validación cruzada de 5 folds, con un checkpoint independiente por fold. No se especifican en la información disponible el número de imágenes, la resolución de entrada ni el número de épocas.

## Capacidades

- Segmentación binaria de lesiones en ecografías de mama (máscara de lesión frente a fondo).
- Integración de módulos multi-escala (AIM) para capturar lesiones de tamaños heterogéneos.
- Consistencia entre ramas de Selective Kernel mediante la pérdida SKC, orientada a estabilizar la selección de escala.
- Entrenamiento y evaluación reproducibles con validación cruzada de 5 folds.
- Inferencia en PyTorch, con API de carga de checkpoint (`load_checkpoint`) y clase `AIMUNet`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en segmentación de lesiones mamarias: uso como baseline reproducible sobre BUSI para comparar arquitecturas U-Net con módulos de atención o multi-escala, gracias a los resultados por fold publicados.
- Preprocesado en pipelines de análisis de ecografías: generar máscaras de lesión que alimenten etapas posteriores (extracción de características, clasificación benigno/maligno) en un entorno de investigación.
- Docencia y formación: el repositorio incluye un notebook de Colab que permite ejecutar el modelo sin infraestructura propia, útil para demostrar segmentación médica con PyTorch.
- Validación de técnicas de consistencia multi-escala: el término SKC y los módulos AIM sirven como punto de partida para experimentos sobre selección adaptativa de kernels.
- Prototipado de herramientas de anotación asistida: el modelo puede pregenerar máscaras que un experto revise y corrija, reduciendo el tiempo de etiquetado en investigación.
- Reproducción de experimentos con validación cruzada: los cinco checkpoints permiten replicar el protocolo de 5 folds y analizar la varianza entre particiones.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre BUSI con validación cruzada de 5 folds:

| Metrica | Media ± Desviacion tipica |
|---|---|
| Dice | 0,8314 ± 0,0125 |
| IoU | 0,7495 ± 0,0106 |
| Precision | 0,8378 ± 0,0182 |
| Recall | 0,8576 ± 0,0221 |

No se han publicado en la información disponible comparaciones directas con otros modelos sobre el mismo protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser una U-Net de segmentación, es previsible que quepa en GPU de consumo, pero no se documenta la cifra.
- GPU recomendadas: no disponible. Para entrenamiento se recomienda una GPU con soporte CUDA; para inferencia, cualquier GPU compatible con PyTorch.
- Cabe en GPU de consumo: probablemente sí (arquitectura U-Net), aunque no se confirma en la documentación.
- Opciones de despliegue: PyTorch nativo (carga de checkpoints `.pth`); no se documentan exportaciones a ONNX, TensorRT, TorchScript ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables bajo el mismo protocolo (BUSI, 5 folds). Como referencia cualitativa, AIM-UNet se sitúa en la familia de U-Net y sus variantes (U-Net original, Attention U-Net, U-Net++), pero no se aportan métricas de estas alternativas en la documentación.

| Modelo | Parametros | Contexto | Rendimiento (Dice, BUSI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIM-UNet | no disponible | no aplica | 0,8314 ± 0,0125 | MIT | Pesos en GitHub Releases, código y Colab |
| U-Net | no disponible | no aplica | no disponible | no disponible | Implementaciones públicas múltiples |
| Attention U-Net | no disponible | no aplica | no disponible | no disponible | Implementaciones públicas múltiples |

## Limitaciones y advertencias

- No es un dispositivo médico: el autor indica explícitamente que es un prototipo de investigación y que debe validarse con datos locales antes de cualquier uso clínico.
- Entrenado únicamente sobre BUSI (ecografía mamaria); el rendimiento puede degradarse en otros equipos, protocolos de adquisición o poblaciones.
- Tarea limitada a segmentación binaria de lesión; no clasifica benigno/maligno ni proporciona diagnóstico.
- Riesgo de falsos positivos y negativos en lesiones de bajo contraste o bordes difusos, habitual en ecografía.
- Sesgos potenciales derivados de la distribución del dataset BUSI (demografía, equipos, criterios de anotación), no documentados.
- No se documentan el número de parámetros, la resolución de entrada ni los detalles del preprocesado, lo que dificulta la reproducibilidad exacta.
- Los pesos no se alojan en Hugging Face sino en GitHub Releases; la disponibilidad depende de ese repositorio.
- Licencia MIT permite uso comercial, pero la ausencia de validación clínica desaconseja cualquier aplicación en producción sanitaria sin estudios adicionales.
- No aplica a tareas de texto, agentes ni razonamiento; cualquier uso fuera de segmentación de imagen médica queda fuera de su ámbito previsto.

## Enlaces

- Hugging Face: https://huggingface.co/chuyen01/AIM-UNet
- Código: https://github.com/MT-Chuyen/AIM-UNet
- Pesos (5 folds): https://github.com/MT-Chuyen/AIM-UNet/releases/tag/v1.0.0
- Demo en Colab: https://colab.research.google.com/github/MT-Chuyen/AIM-UNet/blob/main/notebooks/AIMUNet_demo.ipynb
- Dataset BUSI: no disponible enlace directo en la información proporcionada
