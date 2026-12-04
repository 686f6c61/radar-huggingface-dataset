# jwcwn/zl-flash-f2

## Resumen

zl-flash-f2 es un modelo de decisión de código abierto publicado por el usuario jwcwn en Hugging Face, concebido como el checkpoint operativo del perfil `d3-flash-8.4b-v1` dentro del ecosistema denominado Zils `d3-flash` pool. Se trata de un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, del que hereda la arquitectura transformer y los 8.392.695.024 parámetros totales registrados en los safetensors del repositorio. El repositorio incluye el checkpoint completo en BF16, el runtime de decisión Zils, el tokenizer, el módulo de lectura (readout) y la configuración necesaria para ejecutar el perfil citado.

El modelo está orientado a tareas de decisión y clasificación dentro de un pipeline concreto (el pool `d3-flash`), no a generación de texto generalista. Según la model card, el ajuste se realizó sobre registros de entrenamiento públicos con atribución de fuente y licencias compatibles, sin incluir exámenes privados de validación, conjuntos de test sellados ni etiquetas de modelos propietarios. La evaluación reportada es local: el checkpoint F2 superó en más de 0,5 puntos el margen de promoción en dos conjuntos agregados independientes predeclarados y pasó las compuertas de centinela arts/tools, hash no visto, residual, copia y gemelo conductual.

Su relevancia actual es limitada pero específica: se distribuye bajo licencia Apache-2.0, lo que permite uso comercial, modificación y redistribución, y ofrece un artefacto reproducible para quienes necesiten replicar o integrar el perfil de decisión `d3-flash-8.4b-v1`. No obstante, la información pública disponible es muy escasa (cero descargas, cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados), por lo que debe evaluarse con cautela antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-9B, tag `qwen3_5`, con `custom_code`) |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye BF16; no se documentan otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint BF16 completo; tamano del repo 16,8 GB) |

## Arquitectura y entrenamiento

El modelo parte del chasis público `d3-flash` y se ajusta desde Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 8,4 mil millones de parámetros. El repositorio incluye código personalizado (`custom_code`), lo que implica que la carga del modelo requiere confiar en la implementación empaquetada por el autor y no únicamente en las clases estándar de transformers. Además del checkpoint, se distribuyen el runtime de decisión Zils, el tokenizer, el readout y la configuración del perfil `d3-flash-8.4b-v1`, lo que sugiere que la inferencia no es un simple `generate()` sino un pipeline con etapas de lectura y decisión propias.

En cuanto a los datos de entrenamiento, la model card indica que se usaron registros públicos con atribución de fuente y licencias compatibles, pero no especifica el número de tokens, la composición del corpus ni si hubo RLHF, DPO u otras etapas de alineación. El corpus no se incluye en el repositorio y su redistribución queda sujeta a las licencias y requisitos de atribución de cada fuente original. La evaluación reportada es local y se basa en dos conjuntos agregados independientes predeclarados, con compuertas de validación específicas (centinela arts/tools, hash no visto, residual, copia y gemelo conductual); no se aportan métricas numéricas ni detalles del protocolo.

## Capacidades

