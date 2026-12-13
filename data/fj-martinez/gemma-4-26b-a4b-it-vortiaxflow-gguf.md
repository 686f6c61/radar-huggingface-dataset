# FJ-Martinez/gemma-4-26B-A4B-it-VortiaxFlow-GGUF

## Resumen

Gemma 4 26B-A4B-it Vortiax Flow GGUF es un reempaquetado del modelo Gemma 4 26B-A4B-it de Google, publicado por el usuario FJ-Martinez en diciembre de 2026, orientado a la inferencia totalmente local en dispositivos iOS. La innovación no reside en los pesos (que conservan los valores de la cuantización UD-IQ2_XXS de Unsloth, sin recuantizar), sino en la reorganización de los tensores y en la incorporación de cuatro predictores de expertos entrenados que permiten a un fork de llama.cpp denominado Vortiax Flow leer bajo demanda desde el SSD del teléfono los expertos MoE que no caben en memoria.

El modelo base es un transformer MoE de aproximadamente 25.750 millones de parámetros totales y unos 4.000 millones activos, con 30 capas, 128 expertos por capa (8 activos) más un MLP denso en cada capa, y una combinación de 25 capas de atención de ventana deslizante (1.024 tokens) y 5 capas de atención global. El autor reporta unos 34,9 tokens por segundo de generación en un iPhone 18 Pro Max con 12 GB de RAM, manteniendo en GPU unos 1,4 GB de pesos residentes y una caché de expertos de unos 3,7 GB.

Su relevancia es doble: por un lado demuestra que un MoE de 26B puede ejecutarse de forma completamente offline en un móvil mediante streaming de expertos desde almacenamiento; por otro, el motor Vortiax Flow aún no se ha publicado, por lo que el artefacto es hoy por hoy de interés principalmente para investigación y reproducción del enfoque, no para despliegue en producción. La licencia declarada es Apache 2.0, aunque la licencia del modelo base de Google (Gemma 4) impone sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (30 capas, todas MoE: 128 expertos con 8 activos + MLP denso por capa; 25 capas de atención de ventana deslizante de 1.024 tokens y 5 capas de atención global) |
| Parametros totales | 25.750.421.970 (~26B) |
| Parametros activos | ~4B |
| Longitud de contexto | No disponible en la informacion proporcionada (la ventana deslizante es de 1.024 tokens por capa; el contexto global maximo no se especifica) |
| Tipos de cuantizacion | Unsloth Dynamic UD-IQ2_XXS (sin recuantizar); predictores en f16 convertidos a q8_0 al cargar |
| Idiomas soportados | No disponibles como lista oficial; la cabeza de salida podada limita la escritura a alfabeto latino, ASCII, simbolos, puntuacion, emoji y tokens de bytes (no chino, japones ni cirilico con la cabeza podada) |
| Licencia | Apache 2.0 (con licencia del modelo base Gemma 4 de Google) |
| Formato de pesos | GGUF (archivo gemma-4-26B-A4B-it-UD-IQ2_XXS-VortiaxFlow.gguf, 10,24 GB); predictores tambien en VPR1/VPT1 y safetensors f16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 30 capas, todas ellas MoE, cada una con 128 expertos enrutados (8 activos por token) y un MLP denso adicional. La atención combina 25 capas con ventana deslizante de 1.024 tokens y 5 capas de atención global, un esquema habitual para reducir coste de atención en contextos largos manteniendo capacidad de agregación global. Los pesos provienen de la cuantización UD-IQ2_XXS de Unsloth sobre el checkpoint original de Google; el autor no recuantiza y conserva los valores byte a byte.

