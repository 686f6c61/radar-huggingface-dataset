# cultureyes-stack/Operator-4B

## Resumen

Operator-4B es un modelo de generación de texto publicado por cultureyes-stack bajo el identificador `cultureyes-stack/Operator-4B`. Se distribuye en formato transformers con pesos safetensors y una arquitectura propietaria etiquetada como `hajeri_operator`, con código personalizado (`custom_code`) y una variante interna denominada `hajerilm`. El modelo cuenta con 3.643.529.216 parámetros totales y está orientado a conversación multilingüe en árabe e inglés, según los tags declarados por el autor.

La relevancia de este modelo es limitada por su escasa tracción en el ecosistema: apenas 4 descargas y 0 likes en el momento de la consulta, sin documentación pública sobre arquitectura interna, datos de entrenamiento ni resultados de evaluación. El acceso está restringido (gated), de modo que es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos.

La licencia es CC BY-NC 4.0, lo que restringe el uso comercial. Para cualquier evaluación seria en producción sería necesario solicitar acceso, revisar el código personalizado incluido en el repositorio y validar empíricamente sus capacidades, dado que no hay benchmarks publicados ni una model card detallada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | hajeri_operator (transformer propietario, con custom_code y variante hajerilm) |
| Parámetros totales | 3.643.529.216 (aproximadamente 3,64 mil millones) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (ar) e inglés (en), según tags del autor |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es `hajeri_operator`, un diseño propietario que requiere `trust_remote_code` para cargarse con transformers. El tag `hajerilm` sugiere una variante o componente interno de modelado de lenguaje propio del autor, pero no hay información pública sobre si se trata de un transformer denso estándar, una variante con atención lineal, un híbrido o una arquitectura MoE. El tamaño del repositorio (18,4 GB) es consistente con pesos en precisión alta (probablemente bf16 o fp16) para 3,64 mil millones de parámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF, DPO o SFT, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, destilación, etc.). Tampoco se han publicado detalles sobre la tokenización o el vocabulario, más allá de la orientación declarada a árabe e inglés. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional en árabe e inglés, según los tags del autor.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere despliegue mediante Inference Endpoints de Hugging Face.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o visión: no disponibles en la información proporcionada.
- Modo thinking, audio o multimodalidad: no disponible.
- Capacidades multilingües más allá de árabe e inglés: no disponibles.

## Casos de uso

- Asistencia conversacional en árabe: el modelo declara soporte de árabe e inglés, por lo que podría emplearse en chatbots de atención al cliente para mercados de habla árabe, previa validación empírica de la calidad de sus respuestas.
- Traducción árabe-inglés en pipelines internos: dado el soporte declarado de ambos idiomas, podría integrarse en flujos de traducción asistida, aunque sin benchmarks públicos no es posible garantizar su calidad frente a modelos especializados.
- Prototipado de investigación sobre arquitecturas propietarias: el tag `custom_code` y la arquitectura `hajeri_operator` lo convierten en un objeto de estudio para investigadores interesados en diseños alternativos de transformers.
- Evaluación comparativa de modelos pequeños (aproximadamente 4B) en tareas conversacionales: útil como baseline adicional en estudios de escalado, siempre que se obtenga acceso al modelo.
- Experimentación académica no comercial: la licencia CC BY-NC 4.0 permite su uso en investigación y docencia, lo que encaja con laboratorios que no persigan explotación comercial.
- Despliegue en entornos con restricciones de tamaño: con 3,64 mil millones de parámetros, el modelo es manejable en GPUs de gama alta de consumo si se cuantiza, lo que facilita pruebas locales en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,3 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa de 9-12 GB en función de la longitud de contexto, que se desconoce).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2,5 GB (estimaciones teóricas, no verificadas con este modelo concreto).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en precisión completa; RTX 4080/4070 Ti (16 GB) o superiores para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, 3090, 4080 y modelos con 12-16 GB o más si se cuantiza, aunque falta confirmación por parte del autor.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado); vLLM, llama.cpp, Ollama o TGI no están confirmados como compatibles, ya que dependen de que la arquitectura `hajeri_operator` esté soportada por dichos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Operator-4B | 3,64 B | no disponible | árabe, inglés | CC BY-NC 4.0 | Gated |
| Qwen2.5-3B | 3,09 B | 32.768 tokens (128K en variantes ampliadas) | multilingüe (incluye árabe) | Apache 2.0 | Abierta |
| Llama 3.2 3B | 3,21 B | 128.000 tokens | multilingüe (8 idiomas oficiales, árabe no incluido oficialmente) | Llama 3.2 Community License | Abierta con aceptación |
| Gemma 2 2B | 2,61 B | 8.192 tokens | multilingüe | Gemma Terms of Use | Abierta con aceptación |

Los datos de los modelos comparativos corresponden a sus especificaciones públicas conocidas; los de Operator-4B se limitan a lo declarado en la información disponible. No hay benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial; cualquier despliegue en producción con fines lucrativos requeriría una licencia adicional del autor.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que añade fricción a la evaluación y automatización.
- Ausencia de benchmarks y model card detallada: no es posible estimar su calidad real frente a alternativas consolidadas.
- Arquitectura propietaria con `custom_code`: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en entornos sensibles.
- Riesgo de alucinación: no cuantificado; como en cualquier modelo generativo, debe asumirse y mitigarse con verificación externa.
- Sesgos conocidos: no documentados; al no haber información sobre el dataset de entrenamiento, no se pueden evaluar sesgos lingüísticos, culturales o de género.
- Idiomas: solo se declaran árabe e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto desconocida: limita la planificación de casos de uso con documentos largos.
- Tracción mínima (4 descargas, 0 likes): no hay comunidad ni informes independientes que validen su comportamiento.
- Compatibilidad de despliegue incierta con motores de inferencia optimizados (vLLM, TGI, llama.cpp), lo que puede obligar a usar transformers puro y reducir el throughput.

## Enlaces

- Hugging Face: https://huggingface.co/cultureyes-stack/Operator-4B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
