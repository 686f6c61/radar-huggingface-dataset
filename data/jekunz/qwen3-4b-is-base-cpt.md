# jekunz/Qwen3-4B-is-Base-CPT

## Resumen

Qwen3-4B-is-Base-CPT es un modelo de lenguaje de 4.022 millones de parámetros derivado de Qwen/Qwen3-4B-Base, adaptado al islandés mediante preentrenamiento continuado (CPT) sobre 3 millones de contextos de texto islandés extraídos del dataset FineWeb2. Lo publica el usuario jekunz como parte de un estudio comparativo sobre cómo recuperar la capacidad de seguir instrucciones después de un preentrenamiento continuado en un idioma distinto del original.

La configuración "Base+CPT" representa una de las variantes del estudio: se parte del modelo base (no del instruct) y se somete a CPT en islandés, sirviendo como referencia frente a otras estrategias como los "instruction residuals", el ajuste fino con datos de instrucciones traducidos automáticamente o el CPT sobre el modelo ya instruido. Es relevante porque documenta empíricamente el compromiso entre adaptación lingüística y retención de capacidades instruccionales, un problema habitual al extender modelos multilingües a idiomas de bajos recursos como el islandés.

El modelo conserva la arquitectura y el tamaño del Qwen3-4B-Base original, con licencia Apache 2.0, y está orientado a generación de texto en islandés. Su interés es principalmente de investigación: permite comparar el efecto del CPT puro frente a alternativas de recuperación de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Base; detalles específicos de capas y atención no disponibles) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Islandés (is); capacidades multilingües residuales del modelo base no documentadas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B-Base, un transformer decoder-only de aproximadamente 4.022 millones de parámetros. Sobre ese punto de partida se aplicó preentrenamiento continuado (CPT) con 3 millones de contextos de texto en islandés procedentes del dataset HuggingFaceFW/fineweb-2. No se documentan en la información disponible detalles sobre el número total de tokens procesados, la composición exacta del dataset, la longitud de las secuencias de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas específicas como decodificación especulativa o atención lineal.

El aspecto metodológico destacable es que esta variante forma parte de un estudio comparativo sobre recuperación de la capacidad de seguir instrucciones tras CPT. La configuración "Base+CPT" parte del modelo base y aplica CPT directamente, sin etapas posteriores de ajuste con datos de instrucciones. El resto de variantes del estudio (instruction residuals, ajuste fino con instrucciones traducidas automáticamente, CPT sobre el modelo instruct) están recogidas en la colección "Instruction Residuals" del autor.

## Capacidades

- Generación de texto en islandés, principal objetivo del CPT.
- Capacidad de seguir instrucciones: no garantizada, ya que se parte del modelo base y no se documenta ajuste posterior con datos de instrucciones. El propio estudio compara esta variante con métodos diseñados precisamente para recuperar dicha capacidad.
- Razonamiento, código y matemáticas: capacidades heredadas del Qwen3-4B-Base, pero su nivel tras el CPT en islandés no está documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: el modelo está etiquetado únicamente con el idioma islandés; el grado de retención de otros idiomas del base no se especifica.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre adaptación lingüística: sirve como línea base para medir cuánto conocimiento del islandés adquiere un modelo de 4B tras CPT y cuánta capacidad instruccional se pierde, comparándolo con las otras variantes del estudio.
- Generación de texto en islandés para corpus y contenido: el modelo puede producir texto en islandés aprovechando los 3 millones de contextos de FineWeb2 vistos durante el CPT, útil para tareas de continuación de texto o generación libre.
- Evaluación de estrategias de CPT: al ser una de las configuraciones del estudio "Instruction Residuals", se emplea para comparar curvas de rendimiento entre métodos de recuperación de instrucciones.
- Experimentos de ajuste posterior: al ser un modelo base adaptado, es un punto de partida razonable para aplicar SFT o DPO en islandés y evaluar cuánto ajuste supervisado se necesita para recuperar el seguimiento de instrucciones.
- Análisis de olvido catastrófico: permite estudiar qué capacidades del Qwen3-4B-Base (código, matemáticas, multilingüismo) se degradan tras el CPT en un idioma de bajos recursos.
- Prototipado de aplicaciones en islandés con requisitos bajos de instrucción: para tareas de generación de texto donde no se necesita seguir instrucciones complejas, el modelo puede desplegarse con transformers y cuantización estándar en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 4.022 millones de parámetros en safetensors: aproximadamente 8-9 GB en fp16/bf16, y del orden de 2,5-3 GB en cuantización de 4 bits (estimación general, no confirmada para este modelo).
- GPU recomendadas: no documentadas por el autor. Por tamaño, el modelo cabría en GPUs de consumo con 8-16 GB de VRAM en cuantización, y en GPUs de datacenter (A100, H100) en precisión completa.
- Cabe en GPU de consumo: previsiblemente sí en cuantización de 4-8 bits en GPUs con 8 GB o más, aunque no hay datos oficiales de cuantizaciones publicadas.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles (según los tags del Hub). No se mencionan GGUF, llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jekunz/Qwen3-4B-is-Base-CPT | 4,02B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-4B-Base | 4,02B | No disponible en esta ficha | Sin datos en esta ficha | Apache 2.0 | Hugging Face (modelo base de referencia) |
| Otras variantes del estudio "Instruction Residuals" | 4,02B (misma base) | No disponible | Sin benchmarks publicados | Apache 2.0 (según la colección) | Hugging Face (colección jekunz/instruction-residuals) |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- El modelo parte del Qwen3-4B-Base, no de la versión instruct; no se garantiza la capacidad de seguir instrucciones y el propio estudio la trata como una variable a recuperar.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo base adaptado, es esperable un comportamiento de generación libre sin salvaguardas de instrucción.
- Sesgos conocidos: no documentados; el CPT sobre FineWeb2 puede introducir sesgos del corpus islandés, pero no hay análisis publicado en la información disponible.
- Limitaciones de idioma: etiquetado solo para islandés; el grado de retención de otros idiomas del Qwen3-4B-Base no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base puede tener condiciones adicionales que conviene revisar antes de producción.
- Caveats para producción: sin benchmarks, sin datos de contexto, sin cuantizaciones publicadas y con 0 descargas/likes en el Hub; es un modelo de investigación, no un artefacto validado para despliegue.
- Al ser una de varias variantes del estudio, su utilidad principal es comparativa; no se recomienda como modelo listo para producción sin evaluación propia.

## Enlaces

- [Hugging Face: jekunz/Qwen3-4B-is-Base-CPT](https://huggingface.co/jekunz/Qwen3-4B-is-Base-CPT)
- [Modelo base: Qwen/Qwen3-4B-Base](https://huggingface.co/Qwen/Qwen3-4B-Base)
- [Dataset: HuggingFaceFW/fineweb-2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2)
- [Colección del estudio: Instruction Residuals](https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf)
- [Perfil del autor en Hugging Face](https://huggingface.co/jekunz)
