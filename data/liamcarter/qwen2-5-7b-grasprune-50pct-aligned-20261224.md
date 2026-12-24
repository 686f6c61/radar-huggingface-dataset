# LiamCarter/Qwen2.5-7B-GRASPrune-50pct-aligned-20261224

## Resumen

Qwen2.5-7B-GRASPrune-50pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen2.5-7B al que se ha aplicado una poda estructural del 50% mediante la técnica GRASPrune. Lo publica el usuario LiamCarter en Hugging Face y se distribuye con licencia Apache 2.0. El modelo base es un transformer decoder-only de la familia Qwen2.5 con 7.615.616.512 parámetros originales; tras la poda quedan 3.804.795.392 parámetros, lo que supone una reducción medida del 50,03956% respecto al total de parámetros del modelo original, incluidas las embeddings de tokens y la proyección de salida.

El interés de este checkpoint reside en su carácter experimental: la poda no es uniforme, sino que produce anchuras de capa variables (FFN, número de cabezas de query, número de cabezas KV y dimensión de cabeza por capa), lo que impide cargarlo directamente con un modelo denso estándar de Transformers. Requiere reconstruir cada capa con la función `rebuild_from_meta` de GRASPrune y las dimensiones declaradas en `meta.json` antes de cargar `pruned_state_dict.safetensors` con coincidencia estricta de claves.

La ficha se redacta con la información disponible en el repositorio; no se han publicado datos de evaluación, benchmarks ni detalles del proceso de ajuste posterior a la poda en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con poda estructural GRASPrune de anchura variable por capa |
| Parametros totales | 3.804.795.392 (modelo base original: 7.615.616.512; reducción medida del 50,03956%) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-7B soporta hasta 131.072 tokens según documentación upstream, no verificada aquí) |
| Tipos de cuantizacion | No disponible; el checkpoint se publica en BF16 safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), con pesos de proyección materializados y dimensiones variables por capa |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen2.5-7B (revisión `d149729398750b98c0af14eb82c78cfe92750796`) y aplica una poda estructural GRASPrune con objetivo del 50% y configuración nativa `keep_ratio = 0.416`. La reducción se calcula sobre todos los parámetros del modelo base, incluidas las embeddings de tokens y la proyección de salida. El resultado son capas con anchura de FFN, número de cabezas de query, número de cabezas KV y dimensión de cabeza específicos por capa; los tensores del checkpoint ya contienen los pesos de proyección materializados. Esta exportación conserva los sesgos originales de las proyecciones K y V; el parche posterior de reescalado de sesgos queda excluido.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni de si hubo etapas de RLHF, DPO o ajuste fino adicional tras la poda (el identificador del repo incluye "aligned", pero no se documenta el procedimiento). El checkpoint se guardó en UTC el 2026-12-18T13:35:17+00:00 y el repositorio tiene un tamaño de 7,6 GB.

No hay innovaciones adicionales documentadas (decodificación especulativa, atención lineal, etc.) más allá de la propia técnica de poda GRASPrune y su metodología de reconstrucción por metadatos.

## Capacidades

- Generación de texto en inglés y otros idiomas (heredadas del modelo base Qwen2.5-7B; el repositorio no documenta qué idiomas se conservan tras la poda).
- Razonamiento y matemáticas (capacidades esperadas del base, no verificadas tras la poda; no hay benchmarks publicados).
- Generación de código (capacidad esperada del base, no verificada).
- Tool calling y function calling: no documentado en el repositorio; el modelo base Qwen2.5-7B los soporta, pero no se ha verificado su preservación tras la poda.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas en el repositorio.
- Capacidades especiales: no se documentan en el repositorio (no hay modo thinking, visión ni audio).

## Casos de uso

