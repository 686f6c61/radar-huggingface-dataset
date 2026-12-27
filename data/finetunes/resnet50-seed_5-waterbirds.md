# finetunes/resnet50-seed_5-waterbirds

## Resumen

`resnet50-seed_5-waterbirds` es un ajuste fino completo de `microsoft/resnet-50`, una red convolucional ResNet-50 de 23,56 millones de parámetros, especializada en clasificación binaria de aves (2 clases) sobre el conjunto de datos Waterbirds. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva: cuánta variación introduce el azar del entrenamiento en las predicciones de un mismo modelo base.

El interés técnico de esta ficha no reside en el estado del arte, sino en su utilidad como artefacto reproducible y trazable. Se documenta el commit del modelo base, el commit del conjunto de datos, las versiones exactas de todas las dependencias, el hardware empleado (NVIDIA GeForce RTX 5070 Ti) y se publican, además de los pesos, los logits (`eval_logits.npy`) y las embeddings de la capa previa a la clasificación (`eval_embeddings.npy`) para cada ejemplo del split de test. Waterbirds es un banco de pruebas clásico de atajos espurios (correlación entre fondo y etiqueta), por lo que la métrica de precisión en el peor grupo (0,7741) es tan relevante como la precisión global (0,9291).

Con contexto de fecha de diciembre de 2026, el modelo tiene 0 descargas y 0 likes en el Hub, tamaño de repositorio de 0,1 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional ResNet-50 (familia ResNet, `transformers`) |
| Parametros totales | 23.565.250 |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen de 224x224 px; no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de visión; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`) |

Otros metadatos relevantes: pipeline `image-classification`, modelo base `microsoft/resnet-50`, conjunto de datos `grodino/waterbirds`, tamaño del repositorio 0,1 GB, etiquetas `resnet50`, `waterbirds`, `reproducible`, `seed-5`, marcado como `endpoints_compatible`.

## Arquitectura y entrenamiento

La arquitectura es exactamente la de `microsoft/resnet-50`: una ResNet-50 con bloques residuales de tipo bottleneck, normalización por lotes y una cabeza de clasificación lineal nueva, sustituida tras cargar el backbone preentrenado. El ajuste fino es completo (todos los pesos del backbone se actualizan, no hay LoRA ni congelación de capas). El modelo base se fija en el commit `34c2154c194f829b11125337b98c8f5f9965ff19` y el conjunto de datos `grodino/waterbirds` en el commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`; se entrena sobre el split `train` y se evalúa sobre `test`.

El preprocesado usa imágenes de 224 px: durante el entrenamiento, `RandomResizedCrop` con escala [0,5, 1,0] más volteo horizontal; en evaluación, redimensionado a 256 y recorte centrado. El entrenamiento consta de 10 épocas con lote de 32, optimizador AdamW con tasa de aprendizaje 0,0003, decaimiento de pesos 0,05 (excluido en sesgos y capas de normalización), calentamiento del 10 % de los pasos seguido de decaimiento coseno, recorte de gradiente en 1,0 y autocast en bf16. No se realiza selección de modelo: se publica el estado tras la última época. El tiempo total de entrenamiento declarado es de 1,6 minutos.

