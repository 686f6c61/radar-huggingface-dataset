# mradermacher/NeuralsirkrishnaShadow_Experiment28Inex12-GGUF

## Resumen
NeuralsirkrishnaShadow_Experiment28Inex12 es un modelo de lenguaje de 7.241.732.096 parámetros (aproximadamente 7,24 mil millones) derivado de un merge del modelo base del mismo nombre publicado por MaziyarPanahi. La versión analizada aquí es una colección de cuantizaciones GGUF producidas por mradermacher, diseñada para facilitar la ejecución local del modelo en hardware con recursos limitados.

El modelo está etiquetado como orientado a inglés (código de idioma `en`), con licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. La versión GGUF incluye doce cuantizaciones distintas, desde Q2_K (2,8 GB) hasta f16 (14,6 GB), lo que permite adaptar el requisito de memoria al hardware disponible.

Su relevancia práctica radica en que ofrece una alternativa ejecutable localmente mediante llama.cpp, Ollama o interfaces compatibles con GGUF, sin necesidad de infraestructura de GPU de gran escala. No obstante, la información pública disponible es mínima: no se documentan detalles de arquitectura, datos de entrenamiento, benchmarks ni casos de uso específicos, lo que limita una evaluación rigurosa y obliga a tratar el modelo con precaución en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `merge` y `transformers`; probablemente transformer decoder-only, sin confirmación) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base usa Safetensors |

## Arquitectura y entrenamiento
La información disponible no documenta la arquitectura interna del modelo. Los metadatos de Hugging Face indican la etiqueta `merge`, lo que sugiere que el modelo base se obtuvo mediante técnicas de model merging (combinación de pesos de modelos previamente entrenados), una práctica habitual para consolidar capacidades de distintos fine-tunes sin entrenamiento adicional completo. La librería asociada es `transformers`, y el pipeline no está especificado, aunque se infiere generación de texto (`text-generation-inference` aparece entre las etiquetas).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas destacables (atención lineal, decodificación especulativa, MoE, SSM, etc.). La única información concreta del proceso de producción es la conversión a GGUF realizada por mradermacher mediante cuantización estática (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), sin cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicación.

