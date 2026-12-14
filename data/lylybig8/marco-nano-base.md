# lylybig8/Marco-Nano-Base

## Resumen

Marco-Nano-Base es un checkpoint de entrenamiento publicado por el usuario lylybig8 en Hugging Face bajo el identificador `lylybig8/Marco-Nano-Base`. Se trata de un modelo de arquitectura `qwen3_moe`, es decir, un transformer con mezcla de expertos (MoE) derivado de la familia Qwen3, con 8.157.036.544 parámetros totales según los metadatos del Hub. El repositorio tiene un tamaño de 16,4 GB y contiene pesos en formato safetensors junto con checkpoints intermedios y estados de optimizador.

La model card es extremadamente escueta y se limita a describir el repositorio como un volcado auditado de ficheros de un directorio fuente, incluyendo pesos finales, checkpoints intermedios retenidos y estados de entrenador donde estén presentes. No se documenta el proceso de entrenamiento, la composición del dataset, el número de tokens vistos ni si hubo fases de alineación como RLHF o DPO. Tampoco se especifican la licencia, los idiomas soportados ni el pipeline de uso.

Por tanto, se trata de un artefacto de investigación más que de un modelo listo para producción: no hay benchmarks publicados, no hay garantías de que los checkpoints sean reanudables y la información disponible es insuficiente para evaluar su calidad. Es relevante únicamente como material de estudio de la arquitectura MoE de Qwen3 o como base para experimentación, siempre con cautela extrema dada la ausencia de documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (transformer con mezcla de expertos) |
| Parametros totales | 8.157.036.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el tag `multilingual` sugiere soporte multilingue, sin detalle) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tambien checkpoints intermedios y estados de optimizador) |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen3_moe`, lo que indica un transformer con capas de mezcla de expertos, presumiblemente con enrutamiento tipo top-k sobre un conjunto de expertos por capa. Sin embargo, la model card no aporta ningún detalle sobre el número de expertos, el número de expertos activos por token, la dimensión oculta, el número de capas ni la estrategia de enrutamiento. Tampoco se especifica la longitud de contexto nativa ni si se emplea atención lineal o decodificación especulativa.

En cuanto al entrenamiento, el repositorio se presenta como un volcado de un directorio fuente que incluye pesos finales, checkpoints intermedios y estados de optimizador/trainer. No se documenta el número de tokens de entrenamiento, la composición del dataset, la mezcla de idiomas ni si hubo fases de RLHF, DPO u otra alineación. La model card advierte explícitamente que los directorios de checkpoint sin ficheros de pesos se conservan tal cual y no deben asumirse reanudables, lo que sugiere que parte del material puede estar incompleto o ser inconsistente.

## Capacidades

- Generación de texto: capacidad esperable por la arquitectura, pero no verificada ni documentada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el tag `multilingual` está presente, pero no se detallan los idiomas ni el nivel de soporte.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Estudio de la arquitectura MoE de Qwen3: el repositorio permite inspeccionar la estructura de pesos y la configuración de un modelo MoE de 8,16 mil millones de parámetros, útil para investigación sobre enrutamiento y eficiencia.
- Experimentación con checkpoints intermedios: los checkpoints retenidos permiten analizar la evolución del entrenamiento, siempre que se verifique su integridad y reanudabilidad antes de usarlos.
- Base para fine-tuning controlado: un equipo con recursos suficientes podría partir de los pesos finales para adaptar el modelo a un dominio concreto, asumiendo que la licencia y los términos de uso deben aclararse antes de cualquier uso comercial.
- Reproducción de pipelines de entrenamiento: los estados de optimizador y trainer incluidos pueden servir para estudiar configuraciones de entrenamiento de modelos MoE a gran escala.
- Evaluación comparativa interna: dado que no hay benchmarks públicos, un laboratorio podría usar el modelo como referencia en pruebas propias frente a otros MoE de tamaño similar.
- Docencia y formación: el repositorio, con su manifiesto de ficheros y metadatos originales, puede emplearse como ejemplo de estructura de un checkpoint de entrenamiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,16 mil millones de parámetros totales, en fp16 se requieren aproximadamente 16,3 GB solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 8,2 GB y en 4 bits a unos 4,1 GB, aunque no se confirman formatos de cuantización disponibles.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de gama alta con 24 GB o más (RTX 3090, RTX 4090) para fp16; para cuantización 4/8 bits podría caber en GPUs de 8-12 GB.
- ¿Cabe en GPU consumer? Sí, potencialmente en RTX 3090/4090 en fp16 y en GPUs de 8-12 GB con cuantización, siempre que existan pesos convertibles a GGUF (no confirmado).
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI son candidatos teóricos, pero no hay confirmación de compatibilidad ni de que los pesos sean cargables directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Marco-Nano-Base | 8,16 B (MoE) | no disponible | no disponible | Hugging Face (repo de checkpoints) |
| Qwen3 MoE (referencia de familia) | no disponible en la informacion | no disponible | no disponible | no disponible |
| Alternativas MoE de ~8B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de documentación sobre entrenamiento, datos y alineación: no es posible evaluar sesgos, calidad ni seguridad del modelo.
- Riesgo elevado de alucinación y comportamiento impredecible al no haber información sobre fases de RLHF/DPO.
- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribución; es imprescindible aclarar los términos antes de cualquier despliegue.
- Idiomas no documentados: el tag `multilingual` no aporta detalle sobre cobertura real.
- Contexto no documentado: se desconoce la ventana máxima y el comportamiento en secuencias largas.
- Checkpoints posiblemente incompletos o no reanudables, según advierte la propia model card.
- Los adaptadores de origen pueden contener rutas de servidor originales; la model card recomienda cargar explícitamente el repositorio Base público correspondiente.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- Fecha de creación futura (2026-12-14) en los metadatos, lo que puede indicar anomalías en el registro del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice completo del repositorio: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
- Manifiesto de ficheros: UPLOAD_MANIFEST.json (dentro del repositorio)
- Metadatos originales: carpeta `original_metadata/` (dentro del repositorio)
- Paper, blog, repositorio de código o demo: no disponible
