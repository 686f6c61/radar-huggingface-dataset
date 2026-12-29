# artificiallouis/SYNTHSCAN-NO-v4.4-Mini

## Resumen

SYNTHSCAN-NO-v4.4-Mini es un modelo de clasificación de texto en noruego (bokmål y nynorsk) especializado en detección de texto generado por IA, publicado por el usuario artificiallouis el 26 de diciembre de 2026. Se presenta como un ajuste fino (*fine-tune*) de FacebookAI/xlm-roberta-large, la variante grande de la familia XLM-RoBERTa de Meta AI, orientado a investigación en detección de contenido sintético.

El modelo se distribuye en formato MLX (Apple Machine Learning framework) con pesos en safetensors y un tamaño de repositorio de 1,6 GB, coherente con un encoder de ~560 millones de parámetros en precisión completa o mixta. Su pipeline declarado es `text-classification` y está etiquetado con los códigos ISO 639-1 `nb` (noruego bokmål) y `nn` (noruego nynorsk).

Su relevancia radica en cubrir un hueco poco atendido: la detección de texto sintético en lenguas escandinavas menores, donde los detectores genéricos entrenados en inglés tienen un rendimiento limitado. El acceso al repositorio está restringido (gated) y la licencia es propia (`synthscan-research`), por lo que su uso requiere aceptar condiciones en Hugging Face y está orientado a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, base FacebookAI/xlm-roberta-large) |
| Parametros totales | No disponible de forma explicita; el repo ocupa 1,6 GB, coherente con ~560 M parametros de xlm-roberta-large |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el formato publicado es MLX con pesos safetensors |
| Idiomas soportados | Noruego bokmål (`nb`) y noruego nynorsk (`nn`) |
| Licencia | `synthscan-research` (licencia propia, acceso restringido) |
| Formato de pesos | Safetensors; compatible con MLX y PyTorch (tags `mlx`, `safetensors`, `pytorch`) |
| Tarea | Clasificacion de texto (deteccion de texto generado por IA) |
| Tamano del repositorio | 1,6 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

La arquitectura subyacente es XLM-RoBERTa-large, un transformer encoder de tipo RoBERTa preentrenado de forma multilingüe con *masked language modeling* sobre corpus de 100 idiomas. Sobre esa base, artificiallouis ha realizado un ajuste fino para convertir el modelo en un clasificador binario o de probabilidad de texto generado por IA en noruego. No obstante, la model card no detalla el procedimiento de ajuste: no se especifica si se congelaron capas, qué hiperparámetros se usaron ni la cabeza de clasificación empleada.

Como datos de entrenamiento o ajuste se referencia el dataset `HuggingFaceFW/fineweb-2`, el corpus multilingüe de alta calidad de Hugging Face, que incluye subconjuntos en noruego y sirve como base para generar pares texto humano/texto sintético. La información disponible no indica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un clasificador encoder). Tampoco se documenta ninguna innovación técnica específica como decodificación especulativa o atención lineal, dado que el modelo no es generativo.

## Capacidades

- Clasificación de texto en noruego bokmål y nynorsk para detectar si un texto ha sido generado por IA.
- Probabilidad o etiqueta de salida para cada fragmento evaluado (pipeline `text-classification`).
- Integración con el ecosistema MLX para ejecución eficiente en Apple Silicon.
- Compatibilidad con PyTorch mediante los pesos safetensors publicados.
- Uso orientado a investigación en detección de contenido sintético y estudios sobre sesgo de detectores.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, al ser un modelo exclusivamente discriminativo.

## Casos de uso

