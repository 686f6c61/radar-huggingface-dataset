# mikelmh025/human-ai-classification-errors

## Resumen

`mikelmh025/human-ai-classification-errors` es un paquete de investigacion que reune 65 clasificadores de imagenes entrenados sobre CIFAR-10 (y sus variantes con etiquetas ruidosas CIFAR-10N) para estudiar las diferencias perceptuales entre humanos y modelos de IA al cometer errores de clasificacion. Lo desarrollan Minghao Liu, Jiaheng Wei, Yang Liu y James Davis, y se publico en AAAI 2025. El repositorio no contiene un modelo generativo, sino un conjunto de checkpoints de vision por computadora (ResNet-34, VGG11 e Inception v3) recuperados del archivo experimental del estudio.

El objetivo es servir de banco de pruebas reproducible: cada carpeta (`rand1/`, `rand2/`, `rand3/`, `vgg/`, `inception/`) agrupa 13 metodos de aprendizaje con etiquetas ruidosas (CE, CORES, PLS, F-Div, GCE, FW, PeerLoss, BW, NLS, CAL, Co-teaching+, JoCoR, Co-teaching) entrenados sobre distintas anotaciones humanas. Los pesos se almacenan en SafeTensors y la validacion del paquete demuestra un 99,9955 % de coincidencia con las decisiones archivadas originalmente (649.971 de 650.000 predicciones top-1 identicas).

Es relevante ahora porque permite reproducir y auditar estudios sobre colaboracion humano-IA y ruido de etiquetas con un empaquetado moderno (SafeTensors, script de carga y prediccion), aunque su uso esta acotado a investigacion y no a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-34, VGG11, Inception v3) |
| Parametros totales | no disponible (65 checkpoints; varian por arquitectura) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes de 32x32) |
| Tipos de cuantizacion | no disponible (pesos en FP32 en SafeTensors) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | no disponible (el paquete no concede licencia adicional sobre los pesos) |
| Formato de pesos | SafeTensors (un archivo por checkpoint) |

## Arquitectura y entrenamiento

Se trata de clasificadores convolucionales clasicos de vision entrenados sobre CIFAR-10: ResNet-34 (39 checkpoints, repartidos en `rand1/`, `rand2/` y `rand3/`), VGG11 (13 checkpoints en `vgg/`) e Inception v3 (13 checkpoints en `inception/`). Cada carpeta contiene 13 variantes de metodo de entrenamiento con etiquetas ruidosas, incluyendo Cross-Entropy (CE), CORES, PLS, F-Div, GCE, FW, PeerLoss, BW, NLS, CAL, Co-teaching+, JoCoR y Co-teaching.

El entrenamiento parte de CIFAR-10 con las anotaciones humanas de CIFAR-10N (Wei et al., ICLR 2022). El estudio original reserva 10.000 de las 50.000 imagenes de entrenamiento como conjunto de validacion, usando `numpy.random.RandomState(233).permutation(50000)` y tomando las ultimas 10.000 posiciones; el split de test estandar de CIFAR-10 se mantiene aparte. Los pesos se recuperaron de experimentos guardados y se emparejaron con las salidas archivadas por metodo, variante y comprobaciones de prediccion. El paquete incluye `modeling.py` para construir cada arquitectura con capas de entrada especificas de CIFAR.

La innovacion tecnica no reside en la arquitectura (redes convolucionales estandar) sino en la trazabilidad: los autores verifican la reproducibilidad comparando 650.000 decisiones archivadas, con 29 discrepancias (18 de VGG11 y 11 de Inception v3), un error absoluto medio de confianza de 0,00002043 y un maximo de 0,00675941.

## Capacidades

- Clasificacion de imagenes en las 10 clases de CIFAR-10: airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck.
- Prediccion de etiqueta y puntuacion softmax maxima (confianza) por imagen.
- Preprocesado integrado: lectura RGB, redimensionado a 32x32, escalado a [0, 1] y normalizacion por canal con media (0.4914, 0.4822, 0.4465) y desviacion (0.2023, 0.1994, 0.2010).
- Comparacion entre metodos de aprendizaje con etiquetas ruidosas (13 metodos por arquitectura).
- Reproduccion de decisiones archivadas para auditoria de estudios sobre percepcion humano-IA.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision puro).
- No dispone de modo thinking, vision generativa, audio ni otra modalidad.

