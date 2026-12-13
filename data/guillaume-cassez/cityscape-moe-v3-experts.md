# guillaume-cassez/cityscape-moe-v3-experts

## Resumen

cityscape-moe-v3-experts es un conjunto de pesos entrenados para segmentación semántica de escenas urbanas sobre el dataset Cityscapes, a resolución completa de 1024×2048 y con las 19 clases oficiales. Lo desarrollan Guillaume Cassez y Stanislas Larnier como investigación independiente, y forma parte del proyecto `cityscape-paper3`, cuyo objetivo es medir con rigor si una capa de mezcla de expertos (MoE) aporta ventajas reales frente a un control emparejado con la misma receta de entrenamiento.

El modelo se construye sobre ConvNeXt-V2-Base preentrenado en ImageNet-22K como backbone y un decodificador UPerNet. La innovación principal es una capa MoE con cuatro expertos inicializados a partir de variantes B/D/Dp/G y una compuerta top-2 sobre parches de 3×3, aplicada en BF16 con precisión mixta. Se publican tres semillas (42, 123 y 456) tanto para la variante MoE como para el control sin MoE.

La relevancia es metodológica más que de producto: el trabajo reporta una mejora media de 0,45 puntos de mIoU (81,618 frente a 81,168) sobre el holdout pre-registrado, y el título del preprint anticipa la conclusión de que la compuerta no aprende a discriminar entre expertos. Es un artefacto de investigación reproducible, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-V2-Base (ImageNet-22K) + UPerNet, con capa MoE de 4 expertos y compuerta top-2 sobre parches 3×3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con top-2 sobre 4 expertos; el número exacto no se detalla en la información proporcionada) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024×2048) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | en (etiquetas y documentación; el modelo no procesa texto) |
| Licencia | MIT (pesos y código); manuscritos, tablas y figuras CC-BY-4.0 |
| Formato de pesos | safetensors (fp32, solo pesos de red, sin estado de optimizador ni RNG) |

## Arquitectura y entrenamiento

El modelo es un segmentador semántico denso: backbone ConvNeXt-V2-Base preentrenado en ImageNet-22K, cabeza UPerNet y una capa de mezcla de expertos intercalada. La variante `moe_v3cs` usa cuatro expertos inicializados desde las variantes B, D, Dp y G, con una compuerta top-2 que opera sobre parches de 3×3. El control `control_nomoe` emplea la misma inicialización B y la misma receta, pero sin capa MoE, lo que permite aislar el efecto de la mezcla.

El entrenamiento se realizó a resolución completa 1024×2048 con precisión mixta BF16, 80 épocas y tres semillas (42, 123, 456). La función de pérdida del brazo MoE es la receta MoE-V3-CS; el control usa entropía cruzada más Dice. La evaluación se hace con `cityscapesScripts` a nivel de dataset sobre un holdout pre-registrado (`first:500` del split de validación), recalculando mIoU desde las matrices de confusión por imagen y contrastándolo con las tablas del paper. El resultado central del trabajo es negativo en cuanto al mecanismo: la compuerta no aprende a elegir expertos, y la mejora observada se atribuye a la inicialización experta más que al enrutamiento.

## Capacidades

- Segmentación semántica densa de escenas urbanas en 19 clases oficiales de Cityscapes (carretera, acera, coche, peatón, cielo, vegetación, etc.).
- Predicción a resolución nativa completa (1024×2048), sin reescalado de la entrada.
- Evaluación reproducible a nivel de dataset mediante mIoU oficial.
- Tres semillas independientes por brazo, lo que permite estimar varianza entre ejecuciones.
- Exportación de matrices de confusión por imagen y metadatos por clase en `metadata.json`.
- No soporta tool calling, agentes, texto, audio ni visión general; es un modelo especializado de un único dataset.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación sobre MoE en visión: el par MoE/control con receta emparejada permite estudiar si la ganancia proviene del enrutamiento o de la inicialización, replicando el protocolo de tres semillas.
- Baseline de segmentación urbana: sirve como referencia fuerte (81,6 mIoU) para comparar nuevos decodificadores o funciones de pérdida sobre Cityscapes a resolución completa.
- Estudio de compuertas y enrutamiento: al documentarse que la compuerta no discrimina, es un punto de partida para probar regularizadores de balanceo o inicializaciones alternativas.
- Reproducción de resultados: los scripts del repositorio regeneran tablas y figuras sin GPU a partir de las matrices de confusión publicadas, útil para auditoría de papers.
- Prototipado en percepción para conducción autónoma: permite evaluar la calidad de máscaras por clase en imágenes de calle antes de invertir en un pipeline propio.
- Análisis de errores por clase: los `metadata.json` con IoU por clase y semilla facilitan identificar clases minoritarias problemáticas (por ejemplo, motocicleta o ciclista) sin reentrenar.
- Docencia y formación: ejemplo completo de diseño experimental con control emparejado, holdout pre-registrado y métricas oficiales.

