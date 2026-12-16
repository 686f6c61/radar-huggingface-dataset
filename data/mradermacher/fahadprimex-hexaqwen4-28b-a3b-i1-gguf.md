# mradermacher/FahadPrimeX-HexaQwen4-28B-A3B-i1-GGUF

## Resumen

FahadPrimeX-HexaQwen4-28B-A3B-i1-GGUF es la colección de cuantizaciones GGUF con calibración imatrix publicada por mradermacher sobre el modelo base FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B, un modelo de tipo mixture-of-experts (MoE) derivado de la familia Qwen4. El modelo base ha sido sometido a poda (pruning), reajuste mediante ridge-refit, destilación KL y entrenamiento con refuerzo, y está orientado a tareas de código y conversación multilingüe en inglés, árabe, francés, español y chino. La nomenclatura "28B-A3B" indica aproximadamente 28.000 millones de parámetros totales con unos 3.000 millones activos por token, si bien los metadatos del Hub reportan 48.467.047.552 parámetros en los pesos completos.

El interés práctico de esta publicación reside en que ofrece variantes cuantizadas con imatrix (rango i1, desde IQ1_S de 18,5 GB hasta Q6_K de 45,3 GB) que permiten ejecutar un MoE de gran tamaño en hardware de consumo o en una sola GPU profesional, manteniendo un coste de cómputo por token reducido gracias a la activación dispersa. La model card indica además que el modelo es multimodal (visión), con ficheros mmproj disponibles en el repositorio de cuantizaciones estáticas.

La licencia es Apache 2.0 y el repositorio acumula 7.381 descargas. No se publican en la información disponible datos sobre longitud de contexto, composición del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), con poda y ridge-refit según etiquetas del autor |
| Parametros totales | 48.467.047.552 (metadatos del Hub); la nomenclatura del modelo indica ~28B |
| Parametros activos | ~3B (según sufijo "A3B"; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; también fichero imatrix y variantes estáticas en repositorio aparte |
| Idiomas soportados | en, ar, fr, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con los términos qwen4, moe, pruning, ridge-refit, coding, kl-distillation y reinforcement-learning. Esto sugiere un transformer de tipo mixture-of-experts derivado de Qwen4 al que se ha aplicado poda de expertos o de canales y un reajuste posterior mediante ridge regression (ridge-refit) para recuperar calidad tras la poda. El pipeline declarado en el Hub es reinforcement-learning, y las etiquetas indican destilación por divergencia KL, lo que apunta a un proceso de destilación desde un modelo profesor hacia el MoE podado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas concretas como decodificación especulativa o atención lineal. La model card de esta publicación se limita a describir el proceso de cuantización imatrix y a listar los ficheros generados; no incluye detalles de arquitectura interna ni de entrenamiento del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta "conversational").
- Generación y asistencia de código (etiqueta "coding").
- Razonamiento con entrenamiento por refuerzo (pipeline reinforcement-learning).
- Capacidades multimodales de visión: la model card indica explícitamente que es un modelo de visión y que los ficheros mmproj están en el repositorio de cuantizaciones estáticas.
- Soporte multilingüe en inglés, árabe, francés, español y chino.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en local: las cuantizaciones Q4_K_M (31,8 GB) o Q5_K_M (35,9 GB) permiten ejecutar un MoE de ~48B en una única GPU de 48 GB o en dos GPU de 24 GB, ofreciendo autocompletado y explicación de código con un coste por token reducido gracias a la activación de ~3B parámetros.
- Atención al cliente multilingüe en español y árabe: el modelo cubre es, ar, fr, en y zh, por lo que puede gestionar conversaciones multi-turno en mercados hispanohablantes y del norte de África con un único despliegue.
- Procesamiento de documentos con imagen: al ser un modelo de visión con ficheros mmproj, puede extraer texto y describir capturas, facturas o diagramas en pipelines de digitalización.
- Despliegue en estaciones de trabajo sin conexión: las variantes IQ2_M (21,8 GB) o IQ3_M (24,7 GB) caben en GPU de consumo de 24 GB (RTX 3090/4090) y permiten inferencia privada sin depender de la nube.
- Generación de código en CI/CD: con compatibilidad de endpoints, puede integrarse como servicio HTTP en pipelines de revisión automática de pull requests o generación de pruebas unitarias.
- Chat de soporte técnico con razonamiento reforzado: el entrenamiento con RL puede aprovecharse en tareas de resolución de problemas paso a paso, como diagnóstico de errores de configuración o depuración de scripts.
- Experimentación en investigación sobre poda de MoE: las etiquetas pruning y ridge-refit lo convierten en un caso de estudio para evaluar la pérdida de calidad por cuantización agresiva frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~19 GB (IQ1_M) y ~46 GB (Q6_K) solo para pesos; añadir 2-4 GB para la KV cache según contexto (longitud de contexto no disponible).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para las cuantizaciones Q4_K_M y superiores; RTX 4090/3090 de 24 GB para IQ2_M, IQ3_M o IQ3_S con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones IQ2/IQ3; en GPU de 16 GB solo con IQ2_XXS/IQ1 y calidad degradada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; las cuantizaciones estáticas están en el repositorio mradermacher/FahadPrimeX-HexaQwen4-28B-A3B-GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser MoE con ~3B activos, se espera un throughput superior al de un modelo denso de 28B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FahadPrimeX-HexaQwen4-28B-A3B-i1-GGUF | ~48B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | GGUF en HF (i1 imatrix y estáticos) |
| Qwen2.5-MoE-A14B (referencia de familia) | ~57B totales / ~14B activos | 32K (según documentación pública de Qwen2.5) | no comparable en esta ficha | Apache 2.0 (variantes abiertas) | GGUF y safetensors en HF |
| Mixtral 8x7B | ~47B totales / ~13B activos | 32K | no comparable en esta ficha | Apache 2.0 | GGUF y safetensors en HF |

La comparativa es aproximada: no hay benchmarks publicados para este modelo y los datos de contexto de los alternativas provienen de documentación pública general, no de la información proporcionada en esta búsqueda.

## Limitaciones y advertencias

- Riesgo de alucinación: no hay evaluación publicada de fidelidad; en tareas de código y datos numéricos conviene validar las salidas.
- Calidad degradada en cuantizaciones bajas: la propia model card advierte de que IQ1_S e IQ1_M son "for the desperate", Q2_K_S es "very low quality" y Q2_K es inferior a IQ3_XXS; para producción se recomienda Q4_K_M o superior.
- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento con RL y la poda pueden amplificar sesgos del modelo base.
- Limitaciones de idioma: solo se declaran en, ar, fr, es y zh; el rendimiento en español no está cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y las etiquetas de destilación KL pueden arrastrar obligaciones adicionales no detalladas en esta ficha.
- Caveat de producción: el tamaño del repositorio (603,7 GB) y la multitud de variantes exigen seleccionar cuidadosamente el fichero; los ficheros mmproj para visión están en el repositorio estático, no en este.
- La discrepancia entre el nombre "28B" y los 48,4B de parámetros en metadatos debe verificarse antes de dimensionar hardware.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/FahadPrimeX-HexaQwen4-28B-A3B-i1-GGUF
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/FahadPrimeX-HexaQwen4-28B-A3B-GGUF
- Modelo base: https://huggingface.co/FahadPrimeX/FahadPrimeX-HexaQwen4-28B-A3B
- Vista general de cuantizaciones: https://hf.tst.eu/model#FahadPrimeX-HexaQwen4-28B-A3B-i1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
