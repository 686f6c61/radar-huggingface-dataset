# dmontgomery40/plastic

## Resumen

Plastic es un modelo de investigación publicado por el usuario dmontgomery40 en Hugging Face, etiquetado como state-space-model (SSM) y orientado a test-time learning. El repositorio, de 17,4 GB, contiene pesos en safetensors y está pensado para experimentación académica más que para despliegue en producción. La model card no proporciona información sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento, por lo que muchos datos técnicos quedan como no disponibles.

La relevancia del modelo reside en su enfoque: la combinación de arquitectura de espacio de estados con aprendizaje en tiempo de inferencia (test-time learning) es una línea de investigación activa que busca superar las limitaciones de los transformers en contextos muy largos y en adaptación dinámica. El repositorio referencia un número elevado de papers en arXiv, lo que sugiere que el modelo es una implementación o reproducción de ideas de la literatura reciente más que un modelo entrenado a gran escala.

El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos. La licencia es MIT con restricción de uso comercial, lo que limita su aplicación directa en productos. Con cero descargas y cero likes en el momento de la consulta, se trata de un artefacto de investigación de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | state-space-model (SSM) con test-time learning |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT con restricción de uso comercial (mit-with-commercial-use-restriction) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La etiqueta principal del repositorio es state-space-model, lo que sitúa a Plastic en la familia de modelos de espacio de estados (tipo Mamba o S4) en lugar de la atención cuadrática clásica de los transformers. La segunda etiqueta destacada es test-time-learning, es decir, mecanismos de adaptación de los pesos o del estado interno durante la inferencia. No se detalla en la información disponible si se trata de una SSM pura, de una arquitectura híbrida con capas de atención, ni cómo se implementa exactamente el aprendizaje en tiempo de test.

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. El repositorio incluye referencias a un conjunto amplio de papers de arXiv (entre ellos 2411.12537, 2502.10297 y 2306.09306), lo que apunta a que el modelo implementa o combina técnicas descritas en esa literatura, pero la model card no explicita la correspondencia entre cada paper y cada componente del modelo. Tampoco se documentan innovaciones concretas como decodificación especulativa o atención lineal más allá de lo que implica la propia etiqueta SSM.

## Capacidades

- Generación de texto en inglés, según el campo de idiomas del repositorio.
- Modelado de secuencias mediante arquitectura de espacio de estados, potencialmente adecuado para dependencias de largo alcance.
- Aprendizaje en tiempo de test (test-time learning): capacidad declarada por las etiquetas, aunque sin documentación sobre el mecanismo exacto ni sobre cómo activarlo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación en arquitecturas de espacio de estados: el modelo sirve como base para reproducir experimentos con SSM y comparar su comportamiento frente a transformers en tareas de modelado de secuencias largas.
- Experimentación con test-time learning: útil para estudiar cómo se comporta un modelo que adapta su estado interno durante la inferencia en tareas de streaming o dominios que cambian con el tiempo.
- Prototipado académico de adaptación continua: en entornos de investigación donde se quiere evaluar si el ajuste en tiempo de test mejora la perplejidad en corpus específicos sin reentrenamiento completo.
- Análisis de eficiencia computacional: al ser una SSM, puede emplearse para medir coste de memoria y latencia en secuencias largas frente a alternativas transformer, siempre en un contexto de laboratorio.
- Estudio de licencias y gobernanza de modelos: dado su esquema MIT con restricción comercial y acceso gated, es un caso práctico para analizar flujos de aceptación de condiciones y cumplimiento en entornos corporativos.
- Reproducción de resultados de papers: los múltiples identificadores arXiv del repositorio permiten usar Plastic como implementación de referencia para verificar hallazgos publicados, con la cautela de que no se documenta qué paper corresponde a qué componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 17,4 GB en safetensors, lo que da una cota inferior orientativa del orden de esa cifra para cargar los pesos en precisión original, más memoria para activaciones y estado.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del repositorio, una GPU con 24 GB o más (RTX 4090, A100, H100) sería el punto de partida razonable, aunque no está confirmado.
- Compatibilidad con GPU de consumo: incierta; probablemente requiere cuantización para caber en tarjetas de 16 GB o menos, pero no se publican pesos GGUF ni recetas de cuantización.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de investigación con arquitectura SSM, es posible que no sea compatible con los runners estándar de transformers sin código específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plastic (dmontgomery40) | SSM con test-time learning | no disponible | no disponible | MIT con restricción comercial | gated, 0 descargas |
| Mamba (referencia de la familia SSM) | SSM selectiva | 130M–2.8B según variante | hasta 1M en configuraciones largas | Apache 2.0 | pública |
| Jamba (AI21) | híbrida Mamba-transformer MoE | ~52B totales | 256K | Jamba Open Model License | pública |
| Falcon Mamba 7B (TII) | SSM pura | 7B | 1M+ | Apache 2.0 | pública |

La comparación es orientativa: no hay datos de rendimiento de Plastic que permitan situarlo frente a estas alternativas, y sus parámetros se desconocen. Las filas de Mamba, Jamba y Falcon Mamba se incluyen como referencia de la categoría, no como equivalentes funcionales verificados.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: sin parámetros, contexto, dataset ni receta de entrenamiento, es imposible evaluar su calidad de forma rigurosa.
- Licencia restrictiva para uso comercial: aunque se presenta como MIT, incorpora una restricción de uso comercial que debe revisarse antes de cualquier despliegue en producto.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que añade fricción para automatizaciones y pipelines.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no puede estimarse.
- Sesgos: no documentados; sin información sobre la composición del dataset no es posible evaluar sesgos de género, raza o dominio.
- Compatibilidad de despliegue incierta: al ser una SSM, es probable que no funcione con los runners estándar sin adaptaciones, y no se publican cuantizaciones.
- Madurez: cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Fechas de creación y actualización del repositorio (2026) posteriores a la mayoría de los papers referenciados: conviene verificar la correspondencia real entre el código y las publicaciones citadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dmontgomery40/plastic
- Paper arXiv 2411.12537: https://arxiv.org/abs/2411.12537
- Paper arXiv 2502.10297: https://arxiv.org/abs/2502.10297
- Paper arXiv 2306.09306: https://arxiv.org/abs/2306.09306
- Repositorio de referencia Mamba: https://github.com/state-spaces/mamba
- Repositorio de referencia Falcon Mamba: https://huggingface.co/tiiuae/falcon-mamba-7b
