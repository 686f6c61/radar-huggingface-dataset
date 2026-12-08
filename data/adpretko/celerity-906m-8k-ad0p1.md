# adpretko/celerity-906m-8k-ad0p1

## Resumen

Celerity 906M — 8k — ad0p1 es un checkpoint de un modelo de lenguaje de 906 millones de parámetros desarrollado por el usuario adpretko, publicado en Hugging Face. Se trata de la conversión de un checkpoint entrenado originalmente en el formato del runtime de Cerebras (CS) al formato de Hugging Face, manteniendo una coincidencia estricta de claves para preservar la equivalencia con el original. El modelo está entrenado sobre CommonPile, un corpus de datos de dominio público, y esta revisión concreta corrige una versión anterior que se había entrenado sobre un pool HDF5 de tamaño insuficiente con repetición de datos.

La variante "ad0p1" hace referencia a una configuración de attention dropout de 0,1, y la longitud de secuencia es de 8k tokens. El checkpoint de origen es el número 29117, generado con experimentos del runtime cbcore 2.6.0, y el experimento de origen se denomina cp_906_msl8k_norepeat, lo que indica un entrenamiento sin repetición de datos sobre CommonPile. El repositorio ocupa 3,6 GB y acumula 44 descargas en el momento de la consulta.

El interés de este modelo radica en su carácter de artefacto de investigación: es un modelo pequeño (sub-1000M) con contexto de 8k, entrenado sobre datos de dominio público y convertido desde un stack de entrenamiento propietario (Cerebras) a Hugging Face. No obstante, la información publicada es muy escasa: no hay licencia declarada, no se especifican idiomas, no hay benchmarks y no se documenta el proceso de entrenamiento más allá de la referencia al experimento de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); código de modelado propio de Celerity |
| Parametros totales | 906M |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 8k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 3,6 GB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La model card indica que el modelo utiliza código de modelado propio de Celerity para Hugging Face y que debe cargarse con `trust_remote_code=True`, lo que implica que la arquitectura no es una de las estándar de `transformers` y que el código de definición viaja dentro del repositorio. No se detalla en la información disponible si se trata de un transformer denso convencional, de una variante con atención lineal, de un MoE o de una arquitectura híbrida; tampoco se especifican el número de capas, dimensiones ocultas, número de cabezas ni el tokenizador empleado.

En cuanto al entrenamiento, el checkpoint de origen es el 29117, producido con el runtime cbcore 2.6.0 en el marco del experimento cp_906_msl8k_norepeat. El nombre del experimento indica una longitud de secuencia de 8k (msl8k) y ausencia de repetición de datos (norepeat) sobre CommonPile, un corpus de contenido de dominio público. La revisión actual sustituye a una versión anterior entrenada sobre un pool HDF5 de tamaño insuficiente con repetición, lo que sugiere que la corrección busca mejorar la calidad y la distribución efectiva de los datos vistos durante el entrenamiento. No se documentan el número total de tokens, la composición exacta del dataset, ni si hubo fases de ajuste fino supervisado, RLHF o DPO. La variante ad0p1 corresponde a una configuración de attention dropout de 0,1.

## Capacidades

- Generación de texto autoregresiva, como capacidad base de un modelo de lenguaje entrenado sobre un corpus generalista.
- Razonamiento y respuesta a instrucciones: no hay evidencia publicada de ajuste por instrucciones ni de fases de alineación, por lo que la capacidad de seguir instrucciones no está garantizada.
- Generación de código y matemáticas: no se documenta ni se evalúa en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no se declaran idiomas soportados; el corpus CommonPile es mayoritariamente anglófono.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre entrenamiento con datos de dominio público: el modelo sirve como referencia reproducible de un experimento sobre CommonPile sin repetición de datos, útil para estudiar el efecto de la composición del corpus en modelos de menos de 1000M de parámetros.
- Experimentos de conversión de checkpoints: al ser una conversión desde el formato de Cerebras a Hugging Face con coincidencia estricta de claves, es un caso de estudio para validar pipelines de conversión de pesos entre stacks.
- Evaluación comparativa de modelos pequeños con contexto de 8k: puede emplearse como línea base en estudios de escalado a ~900M de parámetros con ventanas de 8k tokens.
- Generación de texto de dominio general en entornos de investigación: con 906M de parámetros puede ejecutarse en hardware modesto para pruebas de generación, siempre que se valide previamente la calidad de salida.
- Estudio del efecto del attention dropout: la variante ad0p1 permite comparar contra otras variantes del mismo modelo para analizar el impacto del dropout en atención sobre la calidad y la estabilidad del entrenamiento.
- Reproducción de experimentos de runtime: útil para equipos que trabajen con cbcore 2.6.0 y quieran contrastar el comportamiento del checkpoint convertido frente al original en formato Cerebras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 906M de parámetros, los pesos en fp16 ocupan aproximadamente 1,8 GB; en fp32, unos 3,6 GB (coincide con el tamaño del repo). En cuantizaciones de 8 bits o 4 bits el requisito bajaría a rangos de 1 GB o menos, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 con overhead de activaciones y caché KV para 8k de contexto; una RTX 3060 de 12 GB o superior es suficiente en la práctica.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en fp16, y en tarjetas de 6 GB con cuantización.
- Opciones de despliegue: al requerir `trust_remote_code=True` y código de modelado propio, la integración con vLLM, TGI o llama.cpp no está garantizada; la vía más segura es `transformers` con el código del repositorio. No se documentan adaptadores para Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M — 8k — ad0p1 | 906M | 8k | no disponible | Hugging Face, código propio | Conversión desde Cerebras; sin benchmarks |
| Modelos de ~1B de la familia Llama | ~1B | 2k-128k según versión | licencia comunitaria | Hugging Face, ecosistema amplio | Ampliamente evaluados y soportados por vLLM, llama.cpp |
| Modelos de ~1B de la familia Qwen | ~1B | 32k o más según versión | Apache 2.0 en varias versiones | Hugging Face, ecosistema amplio | Multilingües y con soporte de herramientas |

La comparación cuantitativa de rendimiento no está disponible porque el modelo no publica benchmarks. Frente a las alternativas citadas, la diferencia principal es la ausencia de licencia declarada, de idiomas documentados y de soporte en runtimes de inferencia estándar, lo que limita su uso en producción frente a modelos de tamaño similar con ecosistema consolidado.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no se puede asumir permiso para uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no documentados: no se declaran idiomas soportados y el corpus de entrenamiento (CommonPile) es mayoritariamente anglófono, por lo que el rendimiento en castellano es incierto.
- Sin benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni otras tareas, lo que impide estimar su rendimiento real.
- Riesgo de alucinación: al no documentarse fases de alineación ni ajuste por instrucciones, es esperable un comportamiento de modelo base, con tendencia a continuar texto y a generar contenido no verificado.
- Código remoto: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repositorio; conviene auditar el código antes de cargarlo en entornos sensibles.
- Compatibilidad limitada: el modelado personalizado puede no funcionar con vLLM, TGI, llama.cpp u Ollama sin adaptaciones.
- Historial de revisiones: la revisión actual corrige un entrenamiento previo sobre un pool de datos insuficiente con repetición; las revisiones anteriores siguen disponibles y podrían confundirse con la versión corregida.
- Contexto de 8k: suficiente para muchas tareas, pero inferior a los 32k-128k de modelos contemporáneos de tamaño similar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-ad0p1
- CommonPile (corpus de entrenamiento referenciado): no se proporciona enlace en la información disponible
- Runtime cbcore 2.6.0 (referenciado en la model card): no se proporciona enlace en la información disponible
- Paper o blog del modelo: no disponible
