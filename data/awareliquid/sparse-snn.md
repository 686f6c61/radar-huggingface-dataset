# AwareLiquid/Sparse-SNN

## Resumen

Sparse-SNN es una familia de redes neuronales de impulsos (spiking neural networks, SNN) dispersas desarrollada por AwareLiquid, cuyas máscaras estructurales se derivan de las leyes estadísticas del conectoma real de *Drosophila melanogaster*. El modelo resuelve clasificación de imágenes sobre MNIST y Fashion-MNIST manteniendo una precisión cercana a la de un MLP denso con una densidad de conexiones del 5-10 % y tasas de disparo inferiores al 10 %, lo que se traduce en una estimación de ahorro energético de hasta dos órdenes de magnitud según el modelo CMOS de 45 nm de Horowitz (2014).

La relevancia actual del proyecto reside en su enfoque empírico: el autor documenta que la topología estática del conectoma MaleCNS no aporta ventaja medible frente a grafos aleatorios o dispersos estructurados, pero sí lo hacen sus leyes estadísticas (dispersión del 0,09 %, distribución de grado de cola larga, small-worldness marcada y ratio E/I 60/40). Los checkpoints publicados incluyen clasificadores MNIST y Fashion-MNIST con neuronas LIF y entrenamiento por gradiente subrogado, además de un SNN recurrente para MNIST secuencial.

El repositorio ocupa 0,1 GB, no tiene descargas ni likes registrados, y la model card no declara licencia ni idiomas soportados. La arquitectura es una red feedforward de dos capas ocultas (784 → 1000 → 10 en los mejores checkpoints; 784 → 800 → 10 en los canónicos) con máscaras dispersas almacenadas en el propio checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SNN feedforward con neuronas LIF y máscaras dispersas derivadas del conectoma de *Drosophila*; variante recurrente para MNIST secuencial |
| Parámetros totales | No disponible de forma explícita; las configuraciones publicadas son 784 → 1000 → 10 (mejor) y 784 → 800 → 10 (canónica), con densidad de conexión del 10 % y del 5 % respectivamente |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imágenes de 28 × 28 píxeles) |
| Tipos de cuantización | No disponible; los checkpoints se distribuyen en precisión de entrenamiento (PyTorch) |
| Idiomas soportados | No disponible (tarea de visión, sin componente lingüístico) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch `.pt` con `state_dict` (pesos y buffer de máscara), matriz de signo E/I, configuración completa y métricas |

## Arquitectura y entrenamiento

La red emplea neuronas leaky integrate-and-fire (LIF) con entrenamiento mediante gradiente subrogado, concretamente un estimador straight-through con gradiente sigmoide. Las máscaras de conectividad no se generan en inferencia: se almacenan en el checkpoint junto con los pesos, la matriz de signo excitatorio/inhibitorio y la configuración. Las leyes estadísticas extraídas del conectoma que guían la construcción de las máscaras son una dispersión del 0,09 %, una distribución de grado de cola larga con ratio máximo/media de aproximadamente 75, un coeficiente de clustering 6,65 veces el de un grafo aleatorio, una longitud de camino de 2,39 y un ratio E/I de 60/40.

El entrenamiento documentado más reciente consistió en 504 trabajos ejecutados durante 24,0 horas en CPU (24 hilos, torch 2.16.0+cpu), con 60 000 muestras de entrenamiento y 10 000 de test por ejecución, cero fallos, y un barrido de 6 arquitecturas × 21 semillas para MNIST y Fashion-MNIST más 42 ejecuciones recurrentes de sMNIST. El hallazgo principal es que aumentar el ancho oculto junto con la densidad (`hid1000_d10`) supera de forma consistente a la configuración base `hid800_d5` (+0,75 y +0,69 puntos porcentuales), mientras que ensanchar a baja densidad (`hid1200_d2`, 96,05 % / 86,49 %) empeora el resultado: lo que importa es la conectividad activa efectiva, no el número bruto de parámetros. La varianza entre semillas es pequeña (máximo menos media inferior a 0,25 puntos porcentuales por configuración).