- Decisión y clasificación dentro del pool `d3-flash`: el modelo está diseñado para producir decisiones según el perfil `d3-flash-8.4b-v1`, no como generador de texto general.
- Ejecución mediante runtime propio: incluye el runtime Zils, tokenizer, readout y configuración, lo que permite reproducir el pipeline completo tal como lo publica el autor.
- Generación de texto: capacidad heredada del modelo base Qwen3.5-9B, aunque no está documentada ni validada en la model card para este checkpoint.
- Razonamiento y código: presumiblemente heredados del base, pero sin datos de evaluación específicos en la información disponible.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponible; no se especifican idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Replicación del perfil de decisión `d3-flash-8.4b-v1`: el repositorio incluye todo lo necesario (checkpoint, runtime, tokenizer, readout y configuración) para reconstruir el pipeline exacto que el autor evaluó localmente, lo que resulta útil para auditar o reproducir sus resultados.
- Integración en pipelines de decisión existentes del pool `d3-flash`: al estar empaquetado con su runtime, puede incorporarse como componente de decisión en sistemas que ya sigan la convención Zils, sin necesidad de reimplementar la lógica de lectura.
- Evaluación comparativa de fine-tunes sobre Qwen3.5-9B: al partir de un base público y distribuirse en BF16 con licencia Apache-2.0, sirve como punto de referencia para estudiar cómo un ajuste fino específico altera el comportamiento del modelo base en tareas de decisión.
- Investigación sobre validación y compuertas de calidad: la model card describe compuertas concretas (centinela, hash no visto, residual, copia, gemelo conductual) que pueden inspirar protocolos de evaluación para otros modelos de decisión.
- Base para ajustes posteriores: el checkpoint BF16 y la licencia permisiva permiten continuar el entrenamiento o adaptarlo a dominios propios, siempre que se respeten las licencias de los datos originales.
- Despliegue en entornos con requisitos de licencia estrictos: Apache-2.0 facilita el uso comercial y la redistribución con avisos, algo relevante para organizaciones que descartan licencias no comerciales o con restricciones de uso.
- Docencia y experimentación con modelos de decisión: el tamaño de 8,4B y el formato BF16 (16,8 GB) permiten ejecutarlo en hardware de gama alta de consumo o en una sola GPU profesional, lo que facilita experimentos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que el checkpoint F2 superó en más de 0,5 puntos el margen de promoción en dos conjuntos agregados independientes predeclarados y que pasó las compuertas de centinela, hash no visto, residual, copia y gemelo conductual, pero no aporta cifras absolutas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 17 GB solo para pesos (8,39B parámetros × 2 bytes), más overhead de activaciones, KV cache y el runtime Zils; se recomienda al menos 24 GB para margen operativo.
- VRAM estimada en cuantizaciones de 8 bits: aproximadamente 8,5-10 GB para pesos, aunque no se documentan cuantizaciones oficiales y el `custom_code` puede complicar la conversión.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs con 16 GB quedan justas y probablemente requieran cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16 con margen ajustado; en GPUs de 16 GB solo con cuantización, no documentada oficialmente.
- Opciones de despliegue: el repositorio incluye runtime propio (Zils) y `custom_code`, por lo que la vía natural es cargarlo con `trust_remote_code=True` en transformers; vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint y su compatibilidad es incierta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zl-flash-f2 (este) | 8,39B | no disponible | Apache-2.0 | Hugging Face, repo de 16,8 GB | Fine-tune de decisión con runtime propio y `custom_code` |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible en la informacion | Hugging Face | Modelo base del que deriva; capacidades generalistas |
| Alternativas de ~8-9B open source | 7-9B | variable | variable | Hugging Face | No se dispone de datos verificados para comparar rendimiento con este checkpoint |

No se dispone de datos de benchmarks ni de evaluaciones comparativas publicadas que permitan contrastar zl-flash-f2 con alternativas de la misma categoría; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Documentación muy escasa: no se especifican contexto, idiomas, cuantizaciones ni pipeline, lo que dificulta planificar su integración.
- Evaluación local no verificable: los resultados de promoción citados son del autor y no se acompañan de cifras, protocolo detallado ni artefactos reproducibles más allá del propio checkpoint.
- Riesgo de alucinación: inherente a los modelos transformer; no se documentan medidas de mitigación específicas para este checkpoint.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-9B y de un corpus público no descrito, pueden persistir sesgos del base y de los datos de ajuste.
- Dependencia de `custom_code`: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el runtime Zils antes de usarlo en producción.
- Licencia de datos: aunque el checkpoint es Apache-2.0, el corpus de entrenamiento no se distribuye y su reutilización queda sujeta a las licencias y atribuciones de cada fuente original.
- Adopción nula verificable: cero descargas y cero likes en el momento de la consulta, sin comunidad ni soporte documentado.
- Uso comercial: permitido por Apache-2.0, pero sujeto a los avisos incluidos en `LICENSE` y `NOTICE` y a las obligaciones de atribución de las fuentes de datos.
- Especialización estrecha: está pensado para el pool `d3-flash`; su uso como modelo generalista no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwcwn/zl-flash-f2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del repositorio: https://huggingface.co/jwcwn/zl-flash-f2/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/jwcwn/zl-flash-f2/blob/main/NOTICE
