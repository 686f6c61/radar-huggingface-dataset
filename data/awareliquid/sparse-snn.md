# AwareLiquid/Sparse-SNN

## Resumen

Sparse-SNN es un par de clasificadores de imágenes basados en redes neuronales de impulsos (spiking neural networks, SNN) dispersas, desarrollado por AwareLiquid. El modelo resuelve un problema concreto de eficiencia energética: mantener la precisión de un perceptrón multicapa denso convencional reduciendo el coste computacional en aproximadamente dos órdenes de magnitud. La arquitectura es `784 → 800 → 10` con una densidad de conexiones del 5%, neuronas LIF (leaky integrate-and-fire) y entrenamiento mediante gradiente subrogado con estimador straight-through.

La propuesta técnica del autor no es copiar la topología estática del conectoma de *Drosophila melanogaster*, sino extraer sus leyes estadísticas (dispersión del 0,09%, distribución de grado de cola larga, small-worldness marcada y ratio excitatorio/inhibitorio 60/40) y usarlas para generar máscaras estructurales entrenables. El autor documenta explícitamente que la topología estática del conectoma no aportó ventaja medible frente a grafos aleatorios o dispersos estructurados, y que solo las leyes estadísticas transfirieron ganancia.

El modelo es relevante como referencia abierta y reproducible de SNN dispersa de pequeño tamaño: incluye checkpoints verificados con recarga bit-exacta, métricas de tasa de disparo y una estimación analítica de ahorro energético. Su alcance es limitado (clasificación de imágenes de 28×28 en escala de grises), por lo que debe evaluarse como artefacto de investigación, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP de impulsos (SNN) con neuronas LIF, máscara dispersa al 5% y matriz de signos E/I |
| Parámetros totales | 784 → 800 → 10 con densidad 5% (aproximadamente 31.800 conexiones de 635.200 posibles; el número exacto de parámetros no está disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes de 28×28 píxeles aplanados) |
| Tipos de cuantización | no disponible (checkpoints en PyTorch `state_dict`; demo en ONNX Runtime Web) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (los datos del conectoma MaleCNS son CC-BY 4.0 y no se redistribuyen) |
| Formato de pesos | `.pt` (PyTorch `state_dict` con pesos, buffer de máscara, matriz de signos y configuración); ONNX para la demo |

## Arquitectura y entrenamiento

La red es un perceptrón de dos capas con neuronas LIF y conexiones enmascaradas: solo el 5% de las conexiones posibles entre la capa de entrada (784) y la oculta (800) están activas, y la capa de salida tiene 10 neuronas. La máscara estructural se genera a partir de las leyes estadísticas del conectoma MaleCNS de *Drosophila* con semilla fija (`mask_seed=0`), e incluye una matriz de signos que impone el ratio excitatorio/inhibitorio 60/40. El entrenamiento usa gradiente subrogado con estimador straight-through y gradiente sigmoide, y el modelo opera con un número de pasos temporales `T` y decaimiento configurables.

Los checkpoints publicados son dos: MNIST (96,83% de precisión de test, tasa de disparo 7,9%) y Fashion-MNIST (87,07%, tasa de disparo 8,2%). El autor verifica que la recarga reproduce la precisión guardada de forma bit-exacta. El repositorio documenta además una serie de experimentos con una SNN tipo ResNet sobre CIFAR-10: la mejor variante (3 bloques residuales, 60 épocas) alcanza 84,76%, y con 200 épocas y Cutout llega a 84,89%; un ResNet-18 completo de 9 capas LIF cae a 67,93% por muerte de impulsos. El autor fija el techo honesto de esta familia de recetas en torno al 85% en CIFAR-10.

## Capacidades

- Clasificación de imágenes en escala de grises de 28×28 píxeles (MNIST y Fashion-MNIST) con entrada aplanada en el rango [0, 1].
- Inferencia con cómputo disperso y dirigido por eventos: las operaciones de impulso son sumas, no multiplicaciones-acumulaciones.
- Dos checkpoints independientes, uno por tarea, con métricas de precisión y tasa de disparo documentadas.
- Recarga reproducible del modelo con precisión verificada bit-exacta.
- Demo interactiva en navegador mediante ONNX Runtime Web.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión general, audio ni capacidades multilingües.

## Casos de uso

- Investigación en eficiencia energética de SNN: usar los checkpoints como línea base reproducible para comparar estimaciones de coste energético con el modelo CMOS de 45 nm del repositorio (MAC = 3,7 pJ, suma = 0,9 pJ).
- Estudio de máscaras estructurales dispersas: regenerar la máscara con `mask_seed=0` y variar las leyes estadísticas (dispersión, ratio E/I, distribución de grado) para medir su impacto en precisión y tasa de disparo.
- Docencia sobre gradiente subrogado: el código es autocontenido y permite ilustrar el entrenamiento de redes de impulsos con estimador straight-through en un problema de dos capas.
- Prototipado de clasificación binaria o de 10 clases en entornos con restricciones de cómputo, siempre que la entrada sea una imagen de 28×28 en escala de grises.
- Validación de pipelines de despliegue neuromórfico: exportar a ONNX y evaluar la conversión a hardware o runtime de impulsos antes de invertir en modelos mayores.
- Pruebas de regresión de infraestructura de inferencia: la recarga bit-exacta permite usarlo como caso de test determinista en pipelines de CI para frameworks de PyTorch u ONNX.

