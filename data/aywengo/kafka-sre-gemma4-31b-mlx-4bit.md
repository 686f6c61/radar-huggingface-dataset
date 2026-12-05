# aywengo/kafka-sre-gemma4-31b-mlx-4bit

## Resumen

kafka-sre-gemma4-31b-mlx-4bit es una compilación cuantizada a 4 bits en formato MLX del checkpoint `dpo_e2`, un fine-tuning de Gemma 4 31B-it orientado a tareas de Site Reliability Engineering (SRE) sobre Apache Kafka, Strimzi, Kubernetes y Argo CD. Lo desarrolla el usuario `aywengo` como parte del proyecto kafka-sre-llm, en su versión v5.0.0-preview.1, y está pensado para funcionar dentro de un runtime de recuperación (RAG) propietario del proyecto: el mensaje del usuario transporta extractos de documentación, tarjetas de consulta y entradas de hechos, y el modelo responde a partir de ellos. Se trata de un modelo experimental y de previsualización, no apto para uso desatendido.

El modelo parte de Gemma 4 31B-it (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`), sobre el que se aplicó SFT seguido de DPO durante 2 épocas, fusionado posteriormente en BF16. Esta compilación concreta se generó con el script propio `scripts/m8_dwq.py`, que cuantiza a 4 bits (grupo 64, affine) y después destila únicamente las escalas y sesgos de cuantización desde el checkpoint BF16 sobre 60 filas SFT; no se usó `mlx_lm convert -q`. El resultado contiene solo el modelo de lenguaje, sin torre de visión.

La relevancia de esta ficha radica en su transparencia: el autor publica el modelo junto con todos los resultados de sus pruebas, incluidos los umbrales fallidos. La compilación DWQ-4 se sitúa en el límite de la regla de 4 bits (11 respuestas defectuosas frente a 8 de 50 del BF16 en la prueba P-27, el límite de +3), y el release no supera su propio criterio de preferencia (Q4) ni el límite mecánico de −5 puntos en las compilaciones cuantizadas con umbral P-24.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), sin torre de visión en esta compilación |
| Parametros totales | 30.697.345.280 (aproximadamente 30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, grupo 64, affine, DWQ-4 (escalas y sesgos destilados desde BF16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B-it, un transformer decoder-only de aproximadamente 30,7 mil millones de parámetros. Sobre él se aplicó un proceso de ajuste supervisado (SFT) seguido de DPO durante 2 épocas, dando lugar al checkpoint `dpo_e2`, que se fusionó en BF16 y constituye la referencia de calidad del proyecto. El entrenamiento se realizó sobre el formato de prompt medido del runtime de recuperación (configuración RE): el mensaje del usuario incorpora extractos de documentación, tarjetas de consulta y entradas de hechos, y el modelo debe responder a partir de ese material. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

La innovación técnica de esta compilación es el método de cuantización DWQ-4: en lugar de una conversión estándar con `mlx_lm convert -q`, se cuantiza a 4 bits con grupo 64 y esquema affine, y a continuación se destilan solo las escalas y los sesgos de cuantización desde el checkpoint BF16 sobre 60 filas SFT mediante el script `scripts/m8_dwq.py`. El autor indica que una etapa posterior de tool calling con GRPO (`grpo_k1`) no superó sus umbrales (P-17 y P-18) y no se publica. Las compilaciones a 2 bits (PTQ-2, DWQ-2, QAT-2) se retuvieron por producir salidas degeneradas.

## Capacidades

- Generación de texto y respuesta a preguntas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro del runtime de recuperación del proyecto.
- Razonamiento sobre documentación inyectada en el prompt (extractos, tarjetas de consulta y entradas de hechos) con el formato de prompt medido del runtime (configuración RE).
- Respuesta fundamentada en fuentes: el modelo está diseñado para que las respuestas permitan localizar las fuentes, que el operador debe verificar antes de actuar.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: la etapa GRPO específica no superó sus umbrales y no se publica; no se documenta soporte de tool calling en esta compilación.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explícita; el modelo sugiere, nunca ejecuta comandos.
- Visión: no incluida (esta compilación contiene solo el modelo de lenguaje).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistencia a operadores SRE en diagnóstico de clústeres Kafka: el modelo recibe extractos de documentación y hechos del clúster en el prompt y propone hipótesis y pasos de verificación, que el operador valida contra la fuente y el estado real del clúster.
- Consulta de documentación de Strimzi y Kubernetes: dado un problema concreto (por ejemplo, un operador que no reconcilia), el modelo localiza y cita los fragmentos relevantes de la documentación inyectada para acelerar la búsqueda.
- Soporte a pipelines de despliegue con Argo CD: el modelo puede explicar estados de sincronización y errores de despliegue a partir de los extractos proporcionados, ayudando a interpretar mensajes de error.
- Formación y onboarding de nuevos SRE: al responder exclusivamente desde documentación inyectada, sirve como herramienta de estudio guiada sobre Kafka y su ecosistema en Kubernetes.
- Revisión previa de runbooks y procedimientos: el modelo puede contrastar un procedimiento propuesto con los extractos de documentación cargados y señalar posibles discrepancias, siempre con verificación humana.
- Despliegue local en hardware Apple Silicon: al estar en formato MLX de 4 bits (repositorio de 17,3 GB), permite ejecutar el modelo en estaciones de trabajo Mac para pruebas y prototipado del runtime de recuperación sin depender de infraestructura GPU dedicada.
- Evaluación e investigación de métodos de cuantización: el repositorio documenta con detalle el proceso DWQ-4 y sus resultados, por lo que sirve como caso de estudio reproducible de destilación de escalas de cuantización.

## Benchmarks y rendimiento

La model card reporta resultados de pruebas internas del proyecto, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación los datos disponibles:

| Prueba | Resultado | Referencia / umbral |
|---|---|---|
| P-27 (respuestas defectuosas, n 50) | 11 en DWQ-4 | 8 en BF16; límite de la regla de 4 bits: +3 |
| Intervalo superior DWQ-4 frente a BF16 | 0,00 | límite del indicador de regresión a 4 bits |
| Q4 (preferencia, n 250 casos emparejados) | fallido en BF16 y en PTQ-4 | umbral de preferencia no superado |
| P-24 (límite mecánico de −5 puntos, n 100 elementos emparejados) | fallido en compilaciones de 8, 4 y 2 bits con umbral P-24; DWQ-4 sin umbral P-24, extremo inferior por debajo del límite | −5 puntos |
| Comparación PTQ-4 frente al modelo del release anterior (n 100 casos emparejados) | 24 puntos menos de respuestas con afirmación material no respaldada (intervalo del 90 %: 15 a 33 puntos) | sin umbral; PTQ-4 no se publica y DWQ-4 no participó en Q4 |
| P-17 y P-18 (etapa GRPO de tool calling) | ambos umbrales y la comprobación de no regresión fallidos | checkpoint no publicado |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17,3 GB en 4 bits; se requiere memoria unificada o VRAM suficiente para alojar los pesos más el contexto y el runtime de MLX. No se dispone de cifras oficiales de memoria pico para esta compilación.
- GPU recomendadas: al ser un formato MLX, está orientado a Apple Silicon (memoria unificada); no se documentan GPU NVIDIA recomendadas para esta compilación.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con memoria unificada de al menos 24-32 GB (estimación basada en el tamaño del repositorio, no confirmada por el autor). Para GPU de consumo NVIDIA no se proporciona información.
- Opciones de despliegue: MLX (librería `mlx`, `mlx-lm`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta compilación.
- Latencia y throughput: la model card indica que DWQ-4, junto con PTQ-4, son las únicas compilaciones por debajo de la mediana de 60 segundos en las pruebas del proyecto; no se ofrecen cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| kafka-sre-gemma4-31b-mlx-4bit (DWQ-4) | ~30,7 mil millones | no disponible | 4 bits, grupo 64, affine | Apache 2.0 | publicado, en el límite de la regla de 4 bits |
| kafka-sre-gemma4-31b-mlx-8bit (PTQ-8) | ~30,7 mil millones | no disponible | 8 bits, grupo 64, affine | Apache 2.0 | publicado con su fallo en P-24 divulgado; ~57 % de la memoria pico del BF16 |
| kafka-sre-gemma4-31b-bf16 | ~30,7 mil millones | no disponible | BF16 | Apache 2.0 | publicado; referencia de máxima calidad medida |
| PTQ-4 (no publicado) | ~30,7 mil millones | no disponible | 4 bits, grupo 64, affine | — | no publicado: empatado con DWQ-4, perdió el desempate por truncamientos |

No se dispone de información sobre otros modelos comparables de la misma categoría (SRE sobre Kafka) en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo experimental y de previsualización (v5.0.0-preview.1): no apto para uso desatendido. El runtime sugiere; nunca ejecuta comandos, y cada recomendación operativa debe verificarse contra la fuente y el estado del clúster.
- El release no superó su propio criterio de preferencia (Q4) ni el límite mecánico de −5 puntos en las compilaciones cuantizadas con umbral P-24.
- DWQ-4 se sitúa en el límite de la regla de 4 bits: 11 respuestas defectuosas frente a 8 de 50 del BF16 (límite de +3), con el extremo superior del intervalo frente a BF16 en 0,00.
- Las compilaciones a 2 bits se retuvieron por salidas degeneradas; la etapa de tool calling con GRPO no superó sus umbrales y no se publica.
- Riesgo de alucinación: el modelo puede emitir afirmaciones materiales no respaldadas por las fuentes; el autor exige verificación de cada recomendación.
- Idiomas: solo inglés, según la model card.
- Longitud de contexto: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y los fallos de umbral documentados desaconsejan su uso en producción sin evaluación adicional.
- Esta compilación no incluye torre de visión ni capacidades multimodales.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit
- Commit de subida: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit/tree/1faea8c9ef93e193a0704bb13c7438e6c9af8458
- Modelo base BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Commit del BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16/tree/517b0a410a8e1ca705adb3297617cebddd4bcd1d
- Compilación MLX 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit
- Commit de la compilación 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit/tree/8c4d44d8c3bd61686b00f81db1eacbe93732b481
- Modelo base original: `google/gemma-4-31B-it`, revisión `842da3794eaa0b77d5f08bae87a17459d91ff475` (no se proporciona URL directa en la información disponible)
