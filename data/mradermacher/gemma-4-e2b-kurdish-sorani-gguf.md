# mradermacher/Gemma-4-E2B-Kurdish-Sorani-GGUF

## Resumen

Gemma-4-E2B-Kurdish-Sorani-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani, publicada por mradermacher. Se trata de un ajuste fino del modelo base Gemma 4 E2B orientado al kurdo sorani (central kurdo, código ISO `ckb`), con el inglés como idioma secundario. El trabajo de cuantización corre a cargo de mradermacher, mientras que el modelo original y su entrenamiento corresponden a SoftMaxRD.

El modelo resuelve un problema concreto: disponer de un modelo de tamaño reducido (aproximadamente 475 millones de parámetros en el checkpoint de safetensors) capaz de operar en kurdo sorani, un idioma de bajos recursos con escasa representación en los modelos multilingües generalistas. El proceso de ajuste combina continued pre-training (CPT), supervised fine-tuning (SFT) y direct preference optimization (DPO), según las etiquetas de la model card, sobre el dataset SoftMaxRD/kurdish-sorani-tier-c.

La relevancia actual reside en su empaquetado GGUF con cuantizaciones que van desde Q2_K hasta Q8_0, además de un complemento multimodal (mmproj) en Q8_0 y f16, lo que permite desplegarlo en hardware de consumo y en entornos con llama.cpp u Ollama. La licencia Apache 2.0 facilita su uso comercial, y su tamaño compacto lo hace viable para aplicaciones de traducción, asistentes locales y procesamiento de texto en kurdo sorani sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B); detalles internos no disponibles |
| Parametros totales | 475.729.088 (checkpoint de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | ckb (kurdo sorani), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4, en su variante E2B, con aproximadamente 475 millones de parámetros. No se dispone de información detallada sobre el número de capas, la dimensión de las cabezas de atención ni la ventana de contexto nativa, ya que la model card del repositorio cuantizado no los especifica. La arquitectura es de tipo transformer, y las etiquetas indican que se trata de un modelo multimodal, dado que el repositorio incluye ficheros `mmproj` como complemento para visión.

El entrenamiento del modelo original combina tres fases según las etiquetas: continued pre-training (CPT) para adaptar el modelo al kurdo sorani, supervised fine-tuning (SFT) sobre el dataset SoftMaxRD/kurdish-sorani-tier-c y direct preference optimization (DPO) para alinear las respuestas. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros empleados. La cuantización realizada por mradermacher es estática, sin versiones ponderadas ni imatrix en el momento de la publicación, según se indica en la propia model card.

## Capacidades

- Generación de texto en kurdo sorani (ckb) e inglés, con especial atención al primero como idioma objetivo del ajuste.
- Comprensión y generación multimodal: el repositorio incluye ficheros `mmproj` (Q8_0 y f16) que habilitan entrada de imágenes junto con texto.
- Razonamiento y respuesta conversacional multi-turno, derivados del ajuste con SFT y DPO.
- Traducción entre inglés y kurdo sorani, aprovechando el entrenamiento bilingüe.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta un modo de razonamiento extendido (thinking mode) más allá de las etiquetas estándar de la familia.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explícita en la documentación.

## Casos de uso

- Traducción inglés-kurdo sorani en producción: el modelo puede integrarse en pipelines de traducción automática para pares de idiomas con pocos recursos, aprovechando su ajuste específico sobre el dataset kurdish-sorani-tier-c y su licencia Apache 2.0 para uso comercial.
- Asistente conversacional local en kurdo sorani: al caber en cuantizaciones Q4_K_M o Q5_K_M de pocos cientos de megabytes, puede desplegarse en un portátil con llama.cpp u Ollama para atención al usuario en este idioma sin conexión a internet.
- Procesamiento de documentos administrativos o periodísticos en kurdo sorani: resumen, extracción de entidades y reescritura de textos en ckb, con el inglés como idioma puente para consultas.
- Educación y aprendizaje de idiomas: generación de ejercicios, corrección de texto y explicaciones bilingües para estudiantes de kurdo sorani, ejecutándose en hardware de consumo.
- Moderación y clasificación de contenido en ckb: el modelo puede adaptarse mediante prompting para etiquetar o filtrar texto en kurdo sorani en foros y redes sociales.
- Investigación en lingüística computacional de bajos recursos: servir como línea base reproducible (GGUF, cuantizaciones múltiples) para experimentos con kurdo sorani y comparación de técnicas de cuantización.
- Prototipado multimodal: con el complemento `mmproj`, se pueden construir demos de descripción de imágenes en kurdo sorani o inglés para validar flujos visión-lenguaje en un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, el peso ronda los 300-350 MB, por lo que la VRAM necesaria es inferior a 1 GB incluyendo overhead de contexto; en Q8_0 se aproxima a 500-600 MB; en f16, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen un margen amplio. En entornos de servidor, A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para lotes grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta `ollama` presente), y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con transformers. No se documenta soporte de vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera una latencia muy baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E2B-Kurdish-Sorani (este) | ~475 M | no disponible | ckb, en | apache-2.0 | GGUF, safetensors |
| Gemma 4 E2B base | ~475 M (variante E2B) | no disponible | multilingue (no detallado) | Gemma terms (no confirmado) | safetensors |
| Otros ajustes de kurdo sorani de tamano similar | no disponible | no disponible | ckb, en | variable | variable |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría; los datos de benchmarks y de modelos comparables no están publicados en la documentación consultada.

## Limitaciones y advertencias

- El modelo es un ajuste fino de un modelo pequeño (~475 M de parámetros), por lo que su capacidad de razonamiento complejo, matemáticas y código es limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación inherente a los modelos de lenguaje; en un idioma de bajos recursos como el kurdo sorani, la probabilidad de generar contenido inexacto o mezclado con inglés aumenta.
- Cobertura lingüística restringida a ckb y en; no se garantiza un comportamiento correcto en otros dialectos kurdos (kurmanji, zazaki) ni en otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con ventanas largas; conviene validarla empíricamente antes de producción.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en un modelo ya pequeño; se recomienda Q4_K_M o superior para uso real.
- No hay cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicación, según la model card.
- Aunque la licencia es Apache 2.0, el modelo base Gemma puede estar sujeto a los términos de licencia de Google; conviene verificar la cadena de licencias antes de un uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-E2B-Kurdish-Sorani-GGUF
- Modelo base: https://huggingface.co/SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani
- Dataset de entrenamiento: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c
- Página de descargas del cuantizador: https://hf.tst.eu/model#Gemma-4-E2B-Kurdish-Sorani-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del cuantizador: https://github.com/mradermacher
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
