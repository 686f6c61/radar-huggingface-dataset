# LibreYOLO/LibreDDRNetl-imagenet

## Resumen

LibreDDRNetl-imagenet es un checkpoint de clasificación de imágenes correspondiente a DDRNet-39, publicado por el proyecto LibreYOLO como espejo byte a byte del modelo oficial de los autores originales (ydhongHIT/DDRNet). No se trata de un modelo de lenguaje, sino de una red neuronal convolucional para visión por computador, concretamente un backbone DDRNet entrenado sobre ImageNet-1K para clasificación. Su función principal en el ecosistema LibreYOLO es servir de inicialización para el entrenamiento de segmentación semántica, replicando la receta del repositorio original.

El modelo se distribuye con licencia MIT y un tamaño de repositorio de 0,2 GB, lo que corresponde a los pesos de un backbone de profundidad media. La relevancia actual es acotada: no es un modelo de propósito general ni compite en la categoría de los grandes modelos multimodales, sino que es una pieza de infraestructura para pipelines de detección y segmentación dentro del framework LibreYOLO.

El checkpoint se verifica mediante SHA-256 en el código de LibreYOLO y se carga conservando únicamente los tensores compartidos con la red de segmentación, dejando DAPPM y las cabeceras de segmentación con inicialización aleatoria, tal como hace la receta original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDRNet-39 (red convolucional con ramas duales y fusión por DAPPM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT (interpretación declarada por LibreYOLO, no confirmada por el editor original) |
| Formato de pesos | checkpoint PyTorch (.pth); repositorio de 0,2 GB |

## Arquitectura y entrenamiento

DDRNet-39 es una red convolucional diseñada para segmentación semántica en tiempo real, con una arquitectura de dos ramas (una de alta resolución y otra de baja resolución) que se fusionan mediante el módulo DAPPM (Deep Aggregation Pyramid Pooling Module). En esta variante, el modelo se entrena como clasificador sobre ImageNet-1K, y el checkpoint resultante se emplea después para inicializar el entrenamiento de segmentación.

El entrenamiento se realizó sobre el dataset ImageNet-1K, con un error top-1 del 22,7 % reportado por los autores originales. LibreYOLO no ha modificado los pesos: el archivo `DDRNet39_imagenet.pth` es idéntico al publicado por los autores en Google Drive, con SHA-256 `b97be13428534508791e3897f7921d58d4886142bea25a8fa2f582acb26c25fc`. No se documentan detalles adicionales sobre número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO, ya que no aplican a este tipo de modelo.

## Capacidades

- Clasificación de imágenes sobre las 1.000 clases de ImageNet-1K.
- Extracción de características visuales como backbone para tareas posteriores de segmentación semántica y detección.
- Inicialización de entrenamiento de segmentación dentro del framework LibreYOLO mediante `LibreDDRNet(size="l")`.
- Carga de pesos locales mediante el parámetro `pretrained_backbone`.
- Verificación de integridad de los pesos mediante SHA-256 en el cargador de LibreYOLO.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Segmentación semántica en tiempo real: el checkpoint sirve para inicializar el entrenamiento de `LibreDDRNet` sobre datasets como Cityscapes, aprovechando las características aprendidas en ImageNet para acelerar la convergencia.
- Detección de objetos en pipelines LibreYOLO: el backbone DDRNet puede integrarse como extractor de características en etapas previas a la detección, reduciendo el coste de entrenamiento desde cero.
- Investigación en visión por computador: permite reproducir la receta de los autores originales de DDRNet con verificación de integridad de pesos, útil para experimentos comparativos.
- Prototipado de clasificadores de imágenes de bajo coste: al ser un modelo de 0,2 GB, puede desplegarse en entornos con recursos limitados para clasificación de imágenes genéricas.
- Fine-tuning sobre dominios específicos: partiendo de las características de ImageNet, se puede adaptar a tareas de clasificación médica, industrial o agrícola con datasets reducidos.
- Validación de infraestructura de entrenamiento: sirve como modelo de prueba para verificar pipelines de descarga, verificación SHA-256 y carga de pesos en LibreYOLO antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 error | 22,7 % | Reportado por los autores originales de DDRNet |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) por no tratarse de un modelo de lenguaje. Tampoco se proporcionan métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,2 GB) sugiere un modelo manejable en GPUs de gama media, pero no se confirma.
- GPU recomendadas: no disponible. Por el tamaño de los pesos, es probable que quepa en GPUs de consumo como RTX 3060 o superiores, aunque no se documenta.
- Compatibilidad con GPU de consumo: no confirmada explícitamente.
- Opciones de despliegue: el modelo se carga mediante la librería `libreyolo`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreDDRNetl-imagenet | no disponible | no aplica | top-1 error 22,7 % en ImageNet-1K | MIT (interpretación) | Hugging Face (LibreYOLO) |
| DDRNet-39 original (ydhongHIT) | no disponible | no aplica | top-1 error 22,7 % en ImageNet-1K | MIT | GitHub + Google Drive |
| Otros backbones de clasificación (p. ej. ResNet-50) | no disponible en esta ficha | no aplica | no disponible | variable | Hugging Face / torchvision |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia ambigua: LibreYOLO declara la licencia MIT sobre una base implícita, no confirmada por el editor original de los pesos. Conviene revisar los archivos LICENSE y NOTICE del repositorio antes de un uso comercial.
- Términos del dataset: los pesos se entrenaron sobre ImageNet-1K, cuyos términos de acceso son para uso no comercial, educativo e investigación. Esto puede limitar el uso comercial derivado.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, código ni capacidades multilingües.
- Riesgo de sesgos: al entrenarse sobre ImageNet-1K, hereda los sesgos de clase y representación de dicho dataset.
- Alucinación: no aplica en el sentido de modelos generativos, pero la clasificación puede ser errónea en clases poco representadas o imágenes fuera de distribución.
- Limitaciones de contexto: no aplica; el modelo procesa una imagen por inferencia.
- Caveat de producción: el checkpoint se usa principalmente como inicialización para segmentación, no como clasificador final; el rendimiento en producción dependerá del fine-tuning posterior.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreDDRNetl-imagenet
- Repositorio original DDRNet: https://github.com/ydhongHIT/DDRNet
- Commit de referencia: de0db317c5af4b0946231f475cf74ca4f51b8ac2
- Checkpoint original (Google Drive): https://drive.google.com/file/d/122CMx6DZBaRRf-dOHYwuDY9vG0_UQ10i
