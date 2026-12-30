# adpretko/celerity-1810m-8k-103b-ad0p99-ild

## Resumen

Celerity 1810M 8K es un modelo de lenguaje de tipo transformer publicado por el usuario adpretko en Hugging Face bajo el identificador `celerity-1810m-8k-103b-ad0p99-ild`. El nombre indica un modelo de aproximadamente 1810 millones de parámetros con una longitud máxima de secuencia de 8K y entrenado sobre un conjunto de datos de 103 mil millones de tokens (etiqueta "103b"), con una configuración experimental denominada "corrected 103B dataset" y parámetros de dropout máximo etiquetados como "AD 0.99_ild".

El checkpoint final (`checkpoint_32498.mdl`) fue convertido a bfloat16 para inferencia mediante la revisión de conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`, y su uso requiere `trust_remote_code=True` por tratarse de código personalizado (`custom_code`). El repositorio ocupa 3,6 GB.

Es relevante únicamente como artefacto experimental de investigación: no registra descargas ni "likes", no dispone de licencia declarada ni de idiomas documentados, y la model card no incluye información sobre arquitectura interna, datos de entrenamiento, benchmarks ni casos de uso validados. Cualquier evaluación para producción debe tratarse como preliminar y bajo el criterio de que faltan datos esenciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferido del tag `celerity` y la naturaleza del modelo; detalles no disponibles) |
| Parametros totales | Aproximadamente 1810M (segun el identificador del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K (segun el identificador "8k"; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint propietario `.mdl` convertido a bfloat16; requiere `trust_remote_code=True`. Formato exacto de ficheros (safetensors, PyTorch bin) no disponible |

## Arquitectura y entrenamiento

La model card solo indica que se trata de un experimento identificado como `cp_1810_msl8k_103b/ad_0.99_ild_cbcore2.6.0`, que el entrenamiento empleó "AD 0.99_ild" y que los valores ILD denotan probabilidades máximas de dropout. No se documenta el tipo de arquitectura (transformer denso, MoE, híbrido, SSM), el número exacto de capas, la dimensión de los estados ocultos, el mecanismo de atención ni la función de activación.

Respecto a los datos, el identificador y el título sugieren un corpus de 103 mil millones de tokens con un proceso de "corrección" del dataset, pero no se detalla la composición del corpus, el número real de tokens vistos durante el entrenamiento, la proporción de código, idiomas naturales o datos de instrucciones, ni si hubo fases de ajuste supervisado, RLHF o DPO. El checkpoint final corresponde al paso 32498 (`checkpoint_32498.mdl`), y la model card remite a un fichero `training_provenance.json` para obtener más detalles. No se documenta ninguna técnica de aceleración de inferencia (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto autoregresiva: implícita en el uso de `model.eval()` para inferencia, aunque no se describen capacidades concretas.
- Razonamiento y matemáticas: no documentado.
- Generación de código: no documentado.
- Capacidades de visión o audio: no documentado.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentado; los idiomas no están declarados.
- Capacidades especiales (modo thinking, visión, audio u otras): no documentado.

La ausencia de documentación no implica que estas capacidades no existan, pero tampoco hay evidencia que las respalde. Cualquier uso debería ir precedido de evaluación propia.

## Casos de uso

- Experimentación en investigación reproducible: el modelo incluye una referencia explícita a `training_provenance.json` y a una revisión de conversor concreta, lo que permite reproducir la conversión de pesos `.mdl` a bfloat16 y estudiar el efecto de la configuración de dropout (AD 0.99_ild) en el entrenamiento con un corpus "corregido" de 103B tokens.
- Estudio de eficiencia de inferencia en GPUs de gama media: con ~1810M parámetros en bfloat16 (en torno a 3,6 GB según el tamaño del repositorio), el modelo puede cargarse en tarjetas con 8-16 GB de VRAM para medir latencia y memoria en un entorno de laboratorio.
- Evaluación comparativa de checkpoints intermedios: al existir un paso de entrenamiento concreto (`checkpoint_32498`), puede usarse para analizar convergencia, perplejidad o estabilidad frente a configuraciones similares dentro de la familia Celerity.
- Docencia de pipelines de carga con `trust_remote_code`: sirve como ejemplo práctico de modelos que requieren código personalizado y embargo de licencia no declarada, útil para discutir riesgos de seguridad en la cadena de suministro de modelos.
- Pruebas de longitud de contexto de 8K en generación larga: si la ventana de 8K se confirma, permitiría experimentos de summarización o generación de documentos medios en un circuito aislado, bajo supervisión.
- Base para ajuste fino (fine-tuning) experimental de tareas específicas: al ser un modelo pequeño (1,8B) con pesos en bfloat16, un equipo podría utilizarlo como punto de partida para LoRA o QLoRA sobre dominios propios, siempre que se aclare la licencia antes de publicar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 3,6-4,0 GB solo para pesos (el repositorio ocupa 3,6 GB); con activaciones y caché KV para 8K de contexto, se debe prever un margen adicional razonable según el tamaño real de capas (no disponible).
- En cuantización a 8 bits o 4 bits (por ejemplo, con bitsandbytes, si el código custom de Celerity lo soporta; no confirmado): las necesidades de VRAM bajarían sustancialmente, en torno a 2 GB y 1-1,5 GB respectivamente, aunque la compatibilidad con el formato `.mdl` convertido no está documentada.
- GPU recomendadas: una RTX 3090/4090 (24 GB) cubriría el modelo con holgura en bfloat16; tarjetas de 8-12 GB (RTX 3060 Ti, RTX 4060 Ti) podrían alojar los pesos con carga reducida de activaciones si se limita la longitud de contexto.
- GPU de centros de datos (A100, H100) no son necesarias para inferencia de un modelo de ~1,8B, aunque sí podría usarse para entrenamiento.
- Opciones de despliegue: al no haber GGUF ni integración estándar, la única vía documentada es cargar el checkpoint con `trust_remote_code=True` en PyTorch (`model.eval()`). vLLM, llama.cpp, Ollama y TGI no están confirmados como compatibles (la arquitectura y el formato `.mdl` no se describen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Celerity 1810M 8K (`adpretko/celerity-1810m-8k-103b-ad0p99-ild`) | ~1,8B | 8K (no confirmado) | No disponible | Hugging Face, 0 descargas, 0 likes | No documentado |
| No disponible | - | - | - | - | - |

No se identifica ninguna alternativa comparable en la información proporcionada: la familia "Celerity" no está documentada más allá de este repositorio, y no hay benchmarks publicados para situarla frente a modelos abiertos de tamaño similar.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes; no existe validación externa del modelo.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin aclaración del autor. Cualquier publicación de resultados o pesos derivados debe consultarse previamente con adpretko.
- Idiomas no declarados: se desconoce en qué lenguas funciona con calidad aceptable; el etiquetado del repositorio no incluye idioma.
- Sin benchmarks ni evaluación de capacidades: no hay datos de perplejidad, MMLU, HumanEval, GSM8K u otras tareas que permitan estimar calidad.
- Riesgo de alucinación: no medido; en modelos sin ajuste de instrucciones documentado, la probabilidad de salidas incorrectas o incoherentes es alta para usos finales.
- Código personalizado: `trust_remote_code=True` ejecuta código Python procedente del repositorio del autor; conviene revisar los scripts de conversión antes de cargar el modelo en entornos con datos sensibles.
- Formato `.mdl` propietario: la carga depende del conversor referenciado (`0e3d5d375695293479df9d2a3717f05f71a345b4`), lo que puede dificultar la portabilidad a herramientas estándar (vLLM, llama.cpp, TGI, Ollama).
- Etiqueta "corrected 103B dataset": no se especifica qué corrección se aplicó al corpus ni qué impacto puede tener en los sesgos del modelo.
- Sesgos conocidos: no documentados; sin información sobre la composición del dataset de entrenamiento, no es posible evaluar sesgos de género, etnia o idioma.
- Longitud de contexto: los 8K se deducen del identificador del modelo y no están confirmados en la model card; conviene medir el comportamiento real antes de usar contextos largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adpretko/celerity-1810m-8k-103b-ad0p99-ild
- Fichero de procedencia de entrenamiento referenciado en la model card: `training_provenance.json` (ruta exacta no disponible)
- Revisión de conversor citada: `0e3d5d375695293479df9d2a3717f05f71a345b4`
- Checkpoint final citado: `checkpoint_32498.mdl`
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