- Investigación sobre poda estructural: este checkpoint sirve como referencia reproducible de un baseline GRASPrune al 50% sobre Qwen2.5-7B, útil para comparar metodologías de poda, ratios de compresión y estrategias de reconstrucción de capas.
- Estudio de técnicas de reescalado de sesgos: al excluir el parche de reescalado de sesgos, permite aislar el efecto de dicha corrección frente a la versión parcheada.
- Evaluación de pipelines de cuantización sobre modelos podados: el checkpoint en BF16 se puede convertir a GGUF o cuantizar a 4/8 bits para medir impacto de la poda combinada con cuantización.
- Desarrollo de herramientas de carga personalizadas: exige un cargador que use `rebuild_from_meta` y lea `meta.json`; es un caso práctico para ingeniería de infraestructura de inferencia con arquitecturas de anchura variable.
- Benchmarking comparativo de calidad por tamaño efectivo: confrontar los 3,8B parámetros del checkpoint con modelos densos de tamaño similar (p. ej., modelos de ~3-4B) para estudiar la relación entre parámetros, calidad y latencia.
- Reproducibilidad en entornos de investigación: al incluir `provenance.json`, `SHA256SUMS` y `pruning_metrics.json`, el repositorio facilita la verificación de integridad y la reproducción del experimento en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,6 GB solo para pesos, más overhead de activaciones y contexto (estimación conservadora de 9-12 GB según longitud de contexto).
- VRAM estimada tras cuantización: no disponible en la información proporcionada; en función de los pesos BF16 (~3,8B parámetros) cabría esperar rangos habituales de 4-5 GB en 8 bits y 2-3 GB en 4 bits (estimación orientativa, no verificada para este checkpoint).
- GPU recomendadas: no disponibles en la información proporcionada. Con aproximadamente 3,8B parámetros en BF16, cabría en GPUs consumer de 16 GB o más (p. ej., RTX 4060 Ti 16GB, RTX 4080, RTX 4090), pero no se ha verificado en este checkpoint.
- Opciones de despliegue: no se documenta soporte estándar en vLLM, llama.cpp, Ollama o TGI. Debido a la anchura variable por capa, el autor indica que un modelo denso de Transformers no puede cargarlo directamente y se requiere `rebuild_from_meta` con `meta.json` para reconstruir cada capa. No hay confirmación de que existan herramientas de inferencia compatibles sin conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen2.5-7B-GRASPrune-50pct-aligned-20261224 (este) | 3.804.795.392 (base original 7,6B) | No disponible | Apache 2.0 | Experimental, 0 descargas, 0 likes en el momento de consulta |
| Qwen/Qwen2.5-7B (base) | 7.615.616.512 | Hasta 131.072 tokens según documentación upstream | Apache 2.0 | Modelo de referencia, ampliamente usado |
| Modelos densos de ~3-4B (categoría genérica) | ~3-4B | Variable | Variable | No aplica comparación directa sin benchmarks publicados del checkpoint podado |

No se dispone de benchmarks del checkpoint que permitan comparar rendimiento frente a alternativas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en el repositorio. Al derivar de Qwen2.5-7B, se heredan los sesgos del base, pero no se ha evaluado su magnitud tras la poda.
- Riesgo de alucinación: no evaluado; la poda del 50% puede degradar la precisión del modelo y aumentar la tasa de errores o alucinaciones, pero no hay datos publicados que lo cuantifiquen.
- Limitaciones de contexto o idioma: el repositorio no declara idiomas ni longitud de contexto. No hay verificación de que la poda preserve el soporte multilingüe de Qwen2.5.
- Restricciones de licencia para uso comercial: licencia Apache 2.0, permisiva para uso comercial con las obligaciones habituales (incluir aviso de copyright y cambios). Se conserva la licencia del modelo base.
- No soporta carga directa con modelos densos estándar de Transformers: requiere cargador propio basado en `rebuild_from_meta` y `meta.json`. Esto limita la interoperabilidad con herramientas comunes de inferencia y despliegue.
- Excluye el parche posterior de reescalado de sesgos; los sesgos K y V son los originales. Puede haber diferencias de comportamiento frente a versiones parcheadas.
- Es un baseline experimental: no se ha documentado ajuste posterior a la poda, evaluación de calidad ni validación en producción. El checkpoint se publicó sin descargas ni likes en el momento de consulta, lo que indica ausencia de evidencia pública de uso.
- Calidad potencialmente degradada frente al base: la poda del 50% de parámetros es agresiva y no hay métricas que demuestren que el modelo mantenga capacidades de razonamiento, código o matemáticas.
- No hay garantía de compatibilidad con vLLM, llama.cpp, Ollama o TGI sin una conversión y adaptación previas.

## Enlaces

- [Hugging Face: LiamCarter/Qwen2.5-7B-GRASPrune-50pct-aligned-20261224](https://huggingface.co/LiamCarter/Qwen2.5-7B-GRASPrune-50pct-aligned-20261224)
- [Modelo base Qwen/Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B/tree/d149729398750b98c0af14eb82c78cfe92750796)
- [pruning_metrics.json](./pruning_metrics.json) (relativo al repositorio)
- [provenance.json](./provenance.json) (relativo al repositorio)
- [SHA256SUMS](./SHA256SUMS) (relativo al repositorio)
- [LICENSE (Apache 2.0)](./LICENSE) (relativo al repositorio)
