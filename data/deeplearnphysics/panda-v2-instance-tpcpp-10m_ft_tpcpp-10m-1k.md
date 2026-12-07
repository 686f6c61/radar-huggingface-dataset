# DeepLearnPhysics/panda-v2-instance.tpcpp-10m_ft_tpcpp-10m-1k

## Resumen

Panda V2 Instance es un modelo de segmentación de instancias para datos de física de partículas, desarrollado por el grupo DeepLearnPhysics. Concretamente, esta variante (`panda-v2-instance.tpcpp-10m_ft_tpcpp-10m-1k`) parte del encoder de `panda-v2.tpcpp-10m`, preentrenado sobre el conjunto TPCpp-10M, y lo adapta mediante LoRA de rango 16 junto con una cabeza de segmentación afinada sobre 1.000 eventos etiquetados. El resultado son los pesos evaluados en el split de test del artículo asociado.

El modelo opera sobre nubes de puntos derivadas de detectores de proyección temporal (TPC), típicas en experimentos de física de altas energías y nuclear, y su tarea es asignar a cada punto un identificador de instancia, una clase y una confianza. Resuelve el problema de separar trazas y depósitos superpuestos en eventos de colisión, una tarea clásica de reconstrucción que tradicionalmente requiere algoritmos heurísticos.

Es relevante porque forma parte de una línea de trabajo que traslada técnicas de representación a nivel de sensor desde la visión por computador a la física experimental, con un modelo compacto (unos 59,8 millones de parámetros, 0,2 GB en safetensors) y entrenado con un presupuesto de datos reducido gracias al preentrenamiento y a la adaptación con LoRA. La información disponible sobre arquitectura interna, contexto e idiomas es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (encoder Panda V2 con cabeza de segmentación de instancias; detalles en el paper) |
| Parametros totales | 59.836.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo sobre nubes de puntos, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico; entrada de nubes de puntos) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | pimm |
| Dataset de entrenamiento | DeepLearnPhysics/tpcpp-10m (1.000 eventos etiquetados para el ajuste) |
| Adaptacion | LoRA, rango 16 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de transferencia en dos etapas. Primero se parte del encoder `panda-v2.tpcpp-10m`, preentrenado sobre el conjunto TPCpp-10M de 10 millones de eventos (según la nomenclatura del dataset). Sobre ese encoder se aplica una adaptación LoRA de rango 16 y se afina conjuntamente con la cabeza de segmentación de instancias sobre 1.000 eventos etiquetados de TPCpp-10M. Los pesos publicados corresponden al mejor checkpoint de validación de la ejecución `panda-v2-sphenix-n1000-from-sphenix`, evaluado en el split de test del artículo.

La model card no detalla la composición interna del encoder (número de capas, mecanismo de atención, tratamiento de la nube de puntos) ni el número exacto de tokens o eventos usados en el preentrenamiento más allá de la referencia al dataset. Sí se menciona que la inferencia puede ejecutarse con FlashAttention o, en GPUs sin soporte, con el backend de atención de PyTorch (`attention_backend="torch"`). El artículo de referencia es "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics" (arXiv 2609.00611).

## Capacidades

- Segmentación de instancias sobre nubes de puntos de detectores TPC: asigna a cada punto un identificador de instancia, una clase y una confianza mediante `model.postprocess(output)`.
- Clasificación por punto de las instancias detectadas.
- Producción de puntuaciones de confianza por instancia, útiles para filtrado y umbralizado en pipelines de reconstrucción.
- Adaptación mediante LoRA, lo que permite reajustes con pocos datos etiquetados.
- Inferencia en GPU con backend FlashAttention o fallback a atención de PyTorch.
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo, visión genérica ni audio.

## Casos de uso

- Reconstrucción de eventos en experimentos TPC: el modelo separa depósitos y trazas superpuestas en un evento, sustituyendo o complementando algoritmos heurísticos de clustering por una segmentación aprendida punto a punto.
- Etiquetado asistido de datos experimentales: al producir instancias con confianza, puede usarse para preanotar eventos y reducir el esfuerzo de anotación manual en campañas de física de partículas.
- Control de calidad y monitorización del detector: la comparación entre instancias predichas y esperadas por simulación puede señalar anomalías en la respuesta del detector.
- Transferencia a nuevos detectores o configuraciones: gracias al esquema LoRA y al preentrenamiento, puede reajustarse con un conjunto pequeño de eventos etiquetados de un detector distinto (el nombre del checkpoint sugiere transferencia desde sPHENIX).
- Análisis offline por lotes: con 0,2 GB de pesos y 59,8 M de parámetros, es viable procesar grandes volúmenes de eventos en clústeres con GPU.
- Prototipado e investigación en representación a nivel de sensor: sirve como base para estudiar técnicas de aprendizaje de representaciones aplicadas a física de altas energías y nuclear.
- Integración en pipelines de análisis con `pimm`: carga directa mediante `pimm.from_pretrained` y transformaciones de evaluación definidas en la configuración del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que los pesos corresponden al mejor checkpoint de validación evaluado en el split de test del artículo, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 59,8 M de parámetros en safetensors (0,2 GB de repo), la huella de pesos es inferior a 1 GB, por lo que la VRAM dominante dependerá del tamaño del lote de nubes de puntos.
- GPU recomendadas: no especificadas; la model card menciona GPUs con y sin soporte de FlashAttention.
- Cabe en GPU de consumo: probable por el tamaño de parámetros, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería `pimm` (`pimm.from_pretrained`), con `attention_backend="torch"` en GPUs sin FlashAttention. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación de instancias sobre nubes de puntos en física de partículas ni sus métricas.

## Limitaciones y advertencias

- Licencia no especificada: no puede confirmarse el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Entrenado sobre un conjunto concreto (TPCpp-10M) y afinado con solo 1.000 eventos: el rendimiento puede degradarse en detectores, condiciones de ruido o rangos de energía distintos.
- Riesgo de falsos positivos y fusiones de instancias en eventos con alta densidad de depósitos; las confianzas por instancia deben calibrarse en el dominio de destino.
- No es un modelo lingüístico: no soporta texto, tool calling ni agentes; las fichas de evaluación basadas en idioma no aplican.
- Dependencia de la librería `pimm` y de las transformaciones de evaluación específicas del repositorio; una preparación de entrada incorrecta invalida los resultados.
- Sin datos publicados de benchmarks en esta ficha: no es posible verificar el rendimiento de forma independiente.
- El checkpoint está vinculado a una ejecución concreta (`panda-v2-sphenix-n1000-from-sphenix`); cambios en el pipeline de evaluación pueden alterar los resultados.
- Sin información sobre sesgos más allá de los derivados del dataset de física experimental utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.tpcpp-10m_ft_tpcpp-10m-1k
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.tpcpp-10m
- Dataset: https://huggingface.co/datasets/DeepLearnPhysics/tpcpp-10m
- Repositorio `pimm`: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo (arXiv): https://arxiv.org/abs/2609.00611