La reproducibilidad es el eje del proyecto. La semilla de ajuste fino (inicialización de la cabeza, aumento de datos, dropout y orden de los datos) es 5. Se habilita la ejecución determinista de algoritmos, con la advertencia explícita del autor de que la igualdad bit a bit solo cabe esperar en el mismo modelo de GPU y el mismo stack de software. El código de entrenamiento, la configuración y el fichero `uv.lock` están en la carpeta `training/` del repositorio; el commit del repositorio es `a7a435d982a734732e9a7c268fb509f26012785d`. El hardware de referencia es una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18 (Linux 7.0.0-48-generic, x86_64, glibc 2.43). Versiones fijadas: `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1.

## Capacidades

- Clasificación de imágenes en dos clases (aves terrestres frente a aves acuáticas) sobre el dominio de Waterbirds.
- Extracción de características: la salida de la capa previa al clasificador lineal se publica en `eval_embeddings.npy` (float16) para todos los ejemplos de test, lo que permite reutilizar el modelo como extractor de representaciones de 2048 dimensiones.
- Inferencia directa mediante `transformers.pipeline("image-classification", ...)`.
- Compatibilidad con el pipeline estándar de clasificación de imágenes del Hub (`endpoints_compatible`).
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un clasificador visual puro.
- No dispone de modo de razonamiento ni de etiquetas think: el modelo no es de tipo generativo.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de `eval_logits.npy` de esta semilla con los de las otras 19 ejecuciones permite medir el desacuerdo entre modelos entrenados con los mismos datos e hiperparámetros y cuantificar cuántos ejemplos de test reciben predicciones contradictorias.
- Auditoría de robustez ante atajos espurios: Waterbirds está diseñado para detectar el uso del fondo como pista. La precisión en el peor grupo (0,7741, grupo waterbird/land) sirve como señal de alarma frente a la precisión global (0,9291), y el modelo puede usarse como caso de estudio de este fenómeno en cursos o artículos.
- Línea base en experimentos de reentrenamiento: dado su coste de entrenamiento de 1,6 minutos en una RTX 5070 Ti, es viable repetir cientos de ejecuciones para construir distribuciones de métricas y barras de error empíricas.
- Prototipado de clasificadores de aves en entornos de investigación: con un backbone ResNet-50 preentrenado en ImageNet y ajuste en 10 épocas, sirve como punto de partida rápido para una tarea binaria de dominio restringido, antes de decidir si se justifica un modelo mayor.
- Extracción de embeddings para análisis de separabilidad: las embeddings de la última capa permiten entrenar clasificadores lineales alternativos, hacer análisis de vecinos cercanos o visualizar la estructura del espacio de representaciones sin volver a pasar las imágenes por la red.
- Verificación de reproducibilidad en infraestructura propia: el repositorio incluye configuración y `uv.lock`, de modo que un equipo puede reproducir la ejecución en su propio clúster y comprobar si las métricas coinciden, midiendo la sensibilidad al hardware y a las versiones de las librerías.
- Evaluación de estrategias de mitigación de sesgos: al existir 20 semillas con el mismo protocolo, es una referencia cómoda para comparar métodos de reequilibrado o de regularización contra una línea base ya medida en el peor grupo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), sobre el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9291 |
| Macro F1 | 0,8994 |
| Worst-group accuracy | 0,7741 |

Desglose por grupo declarado en la tabla de la model card (split de test):

| Grupo | Accuracy |
|---|---|
| landbird/land | 0,9973 |
| landbird/water | 0,8940 |
| waterbird/land | 0,7741 |
| waterbird/water | 0,9673 |

La diferencia de más de 22 puntos entre la mejor y la peor categoría (0,9973 frente a 0,7741) es el dato más informativo del conjunto: el modelo acierta casi siempre cuando el fondo y la etiqueta coinciden y falla de forma concentrada cuando el fondo contradice la clase. No se han publicado resultados de benchmarks en la informacion disponible más allá de estos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 95 MB solo para pesos (23,57 M de parámetros), más el estado de activaciones y el lote; con lotes pequeños cabe holgadamente en menos de 1 GB.
- En fp16/bf16 los pesos ocupan unos 47 MB; el cuello de botella real es la memoria de activaciones, no el tamaño del modelo.
- GPU recomendadas: cualquiera con soporte CUDA, desde una GTX 1060 o superior. El entrenamiento declarado se hizo en una NVIDIA GeForce RTX 5070 Ti, que completó las 10 épocas en 1,6 minutos.
- Cabe en GPU de consumo sin dificultad, incluidas RTX 3060, RTX 4060, RTX 4090 y tarjetas de portátil con 4 GB o más; también es viable en CPU para inferencia de lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, exportación a ONNX (no documentada en la model card, pero estándar para ResNet-50), TorchServe o cualquier servidor de inferencia que acepte safetensors; no se documentan artefactos GGUF ni cuantizaciones para llama.cpp u Ollama, que en cualquier caso no son el formato natural para una CNN.
- Latencia y throughput estimados: no disponibles de forma explícita. El único dato temporal es el tiempo de entrenamiento (1,6 minutos para 10 épocas con lote 32 en una RTX 5070 Ti), que no equivale a una medida de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Metrica clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resnet50-seed_5-waterbirds` (este) | 23,57 M | Clasificacion binaria en Waterbirds | Accuracy 0,9291; worst-group 0,7741 | Apache 2.0 | Hugging Face, 0 descargas |
| `microsoft/resnet-50` (modelo base) | 25,56 M | Clasificacion ImageNet (1000 clases) | No comparable directamente: otra tarea | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras semillas de la serie (`seed_0` a `seed_19`) | 23,57 M | Identica a este | No disponible en la informacion proporcionada | Apache 2.0 | Publicadas por el mismo autor, segun la model card |
| Alternativas tipo ResNet-101 o ViT-B/16 ajustadas en Waterbirds | No disponible | Identica | No disponible en la informacion proporcionada | No disponible | No disponible |

