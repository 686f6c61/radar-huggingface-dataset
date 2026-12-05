# CMBTech/CMB-Qwen3-Hybrid-Mamba2-8B

## Resumen

CMB-Qwen3-Hybrid-Mamba2-8B es un modelo de lenguaje causal desarrollado por CMBTech que parte de Qwen/Qwen3-8B y lo convierte en una arquitectura híbrida mediante una técnica propia denominada Hybrid-Recast. En lugar de entrenar desde cero, el modelo transfiere los pesos del transformer original y los redistribuye en 36 capas de decodificación: 19 capas conservan atención con grouped-query attention (GQA) y 17 capas se sustituyen por bloques Mamba2 (modelo de espacio de estados). El resultado es un modelo de aproximadamente 8 000 millones de parámetros (el safetensors reporta 897 376 tensores) con un pipeline de entrenamiento en cuatro fases.

La propuesta es relevante por su enfoque de coste: el autor afirma haber utilizado unos 15 000 millones de tokens en todo el proceso, aproximadamente el 0,04 % de la escala de datos de preentrenamiento reportada oficialmente para Qwen3. Esto convierte al modelo en una prueba de concepto de cómo reciclar un transformer preentrenado en una arquitectura híbrida sin un presupuesto de cómputo masivo. Según la model card, conserva el 97,5 % de la puntuación de Qwen3-8B en GSM8K y el 97,7 % en MMLU-Redux, y reduce el uso de caché por petición entre un 35,0 % y un 45,7 % a longitudes de secuencia de 1 024 y 8 192 tokens respectivamente, gracias a los estados fijos de Mamba2.

El modelo está publicado con licencia Apache 2.0, soporta chino e inglés según sus etiquetas de idioma y se distribuye en formato safetensors con código de modelado personalizado (`modeling_qwen3_mamba2.py`), lo que exige confiar en el código remoto o revisarlo antes de cargarlo con `transformers`. Su adopción es todavía muy limitada (195 descargas y 1 like en el momento de la consulta), por lo que debe tratarse como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + Mamba2 (19 capas GQA, 17 capas Mamba2, 36 capas totales) |
| Parametros totales | Aproximadamente 8 000 millones (897 376 tensores en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-8B, sin confirmar) |
| Tipos de cuantizacion | No disponible (solo se mencionan pesos BF16 en las estimaciones de caché) |
| Idiomas soportados | Chino (zh) e inglés (en) según las etiquetas de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con código de modelado personalizado (`custom_code`) |

## Arquitectura y entrenamiento

La arquitectura sustituye parte de las capas de atención del transformer original por bloques Mamba2, un modelo de espacio de estados con estados recurrentes de tamaño fijo. De las 36 capas de decodificación, 19 mantienen atención con GQA y 17 pasan a ser Mamba2. Esta combinación busca reducir el coste de memoria de la caché KV en inferencia: los estados de Mamba2 no crecen con la longitud de la secuencia, y por eso la model card estima una reducción del 35,0 % en caché por petición a 1 024 tokens y del 45,7 % a 8 192 tokens frente a Qwen3-8B, en ambos casos con pesos y caché en BF16.