## Capacidades
- Generación de texto en inglés, con el comportamiento esperado de un modelo causual de 7,24 mil millones de parámetros.
- Capacidades concretas de razonamiento, código, matemáticas o visión: no disponibles (no documentadas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (modo de pensamiento, visión, audio, etiquetas think): no disponibles.

## Casos de uso
- Ejecución local en equipos de desarrollo: el modelo puede cargarse en formato GGUF con cuantizaciones Q4_K_S o Q4_K_M (alrededor de 4,2–4,5 GB), lo que permite pruebas en portátiles con GPU de consumo y sin conexión a servicios en la nube.
- Prototipado de aplicaciones de generación de texto en inglés: uso como modelo de referencia para validar pipelines de inferencia (llama.cpp, Ollama) antes de migrar a modelos mejor documentados y con benchmarks publicados.
- Experimentación académica sobre model merging: al tratarse de un merge cuantizado, sirve para estudiar el efecto de la cuantización GGUF sobre un modelo combinado, comparando las salidas entre Q4_K_M, Q8_0 y f16.
- Despliegue en entornos con recursos muy limitados: la versión Q2_K (2,8 GB) permite ejecutar el modelo en dispositivos con poca memoria, aunque con la pérdida de calidad asociada a las cuantizaciones de 2 bits.
- Chatbots de propósito general en inglés para uso interno: si las pruebas cualitativas del equipo confirman un comportamiento aceptable, puede emplearse como asistente conversacional básico en entornos controlados y sin requisitos regulatorios estrictos.
- Evaluación comparativa de infraestructura de inferencia: al ofrecer doce cuantizaciones distintas, es útil como banco de pruebas para medir latencia, throughput y consumo de VRAM entre formatos (Q3_K_S frente a Q8_0 frente a f16) en hardware concreto.
- Base para fine-tuning ligero en inglés: el modelo base en Safetensors (Apache 2.0) puede servir como punto de partida para adaptaciones con LoRA o QLoRA, siempre que se valide su calidad previamente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K, ARC, HellaSwag ni de ninguna otra evaluación estándar, ni en la model card del modelo base ni en la del repositorio de cuantizaciones. Tampoco se documentan comparaciones con modelos de tamaño similar.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 2,8 GB (Q2_K) y 14,6 GB (f16), según la cuantización elegida. Añadir aproximadamente 1–2 GB adicionales para la caché KV y overhead de ejecución.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM puede ejecutar Q4_K_M (4,5 GB + caché). Para f16 se recomienda una GPU de 24 GB (RTX 4090, A10, L4) o superior.
- Cabe en GPU de consumo: sí. RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y RTX 4090 24 GB pueden ejecutar cuantizaciones Q4_K_M, Q5_K_M, Q6_K e incluso Q8_0 con margen. En GPUs de 8 GB caben Q2_K a Q4_K_S. En GPUs de 4 GB solo Q2_K con ajustes.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama-cpp-python, LM Studio y servidores compatibles con GGUF. Para el modelo base en Safetensors: transformers y text-generation-inference (TGI), aunque la model card no confirma compatibilidad probada con TGI.
- Latencia y throughput estimados: no disponibles (no hay datos publicados para este modelo concreto). Como referencia orientativa de un transformer denso de 7 mil millones de parámetros en Q4_K_M: decenas de tokens por segundo en RTX 4090 y un dígito bajo de tokens por segundo en CPU de escritorio, pero estos valores son estimaciones de categoría, no medidas del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NeuralsirkrishnaShadow_Experiment28Inex12 (este) | 7,24 mil millones | no disponible | Apache 2.0 | GGUF (12 cuants) + Safetensors del base | Sin benchmarks publicados |
| Mistral 7B | 7,24 mil millones | 8.192 (v0.1) a 32.768 (v0.2) | Apache 2.0 | GGUF, Safetensors, AWQ, GPTQ | Benchmarks públicos abundantes |
| Llama 2 7B | 6,74 mil millones | 4.096 | Llama 2 Community | GGUF, Safetensors | Benchmarks públicos; licencia con cláusulas |
| Qwen2 7B | 7,62 mil millones | 32.768 | Apache 2.0 | GGUF, Safetensors, AWQ | Benchmarks públicos; multilingüe |

La comparación con estas alternativas es cualitativa: no hay benchmarks del modelo analizado que permitan contrastar rendimiento numérico. La principal desventaja frente a Mistral 7B o Qwen2 7B es la ausencia total de documentación sobre entrenamiento, contexto y calidad, además de estar restringido al inglés. La ventaja compartida con Mistral y Qwen2 es la licencia Apache 2.0.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados. Al no existir información sobre el dataset de entrenamiento ni evaluaciones de sesgo, se recomienda auditoría previa antes de cualquier uso sensible.
- Riesgo de alucinación: no evaluado. Al tratarse de un merge sin documentación de entrenamiento, el riesgo es potencialmente elevado y difícil de caracterizar.
- Limitaciones de contexto o idioma: el modelo declara soporte únicamente de inglés. La longitud de contexto es desconocida; asumir ventanas cortas (4.096–8.192 tokens) como hipótesis conservadora hasta confirmación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No obstante, el modelo base es un merge de origen no documentado, por lo que conviene verificar que los componentes combinados no arrastren licencias adicionales (el metadato `merge` no detalla los modelos fuente).
- Cuantizaciones de baja precisión: Q2_K y Q3_K_S degradan notablemente la calidad. Mradermacher recomienda Q4_K_S, Q4_K_M y Q8_0 para un equilibrio calidad/velocidad; f16 es "overkill" según el propio autor.
- Ausencia de cuantizaciones ponderadas o imatrix: no están disponibles en el momento de publicación, lo que implica que las cuantizaciones IQ no aprovechan métodos avanzados de preservación de calidad.
- Documentación mínima: la model card del repo GGUF es la plantilla estándar de mradermacher y no incluye información sobre capacitación, evaluación ni uso recomendado. No hay información sobre prompt template ni formato de instrucciones (chat template), lo que complica su uso en aplicaciones de chat.
- Popularidad y mantenimiento: 241 descargas y 0 "likes" en el momento de la consulta, lo que sugiere un modelo poco validado por la comunidad. No se recomienda su uso en producción sin una fase previa de evaluación cualitativa interna.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/NeuralsirkrishnaShadow_Experiment28Inex12-GGUF
- Modelo base en Hugging Face: https://huggingface.co/MaziyarPanahi/NeuralsirkrishnaShadow_Experiment28Inex12
- Página de resumen de descargas del repositorio: https://hf.tst.eu/model#NeuralsirkrishnaShadow_Experiment28Inex12-GGUF
- README de referencia sobre el uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Repositorio de solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Comparativa de calidad entre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Web de nethype GmbH (agradecimiento del cuantizador): https://www.nethype.de/
- Perfil de nicoboss (acceso a hardware para cuantizaciones imatrix): https://huggingface.co/nicoboss