## Casos de uso

- Auditoria de estudios sobre ruido de etiquetas: cargar los 65 checkpoints y comparar sus predicciones con las votaciones humanas del dataset emparejado para replicar el analisis del paper AAAI 2025.
- Investigacion en colaboracion humano-IA: usar las predicciones y confianzas archivadas para estudiar donde los humanos y los modelos discrepan y por que.
- Benchmarking de metodos de aprendizaje robusto: evaluar CE, Co-teaching, JoCoR, CORES y el resto sobre el mismo split de validacion (10.000 imagenes) para comparar estabilidad frente a etiquetas ruidosas.
- Docencia en vision por computadora: emplear `rand1/ce.safetensors` como linea base reproducible (8.496 aciertos de 10.000) para explicar el efecto del ruido en etiquetas.
- Verificacion de pipelines de inferencia: usar `modeling.py` y `predict.py` como referencia para comprobar que una implementacion propia reproduce las predicciones del archivo.
- Analisis de calibracion de confianza: estudiar la fiabilidad del softmax en modelos entrenados con ruido, comparando la confianza maxima frente a la exactitud real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos de consistencia de reproduccion: la linea base `rand1/ce.safetensors` clasifica correctamente 8.496 de las 10.000 imagenes reservadas, y el replay en FP32 coincide en 649.971 de 650.000 decisiones top-1 (99,9955 %). No hay cifras de MMLU, HumanEval, GSM8K ni equivalentes de vision como ImageNet, pues el modelo solo opera sobre CIFAR-10.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 5,0 GB en total para los 65 checkpoints, por lo que un solo checkpoint de ResNet-34, VGG11 o Inception v3 cabe holgadamente en una GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada.
- Cabe en GPU consumer: si, dado que las arquitecturas son CNN pequenas y la entrada es 32x32.
- Opciones de despliegue: carga directa con PyTorch y SafeTensors mediante `modeling.py` y `predict.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria (clasificadores CIFAR-10 con etiquetas ruidosas) ni cifras de terceros.

## Limitaciones y advertencias

- Los pesos se obtuvieron recuperando experimentos guardados; no se garantiza una historia de entrenamiento unica y las comprobaciones solo miden reproduccion sobre datos conocidos, no rendimiento en imagenes nuevas.
- La confianza softmax puede estar mal calibrada, especialmente fuera de CIFAR-10.
- El paquete no concede licencia adicional sobre los pesos; los datasets de origen (CIFAR-10, CIFAR-10N) mantienen sus propios terminos.
- Una misma imagen contribuye con muchas decisiones correlacionadas en el dataset emparejado, por lo que las comparaciones estadisticas deben interpretarse con cuidado.
- Los archivos VGG CE y F-Div tienen clases predichas identicas con puntuaciones ligeramente distintas.
- El estado del optimizador, las imagenes fuente y la informacion de anotadores quedan excluidos del paquete.
- Es un modelo de investigacion para estudiar errores de clasificacion; no esta pensado para produccion ni para tareas fuera de CIFAR-10.
- No hay informacion sobre sesgos demograficos ni sobre el idioma, al ser un modelo puramente visual.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/mikelmh025/human-ai-classification-errors
- Dataset emparejado: https://huggingface.co/datasets/mikelmh025/human-ai-classification-errors
- Pagina del proyecto: https://mikelmh025.github.io/Minghao-web-page/labs/human-ai-perception/
- Paper (AAAI 2025): https://doi.org/10.1609/aaai.v39i13.33568
- Codigo: https://github.com/mikelmh025/human-ai-classification-errors
- Paper relacionado (CIFAR-N, ICLR 2022): https://openreview.net/forum?id=TBWA6PLJZQm
- Repositorio CIFAR-N: https://github.com/UCSC-REAL/cifar-10-100n
- CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html
