# mikelmh025/human-ai-classification-errors

## Resumen

El repositorio `mikelmh025/human-ai-classification-errors` reúne 65 clasificadores de imágenes CIFAR-10 recuperados del archivo experimental del estudio "Human and AI Perceptual Differences in Image Classification Errors" (Liu, Wei, Liu y Davis, AAAI 2025). El paquete no contiene un modelo único, sino una colección de checkpoints entrenados con 13 métodos distintos de aprendizaje con etiquetas ruidosas (CORES, CE, PLS, F-Div, GCE, FW, PeerLoss, BW, NLS, CAL, Co-teaching+, JoCoR y Co-teaching) sobre cinco configuraciones de arquitectura y anotación.

El objetivo del material es permitir la reproducción y el análisis de cómo los modelos clasifican erróneamente imágenes cuando se entrenan con anotaciones humanas ruidosas (CIFAR-10N), comparando esos errores con la percepción humana. Los checkpoints se distribuyen en formato SafeTensors y el repositorio ocupa 5,0 GB. Es un recurso de investigación, no un modelo listo para producción: las softmax pueden estar mal calibradas y el paquete no concede licencia adicional sobre los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (39 checkpoints), VGG11 (13), Inception v3 (13) |
| Parametros totales | no disponible (varía por arquitectura; el repo pesa 5,0 GB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes de 32 × 32) |
| Tipos de cuantizacion | no disponible (checkpoints en FP32) |
| Idiomas soportados | no aplica (visión por computador) |
| Licencia | no disponible (el paquete no concede licencia adicional) |
| Formato de pesos | SafeTensors (.safetensors) |

## Arquitectura y entrenamiento

Los 65 clasificadores se organizan en cinco carpetas: `rand1/`, `rand2/` y `rand3/` (ResNet-34, primera, segunda y tercera anotación respectivamente), `vgg/` (VGG11, primera anotación) e `inception/` (Inception v3, primera anotación). Cada carpeta contiene 13 ficheros correspondientes a los métodos CORES, CE, PLS, F-Div, GCE, FW, PeerLoss, BW, NLS, CAL, Co-teaching+, JoCoR y Co-teaching. Las arquitecturas usan capas de entrada específicas para CIFAR y el cargador `modeling.py` reconstruye cada una.

El entrenamiento parte de CIFAR-10 con las anotaciones humanas ruidosas de CIFAR-10N (procedentes de CIFAR-N). El estudio reservó 10.000 de las 50.000 imágenes de entrenamiento como conjunto de validación, usando las últimas 10.000 posiciones de `numpy.random.RandomState(233).permutation(50000)`; el split de test estándar de CIFAR-10 es independiente. No se detalla el número de épocas, hiperparámetros ni si hubo fases de RLHF o ajuste fino adicional. El baseline de entropía cruzada `rand1/ce.safetensors` clasificó correctamente 8.496 de las 10.000 imágenes de validación.

## Capacidades

- Clasificación de imágenes en las 10 clases de CIFAR-10: airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck.
- Salida de etiqueta predicha y puntuación softmax máxima.
- Evaluación comparativa de 13 métodos de aprendizaje con etiquetas ruidosas sobre una misma arquitectura.
- Análisis de errores de percepción humano-IA mediante el dataset emparejado de votos y confidencias.
- No dispone de tool calling, agentes, capacidades multilingües ni modos de razonamiento; es un clasificador puro.
- Preprocesado incluido en `predict.py`: redimensionado a 32 × 32, escalado a [0, 1] y normalización por canal con media (0,4914, 0,4822, 0,4465) y desviación (0,2023, 0,1994, 0,2010).

## Casos de uso

- Investigación en aprendizaje con etiquetas ruidosas: comparar el comportamiento de 13 métodos (CE, Co-teaching+, JoCoR, PeerLoss, etc.) bajo las mismas condiciones de datos, usando el manifiesto y los scripts de verificación incluidos.
- Reproducción de resultados académicos: los checkpoints permiten replicar las decisiones top-1 del archivo original con un 99,9955 % de acuerdo (649.971 de 650.000 decisiones), lo que facilita validar estudios previos.
- Estudio de percepción humano-IA: cruzar las predicciones de los modelos con el dataset emparejado de votos humanos para analizar discrepancias y sesgos en la clasificación de imágenes ambiguas.
- Análisis de calibración de confianza: medir la fiabilidad de las probabilidades softmax con el error absoluto medio de confianza documentado (0,00002043), útil para diseñar métodos de detección de errores.
- Docencia y formación: usar el baseline `rand1/ce.safetensors` y el script `predict.py` como ejemplo mínimo de inferencia SafeTensors en PyTorch sobre imágenes CIFAR.
- Auditoría de métodos de robustez frente a ruido: evaluar en un entorno controlado qué estrategia de entrenamiento produce menos errores sistemáticos en clases concretas.
- Análisis de sensibilidad a la anotación: comparar `rand1/`, `rand2/` y `rand3/` para medir cuánto varía el rendimiento según el conjunto de anotaciones humanas empleado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos son los del propio estudio:

