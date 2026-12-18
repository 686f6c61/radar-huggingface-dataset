# ICICLE-AI/multimodal-yield-estimation

## Resumen

Multimodal Yield Estimation es un modelo de regresión tabular multimodal desarrollado por ICICLE-AI (instituto financiado por la NSF en la Universidad Estatal de Ohio) que estima el rendimiento de maíz a nivel de parcela en bushels por acre (bu/acre) a partir de dos fuentes de datos: captiones semanales de texto con condiciones del campo y ortoimágenes RGB capturadas con drones (UAS). El modelo combina embeddings de texto de Qwen3-Embedding-0.6B (1024 dimensiones proyectadas a 512) con embeddings de imagen de DINOv3 ViT-B/16 (768 dimensiones) para producir una predicción continua de rendimiento en cualquier punto de la temporada de cultivo.

El checkpoint publicado incluye 1.961.873 parámetros propios (la mayor parte del cómputo reside en los backbones congelados de texto e imagen) y cubre una temporada de 22 semanas (150 días) tras la siembra, con evaluaciones en las semanas 4, 8, 12, 16, 20 y 22. Es relevante para el sector de agricultura digital porque permite estimar rendimiento de forma temprana y multi-temporal, integrando variables meteorológicas (Daymet), químicas del suelo, topografía y observaciones visuales en un único pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fusion de embeddings de texto e imagen) con capas de proyeccion y regresion; backbones congelados Qwen3-Embedding-0.6B y DINOv3 ViT-B/16 |
| Parametros totales | 1.961.873 (checkpoint propio; los backbones se cargan por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa hasta 22 captiones semanales, una por semana) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un regresor multimodal que procesa dos modalidades en paralelo. Por un lado, cada captión semanal (que describe 38 variables: 11 meteorológicas de Daymet, 23 de química del suelo, topografía y un proxy de humedad previa a la siembra) se embebe con Qwen3-Embedding-0.6B en vectores de 1024 dimensiones que después se proyectan a 512 mediante una capa compartida. Por otro, las teselas RGB de la parcela capturadas con UAS se embeben con DINOv3 ViT-B/16 (768 dimensiones). Ambas representaciones se combinan junto con la información temporal (semana de corte, antigüedad de la imagen) para predecir el rendimiento en bu/acre.

El entrenamiento cubre una temporada de 22 semanas (150 días) y se evalúa en seis puntos de corte (semanas 4, 8, 12, 16, 20 y 22), lo que permite estimaciones progresivas a lo largo del ciclo del cultivo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (en un problema de regresión supervisada no serían de aplicación directa). El modelo requiere `trust_remote_code=True` para cargar el código personalizado de arquitectura.

## Capacidades

- Regresión tabular multimodal para estimación de rendimiento de maíz (bu/acre) a nivel de parcela.
- Procesamiento de series temporales de captiones semanales (hasta 22 semanas tras la siembra).
- Integración de embeddings de imagen RGB de drones (UAS) con fechas de captura.
- Estimación en cualquier semana entre la 1 y la 22 (puntos de corte entrenados en 4, 8, 12, 16, 20 y 22).
- Manejo de variables meteorológicas, químicas del suelo y topográficas mediante texto estructurado.
- Inferencia por muestra individual (JSON) y por lotes (JSONL).
- No dispone de generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo puramente predictivo/regresivo.

## Casos de uso

- **Estimación temprana de rendimiento para aseguradoras agrícolas**: el modelo puede predecir bu/acre desde la semana 4 usando solo captiones meteorológicas y de suelo, lo que permite ajustar pólizas y detectar parcelas en riesgo antes de la cosecha.
- **Monitorización de parcelas con drones en campaña**: integrando teselas RGB de UAS con captiones semanales, los agrónomos pueden seguir la evolución del cultivo semana a semana y comparar la predicción con el rendimiento real al final de temporada.
- **Planificación logística de cosecha**: con estimaciones a semana 16 o 20, los operadores pueden priorizar parcelas con mayor rendimiento esperado y dimensionar maquinaria y transporte.
- **Investigación agronómica multi-temporal**: el modelo permite estudiar el impacto de variables de suelo (pH, materia orgánica, CEC) y meteorológicas (GDD, precipitación) sobre el rendimiento usando los puntos de corte como análisis de sensibilidad temporal.
- **Sistemas de recomendación de tratamiento**: al evaluar predicciones antes y después de una intervención (fertilización, riego), se puede cuantificar el efecto estimado sobre el rendimiento final.
- **Validación de modelos de simulación de cultivos**: las predicciones del modelo pueden usarse como referencia empírica para calibrar o contrastar simuladores agronómicos basados en procesos.
- **Procesamiento por lotes de carteras de parcelas**: la inferencia JSONL permite evaluar cientos de parcelas en una sola pasada, adecuada para plataformas de agricultura digital que gestionan múltiples explotaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint propio ocupa 0.0 GB en el Hub, pero la inferencia carga Qwen3-Embedding-0.6B (aproximadamente 1,2 GB en fp16) y DINOv3 ViT-B/16 (aproximadamente 0,35 GB en fp16), por lo que se estima un consumo en torno a 3-4 GB de VRAM en precisión completa.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; se recomienda GPU para evitar los "varios minutos" que tarda la inferencia en CPU según la model card.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: scripts de inferencia propios del repositorio (`scripts/inference_single_hf.py`) con `transformers` y `sentence-transformers`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card indica que en CPU la inferencia tarda varios minutos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de estimación de rendimiento multimodal con las mismas características en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ICICLE-AI/multimodal-yield-estimation | 1.961.873 (checkpoint propio) | 22 semanas de captiones | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado específicamente para maíz y para el formato de captiones semanales descrito (38 variables por semana); no es generalizable a otros cultivos sin reentrenamiento.
- Requiere al menos una imagen UAS por muestra y captiones semanales desde la semana 0; la ausencia de datos reduce o invalida la predicción.
- La inferencia en CPU tarda varios minutos por muestra, lo que limita su uso interactivo sin GPU.
- Riesgo de alucinación no aplicable en sentido estricto (es un regresor), pero sí existe riesgo de predicciones fuera de rango si las entradas se salen de la distribución de entrenamiento.
- No se documentan sesgos conocidos ni evaluación por regiones geográficas; la generalización fuera de las condiciones de entrenamiento (EE. UU., datos Daymet) no está garantizada.
- La licencia MIT permite uso comercial, pero el modelo depende de Qwen3-Embedding-0.6B y DINOv3, cuyas licencias deben verificarse por separado antes de desplegar en producción.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar dicho código antes de usarlo en entornos productivos.
- No se proporcionan métricas de error (RMSE, MAE, R²) en la información disponible, por lo que no se puede evaluar su precisión frente a alternativas.

## Enlaces

- [Hugging Face: ICICLE-AI/multimodal-yield-estimation](https://huggingface.co/ICICLE-AI/multimodal-yield-estimation)
- [Qwen/Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B)
- [facebook/dinov3-vitb16-pretrain-lvd1689m](https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m)
- [Daymet (ORNL)](https://daymet.ornl.gov/)
- [Hugging Face custom models](https://huggingface.co/docs/transformers/custom_models)
- [Licencia MIT del repositorio](https://huggingface.co/ICICLE-AI/multimodal-yield-estimation/blob/main/LICENSE)
