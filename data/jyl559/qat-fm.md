# JYL559/QAT-FM

## Resumen

QAT-FM (Quantile AlignTree Coupling Flow Matching) es un método de generación de imágenes mediante flow matching que introduce un acoplamiento de transporte basado en árboles de cuantiles. Lo desarrolla el grupo de investigación de Junyi Lin y colaboradores (Junyi Lin, Mengyu Li, Jingxuan Hu, Kejun He y Cheng Meng) y está asociado al artículo "Beyond Straightness: Non-Crossing Flow Matching via Quantile AlignTree Coupling", presentado en ICLR 2027. El repositorio de Hugging Face publica los puntos de control entrenados por el autor.

El problema que resuelve es el de los flujos que se cruzan en flow matching estándar: el acoplamiento propuesto empareja el ruido gaussiano con las muestras de datos mediante particiones por cuantiles en un árbol, de forma que cada ejemplo de entrenamiento extrae ruido de su región correspondiente y se reducen los cruces entre trayectorias. El repositorio incluye pares comparativos QAT-FM frente a I-FM en cuatro configuraciones (CIFAR-10, ImageNet-32, CelebA-64 e ImageNet-256).

No se trata de un modelo de lenguaje con parámetros publicados, sino de una colección de modelos de difusión/flow matching con arquitecturas U-Net y LightningDiT-XL, de tamaño no especificado. El proyecto es relevante para investigadores en generación de imágenes y métodos de muestreo eficiente, no para despliegue de chat o agentes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching con acoplamiento Quantile AlignTree; backbone U-Net (CIFAR-10, ImageNet-32, CelebA-64) y LightningDiT-XL (ImageNet-256) |
| Parametros totales | No disponible (no se publican recuentos por checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imágenes, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica; CelebA-64 usa condicionamiento por texto (embeddings de captions), sin listado de idiomas |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), pesos distribuidos en `qatfm/` e `ifm/` dentro del repositorio |

## Arquitectura y entrenamiento

QAT-FM propone un acoplamiento entre la fuente gaussiana y la distribución de datos construido a partir de un árbol de datos que particiona la fuente por cuantiles; cada ejemplo de entrenamiento muestrea el ruido de la región alineada por cuantil, lo que produce trayectorias de flujo no cruzadas. Sobre ese acoplamiento se entrena un modelo de flow matching cuya red predictora es un U-Net para resoluciones 32 y 64 (CIFAR-10, ImageNet-32, CelebA-64) y un LightningDiT-XL para ImageNet-256 con backbone basado en transformer y tokenizador VA-VAE.

Los checkpoints publicados cubren presupuestos de entrenamiento distintos: 100k pasos en CIFAR-10 (sin condicionamiento), 200k pasos en ImageNet-32 (condicionado por clase), 100k pasos en CelebA-64 (condicionado por texto mediante embeddings de captions) y 80k pasos en ImageNet-256 (condicionado por clase). En cada dataset el repositorio proporciona tanto el checkpoint QAT-FM como el de la línea base I-FM para comparación directa. No se detallan el número total de tokens, la composición exacta de los datasets de entrenamiento ni el uso de RLHF/DPO, que no aplican en un modelo de difusión.

## Capacidades

- Generación de imágenes no condicionada (CIFAR-10) y condicionada por clase (ImageNet-32, ImageNet-256).
- Generación condicionada por texto mediante embeddings de captions (CelebA-64).
- Muestreo con solucionadores numéricos; el ejemplo de la model card emplea `euler2` con 64 muestras.
- Integración con el repositorio de código `junyilin559/QAT-FM` para entrenamiento y evaluación.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No se declaran capacidades multilingües, de audio ni de visión más allá de la síntesis de imagen.

## Casos de uso