La aportación técnica del reempaquetado es el reordenamiento del layout GGUF (tensores residentes primero, expertos enrutados al final) y la inclusión de cuatro predictores aprendidos (`vx.pred.n1`, `vx.pred.n2`, `vx.pred.l0`, `vx.pred.token`) entrenados sobre 100 conversaciones trazadas con la plantilla de chat y el muestreo del propio modelo. El predictor de siguiente capa alcanza un 87,0 % de acierto en el top-8 frente al 70,0 % de reutilizar el router; para las capas 0-2 del siguiente token el acierto top-8 es de 76/65/66 % desde la última capa y de 81/68/70 % una vez conocido el token muestreado. Además se incluye una cabeza de salida podada (`output.kept`) que conserva 166.797 de los 262.144 tokens para ahorrar memoria y tiempo por token. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni las etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia del modelo base.
- Razonamiento y matemáticas heredados de Gemma 4 26B-A4B-it (no se detallan capacidades específicas en la información disponible).
- Generación de código y soporte de tool calling/función: no confirmado explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información proporcionada.
- Soporte multilingüe limitado por la cabeza podada: con `LLAMA_VOCAB_FULL_HEAD=1` se recupera la cabeza completa; por defecto no puede escribir chino, japonés ni cirílico.
- Ejecución totalmente offline en dispositivo iOS mediante streaming de expertos desde SSD.
- Predictores de expertos reutilizables y publicados por separado para estudio o reentrenamiento.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo puede mantener conversaciones multi-turno sin conexión, con prefill de 270-303 tok/s y generación de 31-35 tok/s en un iPhone 18 Pro Max, adecuado para respuestas de longitud media en movilidad.
- Investigación sobre streaming de expertos MoE: los predictores publicados en `predictors/` permiten estudiar y reentrenar el mecanismo de prefetch sin parsear el GGUF, útil para grupos que investigan inferencia de MoE en memoria limitada.
- Prototipado de aplicaciones iOS con LLM local: sirve para validar latencia percibida (time-to-first-token de 0,65 s con prompt corto) antes de comprometerse con un modelo mayor o un servicio en la nube.
- Evaluación de cuantizaciones extremas (UD-IQ2_XXS): permite medir la degradación de calidad de un MoE de 26B a ~2 bits en tareas conversacionales reales sobre hardware móvil.
- Demostraciones de privacidad por diseño: al ejecutarse completamente offline, encaja en escenarios donde los datos no pueden salir del dispositivo (notas personales, borradores sensibles).
- Reproducción de resultados de velocidad: el SHA-256 y el tamaño exacto del archivo permiten replicar las mediciones del autor en hardware equivalente (iPhone 18 Pro Max, A20 Pro, 12 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los únicos datos de rendimiento son las mediciones de velocidad del autor en un iPhone 18 Pro Max (12 GB, A20 Pro), decodificación greedy, medidas sobre los tokens 10-149 de la respuesta:

| Prompt (tokens) | Prefill (tok/s) | Time to first token | Generacion (tok/s) |
|---|---|---|---|
| 74 | 114 | 0,65 s | 34,9 |
| 742 | 270 | 2,75 s | 32,5 |
| 2.272 | 303 | 7,49 s | 31,8 |

## Requisitos de hardware

- VRAM/RAM estimada: el archivo GGUF ocupa 10,24 GB; en el iPhone de referencia se mantienen ~1,4 GB de pesos residentes en GPU y una caché de ~3,7 GB de expertos (61 de 128 expertos por capa), con el resto leído desde SSD bajo demanda.
- GPU recomendadas: no aplica en el caso móvil; el autor no proporciona requisitos para escritorio o servidor.
- Compatibilidad con GPU de consumo: no confirmada; el motor Vortiax Flow no se ha publicado y llama.cpp estándar no soporta los tensores `vx.pred.*`.
- Opciones de despliegue: únicamente Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD). Para escritorio o servidor, el autor recomienda usar el GGUF original de Unsloth.
- Latencia y throughput: ver tabla de benchmarks; el prefill mejora por token con prompts más largos porque cada lote lee del SSD solo los expertos que toca.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 26B-A4B-it Vortiax Flow GGUF (este) | ~26B / ~4B | No disponible | Apache 2.0 (base Gemma 4) | GGUF en HF, requiere Vortiax Flow (no publicado) |
| google/gemma-4-26B-A4B-it | ~26B / ~4B | No disponible | Gemma 4 license | Checkpoint original en HF |
| unsloth/gemma-4-26B-A4B-it-GGUF | ~26B / ~4B | No disponible | Gemma 4 license | GGUF estándar, compatible con llama.cpp |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la diferencia principal es el formato y el motor de ejecución, no los pesos.

## Limitaciones y advertencias

- El motor Vortiax Flow no se ha publicado todavía; sin él, el GGUF no es utilizable y llama.cpp estándar no lo soporta.
- La cabeza de salida podada impide escribir chino, japonés, cirílico y otros alfabetos no latinos salvo que se active `LLAMA_VOCAB_FULL_HEAD=1`, con el coste de memoria y velocidad asociado.
- La cuantización UD-IQ2_XXS (~2 bits) implica pérdida de calidad respecto al modelo original; no se han publicado evaluaciones de calidad que la cuantifiquen.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización agresiva; no hay datos específicos en la información disponible.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- La licencia Apache 2.0 declarada convive con la licencia del modelo base Gemma 4 de Google, que puede imponer restricciones adicionales para uso comercial; conviene revisar `license_link`.
- El rendimiento medido corresponde a un dispositivo concreto (iPhone 18 Pro Max, A20 Pro, 12 GB) y a los ajustes por defecto del motor; no es extrapolable a otros modelos de teléfono.
- El autor no documenta el contexto máximo efectivo ni el comportamiento con prompts muy largos más allá de los 2.272 tokens medidos.

## Enlaces

- Hugging Face: https://huggingface.co/FJ-Martinez/gemma-4-26B-A4B-it-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantización de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