El entrenamiento se articula en cuatro etapas: preentrenamiento continuo (CPT), destilación de conocimiento offline (GKD), ajuste fino supervisado multi-ronda (SFT) y destilación on-policy (OPD). El autor declara un total de unos 15 000 millones de tokens, muy por debajo de la escala de preentrenamiento de Qwen3. No se detalla en la información disponible la composición del dataset, la presencia de RLHF/DPO, ni innovaciones adicionales como decodificación especulativa. El repositorio incluye `configuration_qwen3_mamba2.py` y `modeling_qwen3_mamba2.py`, lo que implica que la arquitectura no es nativa en `transformers` y requiere `trust_remote_code=True` o una integración manual.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` y las etiquetas incluyen `conversational` y `causal-lm`.
- Razonamiento y matemáticas: la model card reporta 93,48 en GSM8K, lo que indica competencia en problemas aritméticos de varios pasos.
- Conocimiento general: 90,70 en MMLU-Redux, cerca del rendimiento del Qwen3-8B original.
- Multilingüismo limitado: chino e inglés según las etiquetas; no se declaran otros idiomas.
- Eficiencia de contexto largo: la arquitectura híbrida reduce la memoria de caché a medida que crece la secuencia, lo que favorece conversaciones y documentos largos.
- Tool calling / function calling: no confirmado en la información disponible.
- Modo thinking o etiquetas think: no confirmado en la información disponible.
- Visión o audio: no soportado; es un modelo exclusivamente de texto.
- Capacidades de agente multi-paso: no documentadas explícitamente.

## Casos de uso

- Investigación en arquitecturas híbridas: sirve como banco de pruebas para estudiar cómo se comporta la mezcla GQA + Mamba2 al reciclar pesos de un transformer preentrenado, comparando curvas de pérdida y calidad frente a Qwen3-8B.
- Despliegue con memoria de caché reducida: en servicios con muchas peticiones concurrentes y secuencias de 1 024 a 8 192 tokens, la reducción de caché del 35-45 % permite alojar más sesiones simultáneas por GPU que el modelo base.
- Procesamiento de documentos largos en chino e inglés: la ventana de contexto heredada y los estados fijos de Mamba2 facilitan resumir o extraer información de informes extensos sin que la caché crezca de forma lineal.
- Asistente conversacional de dominio acotado: con 93,48 en GSM8K y 90,70 en MMLU-Redux, es adecuado para atención al cliente técnica que requiera cálculos sencillos y conocimiento general, siempre con validación humana.
- Generación de código asistida: aunque no se reportan resultados en HumanEval, la base Qwen3-8B tiene capacidad de código; puede integrarse en editores o pipelines de revisión, con pruebas automatizadas que mitiguen errores.
- Evaluación comparativa de eficiencia: útil en equipos de infraestructura para medir throughput y latencia reales de una arquitectura híbrida frente a un transformer denso del mismo tamaño antes de comprometerse con un rediseño.
- Educación e investigación académica: al ser Apache 2.0 y de tamaño 8B, puede ejecutarse en laboratorios con una sola GPU de 80 GB para experimentos de destilación y ajuste fino.

## Benchmarks y rendimiento

| Benchmark | CMB-Qwen3-Hybrid-Mamba2-8B | Qwen3-8B (referencia según model card) | Porcentaje retenido |
|---|---|---|---|
| GSM8K | 93,48 | No disponible el valor exacto | 97,5 % |
| MMLU-Redux | 90,70 | No disponible el valor exacto | 97,7 % |

No se han publicado en la información disponible resultados de otros benchmarks como HumanEval, MBPP, MATH, BBH o evaluaciones multilingües. Tampoco se aportan cifras de latencia o throughput medidas, solo estimaciones de tamaño de caché.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 16-17 GB solo para pesos (el repositorio ocupa 17,0 GB), más caché y activaciones; una GPU de 24 GB es el mínimo práctico.
- VRAM en cuantización de 8 bits: alrededor de 9-10 GB de pesos, viable en GPUs de 16 GB; en 4 bits, unos 5-6 GB, viable en GPUs de 8-12 GB. Estas cifras son estimaciones por tamaño, no publicadas por el autor.
- GPUs recomendadas: A100 40/80 GB o H100 para producción con concurrencia alta; RTX 4090 (24 GB) para BF16 en una sola tarjeta; RTX 3090, RTX 4080 o L4 para cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 y en RTX 3090/4080 con cuantización, siempre que exista soporte para el código personalizado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; la etiqueta `text-generation-inference` sugiere compatibilidad con TGI, pero no está confirmada para la arquitectura híbrida. vLLM, llama.cpp y Ollama no están confirmados y probablemente requieran portar el código de modelado, ya que Mamba2 híbrido no es una arquitectura estándar en esos motores.
- Latencia y throughput: no disponibles; la model card solo cuantifica la reducción de caché (35,0 % a 1 024 tokens y 45,7 % a 8 192 tokens), no el tiempo por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CMB-Qwen3-Hybrid-Mamba2-8B | ~8B | No disponible | Apache 2.0 | Híbrido GQA + Mamba2, 15B tokens de entrenamiento, 93,48 GSM8K |
| Qwen/Qwen3-8B | ~8B | No disponible en esta ficha | Apache 2.0 | Modelo base; referencia de calidad (97,5-97,7 % retenido) y de caché |
| Zamba2 (Zyphra) | 1,2B / 7B según variante | No disponible | Apache 2.0 | Híbrido Mamba2 + atención compartida; alternativa conceptual de arquitectura híbrida |
| Jamba (AI21) | ~52B totales, ~12B activos | 256K | Apache 2.0 | Híbrido transformer + Mamba, mucho mayor; no comparable en tamaño pero sí en enfoque |

La comparación directa más justa es con Qwen3-8B, del que deriva: misma licencia, mismo tamaño y calidad casi idéntica en GSM8K y MMLU-Redux, con la ventaja de menor caché. Frente a otros híbridos como Zamba2 o Jamba, la diferencia principal es el método de conversión de bajo coste y el tamaño (8B), aunque no hay benchmarks cruzados publicados que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Madurez: solo 195 descargas y 1 like; no hay evidencia de uso en producción ni de validación independiente de los resultados reportados.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `modeling_qwen3_mamba2.py` antes de desplegarlo.
- Compatibilidad de ecosistema: al no ser una arquitectura estándar, es probable que vLLM, llama.cpp, Ollama y otros motores no lo soporten sin trabajo de portabilidad; la etiqueta `text-generation-inference` no garantiza funcionamiento.
- Idiomas: solo chino e inglés declarados; el rendimiento en castellano no está evaluado y probablemente sea inferior al de Qwen3-8B en ese idioma.
- Sesgos y alucinación: hereda los sesgos y la tendencia a la alucinación de Qwen3-8B, y el proceso de destilación y SFT con solo 15B tokens puede ampliar desviaciones no documentadas.
- Contexto: la longitud de contexto efectiva no se especifica; no debe asumirse la de Qwen3-8B sin verificación empírica.
- Benchmarks incompletos: no hay HumanEval, MATH, BBH ni evaluaciones de seguridad; los dos únicos resultados publicados son del propio autor.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar los términos de Qwen3 por si hubiera condiciones específicas de atribución.
- Producción: sin datos de latencia, throughput ni estabilidad, no se recomienda sustituir un modelo probado por este sin una evaluación propia en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMBTech/CMB-Qwen3-Hybrid-Mamba2-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de Qwen3 (GitHub): https://github.com/QwenLM/Qwen3
- Documentación de Mamba2 (paper): https://arxiv.org/abs/2405.21060
- Documentación de transformers sobre modelos híbridos y `trust_remote_code`: https://huggingface.co/docs/transformers/main/en/models
- No se han encontrado en la información proporcionada papers, blogs o demos adicionales específicos de CMBTech o de Hybrid-Recast.