La información disponible no incluye resultados de otros modelos sobre `grodino/waterbirds`, por lo que no es posible establecer una comparativa numérica con alternativas de la misma tarea. La comparación más sólida que permite el material es la del interno de la serie de 20 semillas.

## Limitaciones y advertencias

- Sesgo de atajo documentado: la precisión cae a 0,7741 en el grupo waterbird/land, lo que indica que el modelo explota la correlación espuria entre fondo e etiqueta en lugar de aprender únicamente el objeto. Es inservible como clasificador de producción en escenarios donde el fondo no esté correlacionado con la etiqueta.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí existe el riesgo de confianza alta en predicciones erróneas: los logits publicados permitirían calibrar y detectar falsos positivos sistemáticos.
- Dominio muy restringido: solo dos clases de aves y un único conjunto de datos. No debe extrapolarse a otras especies, otros hábitos de ave o imágenes fuera de la distribución de Waterbirds.
- Sin soporte multilingüe ni de texto: no procesa instrucciones, etiquetas arbitrarias ni explicaciones; las etiquetas provienen del conjunto de datos de origen.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar avisos de licencia y atribución. Al derivar de `microsoft/resnet-50`, conviene revisar también los términos del modelo base.
- Métricas no verificadas: el `model-index` marca los tres valores principales como `verified: false`, de modo que proceden del propio autor y no han pasada una validación independiente.
- Reproducibilidad condicionada al hardware: el autor avisa de que la igualdad bit a bit solo es esperable con el mismo modelo de GPU y el mismo stack de software; los resultados en otro hardware pueden diferir ligeramente.
- Ausencia de selección de modelo: se publica el estado de la última época sin validación intermedia, por lo que no hay garantía de que sea el mejor punto del entrenamiento.
- Robustez del ecosistema: la model card cita `transformers` 5.27.1 y `datasets` 5.2.0, versiones posteriores a las habituales en numerosos despliegues; cargar el modelo en entornos más antiguos puede requerir ajustes.
- Licencia: Apache 2.0 confirmada. No se han identificado restricciones adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_5-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
- Commit del modelo base: `34c2154c194f829b11125337b98c8f5f9965ff19`
- Commit del conjunto de datos: `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`
- Commit del repositorio del modelo: `a7a435d982a734732e9a7c268fb509f26012785d`
- Carpeta de código de entrenamiento: `training/` dentro del repositorio del modelo (incluye configuración y `uv.lock`)
- Artefactos de evaluación: `eval_logits.npy` y `eval_embeddings.npy` (float16) en el repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