En CIFAR-10 se documenta una serie de seis experimentos con una SNN de estilo ResNet (LIF con residuales de tasa de disparo): la versión v1 con 3 bloques residuales y 60 épocas alcanza 84,76 %, y con 200 épocas más Cutout llega a 84,89 %. Un ResNet-18 completo con 9 capas LIF cae a 67,93 % por muerte de spikes, y canales anchos (96/192/384) quedan entre 66,96 % y 75,50 % por saturación de umbral fijo. El autor declara un techo honesto de aproximadamente 85 % para esta familia de recetas de entrenamiento directo, frente a un 86,22 % de una variante VGG-SNN del mismo repositorio.

## Capacidades

- Clasificación de imágenes de 28 × 28 píxeles en dos dominios: dígitos manuscritos (MNIST) y prendas de vestir (Fashion-MNIST).
- Clasificación secuencial sobre MNIST con la variante recurrente (precisión máxima documentada del 71,60 %, media del 65,6 % en 42 ejecuciones).
- Procesamiento con activaciones dispersas en el tiempo: tasas de disparo medidas del 8,73 % (mejor MNIST), 9,62 % (mejor Fashion-MNIST), 8,39 % (canónica MNIST) y 8,16 % (canónica Fashion-MNIST).
- Inferencia con máscaras precomputadas en el checkpoint, sin necesidad de regenerar la topología.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, soporte de agentes ni capacidades multilingües.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Clasificación de dígitos manuscritos en entornos embebidos: el checkpoint `sparse_snn_mnist_best_97.79.pt` ofrece un 97,79 % de precisión con una tasa de disparo del 8,73 %, lo que permite desplegar reconocimiento de dígitos en microcontroladores o aceleradores neuromórficos donde el presupuesto energético es la restricción principal.
- Clasificación de prendas en pipelines de inventario y logística: `sparse_snn_fashion_best_88.01.pt` alcanza un 88,01 % sobre Fashion-MNIST, suficiente para tareas de etiquetado grueso de categorías de ropa en cadenas de procesamiento por lotes.
- Investigación en neuromórfica y eficiencia energética: los checkpoints permiten reproducir las estimaciones de ahorro energético del repositorio (aproximadamente 45× en MNIST y 41× en Fashion-MNIST frente a un MLP denso de referencia, según el modelo CMOS de 45 nm) y validar modelos de coste de operaciones de tipo spike.
- Estudio de leyes estructurales de conectomas: las máscaras almacenadas en los checkpoints sirven como material de partida para experimentos de ablación sobre dispersión, distribución de grado y ratio E/I, dado que el autor documenta que la topología estática del conectoma no aporta ventaja pero sus estadísticas sí.
- Clasificación de secuencias temporales de bajo coste: el checkpoint recurrente `smnist_recurrent_best_71.60.pt` (500 unidades ocultas, k = 20) permite explorar modelos recurrentes dispersos sobre series de píxeles con un coste computacional reducido.
- Banco de pruebas para entrenamiento por gradiente subrogado: el código y los checkpoints permiten comparar estimadores straight-through con gradiente sigmoide frente a otras alternativas de entrenamiento de SNN en tareas de visión de pequeño formato.
- Prototipado de clasificadores dispersos en CPU: el barrido de 504 trabajos en 24 horas con 24 hilos de CPU demuestra que el flujo completo de entrenamiento y evaluación es viable sin GPU, útil para laboratorios con recursos limitados.

## Benchmarks y rendimiento

| Tarea | MLP denso (documentado) | Sparse SNN mejor | Canónico (5 %) | Ahorro energético estimado (mejor) | Ahorro energético estimado (canónico) |
|---|---|---|---|---|---|
| MNIST | 98,32 % | 97,79 % | 96,94 % | ~45× | ~105× |
| Fashion-MNIST | 87,56 % | 88,01 % | 86,99 % | ~41× | ~108× |

Los ahorros energéticos son estimaciones basadas en el modelo CMOS de 45 nm de Horowitz (2014), con MAC = 3,7 pJ y suma = 0,9 pJ, usando la tasa de disparo medida de cada checkpoint frente al MLP denso documentado `784→800→10`; las operaciones de spike en modo event-driven son únicamente sumas. El autor advierte explícitamente de que se trata de una estimación modelada, no medida en hardware. Frente a un MLP denso de la misma anchura `784→1000→10`, el ahorro estimado sería de aproximadamente 56× y 51× respectivamente. Ejecuciones anteriores al 5 % de densidad se reportaron con ahorros de 105-112×.

