# ChodBhangra/knee-cartilage-segmentation

## Resumen

Knee Cartilage Segmentation es un repositorio de investigación publicado en Hugging Face por el usuario ChodBhangra que proporciona un banco de pruebas de aprendizaje profundo para la segmentación multiclase de cartílago de rodilla en imágenes de resonancia magnética (MRI). El modelo aborda la segmentación de tres estructuras anatómicas concretas: cartílago femoral (FC), cartílago tibial medial (MTC) y cartílago tibial lateral (LTC), sobre el conjunto de datos Osteoarthritis Initiative (OAI / OAIZIB-CM).

El repositorio no es un modelo único preentrenado, sino un marco de experimentación que permite entrenar y evaluar cinco arquitecturas de segmentación distintas: UNet 2D, Pseudo3D (2.5D con apilado de canales en tripletes), nnUNet 2D con bloques residuales y supervisión profunda, TransUNet híbrido CNN-Transformer con cuello de botella ViT, y UNet3D volumétrico con puertas de atención. Esta orientación a la comparación de arquitecturas lo hace relevante para investigadores que trabajan en imagen médica y quieren reproducir o extender experimentos de segmentación de cartílago.

El tamaño del repositorio, 416,8 GB, sugiere que incluye pesos, datos o artefactos de entrenamiento de gran volumen, aunque la model card no detalla su contenido exacto. La información pública disponible es muy limitada: no se especifican parámetros, contexto, licencia ni idiomas, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiple: UNet 2D, Pseudo3D (2.5D), nnUNet 2D, TransUNet (CNN+ViT), UNet3D con attention gates |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio ocupa 416,8 GB; la model card no detalla formatos) |

## Arquitectura y entrenamiento

El repositorio agrupa cinco arquitecturas de segmentación con enfoques distintos. UNet 2D actúa como línea base por cortes individuales. Pseudo3D implementa un esquema 2.5D mediante apilado de canales en tripletes de cortes adyacentes, lo que aporta contexto inter-slice sin el coste computacional de un modelo volumétrico completo. nnUNet 2D incorpora bloques residuales y supervisión profunda, siguiendo la filosofía de configuración automática del framework nnU-Net. TransUNet combina un codificador CNN con un cuello de botella basado en Vision Transformer, capturando dependencias globales. UNet3D procesa volúmenes completos e incorpora puertas de atención para ponderar regiones relevantes.

No se dispone de información sobre el número de tokens o volúmenes de entrenamiento, la composición exacta del dataset más allá de la referencia a OAI/OAIZIB-CM, ni sobre el uso de técnicas de aumento de datos, funciones de pérdida o estrategias de validación. Tampoco se documenta si hubo entrenamiento con datos adicionales o ajuste fino. La model card únicamente describe la infraestructura de experimentación y el procedimiento de ejecución mediante `run_config.py`, con opciones como `--model unet --gpu 0 --fraction 50 --yes`.

## Capacidades

- Segmentación multiclase de cartílago de rodilla en MRI: distingue cartílago femoral (FC), tibial medial (MTC) y tibial lateral (LTC).
- Soporte de cinco arquitecturas de segmentación seleccionables por configuración: unet, pseudo3d, nnunet, transunet y unet3d.
- Procesamiento 2D por cortes, 2.5D por tripletes de cortes y 3D volumétrico completo.
- Generación de notebooks de experimento mediante `run_config.py`, con ejecución interactiva o no interactiva.
- Entrenamiento con fracciones configurables del dataset (parámetro `--fraction`), útil para experimentos rápidos o ablaciones.
- Selección de GPU mediante parámetro `--gpu`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step ni procesamiento de lenguaje, al tratarse de un modelo de visión médica.
- Capacidades multilingües: no aplica.

## Casos de uso

- Investigación en segmentación de cartílago de rodilla: el repositorio permite reproducir y comparar cinco arquitecturas sobre OAI/OAIZIB-CM, facilitando estudios de ablación controlados con la misma configuración de datos y hardware.
- Evaluación de arquitecturas 2D frente a 3D: un equipo de imagen médica puede entrenar UNet 2D y UNet3D con la misma fracción de datos para cuantificar la ganancia de contexto volumétrico en la delineación de MTC y LTC.
- Desarrollo de herramientas de artrosis de rodilla: la segmentación precisa de FC, MTC y LTC es un paso previo al cálculo de métricas de grosor y pérdida de cartílago asociadas a la progresión de la osteoarthritis.
- Prototipado de pipelines clínicos: el script `run_config.py` permite lanzar experimentos no interactivos en servidores con GPU, integrándose en flujos de investigación que requieren entrenamientos desatendidos.
- Benchmarking de TransUNet en imagen médica: investigadores interesados en codificadores híbridos CNN-Transformer pueden usar el repositorio como base para comparar el cuello de botella ViT frente a UNet puro.
- Docencia y formación: el repositorio sirve como material práctico para cursos de deep learning aplicado a imagen médica, con cinco arquitecturas de referencia y un dataset público conocido.
- Experimentación con subconjuntos de datos: el parámetro `--fraction` facilita pruebas rápidas de viabilidad antes de lanzar entrenamientos completos sobre el dataset íntegro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de la arquitectura seleccionada (UNet 2D es la más ligera; UNet3D y TransUNet son las más exigentes) y del tamaño de volumen de entrada, que no se documenta.
- GPU recomendadas: no disponible. El repositorio permite seleccionar GPU con `--gpu 0`, pero no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no disponible. UNet 2D y Pseudo3D podrían caber en GPUs de consumo según el tamaño de lote y resolución, pero no hay datos confirmados.
- Opciones de despliegue: el repositorio está orientado a entrenamiento e investigación mediante Python y `run_config.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de segmentación de imagen.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 416,8 GB, por lo que se requiere espacio en disco considerable para clonarlo y ejecutar experimentos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados comparativos con otros modelos de segmentación de cartílago ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información pública muy escasa: no se especifican licencia, parámetros, formato de pesos ni métricas de rendimiento, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no puede confirmarse si el uso comercial está permitido; es imprescindible contactar con el autor antes de cualquier despliegue comercial.
- Orientado a investigación: el repositorio es un banco de pruebas de arquitecturas, no un modelo clínico validado; no debe usarse para diagnóstico sin validación externa.
- Dependencia del dataset OAI/OAIZIB-CM: el rendimiento fuera de esa distribución de datos (otros escáneres, protocolos o poblaciones) no está documentado.
- Riesgo de sobreajuste a la anatomía y protocolo de adquisición del dataset de entrenamiento.
- Tamaño del repositorio de 416,8 GB: requiere infraestructura de almacenamiento significativa y puede dificultar su descarga y replicación.
- Sin información sobre sesgos poblacionales del dataset subyacente.
- No se documentan limitaciones de contexto o idioma porque el modelo no procesa texto.
- Ausencia de pipeline declarado en Hugging Face: la integración con herramientas estándar del ecosistema no está garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ChodBhangra/knee-cartilage-segmentation
- Dataset Osteoarthritis Initiative (OAI): no se proporciona enlace directo en la información disponible.
- Paper o publicación asociada: no disponible.
- Repositorio de código o demo: no disponible.