- Investigación en transporte óptimo y couplings para flow matching: comparar QAT-FM frente a I-FM con los mismos datos y presupuestos de pasos para medir el efecto del acoplamiento no cruzado en la calidad de muestreo.
- Reproducción de resultados del paper: usar los checkpoints de CIFAR-10 e ImageNet-32 con `euler2` y el número de pasos publicado para validar los experimentos de ICLR 2027.
- Generación de imágenes pequeñas condicionadas por clase sobre ImageNet-32 para estudios de escalado y ablaciones entre backbones U-Net y LightningDiT-XL.
- Generación condicionada por texto en baja resolución con CelebA-64, útil para prototipos de pipelines texto-imagen con embeddings precomputados.
- Experimentos de transferencia de tokenizadores latentes: el checkpoint de ImageNet-256 usa VA-VAE, lo que permite validar el pipeline de tokenización y muestreo a mayor resolución.
- Base para desarrollo de métodos de muestreo rápido: al reducir el cruce entre trayectorias, el coupling puede combinarse con solucionadores de pocos pasos y evaluarse frente a baselines.
- Docencia y formación en modelos generativos: el código de evaluación (`eval.py`, configs YAML) sirve como ejemplo reproducible de flow matching con acoplamiento estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del backbone (U-Net para 32/64 y LightningDiT-XL para ImageNet-256), cuyos recuentos de parámetros no se publican. La resolución 256 con un backbone DiT-XL es la configuración más exigente.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; los checkpoints CIFAR-10/ImageNet-32 (U-Net, baja resolución) son los candidatos más razonables para GPU de consumo, aunque no se indica VRAM mínima.
- Opciones de despliegue: scripts Python del repositorio `junyilin559/QAT-FM` (`eval.py`, configs YAML, solver `euler2`), descarga de pesos con `hf download`; no se mencionan servidores de inferencia tipo vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución máxima | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QAT-FM | Flow matching con coupling por cuantiles (U-Net / LightningDiT-XL) | 256 | Clase y texto | MIT | Hugging Face + GitHub |
| I-FM | Flow matching línea base incluida en el mismo repo | 256 | Clase y texto | MIT | Hugging Face + GitHub |
| Otros baselines de flow matching (p. ej. coupling independiente) | Flow matching | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada de forma explícita en el repositorio es frente a I-FM, con los mismos datasets, pasos y backbones. No se dispone de comparación numérica con modelos externos.

## Limitaciones y advertencias

- No se publican métricas (FID, IS, precisión, recall) en la información disponible; el rendimiento debe medirse por el usuario.
- No se detalla el tamaño de los checkpoints ni el número de parámetros, lo que impide estimar requisitos de VRAM y costes de inferencia a partir de la ficha.
- El modelo está entrenado en datasets académicos de baja resolución (32, 64 y 256 píxeles); no hay evidencia de calidad en resoluciones altas ni datos realistas más allá de CIFAR-10, ImageNet y CelebA.
- El condicionamiento por texto solo está presente en CelebA-64 y depende de embeddings de captions precomputados; no es un generador texto-imagen general.
- No hay listado de idiomas; no se debe asumir soporte multilingüe en prompts de texto más allá de los embeddings utilizados.
- No se documentan sesgos del dataset ni análisis de alucinación (no aplica en el sentido de LM, pero sí riesgo de artefactos y memorización de datos de entrenamiento).
- Licencia MIT permitiría uso comercial, pero el código y los pesos se ofrecen sin garantía y el despliegue en producción no está validado por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe soporte de comunidad documentado.

## Enlaces

- Hugging Face: https://huggingface.co/JYL559/QAT-FM
- Paper (arXiv): https://arxiv.org/abs/2609.03443
- OpenReview: https://openreview.net/forum?id=YmLA7r8Hne
- Código: https://github.com/junyilin559/QAT-FM
- Guía de ImageNet-256 / VA-VAE: https://github.com/junyilin559/QAT-FM/blob/main/imagenet256/README.md
- Documentación de datos (CelebA-64): https://github.com/junyilin559/QAT-FM/blob/main/docs/data.md
