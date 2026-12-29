# JeonghyeokDo/SAREO-FM

## Resumen

SAREO-FM es un modelo fundacional de teledetección desarrollado por JeonghyeokDo y Kim Munchurl (KAIST-VICLab) que aprende de forma auto-supervisada a partir de imágenes SAR (radar de apertura sintética) e imágenes EO (observación terrestre óptica) mediante un autoencoder enmascarado (MAE) con un codificador compartido. El modelo resuelve el problema de construir representaciones útiles para ambas modalidades, permitiendo transferencia en modo solo SAR, solo EO o conjunto SAR-EO, algo relevante para aplicaciones de observación terrestre donde las imágenes ópticas pueden estar cubiertas por nubes mientras el radar sigue operativo.

La arquitectura se basa en un ViT-B/16 de 86,4 millones de parámetros más un proyector semántico de 1,2 millones, con 256 tokens de parche y dimensión de características de 768. La innovación principal es la supervisión semántica desacoplada: la alineación con un modelo fundacional visual EO congelado (DINOv3 ViT-B/16) se asigna a consultas semánticas aprendibles, mientras que la reconstrucción de píxeles enmascarados se asigna a los tokens de modalidad SAR y EO, interactuando los tres flujos dentro del codificador compartido. El checkpoint se publica bajo licencia MIT y se presenta en ICLR 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (Vision Transformer, parche 16x16) con autoencoder enmascarado y proyector semántico |
| Parametros totales | 86,4 M (codificador) + 1,2 M (proyector semántico) = 87,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 256x256, 256 tokens de parche) |
| Tipos de cuantizacion | fp16 en el checkpoint publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, no de texto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch, fp16, 175 MB) |

## Arquitectura y entrenamiento

SAREO-FM emplea un codificador ViT-B/16 compartido entre las modalidades SAR y EO. El entrenamiento es auto-supervisado con un esquema MAE: se enmascaran píxeles y se reconstruyen, asignando la reconstrucción a los tokens de modalidad. De forma paralela, la alineación semántica con DINOv3 ViT-B/16 congelado se asigna a consultas semánticas aprendibles, de modo que los tres flujos (SAR, EO y semántico) interactúan dentro del mismo codificador. El checkpoint publicado corresponde a un entrenamiento de 352.800 pasos con DINOv3 ViT-B/16 como profesor, configuración que difiere de la predeterminada en `scripts/pretrain.py` del repositorio.

El modelo produce características de 768 dimensiones por token (256 tokens de parche, `[B, 256, 768]`) o características agregadas de 768 dimensiones (`[B, 768]`) para los flujos `sar`, `eo` y `sem`. Las imágenes SAR de un solo canal deben repetirse a tres canales, y las entradas se normalizan como en ImageNet con forma `[B, 3, 256, 256]`.

## Capacidades

- Extracción de características visuales para imágenes SAR, EO o ambas simultáneamente.
- Representaciones separadas por modalidad (`sar`, `eo`) y consultas semánticas (`sem`) alineadas con DINOv3.
- Transferencia en modo solo SAR, solo EO o conjunto SAR-EO.
- Soporte de extracción de tokens por parche o de características agregadas.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo de visión para representaciones.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Segmentación y clasificación de cobertura terrestre: las características `eo` y `sar` pueden alimentar cabezales de segmentación semántica en pipelines de cartografía, aprovechando la ventana de 256 tokens de parche para resolver estructuras locales.
- Detección de cambios en zonas nubladas: al combinar los flujos `sar` y `eo`, el modelo permite comparar observaciones ópticas y de radar en la misma representación, útil cuando la cobertura nubosa impide el seguimiento óptico continuo.
- Búsqueda y recuperación de imágenes satelitales: las características agregadas de 768 dimensiones sirven como embeddings para indexar y recuperar escenas por similitud en catálogos de observación terrestre.
- Monitorización de infraestructuras y zonas urbanas: los tokens `sar` permiten detectar edificios y cambios estructurales independientemente de la iluminación, integrándose en flujos de inspección periódica.
- Detección de vertidos o anomalías marinas: las representaciones SAR son adecuadas para localizar manchas y objetos sobre el agua, donde el radar ofrece contraste estable frente a condiciones atmosféricas.
- Preentrenamiento y ajuste fino para tareas downstream: el checkpoint ViT-B/16 de 87,6 M de parámetros puede inicializar cabezales de clasificación, detección o regresión en conjuntos de datos de teledetección con recursos de GPU moderados.
- Evaluación de cultivos y humedad del suelo: la combinación SAR-EO permite construir características multitemporales para modelos agrícolas que necesitan señales tanto ópticas como de radar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint fp16 ocupa 175 MB; con activaciones para lotes pequeños de imágenes de 256x256, la inferencia cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte PyTorch fiable; para entrenamiento o lotes grandes se recomiendan A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria para lotes pequeños.
- Opciones de despliegue: el modelo se ejecuta con el código del repositorio de GitHub (`sareo_fm.models.SAREOEncoder` y `load_encoder_checkpoint`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAREO-FM (ViT-B/16) | 87,6 M | Imagen 256x256, 256 tokens de parche | MIT | Hugging Face y GitHub |
| DINOv3 ViT-B/16 (profesor) | no disponible en la informacion | no disponible | no disponible | usado como modelo congelado en el entrenamiento |
| Otros modelos fundacionales SAR/EO | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de extracción de características, no un generador: no produce texto ni respuestas.
- Las imágenes SAR de un solo canal deben repetirse a tres canales antes de la inferencia.
- La entrada está fijada a 256x256 con normalización de ImageNet; no se documenta soporte para resoluciones arbitrarias.
- El checkpoint publicado difiere de la configuración predeterminada del script de preentrenamiento del repositorio (profesor DINOv3 ViT-B/16 y 352.800 pasos), lo que puede afectar a la reproducibilidad.
- No se han publicado benchmarks ni evaluaciones downstream en la informacion disponible, por lo que el rendimiento real en tareas concretas no está cuantificado.
- Al ser un modelo auto-supervisado, puede heredar sesgos de los datos de entrenamiento SAR y EO, aunque no se documentan sesgos específicos.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- No se documentan cuantizaciones alternativas ni formatos como GGUF u ONNX; el despliegue depende del código PyTorch del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/JeonghyeokDo/SAREO-FM
- Paper (OpenReview): https://openreview.net/forum?id=XD9uilvuGG
- arXiv: https://arxiv.org/abs/2610.09317
- Código: https://github.com/KAIST-VICLab/SAREO-FM
- Página del proyecto: https://kaist-viclab.github.io/SAREO-FM_site/
