# dronefreak/oknet-i-haze

## Resumen

OKNet es una red neuronal convolucional disenada para la restauracion de imagenes, en concreto para la eliminacion de niebla (dehazing) en una sola imagen. El modelo fue desarrollado por Yuning Cui y publicado en el paper "Omni-Kernel Network for Image Restoration" (AAAI 2024). Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que contiene los pesos originales del checkpoint entrenado sobre el dataset I-Haze de NTIRE 2018, junto con una copia en formato safetensors, un archivo de configuracion y una evaluacion independiente.

La arquitectura es una U-Net convolucional de tres escalas con salidas multiples (a 1/4, 1/2 y resolucion completa), donde el cuello de botella incorpora el modulo omni-kernel. Este modulo combina tres ramas: una rama de kernel grande con convoluciones depthwise de 63x63, 1x63 y 63x1; una rama global que repondera caracteristicas en el dominio de la frecuencia mediante atencion de canales basada en FFT y compuerta frecuencial; y una rama local de 1x1. Con solo 4,72 millones de parametros, el modelo logra un campo receptivo amplio al concentrar los kernels grandes en la resolucion mas baja.

El modelo es relevante para tareas de vision por computador que requieren limpieza de imagenes con niebla en entornos controlados o de laboratorio, aunque su entrenamiento sobre un conjunto muy reducido (35 pares de imagenes reales) limita su generalizacion. Es un checkpoint ligero y facil de desplegar en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OKNet (U-Net convolucional de tres escalas con modulo omni-kernel en el cuello de botella) |
| Parametros totales | 4.722.857 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors, pytorch (.pkl original) |

## Arquitectura y entrenamiento

OKNet emplea una arquitectura U-Net convolucional de tres escalas con estilo multi-entrada y multi-salida: devuelve tres salidas a resoluciones 1/4, 1/2 y completa, siendo la ultima el resultado final. El componente clave es el modulo omni-kernel, situado en el cuello de botella (la resolucion mas baja), que integra tres ramas paralelas. La rama de kernel grande aplica convoluciones depthwise de 63x63, 1x63 y 63x1 para capturar contexto espacial amplio con bajo coste computacional. La rama global usa atencion de canales basada en FFT y una etapa de compuerta frecuencial para reponderar caracteristicas en el dominio espectral. La rama local de 1x1 preserva detalles finos. Esta combinacion permite un campo receptivo amplio con solo 4,72M de parametros.

El checkpoint fue entrenado sobre el dataset I-Haze de NTIRE 2018, compuesto por 35 pares reales de imagenes con y sin niebla capturadas con una maquina de niebla, de los cuales las imagenes 31 a 35 se reservaron para test. No se documenta en la model card el numero de tokens ni la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision). El entrenamiento es supervisado imagen a imagen.

## Capacidades

- Eliminacion de niebla en imagenes individuales (single image dehazing): dada una imagen con niebla, genera una version limpia estimada.
- Restauracion de imagenes a resolucion completa: el modelo produce salidas a tres escalas y la final a resolucion original.
- Procesamiento de imagenes de cualquier tamano con padding reflectante a multiplos de 4 en los lados.
- Inferencia en modo evaluacion (eval) sin necesidad de ajuste fino.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de vision puro).
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision adicional, audio ni otras capacidades especiales.

## Casos de uso

- Restauracion de imagenes de laboratorio con niebla controlada: el modelo esta entrenado especificamente sobre el dataset I-Haze, por lo que es adecuado para limpiar imagenes capturadas en condiciones de niebla artificial similares a las del conjunto de entrenamiento, como las de experimentos con maquina de niebla.
- Preprocesado en pipelines de vision artificial: se puede aplicar como paso previo a tareas de deteccion, segmentacion o reconocimiento sobre imagenes con niebla, mejorando la visibilidad antes de alimentar otros modelos.
- Evaluacion comparativa de algoritmos de dehazing: al ser un checkpoint ligero (4,72M de parametros) y con licencia MIT, sirve como linea base reproducible en experimentos academicos de restauracion de imagen.
- Despliegue en GPU de consumo: su reducido tamano permite ejecutarlo en tarjetas graficas de gama media para prototipos y demostraciones en tiempo casi real, segun el tamano de imagen.
- Generacion de pares sinteticos de entrenamiento: el modelo puede usarse para producir versiones sin niebla de imagenes que luego sirvan como datos aumentados en el entrenamiento de otros sistemas de vision.
- Investigacion en arquitecturas convolucionales eficientes: el modulo omni-kernel y su combinacion de kernels grandes, atencion frecuencial y rama local son un caso de estudio para disenar redes de restauracion con pocos parametros.
- Integracion en aplicaciones de fotografia computacional: para usuarios que necesiten limpiar fotos con niebla en entornos controlados, el modelo puede integrarse en herramientas de posprocesado por lotes.