## Benchmarks y rendimiento

| Tarea | MLP denso (documentado) | Sparse SNN (este checkpoint) | Diferencia | Ahorro energético estimado |
|---|---|---|---|---|
| MNIST | 98,32% | 96,83% | 1,5 puntos | ~112× |
| Fashion-MNIST | 87,56% | 87,07% | 0,5 puntos | ~107× |

Serie CIFAR-10 del repositorio (SNN tipo ResNet, no incluida en estos checkpoints):

| Experimento | CIFAR-10 |
|---|---|
| ResNet SNN v1 (3 bloques residuales, 60 épocas) | 84,76% |
| v1 + 200 épocas + Cutout | 84,89% |
| ResNet-18 completo (9 capas LIF) | 67,93% (muerte de impulsos) |
| Canales anchos 96/192/384 | 66,96–75,50% (saturación de umbral fijo) |
| PLIF con umbral aprendible + Cutout | 83,43% |
| CNN densa (línea base) | 75,00% |
| Variante VGG-SNN | 86,22% |

El ahorro energético es una estimación analítica con modelo CMOS de 45 nm, no una medición sobre hardware neuromórfico. El rango declarado por el proyecto entre ejecuciones es de 105–106×.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene del orden de decenas de miles de conexiones activas y los checkpoints son de tamaño muy reducido (el repositorio ocupa 0,0 GB según Hugging Face).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada, pero no aporta ventaja significativa.
- Cabe en cualquier GPU consumer y en CPU de portátil; también en navegador mediante ONNX Runtime Web.
- Opciones de despliegue: PyTorch nativo con el código del repositorio, exportación a ONNX y ONNX Runtime Web para la demo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. No se han publicado mediciones sobre hardware neuromórfico ni cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sparse-SNN (AwareLiquid) | SNN LIF dispersa, 784→800→10 | MNIST / Fashion-MNIST | 96,83% / 87,07% | MIT | Hugging Face + GitHub |
| MLP denso de referencia del repositorio | MLP denso | MNIST / Fashion-MNIST | 98,32% / 87,56% | no disponible | documentado en el repositorio |
| VGG-SNN del mismo repositorio | SNN tipo VGG | CIFAR-10 | 86,22% | no disponible | GitHub |
| ResNet SNN v1 del mismo repositorio | SNN residual | CIFAR-10 | 84,76–84,89% | no disponible | GitHub |

No se dispone de comparación con SNN de terceros (por ejemplo, implementaciones de SpyTorch, snnTorch o Norse) en la información proporcionada.

## Limitaciones y advertencias

- La brecha de precisión frente al MLP denso es pequeña pero real: 1,5 puntos en MNIST y 0,5 en Fashion-MNIST. El autor la califica de "casi sin pérdida", no sin pérdida.
- La topología estática del conectoma no aportó ventaja medible frente a grafos aleatorios o dispersos estructurados en cinco experimentos; no debe atribuirse el resultado a "copiar el cerebro de la mosca".
- Las cifras de ahorro energético son estimaciones analíticas con un modelo CMOS de 45 nm, no mediciones sobre hardware neuromórfico.
- El entrenamiento de SNN recurrentes sigue siendo un problema abierto en esta línea: sMNIST desde cero alcanza solo en torno al 70%.
- Las máscaras se generan con semilla fija (`mask_seed=0`); para reproducir la estructura exacta hay que reejecutar el código del repositorio.
- El modelo solo clasifica imágenes de 28×28 en escala de grises; no procesa texto, audio ni imágenes de mayor resolución.
- No hay información sobre sesgos, robustez adversarial ni comportamiento fuera de distribución.
- La licencia del modelo es MIT, pero los datos del conectoma MaleCNS son CC-BY 4.0 y no se redistribuyen; conviene verificar la atribución si se reutilizan.
- El repositorio de Hugging Face no incluye el código del modelo; es necesario obtener la clase `SparseSNN` del repositorio de GitHub para cargar los checkpoints.
- No se han publicado resultados de benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) porque el modelo no aborda esas tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AwareLiquid/Sparse-SNN
- Demo interactiva: https://huggingface.co/spaces/AwareLiquid/Sparse-SNN-demo
- Repositorio de código y experimentos: https://github.com/AwareLiquid/human-brain-simulation
- Discusiones: https://github.com/AwareLiquid/human-brain-simulation/discussions
- Issues: https://github.com/AwareLiquid/human-brain-simulation/issues
- Arquitectura líquida MT-LNN: https://github.com/AwareLiquid/M1
- Sitio del proyecto: https://awareliquid.ai
- Datos del conectoma MaleCNS: https://male-cns.janelia.org
