# kooroshrh/MURL-SR

## Resumen

MURL-SR es un modelo de superresolución de imagen perceptual desarrollado por KooroshRH, orientado a la restauración de imágenes y a la supresión de detalles alucinados en superresolución generativa. El modelo se presenta como un fine-tuning del modelo base CSWRY/VOSR-1.4B en su variante one-step, es decir, un modelo de flujo que genera la imagen de alta resolución en una única evaluación de red.

La contribución técnica principal es la Multimodal Unified Representation (MURL), una representación que combina apariencia visual, segmentación y profundidad para medir discrepancias entre la imagen generada y la de referencia. MURL se emplea únicamente durante el entrenamiento, mediante supervisión directa y un proceso de preferencia tipo DPO consciente de alucinaciones, de modo que en inferencia no añade coste computacional.

El repositorio contiene los pesos en el formato de checkpoint de VOSR (ficheros `args.json` y `ema_model.safetensors`), con un tamaño total de 5,6 GB y licencia Apache 2.0. Es relevante para investigadores y desarrolladores que trabajan en superresolución generativa donde la fidelidad estructural importa tanto como la nitidez percibida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de flujo one-step (fine-tuning de VOSR-1.4B) |
| Parametros totales | 1,4 mil millones (según denominación VOSR-1.4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`ema_model.safetensors` + `args.json`) |

## Arquitectura y entrenamiento

MURL-SR parte de VOSR-1.4B one-step, un modelo de flujo que realiza superresolución en una sola evaluación de red en lugar de requerir múltiples pasos de difusión. Sobre esa base se aplica un fine-tuning guiado por una Multimodal Unified Representation que codifica simultáneamente apariencia visual, mapas de segmentación y mapas de profundidad. Esta representación se usa para detectar discrepancias entre la salida generada y la referencia, es decir, detalles inventados que no corresponden a la escena real.

El entrenamiento combina supervisión directa con un procedimiento de optimización de preferencias (DPO) consciente de alucinaciones, que penaliza las salidas con mayor discrepancia multimodal. Como MURL solo interviene en la fase de entrenamiento, la inferencia se reduce a una única pasada del modelo, lo que mantiene el coste de despliegue bajo en comparación con pipelines de difusión multi-paso. No se han publicado en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset ni detalles del esquema de RLHF/DPO más allá de lo indicado.

## Capacidades

- Superresolución de imagen en un solo paso de inferencia.
- Restauración de imágenes con supresión de detalles alucinados gracias al entrenamiento con MURL.
- Pipeline de imagen a imagen (`image-to-image`), con entrada de imágenes de baja resolución y salida de alta resolución.
- Integración con PyTorch y carga mediante safetensors.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al tratarse de un modelo de visión.
- No se ha documentado soporte de visión general, audio ni modos de pensamiento.

## Casos de uso

- Restauración de fotografías antiguas o degradadas: el modelo reconstruye detalle fino en una sola pasada, lo que permite procesar lotes grandes sin el coste de pipelines de difusión multi-paso.
- Mejora de imágenes satelitales o de teledetección: la supervisión con mapas de segmentación y profundidad reduce el riesgo de inventar estructuras que no existen en el terreno.
- Escalado de material de archivo para cine o televisión: el modelo puede ampliar fotogramas de baja resolución manteniendo coherencia estructural, útil en flujos de postproducción.
- Preprocesado para pipelines de visión por computador: aumentar la resolución de imágenes de entrada antes de modelos de detección o segmentación, con menor riesgo de artefactos inventados.
- Restauración de imágenes médicas de baja resolución: la penalización de alucinaciones es especialmente relevante en dominios donde los detalles inventados pueden inducir a error diagnóstico.
- Generación de miniaturas y assets web de alta calidad: el modelo permite escalar imágenes de producto o catálogo en un solo paso, adecuado para servicios con requisitos de latencia estrictos.
- Investigación en superresolución generativa: el repositorio incluye código de entrenamiento e inferencia, lo que facilita reproducir y extender el método MURL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,4 mil millones de parámetros en precisión completa se sitúa en torno a 3-6 GB, aunque no se ha confirmado en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de parámetros es plausible en GPU de consumo con VRAM suficiente, pero no hay datos oficiales.
- Opciones de despliegue: el repositorio proporciona un script de inferencia en PyTorch (`scripts/inference.py`) y descarga automática de pesos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| MURL-SR | 1,4 mil millones | Superresolución one-step con DPO consciente de alucinaciones | Apache 2.0 | Hugging Face y GitHub |
| CSWRY/VOSR-1.4B | 1,4 mil millones | Modelo de flujo one-step base | No disponible | Hugging Face |
| Otros modelos de superresolución generativa | No disponible | Difusión multi-paso o GAN | Variable | Variable |

No se dispone de datos comparativos de rendimiento entre MURL-SR y alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se han documentado sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- El riesgo de alucinación es el problema central que el modelo aborda, pero no se han publicado métricas cuantitativas que confirmen su reducción frente al modelo base.
- No se especifican limitaciones de resolución de entrada, dominio de aplicación ni tipo de imágenes soportadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base CSWRY/VOSR, cuya licencia no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 1 like, lo que indica un modelo reciente y sin validación comunitaria extensa; no se recomienda su uso en producción sin evaluación propia.
- El paper asociado aparece como "arXiv coming soon", por lo que no hay publicación revisada por pares disponible.
- El tamaño del repositorio (5,6 GB) es notable para un modelo de 1,4 mil millones de parámetros, lo que puede indicar pesos en precisión alta o ficheros adicionales; conviene verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/kooroshrh/MURL-SR
- GitHub: https://github.com/KooroshRH/MURL-SR
- Modelo base VOSR: https://github.com/cswry/VOSR
- Modelo base en Hugging Face: https://huggingface.co/CSWRY/VOSR
- arXiv: pendiente de publicación ("coming soon")
