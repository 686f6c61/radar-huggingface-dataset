# jimmylomro/hercunet-v0

## Resumen

HercUNet v0 (run301) es un modelo de segmentación de superficies (sheets) de papiro carbonizado en rollos de Herculano a partir de tomografías X-ray µCT. Lo desarrolla el usuario jimmylomro como parte de su proyecto hercUNet, orientado al reto Vesuvius (ScrollPrize). El modelo resuelve la detección de las superficies mediales del papiro enrollado, una tarea crítica para la reconstrucción virtual y posterior lectura de los textos carbonizados.

Técnicamente es una U-Net autorrefinante de tipo nnU-Net (`nnUNetResEncUNetLPlans`) con un vástago de entrada ampliado a 8 canales (CT, predicción previa y 6 orientaciones) y una cabeza de afinidad. La inferencia es iterativa: se realimenta el softmax de la pasada anterior mediante mezcla Jacobi. Se inicializa (warm-start) desde el detector de superficies m7 de ScrollPrize y se entrena sobre pseudoetiquetas ∇φ de etapa 1 más un corpus de repetición (rehearsal) minado de m7. El repo pesa 1,6 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net ResEncUNet L (U-Net autorrefinante con vástago de 8 canales y cabeza de afinidad) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión/segmentación 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoints (`checkpoint_best.pth`, `checkpoint_latest.pth`) dentro de estructura nnU-Net (`plans.json`, `dataset.json`, `dataset_fingerprint.json`) |

## Arquitectura y entrenamiento

HercUNet v0 parte de la geometría de `nnUNetResEncUNetLPlans`, parcheada a 5 canales de entrada en `plans.json` (CT + 4 crestas candidatas/previas). Sin embargo, el entrenador construye en realidad un vástago de 8 canales compuesto por `[CT, prev, orientation×6]` más una cabeza de afinidad, y la inferencia es iterativa: se introduce el softmax de la pasada anterior y se aplica mezcla Jacobi. Por eso el checkpoint no es ejecutable con `nnUNetv2_predict` estándar (construiría una red incorrecta de forma silenciosa); requiere el código de inferencia de `hercunet`.

El entrenador es `nnUNetTrainer_AffinityMalis_IterDagger_500epochs`, con `K=4` canales candidatos. La receta exacta (run301) está en `hercunet/recipes/hercunet.yml` del repositorio. El modelo se inicializa desde el detector de superficies m7 de ScrollPrize y se entrena sobre pseudoetiquetas ∇φ de etapa 1 más un corpus de rehearsal minado de m7, con un esquema de online-DAgger iterativo. El dataset define canales `{CT, cand0..3}` y etiquetas `{background:0, surface:1, ignore:2}` con Tiff3DIO.

## Capacidades

- Segmentación 3D de superficies mediales (sheets) de papiro en volúmenes X-ray µCT de rollos carbonizados.
- Refinamiento iterativo de la predicción: cada pasada realimenta el softmax anterior (mezcla Jacobi), mejorando la coherencia de la superficie detectada.
- Integración con el flujo de entrenamiento de nnU-Net: permite warm-start, reentrenamiento y fine-tuning desde el checkpoint publicado.
- Soporte de online-DAgger para corregir errores de la política durante el entrenamiento.
- No es un modelo de lenguaje: no ofrece generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reconstrucción virtual de rollos de Herculano: usar HercUNet v0 para detectar las superficies del papiro en volúmenes µCT y alimentar el pipeline de "unrolling" virtual que permite leer textos carbonizados sin abrirlos físicamente.
- Investigación en el reto Vesuvius/ScrollPrize: emplear el checkpoint como punto de partida (warm-start) para experimentos de segmentación de superficies con `hercunet train fit --pretrained-hf jimmylomro/hercunet-v0`.
- Fine-tuning sobre nuevos escaneos: reentrenar el modelo con datasets propios de rollos o fragmentos usando la receta `hercunet.yml` y el corpus `hercunet-corpus`.
- Segmentación iterativa con DAgger: aplicar el esquema de refinamiento iterativo en otros dominios de imagen 3D donde la predicción previa ayude a guiar la siguiente pasada.
- Análisis de estructura interna de materiales enrollados: adaptar la arquitectura de vástago ampliado y cabeza de afinidad a otros materiales con superficies mediales (no papiro) mediante fine-tuning.
- Benchmarking de detectores de superficie: comparar el rendimiento de HercUNet v0 frente al detector m7 de ScrollPrize en el mismo corpus de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de parche de `nnUNetResEncUNetLPlans` y del número de pasadas iterativas.
- GPU recomendadas: no disponible. Al tratarse de un modelo 3D tipo nnU-Net L, se espera que requiera GPU con memoria suficiente para volúmenes 3D (no se especifica modelo concreto).
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: inferencia mediante el código `hercunet` (no compatible con `nnUNetv2_predict` estándar). Entrenamiento mediante `hercunet train fit` con `pip install -e ".[train]"`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| HercUNet v0 (run301) | U-Net 3D autorrefinante (nnU-Net ResEncUNet L) | Volúmenes µCT 3D | MIT | Hugging Face (`jimmylomro/hercunet-v0`) |
| ScrollPrize m7 surface detector | Detector de superficies de referencia | Volúmenes µCT 3D | no disponible | Referencia del proyecto ScrollPrize |
| nnU-Net ResEncUNet L estándar | U-Net 3D genérico | Volúmenes 3D | Apache 2.0 (nnU-Net) | Disponible públicamente |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no es ejecutable con `nnUNetv2_predict` estándar: la red real tiene vástago de 8 canales y cabeza de afinidad, y la inferencia es iterativa; usar el predictor estándar construye una red incorrecta de forma silenciosa.
- `plans.json` solo describe la geometría base; el vástago, la cabeza y la iteración viven en el código `hercunet`.
- Riesgo de sobreajuste al dominio específico de papiro carbonizado de Herculano; no se han documentado evaluaciones en otros materiales o dominios.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible.
- No hay datos sobre sesgos, idiomas ni cuantizaciones (no aplica a un modelo de segmentación).
- Licencia MIT, pero la model card remite a la licencia del repositorio de GitHub para más detalle; conviene verificar términos antes de uso comercial.
- El modelo es v0 (run301) y está en fase temprana de desarrollo; el autor no garantiza estabilidad de la API ni del formato de checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/jimmylomro/hercunet-v0
- Repositorio de código y documentación: https://github.com/jimmylomro/hercUNet
- Corpus de entrenamiento: https://huggingface.co/datasets/jimmylomro/hercunet-corpus
- Documentación de entrenamiento: https://github.com/jimmylomro/hercUNet/blob/main/docs/training.md
- Receta de entrenamiento (run301): https://github.com/jimmylomro/hercUNet/blob/main/hercunet/recipes/hercunet.yml
