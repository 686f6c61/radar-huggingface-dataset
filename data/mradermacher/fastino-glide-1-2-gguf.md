# mradermacher/Fastino-GLiDE-1.2-GGUF

## Resumen

Fastino-GLiDE-1.2 es un modelo de decisión (decision-model) de tipo conversacional publicado originalmente por XinyiYu en Hugging Face. La versión aquí descrita es una cuantización estática en formato GGUF realizada por mradermacher, un mantenedor habitual de cuantizaciones GGUF en Hugging Face. El modelo cuenta con 26.895.998.464 parámetros totales según los pesos en safetensors del repositorio original, lo que lo sitúa en la categoría de modelos de aproximadamente 27.000 millones de parámetros.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamano en hardware de consumo mediante cuantizaciones GGUF de distintos niveles (desde Q2_K hasta Q8_0), lo que facilita su despliegue local con llama.cpp u Ollama. El repositorio ocupa 17,2 GB e incluye múltiples variantes de cuantización.

No obstante, la información pública disponible es muy limitada: no se especifican arquitectura, contexto, licencia, idiomas ni datos de entrenamiento en la información proporcionada, por lo que numerosos campos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo original |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo (transformer, MoE, híbrida u otra), ni sobre el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio de cuantización únicamente indica que se trata de cuantizaciones estáticas del modelo original XinyiYu/Fastino-GLiDE-1.2, generadas con convert_type hf y output_tensor_quantised activado.

La única innovación técnica documentada en la información disponible es el propio proceso de cuantización estática, que permite reducir el peso del modelo desde los aproximadamente 53,8 GB que ocuparían los pesos en FP16 (27.000 millones de parámetros × 2 bytes) hasta los 17,2 GB del repositorio completo con todas las variantes. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto conversacional: el tag "conversational" indica que el modelo está orientado a diálogo multi-turno.
- Modelo de decisión: el tag "decision-model" sugiere que el modelo está especializado en tareas de toma de decisiones o clasificación de opciones, aunque no se detalla el mecanismo exacto.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse a través de infraestructura de inferencia compatible con la API de Hugging Face.
- Capacidades de razonamiento, código, matemáticas, visión o audio: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local de un modelo de 27.000 millones de parámetros: gracias a las cuantizaciones Q4_K_M o IQ4_XS, el modelo puede ejecutarse en estaciones de trabajo con GPU de 24 GB de VRAM, algo inviable con los pesos en FP16.
- Asistentes conversacionales autoalojados: el tag "conversational" permite integrar el modelo en aplicaciones de chat donde la privacidad exige que los datos no salgan de la infraestructura propia.
- Toma de decisiones automatizada: el tag "decision-model" sugiere su uso en pipelines donde el modelo debe elegir entre opciones o clasificar escenarios, por ejemplo en enrutamiento de consultas o priorización de tareas.
- Experimentación e investigación: el rango de cuantizaciones disponibles (desde Q2_K hasta Q8_0) permite estudiar el impacto de la compresión en la calidad de las respuestas sin necesidad de reentrenar el modelo.
- Servicio mediante endpoints compatibles: al ser endpoints_compatible, puede desplegarse en plataformas de inferencia gestionada que acepten el formato GGUF o el modelo original.
- Evaluación comparativa de cuantizaciones: investigadores pueden medir la degradación de calidad entre Q2_K y Q8_0 sobre el mismo modelo base, usando el repositorio como banco de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 54 GB en FP16; unos 27 GB en Q8_0; unos 16-18 GB en Q4_K_M; unos 11-12 GB en Q2_K (estimaciones basadas en el tamano de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para FP16; RTX 4090 (24 GB) o A6000 (48 GB) para cuantizaciones Q4/Q5; GPU con 16 GB para Q2_K.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantizaciones Q4_K_M o inferiores; en RTX 4080/4070 Ti (16 GB) con Q2_K o IQ4_XS ajustado.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; también servicios de inferencia que acepten endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fastino-GLiDE-1.2 (esta ficha) | 26,9 B | no disponible | no disponible | GGUF / safetensors | Modelo de decisión conversacional |
| Qwen3-30B-A3B (referencia de mradermacher) | 30 B (MoE) | no disponible | no disponible | GGUF | Otra cuantización del mismo mantenedor; categoría similar de tamano |
| Modelos de ~27 B de la familia Qwen/Llama | ~27 B | variable | variable | GGUF / safetensors | Alternativas habituales en el mismo rango de parámetros |

La comparación detallada con alternativas concretas no está disponible porque no se han publicado datos de rendimiento del modelo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta el dataset de entrenamiento ni procesos de alineación.
- Riesgo de alucinación: no evaluado; al no haber benchmarks publicados, no puede cuantificarse la fiabilidad factual del modelo.
- Limitaciones de contexto o idioma: se desconoce la ventana de contexto y los idiomas soportados, lo que impide garantizar su uso en producción multilingüe.
- Restricciones de licencia: la licencia no está especificada, por lo que no puede confirmarse el uso comercial; es imprescindible consultar el repositorio original XinyiYu/Fastino-GLiDE-1.2 antes de cualquier despliegue comercial.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad; conviene tratar las cuantizaciones como no verificadas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en un modelo de este tamano; se recomienda Q4_K_M o superior para uso real.
- El tag "decision-model" no viene acompanado de documentación sobre el formato de entrada/salida esperado, lo que dificulta su integración sin pruebas previas.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Fastino-GLiDE-1.2-GGUF
- Modelo original: https://huggingface.co/XinyiYu/Fastino-GLiDE-1.2
- Perfil del mantenedor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del mantenedor: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del mantenedor: https://github.com/mradermacher