| Metrica | Valor |
|---|---|
| Aciertos del baseline CE (rand1/ce) en validación | 8.496 / 10.000 |
| Acuerdo top-1 con el archivo (FP32, todos los checkpoints) | 649.971 / 650.000 (99,9955 %) |
| Diferencias en ResNet-34 (39 checkpoints) | 0 / 390.000 |
| Diferencias en VGG11 | 18 / 130.000 |
| Diferencias en Inception v3 | 11 / 130.000 |
| Error absoluto medio de confianza | 0,00002043 |
| Error absoluto máximo de confianza | 0,00675941 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 5,0 GB, pero se recomienda descargar un único checkpoint (~7-21 MB en FP32 según arquitectura ResNet-34, VGG11 o Inception v3, con capas de entrada CIFAR reducidas), por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU compatible con PyTorch (RTX 3060, RTX 4090, A100, H100); también funciona en CPU, dado el tamaño reducido de los modelos y las imágenes de 32 × 32.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con `modeling.py` y `predict.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible; el estudio no publica mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mikelmh025/human-ai-classification-errors | no disponible (ResNet-34, VGG11, Inception v3) | no aplica | 8.496 / 10.000 (CE baseline) | no disponible | Hugging Face |
| ResNet-34 estándar en CIFAR-10 | ~21,3 M | no aplica | ~93-95 % top-1 (referencia pública) | MIT (torchvision) | torchvision |
| VGG11 estándar en CIFAR-10 | ~132,9 M | no aplica | ~92-93 % top-1 (referencia pública) | MIT (torchvision) | torchvision |
| Inception v3 estándar en CIFAR-10 | ~23,8 M | no aplica | ~93-94 % top-1 (referencia pública) | MIT (torchvision) | torchvision |

Las cifras de referencia de torchvision son orientativas; este repositorio se centra en el estudio de etiquetas ruidosas y no publica resultados estándar comparables.

## Limitaciones y advertencias

- Investigación, no producción: el paquete está pensado para estudiar errores de clasificación con etiquetas ruidosas; no se ha validado para uso comercial ni en dominios distintos de CIFAR-10.
- Calibración: la model card advierte que las softmax pueden estar mal calibradas, especialmente fuera de CIFAR-10.
- Validez de la verificación: las comprobaciones de reproducción (acuerdo del 99,9955 %) miden consistencia con el archivo, no rendimiento en imágenes nuevas ni una historia de entrenamiento única.
- Datos correlacionados: una misma imagen contribuye con múltiples decisiones correlacionadas (votos y confidencias), por lo que las métricas agregadas deben interpretarse con cuidado.
- Casos idénticos: los archivos VGG CE y F-Div tienen clases predichas idénticas y puntuaciones ligeramente distintas; no son comparaciones independientes.
- Ausencia de información: no se incluyen estado del optimizador, imágenes fuente ni información de anotadores; la licencia no está especificada y los datasets originales mantienen sus propios términos.
- Idioma y contexto: no aplica como modelo generativo; no hay ventana de contexto ni soporte multilingüe.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/mikelmh025/human-ai-classification-errors
- Hugging Face (dataset emparejado): https://huggingface.co/datasets/mikelmh025/human-ai-classification-errors
- Paper (AAAI 2025): https://doi.org/10.1609/aaai.v39i13.33568
- Proyecto: https://mikelmh025.github.io/Minghao-web-page/labs/human-ai-perception/
- Código: https://github.com/mikelmh025/human-ai-classification-errors
- CIFAR-N: https://github.com/UCSC-REAL/cifar-10-100n
- CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html
- Paper ICLR 2022 (Learning with Noisy Labels Revisited): https://openreview.net/forum?id=TBWA6PLJZQm