Resultados en CIFAR-10 con la SNN de estilo ResNet:

| Experimento | Precisión CIFAR-10 |
|---|---|
| ResNet SNN v1 (3 bloques residuales, 60 épocas) | 84,76 % |
| v1 + 200 épocas + Cutout | 84,89 % |
| ResNet-18 completo (9 capas LIF) | 67,93 % (muerte de spikes) |
| Canales anchos 96/192/384 | 66,96-75,50 % (saturación de umbral fijo) |
| PLIF con umbral aprendible + Cutout | 83,43 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,1 GB y las configuraciones publicadas (784 → 1000 → 10 con densidad del 10 %) implican del orden de decenas de miles de pesos activos, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el entrenamiento documentado se realizó íntegramente en CPU con 24 hilos y torch 2.16.0+cpu. Cualquier GPU con soporte PyTorch es suficiente para inferencia.
- Cabe en GPU consumer: sí, en cualquier modelo con soporte CUDA, y también en CPU.
- Opciones de despliegue: el autor indica que se requiere el código del repositorio (`sparse_snn.SparseSNN`), ya que la clase es pequeña y autocontenida. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sparse-SNN (AwareLiquid) | 784 → 1000 → 10, densidad 10 % | No aplica | 97,79 % | No disponible | Hugging Face y GitHub |
| MLP denso de referencia | 784 → 800 → 10 | No aplica | 98,32 % | No disponible | Documentado en el repositorio |
| VGG-SNN (mismo repositorio, CIFAR-10) | No disponible | No aplica | 86,22 % en CIFAR-10 | No disponible | GitHub |
| SNN ResNet v1 (mismo repositorio, CIFAR-10) | No disponible | No aplica | 84,76 % en CIFAR-10 | No disponible | GitHub |

No se han identificado en la información proporcionada modelos de terceros comparables en la misma categoría de SNN dispersas derivadas de conectoma.

## Limitaciones y advertencias

- El alcance es muy restringido: clasificación de imágenes de 28 × 28 píxeles en MNIST y Fashion-MNIST, más una variante recurrente con precisión del 71,60 % en MNIST secuencial. No es un modelo de propósito general.
- Las cifras de ahorro energético son estimaciones basadas en un modelo CMOS de 45 nm, no mediciones en hardware neuromórfico real; el autor lo advierte de forma explícita.
- La precisión en MNIST (97,79 %) queda por debajo del MLP denso de referencia (98,32 %), aunque en Fashion-MNIST la supera ligeramente (88,01 % frente a 87,56 %).
- En CIFAR-10 el techo declarado es de aproximadamente 85 % para esta familia de recetas de entrenamiento directo; superar el 90 % requiere rutas distintas, como T > 10 con equilibrado de umbrales o calibración de conversión ANN → SNN.
- El autor documenta que la topología estática del conectoma MaleCNS no aporta ventaja medible frente a grafos aleatorios o dispersos estructurados en cinco experimentos (clasificación, temporal, robustez, eficiencia de muestras y plasticidad).
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue en producción.
- El repositorio no registra descargas ni likes, y la documentación de la model card está truncada en la sección de uso, por lo que el ejemplo de código disponible está incompleto.
- El modelo requiere código externo del repositorio de GitHub para la inferencia; no es autocontenido en el formato de pesos.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual al no ser un modelo generativo, pero no se documentan análisis de sesgo sobre los conjuntos de datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/AwareLiquid/Sparse-SNN
- Repositorio GitHub: https://github.com/AwareLiquid/human-brain-simulation
- Discusiones: https://github.com/AwareLiquid/human-brain-simulation/discussions
- Issues: https://github.com/AwareLiquid/human-brain-simulation/issues
- Release de entrenamiento: https://github.com/AwareLiquid/human-brain-simulation/releases/tag/training-2026-12-18
- Referencia del modelo energético: Horowitz, M. (2014), "Computing's energy problem (and what we can do about it)", ISSCC 2014 (citado en la model card; no se proporciona URL directa).