- Moderación de contenido en foros noruegos: el modelo puntúa automáticamente entradas de usuarios para señalar posibles textos generados por IA, aportando un indicador adicional al sistema de moderación humana.
- Investigación en detección de texto sintético en lenguas escandinavas: útil para evaluar cuán bien generalizan los detectores a bokmål y nynorsk frente a modelos entrenados en inglés.
- Auditoría de contenido editorial: redacciones y medios noruegos pueden analizar lote de artículos o resúmenes generados automáticamente para verificar si cumplen políticas de contenido original.
- Estudios académicos sobre sesgos de detectores: un modelo accesible y ligero permite reproducir experimentos sobre falsos positivos en textos humanos de autores no nativos o en dominios técnicos.
- Filtrado de datasets para entrenamiento: al procesar corpus noruegos (por ejemplo, derivados de fineweb-2), el clasificador puede retirar muestras sospechosas de proceder de modelos generativos antes de reutilizarlas.
- Tests de robustez en pipelines de detección: integrar este modelo junto con otros clasificadores para medir concordancia y construir sistemas de votación ante adversariales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~560 M parámetros, la inferencia en fp16 requiere aproximadamente 1,1-1,3 GB de memoria y en fp32 alrededor de 2,2-2,5 GB, más el overhead de activaciones para la secuencia de entrada.
- GPU recomendadas: al ser un encoder de tamaño grande y uso clasificador, puede ejecutarse en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; en entorno de datacenter, A100, H100 o L4 sobran. También es ejecutable en CPU, con mayor latencia.
- Compatibilidad con Apple Silicon: el formato MLX publicado está pensado para chips M1/M2/M3/M4 (serie M), donde debería cargar sin problemas con memoria unificada de 16 GB o más.
- Opciones de despliegue: el repositorio está orientado a MLX; los pesos safetensors permiten cargarlo con `transformers` (AutoModelForSequenceClassification) en PyTorch; despliegue en servidor mediante TGI o vLLM es posible en principio para modelos encoder, aunque no se documenta soporte específico. llama.cpp/Ollama no están indicados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4.4-Mini | No disponible (~560 M, base xlm-roberta-large) | No disponible | Deteccion de texto IA (nb/nn) | synthscan-research | Gated |
| FacebookAI/xlm-roberta-large | ~560 M | 512 tokens (configuracion tipica) | Encoder multilingue generico | MIT | Publico |
| RoBERTa-base (multilingue) | ~125 M | 512 tokens (configuracion tipica) | Encoder multilingue | MIT | Publico |
| Detectores comerciales de texto IA (p. ej. GPTZero, Originality.ai) | No disponibles | No aplica (API) | Deteccion de texto IA | Propietaria | API de pago |

La comparativa directa con detectores noruegos especializados no está disponible. Frente a xlm-roberta-large base, SYNTHSCAN-NO añade la cabeza de clasificación y el ajuste específico para detección en noruego, a costa de una licencia restrictiva y acceso gated. Frente a detectores comerciales, ofrece ejecución local y reproducibilidad para investigación, pero con alcance limitado a dos variedades del noruego.

## Limitaciones y advertencias

- Licencia `synthscan-research` con condiciones propias y acceso restringido en Hugging Face: es imprescindible revisar los términos antes de cualquier uso, y el uso comercial probablemente no está permitido o queda sujeto a autorización.
- Solo cubre noruego bokmål y nynorsk; no debe esperarse buen rendimiento en sueco, danés, inglés ni otras lenguas.
- Riesgo de alucinación o, en este caso, de falsos positivos y falsos negativos: los detectores de texto sintético son intrínsecamente propensos a errores ante textos humanos muy formales o ante textos generados con parafraseo adversarial.
- No se documenta la longitud máxima de entrada ni la estrategia de troceado, lo que limita el diseño de pipelines con textos largos.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de precisión, recall o F1 frente a alternativas; cualquier uso en producción debería ir precedido de una evaluación propia en el dominio objetivo.
- Modelo con 0 descargas y 0 likes en el momento de redactar la ficha; la ausencia de comunidad y de validación externa incrementa el riesgo de comportamiento no documentado.
- Orientado a investigación: no se indica soporte a largo plazo, mantenimiento ni actualizaciones.
- El uso en decisiones sensibles (moderación con consecuencias legales, peritajes) no está respaldado por métricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4.4-Mini
- Modelo base XLM-RoBERTa-large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Dataset de referencia fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Repositorio MLX (framework de ejecucion): https://github.com/ml-explore/mlx
