# mradermacher/medgemma-2-E4B-it-i1-GGUF

## Resumen

medgemma-2-E4B-it-i1-GGUF es una cuantización en formato GGUF del modelo google/medgemma-2-E4B-it, publicada por el usuario mradermacher. Se trata de una conversión de pesos realizada con la herramienta de cuantización de llama.cpp, empleando el método de imatrix (importance matrix) para preservar la calidad de las capas más sensibles durante la compresión. El modelo base es un modelo médico de Google, presumiblemente perteneciente a la familia Gemma, especializado en tareas de salud y conversación clínica.

El repositorio contiene un conjunto amplio de cuantizaciones (desde IQ1_S hasta Q6_K, pasando por Q4_K_M, Q5_K_M y variantes intermedias), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores profesionales. El tamaño total del repositorio es de 97,1 GB, lo que refleja la suma de todos los archivos de cuantización publicados, no el peso de una sola variante.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar localmente un modelo médico de aproximadamente 7.500 millones de parámetros totales, con licencia y condiciones de uso que deben verificarse en el modelo original, ya que la model card de esta conversión no las especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma, según el identificador del modelo base); detalles no disponibles |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se confirma que sea MoE; el sufijo E4B sugiere una variante eficiente, pero no hay datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base google/medgemma-2-E4B-it más allá de su pertenencia a la familia Gemma. El identificador "E4B" y el recuento de parámetros (unos 7.500 millones totales) sugieren una variante optimizada para eficiencia, pero no se confirma si emplea mezcla de expertos, atención lineal u otra técnica de compresión arquitectónica. Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset médico, ni si se aplicaron fases de RLHF o DPO.

Lo que sí documenta esta model card es el proceso de cuantización: se han generado pesos GGUF mediante la herramienta de llama.cpp con cuantización ponderada por imatrix, una técnica que calcula una matriz de importancia a partir de datos de calibración para asignar más bits a los tensores que más afectan a la perplejidad. El resultado es una familia de cuantizaciones que van desde IQ1_S (muy agresiva, ~1 bit por peso en promedio) hasta Q6_K (alta fidelidad), pasando por las recomendadas Q4_K_M y Q5_K_M.

## Capacidades

- Generación de texto conversacional orientada al dominio médico, según el nombre del modelo base.
- Razonamiento clínico y respuesta a preguntas de salud (presumiblemente; no verificado en la información disponible).
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Capacidades multilingües: no disponibles.
- Tool calling, agentes, visión o audio: no disponibles.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Asistente de triaje conversacional: el modelo puede mantener diálogos multi-turno con pacientes para recoger síntomas y orientar hacia el nivel de atención adecuado, siempre con supervisión clínica y sin sustituir el juicio médico.
- Soporte a la documentación clínica: generación de borradores de notas de consulta o resúmenes de historiales a partir de texto introducido por el profesional, aprovechando su especialización médica.
- Educación sanitaria: respuesta a preguntas frecuentes de pacientes sobre patologías comunes, medicación o hábitos saludables, con cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y coste.
- Despliegue en entornos con recursos limitados: las variantes IQ2/IQ3 permiten ejecutar el modelo en GPUs de consumo o incluso en CPU, útil para prototipos y pruebas de concepto en consultas o laboratorios pequeños.
- Investigación en NLP clínico: evaluación de modelos médicos abiertos en tareas de extracción de entidades, clasificación de textos clínicos o generación de informes, usando la cuantización Q6_K para minimizar la degradación.
- Integración en pipelines de datos sanitarios: el formato GGUF y la compatibilidad con endpoints permiten servir el modelo con llama.cpp u Ollama dentro de infraestructuras locales que no pueden enviar datos a la nube por requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según el tamaño de cada cuantización de un modelo de ~7,5 mil millones de parámetros):
  - IQ1_S / IQ2_XXS: en torno a 2-3 GB.
  - Q3_K_M / IQ3_M: en torno a 3,5-4,5 GB.
  - Q4_K_M: en torno a 4,5-5,5 GB.
  - Q5_K_M: en torno a 5,5-6,5 GB.
  - Q6_K: en torno a 6,5-7,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para las variantes Q4-Q6; A100 o H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, prácticamente todas las cuantizaciones desde IQ2 hasta Q6 en GPUs con 8 GB o más; las variantes IQ1/IQ2 pueden caber en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible), vLLM con soporte GGUF (limitado) y TGI no aplica directamente a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-E4B-it (base) | ~7,5 B | no disponible | no disponible | safetensors | Hugging Face (google) |
| medgemma-2-E4B-it-i1-GGUF (esta ficha) | ~7,5 B | no disponible | no disponible | GGUF (24 cuantizaciones) | Hugging Face (mradermacher) |
| Alternativas médicas abiertas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (por ejemplo, otros modelos médicos de 7-8 mil millones de parámetros) sin inventar datos.

## Limitaciones y advertencias

- La model card de esta conversión no especifica la licencia; es imprescindible consultar la licencia del modelo base google/medgemma-2-E4B-it antes de cualquier uso comercial.
- No se documentan los idiomas soportados; el comportamiento en castellano no está verificado.
- No se confirma la arquitectura exacta ni si el modelo emplea mezcla de expertos; el sufijo E4B puede inducir a error.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ2_XXS, Q2_K) degradan notablemente la calidad y no son recomendables para uso clínico real.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en dominio médico; cualquier salida debe ser validada por profesionales sanitarios.
- Sesgos potenciales derivados de los datos de entrenamiento del modelo base, no documentados en esta ficha.
- El repositorio ocupa 97,1 GB en total; descargar solo la cuantización necesaria para evitar consumo innecesario de almacenamiento.
- No hay resultados de benchmarks publicados para esta conversión, por lo que no se puede garantizar la fidelidad respecto al modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/medgemma-2-E4B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