## Benchmarks y rendimiento

Resultados medidos por el espejo sobre las imagenes 31-35 de I-Haze (5 pares, resolucion completa):

| Metrica | Valor |
|---|---|
| PSNR (dB) | 21,72 |
| SSIM | 0,870 |

El README oficial no lista resultados por dataset (se encuentran en el paper AAAI, no transcritos en la model card). No se han publicado en la informacion disponible resultados comparativos con otros modelos en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para imagenes de tamano moderado (el modelo tiene 4,72M de parametros, aproximadamente 19 MB en FP32); la VRAM real dependera de la resolucion de la imagen de entrada y de los mapas de activacion intermedios.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en NVIDIA GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo (el codigo oficial se clona desde el repositorio de GitHub); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo). Se puede exportar a TorchScript o ONNX para despliegue en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo pequeno, la latencia sera baja en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

Comparativa con otros modelos de restauracion de la misma familia (datos del propio espejo, medidos con el codigo de evaluacion de los autores):

| Modelo | Entrenado en | Tarea | Parametros | Test set | PSNR / SSIM | Licencia |
|---|---|---|---|---|---|---|
| OKNet (este) | I-Haze | dehazing | 4,72M | I-Haze | 21,72 / 0,870 | MIT |
| ConvIR-S | I-Haze | dehazing | 5,53M | I-Haze | 21,95 / 0,888 | MIT |
| ConvIR-S | RESIDE-ITS | dehazing | 5,53M | SOTS indoor | 41,53 / 0,996 | MIT |
| ConvIR-S | NH-Haze | dehazing | 5,53M | NH-Haze | 20,65 / 0,806 | MIT |

ConvIR-S es otro modelo de restauracion de Yuning Cui, con un numero de parametros ligeramente superior (5,53M frente a 4,72M). En el conjunto I-Haze, ConvIR-S obtiene un PSNR de 21,95 y SSIM de 0,888, ligeramente por encima de OKNet (21,72 / 0,870). Ambos comparten licencia MIT y estan disponibles como espejos en Hugging Face.

## Limitaciones y advertencias

- Generalizacion limitada: el modelo se entreno sobre solo 35 pares de imagenes de I-Haze, capturadas con una unica configuracion de maquina de niebla; se espera un rendimiento pobre en otros tipos de niebla o condiciones atmosfericas no representadas.
- Riesgo de alucinacion visual: como todo modelo de restauracion, puede generar detalles inexistentes o distorsiones en zonas con niebla densa, especialmente fuera de la distribucion de entrenamiento.
- Sin soporte para texto ni idiomas: no es un modelo linguistico, por lo que no aplican capacidades multilingues ni de generacion de texto.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el modelo se distribuye como espejo no oficial; se recomienda verificar la procedencia y los terminos del repositorio original.
- Dependencia de codigo externo: la inferencia requiere clonar el repositorio oficial de GitHub (c-yn/OKNet) y usar su codigo de modelo; el espejo solo proporciona los pesos y la configuracion.
- Sin datos de benchmarks oficiales en la model card: los resultados presentados son mediciones del espejo, no del autor original, y no se han transcrito los del paper AAAI.
- Entrada limitada a imagenes RGB: no se documenta soporte para otros formatos o canales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/oknet-i-haze
- Paper: https://ojs.aaai.org/index.php/AAAI/article/view/27907 (Omni-Kernel Network for Image Restoration, AAAI 2024)
- Codigo oficial: https://github.com/c-yn/OKNet
- Dataset I-Haze (espejo): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Repositorio de pytorch-msssim (usado en la evaluacion): https://github.com/VainF/pytorch-msssim
