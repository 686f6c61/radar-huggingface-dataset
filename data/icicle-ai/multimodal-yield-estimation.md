# ICICLE-AI/multimodal-yield-estimation

## Resumen

Multimodal Yield Estimation es un modelo de regresión multimodal desarrollado por ICICLE-AI (instituto NSF de la Universidad Estatal de Ohio) que estima el rendimiento de maíz a nivel de parcela en bushels por acre (bu/acre) combinando dos modalidades: captiones semanales de texto con variables agronómicas y meteorológicas, e imágenes RGB de dron (UAS) de la parcela. El modelo se construye sobre dos backbones preentrenados: Qwen3-Embedding-0.6B para el texto (embeddings de 1024 dimensiones proyectados a 512) y DINOv3 ViT-B/16 para las imágenes (embeddings de 768 dimensiones).

La relevancia del modelo radica en su capacidad de predicción multi-temporal: puede estimar el rendimiento en cualquier semana entre la 1 y la 22 tras la siembra, lo que permite hacer seguimiento del cultivo durante toda la campaña y no solo al final. Está entrenado y evaluado en las semanas 4, 8, 12, 16, 20 y 22, con una temporada de 22 semanas (150 días). El checkpoint publicado tiene 1.961.873 parámetros de pesos y se distribuye con licencia MIT.

Se trata de un modelo de nicho orientado a agricultura digital, no un modelo de propósito general: su pipeline es `tabular-regression` y requiere código personalizado (`trust_remote_code=True`) para cargarse con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fusion de embeddings de texto Qwen3-Embedding-0.6B y vision DINOv3 ViT-B/16) con cabeza de regresion |
| Parametros totales | 1.961.873 (pesos del checkpoint; los backbones se cargan por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa hasta 22 captiones semanales y un numero variable de imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los captiones de ejemplo estan en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que procesa dos flujos de entrada. Por el lado del texto, cada captión semanal contiene 38 frases de características (11 variables meteorológicas de Daymet, 23 variables de química del suelo, topografía y tratamiento) que se embeben con Qwen3-Embedding-0.6B en vectores de 1024 dimensiones y se proyectan a 512 dimensiones mediante una capa compartida. Por el lado de la imagen, los tiles RGB de la parcela capturados con UAS (formato `.tif` con fecha de captura) se embeben con DINOv3 ViT-B/16 en vectores de 768 dimensiones. Ambas representaciones se fusionan y alimentan una cabeza de regresión que predice el rendimiento en bu/acre.

El entrenamiento es multi-temporal: el modelo se entrena y evalúa con cortes (cutoffs) en las semanas 4, 8, 12, 16, 20 y 22 tras la siembra, de modo que en cada corte solo ve las captiones e imágenes de las primeras N semanas. La temporada completa abarca 22 semanas (150 días). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo base de texto es Qwen3-Embedding-0.6B y el de imagen es facebook/dinov3-vitb16-pretrain-lvd1689m.

## Capacidades

- Regresión de rendimiento de maíz a nivel de parcela en bu/acre.
- Predicción multi-temporal: estimación en cualquier semana entre la 1 y la 22 tras la siembra.
- Fusión multimodal de texto (captiones semanales con variables meteorológicas, edáficas y topográficas) e imagen (tiles RGB de dron).
- Manejo de series temporales semanales de captiones (hasta 22 captiones por parcela).
- Manejo de múltiples imágenes por parcela con fechas de captura; el orden no importa.
- Inferencia individual (JSON) y por lotes (JSONL).
- No dispone de generación de texto, tool calling, capacidades de agente ni modo de razonamiento explícito.

## Casos de uso

- Seguimiento del cultivo en campaña: estimar el rendimiento potencial de cada parcela en las semanas 4, 8, 12, 16, 20 y 22 permite detectar parcelas con rendimiento esperado bajo y actuar con tratamiento o riego antes de la cosecha.
- Planificación de cosecha y logística: con predicciones a semana 12 o 16, los agricultores pueden dimensionar maquinaria, silos y transporte con antelación, usando la ventana multi-temporal del modelo.
- Agricultura de precisión por parcela: al combinar variables de suelo (pH, materia orgánica, CEC, P, K) y topografía (elevación, pendiente) con imágenes RGB, el modelo permite priorizar intervenciones en las parcelas con peor pronóstico.
- Investigación agronómica: el modelo sirve como línea base reproducible para estudios de rendimiento con datos de Daymet y vuelos UAS, dado que el repositorio incluye el código de entrenamiento y las versiones exactas de dependencias.
- Integración en plataformas de teledetección: el pipeline de inferencia por lotes (JSONL) permite procesar cientos de parcelas de una campaña en un solo paso, alimentando dashboards de rendimiento.
- Evaluación de tratamientos: al incluir la variable de tratamiento en los captiones, el modelo puede comparar el rendimiento esperado entre parcelas con distintos tratamientos bajo condiciones meteorológicas y edáficas similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint es pequeño (1,96 M de parámetros), pero la inferencia ejecuta Qwen3-Embedding-0.6B y DINOv3 ViT-B/16, que dominan el consumo de memoria.
- GPU recomendadas: no disponible. El autor recomienda GPU; en CPU la inferencia tarda varios minutos porque ejecuta ambos backbones.
- Cabe en GPU de consumo: no disponible de forma explícita, pero al ejecutar un modelo de embeddings de 0,6 B y un ViT-B, es plausible en GPUs de consumo con suficiente VRAM; el autor no lo confirma.
- Opciones de despliegue: transformers con `trust_remote_code=True` (scripts `scripts/inference_single_hf.py` y el equivalente por lotes), Python 3.11 o superior.
- Latencia y throughput estimados: no disponible; solo se indica que en CPU tarda varios minutos por muestra.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un modelo de nicho (regresión de rendimiento de maíz multimodal) sin alternativas identificadas en la información disponible.

## Limitaciones y advertencias

- Modelo de nicho: solo predice rendimiento de maíz a nivel de parcela; no es un modelo de propósito general.
- Requiere código personalizado (`trust_remote_code=True`) para cargarse con transformers, lo que implica revisar el código antes de ejecutarlo en producción.
- Dependencia de dos backbones externos (Qwen3-Embedding-0.6B y DINOv3 ViT-B/16) que deben descargarse y ejecutarse, con el coste computacional asociado.
- Los captiones de texto deben seguir un formato muy específico (38 frases de características con 11 variables meteorológicas, 23 de suelo, topografía y tratamiento); desviarse del formato puede degradar la predicción.
- Requiere al menos una imagen UAS por muestra; el ejemplo incluido no trae los tiles `.tif`, solo rutas de marcador.
- Las semanas se cuentan desde `planting_date`; errores en esa fecha desplazan todas las ventanas temporales.
- No se dispone de información sobre sesgos, riesgo de alucinación (es un modelo de regresión, no generativo), cobertura geográfica del entrenamiento ni rendimiento fuera de las condiciones de los datos de entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los backbones (Qwen3-Embedding-0.6B y DINOv3) antes de desplegar en producción.
- El modelo se entrenó y evaluó en las semanas 4, 8, 12, 16, 20 y 22; las predicciones en otras semanas son posibles pero no están evaluadas explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/ICICLE-AI/multimodal-yield-estimation
- Modelo base de texto: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo base de imagen: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Daymet (fuente de variables meteorológicas): https://daymet.ornl.gov/
- Documentación de modelos personalizados en transformers: https://huggingface.co/docs/transformers/custom_models
- Contacto: Sarikaa Sridhar, sridhar.86@osu.edu
