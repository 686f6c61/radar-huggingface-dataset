# adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp16

## Resumen

Celerity 504M 8K es un checkpoint de investigación de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un transformer decoder-only de aproximadamente 504 millones de parámetros con una ventana de contexto de 8192 tokens, pensado como parte de un estudio de ablación sobre tokens por parámetro (TPP) y esquemas de dropout en la atención. El identificador del repositorio (`ad0p4-ild-tpp16`) refleja la configuración concreta del experimento: dropout de atención con valor final 0,4, escalado lineal por capas y 16 tokens por parámetro nominal.

El modelo no es un producto listo para producción, sino un artefacto de investigación que documenta una configuración específica dentro de una matriz de experimentos. Su relevancia es metodológica: permite reproducir y comparar el efecto de distintas tasas de dropout de atención y distintos regímenes de TPP sobre el rendimiento de un modelo de tamaño medio entrenado sobre CommonPile. Emplea embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE, lo que condiciona su comportamiento en contextos largos.

La información pública disponible es escasa: no hay model card con resultados de evaluación, no se declaran idiomas soportados ni licencia, y el repositorio no registra descargas ni interacciones. Cualquier uso en producción requeriría una evaluación propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi |
| Parametros totales | ~504 M (según nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (`pytorch`), requiere `trust_remote_code=True` |
| Tamano del repositorio | 1.0 GB |
| Dropout de atencion | 0,4 como extremo de una programación lineal por capas |
| Dropout residual / stochastic depth / LayerDrop | 0,0 en todos los casos |
| Tipo de dataset | CommonPile (pool TPP de 103B tokens con barajado global) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención multi-cabeza estándar y codificación posicional ALiBi, que introduce sesgos lineales decrecientes por distancia en las puntuaciones de atención en lugar de sumar embeddings posicionales. Esta elección favorece la extrapolación a secuencias largas, aunque la ventana declarada es de 8192 tokens. La innovación metodológica del checkpoint no está en la arquitectura sino en el esquema de regularización: el dropout de atención no es uniforme, sino que sigue una programación lineal dependiente de la capa cuyo extremo es 0,4. La model card advierte explícitamente que ese 0,4 no debe interpretarse como una probabilidad de dropout uniforme.

El entrenamiento se realizó sobre 2 sistemas CSX de Cerebras, con un total de 16 375 pasos y 8 048 640 000 tokens procesados, lo que equivale a 16 tokens por parámetro nominal. Se usó un batch global de 60, learning rate máximo de 0,15, weight decay de 0,002087 y un `tau_ema` de 0,1951. El dataset es CommonPile, aumentado con un pool TPP de 103B tokens barajado globalmente, con posible repetición limitada en la porción de Pressbooks. No se documenta RLHF, DPO ni ninguna fase de alineación posterior al preentrenamiento. El checkpoint de origen es `checkpoint_16375.mdl`, convertido con el commit `0e3d5d375695293479df9d2a3717f05f71a345b4` sobre el runtime `cbcore 2.6.0`.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 8192 tokens.
- Modelado de lenguaje base; no se documenta ningún ajuste instructivo ni de chat.
- Razonamiento y matemáticas: capacidad no evaluada ni documentada en la información disponible.
- Generación de código: no evaluada ni documentada.
- Tool calling / function calling: no documentado; al ser un modelo base sin alineación, no cabe esperar soporte nativo.
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Multilingüismo: no declarado; el dataset CommonPile es predominantemente inglés, pero no se confirma.
- Modo thinking, visión o audio: no disponibles.
- Capacidad destacable: servir como punto de comparación reproducible en estudios de ablación de dropout de atención y TPP.

## Casos de uso

- Reproducción de experimentos de ablación: cargar el checkpoint con `trust_remote_code=True` y comparar su perplejidad frente a otras configuraciones de la misma matriz (distintos valores de dropout de atención y TPP) para aislar el efecto de cada hiperparámetro.
- Investigación sobre regularización en atención: analizar cómo la programación lineal de dropout por capas afecta a las curvas de entrenamiento y a la estabilidad del modelo en contextos de 8192 tokens.
- Estudio de codificaciones posicionales: comparar el comportamiento de ALiBi frente a RoPE en modelos de ~500 M de parámetros sobre tareas de recuperación en contexto largo.
- Fine-tuning académico de bajo coste: al tratarse de un modelo de 504 M, es viable ajustarlo en una única GPU de consumo para tareas de clasificación o generación acotada, siempre que se valide antes su calidad base.
- Baseline en pipelines de evaluación interna: usar el modelo como referencia de un régimen de entrenamiento concreto (16 TPP, dropout 0,4) frente a modelos públicos de tamaño similar.
- Docencia y divulgación: ilustrar el efecto de los hiperparámetros de regularización en transformadores pequeños con un checkpoint real y trazable hasta su configuración exacta de entrenamiento.
- Generación de texto exploratoria: prototipado de completaciones en inglés sobre dominios cubiertos por CommonPile, con la cautela de que no ha pasado por alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (MMLU, HumanEval, GSM8K, perplejidad ni ninguna otra), y el repositorio no registra descargas ni discusión pública que permita inferirlas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1 GB para los pesos (~504 M de parámetros), más el overhead de activaciones y caché KV para 8192 tokens.
- VRAM estimada en fp32: aproximadamente 2 GB solo para pesos.
- Caché KV: con 8192 tokens de contexto, la memoria de caché crece de forma lineal con la longitud; conviene dimensionarla según el número de capas y cabezas, dato no disponible en la model card.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precisión reducida; A100 o H100 no son necesarias para un modelo de este tamaño, pero aceleran el procesamiento por lotes.
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: al requerir `trust_remote_code=True` y código de conversión propio, la vía más directa es `transformers` con el código remoto del repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la conversión a GGUF no está disponible de serie y requeriría trabajo adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 504M 8K (este) | ~504 M | 8192 | no disponible | Hugging Face, código remoto | Checkpoint de ablación, sin benchmarks |
| Pythia 410M | 410 M | 2048 | Apache 2.0 | Hugging Face, ampliamente integrado | Suite de investigación con evaluaciones públicas |
| GPT-2 medium | 355 M | 1024 | MIT | Hugging Face, ecosistema maduro | Referencia histórica, sin ALiBi |
| OPT-350M | 350 M | 2048 | OPT-175B license | Hugging Face | Uso comercial con condiciones |

La comparación es aproximada: no hay datos de rendimiento del modelo Celerity que permitan situarlo frente a estas alternativas. La ventaja principal de Pythia y OPT es su licencia clara y su integración en herramientas estándar; la de Celerity es su contexto de 8192 tokens y su trazabilidad experimental.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia pública de su calidad en ninguna tarea.
- Sin alineación: es un modelo base, no instruct; no cabe esperar que siga instrucciones ni que mantenga formatos de conversación.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el modelo como no licenciado para producción.
- Idiomas no declarados: el dataset CommonPile es mayoritariamente anglófono, por lo que el rendimiento en castellano es incierto y probablemente pobre.
- Riesgo de alucinación y sesgos: al no haber evaluación ni filtrado documentado, los sesgos del corpus CommonPile se propagan sin mitigación conocida.
- Dependencia de código remoto: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de cargarlo en entornos sensibles.
- Configuración de dropout no estándar: el valor 0,4 es un extremo de una programación lineal por capas, no una tasa uniforme; interpretarlo mal puede llevar a conclusiones erróneas en experimentos.
- Posible repetición de datos: la model card admite repetición limitada en la porción de Pressbooks, lo que puede sesgar la distribución efectiva del entrenamiento.
- Modelo de nicho: cero descargas y cero likes en el momento de la consulta; no hay comunidad ni soporte.
- Fecha de creación futura en los metadatos (2026-12-04): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp16
- Cerebras (organización que entrena la familia Celerity): https://www.cerebras.ai
- CommonPile (dataset de entrenamiento): https://huggingface.co/datasets/common-pile
- Documentación de `trust_remote_code` en transformers: https://huggingface.co/docs/transformers/main/en/models#custom-models
- Repositorio de PyTorch: https://github.com/pytorch/pytorch