## Benchmarks y rendimiento

mIoU oficial a nivel de dataset (%) sobre el holdout pre-registrado (`first:500` del split de validación):

| Brazo | Épocas | Pérdida | mIoU medio | Semilla 42 | Semilla 123 | Semilla 456 |
|---|---|---|---|---|---|---|
| `moe_v3cs` | 80 | MoE-V3-CS (4 expertos B/D/Dp/G + compuerta top-2 3×3) | 81,618 | 81,814 | 81,339 | 81,701 |
| `control_nomoe` | 80 | CE + Dice (control emparejado, sin MoE) | 81,168 | 81,561 | 80,556 | 81,388 |

La diferencia media es de 0,45 puntos de mIoU, con solapamiento entre semillas: la semilla 123 del control (80,556) queda por debajo de las tres ejecuciones MoE, pero la semilla 42 del control (81,561) supera a la semilla 123 del MoE (81,339). No se han publicado en la información disponible resultados de otros benchmarks ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con backbone ConvNeXt-V2-Base, decodificador UPerNet y cuatro expertos, y entrada a 1024×2048 en fp32, es previsible una demanda alta, pero el autor no publica la cifra.
- GPU recomendadas: no disponible. Por el tamaño del repo (3,1 GB) y la resolución de entrada, se requiere una GPU con memoria amplia; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado. La resolución completa y la precisión fp32 de los pesos hacen arriesgado asumirlo; no hay datos publicados.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file`; la arquitectura y la lógica de acoplamiento están en el directorio `src/` del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone / decodificador | Resolución | mIoU Cityscapes val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cityscape-moe-v3-experts (`moe_v3cs`) | ConvNeXt-V2-Base + UPerNet + MoE 4 expertos | 1024×2048 | 81,618 (holdout `first:500`) | MIT | Pesos en Hugging Face, código en GitHub |
| cityscape-moe-v3-experts (`control_nomoe`) | ConvNeXt-V2-Base + UPerNet | 1024×2048 | 81,168 (holdout `first:500`) | MIT | Pesos en Hugging Face, código en GitHub |
| Segmentadores Cityscapes de referencia (p. ej. SegFormer, Mask2Former) | Varios | Variable | no disponible en la información proporcionada | Variable | no disponible |

No se dispone de datos comparativos con modelos externos en la información proporcionada; la única comparación documentada es interna, entre el brazo MoE y su control emparejado.

## Limitaciones y advertencias

- Sesgos: entrenado exclusivamente con Cityscapes, dominado por escenas urbanas de Alemania; el rendimiento puede degradarse en otras geografías, condiciones meteorológicas o clases no representadas.
- Alucinación: en segmentación se traduce en máscaras plausibles pero incorrectas en regiones ambiguas u objetos pequeños; no hay estimación de incertidumbre publicada.
- Contexto e idioma: no procesa texto; la etiqueta de idioma `en` se refiere a la documentación, no a una capacidad multilingüe.
- Licencia: pesos y código bajo MIT, lo que permite uso comercial; los manuscritos, tablas y figuras quedan bajo CC-BY-4.0 y requieren atribución. Los datos de Cityscapes mantienen su propia licencia y no se redistribuyen.
- Caveat de producción: el resultado del paper indica que la compuerta no aprende a elegir expertos; la mejora frente al control es pequeña y con solapamiento entre semillas, por lo que no debe presentarse como una ventaja robusta del enrutamiento.
- Evaluación limitada a un holdout de 500 imágenes del split de validación; no se reportan resultados en el test oficial de Cityscapes.
- Artefacto de investigación: sin cifras de latencia, VRAM ni soporte de frameworks de serving; requiere integrar la arquitectura desde el repositorio para su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guillaume-cassez/cityscape-moe-v3-experts
- Repositorio de código, configs y scripts: https://github.com/guillaume-cassez/cityscape-moe-experts
- DOI de concepto del preprint: https://doi.org/10.5281/zenodo.23090081
- Depósito Zenodo vigente en el momento de redacción: https://doi.org/10.5281/zenodo.23147252
- Página del proyecto con PDF en inglés y francés: https://guillaume-cassez.fr/voiture-autonome/cityscapes/moe-experts/
- Depósitos hermanos:
  - https://huggingface.co/guillaume-cassez/cityscape-distmap-aux-regression
  - https://huggingface.co/guillaume-cassez/cityscape-boundary-loss-kervadec
  - https://huggingface.co/guillaume-cassez/cityscape-blob-loss-kofler
  - https://huggingface.co/guillaume-cassez/mednext-moe-v3-brats2023gli
