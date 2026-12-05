# mradermacher/SatellaCortex-35B-A3B-v0.1-i1-GGUF

## Resumen

SatellaCortex-35B-A3B-v0.1-i1-GGUF es una reedición en formato GGUF del modelo SatellaCortex-35B-A3B-v0.1, publicado originalmente por el usuario EphAsad en Hugging Face. Esta versión la distribuye mradermacher, conocido por producir cuantizaciones de alta calidad con matrices de importancia (imatrix) para la comunidad de llama.cpp. El modelo se presenta como un MoE (Mixture of Experts) de aproximadamente 35.000 millones de parámetros totales, con unos 3.000 millones de parámetros activos por token, según indica su denominación "35B-A3B".

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamaño en hardware de consumo mediante cuantización agresiva, manteniendo un perfil de activación reducido. No obstante, la información pública disponible es muy limitada: no hay model card descriptiva, no se especifican licencia, idiomas ni datos de entrenamiento, y el repositorio no registra descargas ni interacciones en el momento de la consulta.

El repositorio tiene un tamaño de 89,3 GB e incluye múltiples variantes de cuantización (desde IQ1_S hasta Q6_K), lo que sugiere que está pensado para un rango amplio de presupuestos de VRAM. El dato de parámetros totales en safetensors (56.376.690.560) no coincide con la denominación "35B", lo que conviene tener en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), según denominación del modelo; detalles no disponibles |
| Parametros totales | 56.376.690.560 (según safetensors); la denominación comercial indica 35B |
| Parametros activos | Aproximadamente 3B (según "A3B" en el nombre); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado), con origen en safetensors HF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la indicación "MoE" implícita en el nombre (35B-A3B). No se especifican el número de expertos, la estrategia de enrutamiento, el tipo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se documentan los datos de entrenamiento: número de tokens, composición del corpus, fases de RLHF o DPO, ni el proceso de alineación.

Lo único verificable es el proceso de cuantización: mradermacher ha generado las variantes GGUF a partir del modelo original de EphAsad, utilizando cuantización con matrices de importancia (imatrix) ponderadas, lo que típicamente mejora la calidad de las cuantizaciones de baja precisión (IQ1, IQ2, IQ3) en comparación con las cuantizaciones estándar. El README no incluye información sobre el tokenizador, la longitud de contexto nativa ni los idiomas de entrenamiento.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio sugiere un ajuste orientado a diálogo, aunque no se detalla el formato de prompt.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse mediante infraestructura compatible con la API de Hugging Face.
- Razonamiento y código: no confirmado por falta de documentación.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en hardware de consumo: gracias a las cuantizaciones IQ2/IQ3 y Q4, el modelo puede ejecutarse en GPU con 12-24 GB de VRAM mediante llama.cpp u Ollama, lo que permite probar un MoE de gran tamaño en estaciones de trabajo locales.
- Prototipado de asistentes conversacionales: la orientación conversacional del modelo permite construir chatbots de prueba en entornos de desarrollo antes de migrar a infraestructura de producción.
- Evaluación comparativa de cuantizaciones: al ofrecer 24 variantes de cuantización, el repositorio es útil para estudiar el impacto de la precisión en la calidad de salida de un mismo modelo base.
- Inferencia en CPU: las variantes IQ1_S e IQ2 permiten ejecutar el modelo en servidores sin GPU, con throughput reducido pero funcional para tareas por lotes.
- Experimentación académica: permite reproducir experimentos con modelos MoE de gran tamaño en entornos con presupuesto limitado de hardware.
- Servicio de endpoints: al ser compatible con endpoints, puede integrarse en plataformas de inferencia gestionada para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. Las variantes IQ1_S e IQ2 rondarían los 10-15 GB; Q4_K_M en torno a 20-25 GB; Q6_K superaría los 30 GB. Estas cifras son estimaciones a partir del tamaño del repo (89,3 GB para el conjunto de todas las variantes) y deben verificarse con el tamaño real de cada archivo.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4; A100/H100 para Q6_K o precisión mayor; RTX 3060/4060 Ti (12-16 GB) para IQ2/IQ3.
- Cabe en GPU de consumo: sí, en variantes IQ2, IQ3 y Q4, siempre que el contexto utilizado no sea muy largo.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| SatellaCortex-35B-A3B-v0.1 (este) | ~35B totales / ~3B activos (según nombre) | no disponible | no disponible | GGUF |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | 14,3B totales / 2,7B activos | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 32K | MIT | safetensors, GGUF |

La comparativa es orientativa: no hay datos públicos de rendimiento de SatellaCortex que permitan una comparación cuantitativa con estos modelos.

## Limitaciones y advertencias

- Ausencia de model card: no se documentan sesgos, datos de entrenamiento ni proceso de alineación, lo que impide evaluar riesgos de sesgo o toxicidad.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks ni evaluación de seguridad, debe tratarse con cautela en producción.
- Licencia desconocida: no se especifica licencia, por lo que el uso comercial no está garantizado y requiere contactar con el autor original.
- Idiomas no confirmados: no se puede asegurar un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- Discrepancia de parámetros: el dato de safetensors (56,4B) no coincide con la denominación "35B", lo que puede afectar a la planificación de memoria.
- Contexto desconocido: sin longitud de contexto documentada, no se recomienda su uso en tareas que requieran ventanas largas.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- Cuantizaciones muy agresivas (IQ1, IQ2): pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SatellaCortex-35B-A3B-v0.1-i1-GGUF
- Modelo original: https://huggingface.co/EphAsad/SatellaCortex-35B-A3B-v0.1
- Perfil del cuantizador: https://huggingface.co/mradermacher
