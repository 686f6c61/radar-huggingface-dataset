# mradermacher/Darab-2B-GGUF

## Resumen

Darab-2B-GGUF es la versión cuantizada en formato GGUF del modelo Darab-2B, desarrollado originalmente por el usuario mzakersh y empaquetado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 2.610 millones de parámetros, afinado a partir de una base Gemma y especializado en preguntas y respuestas financieras y razonamiento numérico, con especial atención al persa (farsi) y al inglés. El repositorio pone a disposición una batería de cuantizaciones estáticas que van desde Q2_K hasta f16, lo que permite ejecutar el modelo en hardware de consumo.

El modelo resuelve el problema de disponer de un asistente conversacional ligero y desplegable localmente para dominios financieros en persa, un nicho poco cubierto por los modelos generalistas. Su tamaño compacto (unos 2,6 mil millones de parámetros) lo hace adecuado para entornos con recursos limitados, y la disponibilidad de cuantizaciones de 1,3 a 5,3 GB facilita su integración en aplicaciones de escritorio, servidores modestos o incluso dispositivos con GPU de gama media.

La relevancia actual del repositorio radica en que ofrece una vía práctica para probar el modelo base sin necesidad de infraestructura de alto rendimiento, manteniendo la licencia Gemma del modelo original. No obstante, la información pública sobre el entrenamiento, los datos exactos y los resultados de evaluación es escasa, lo que limita la evaluación rigurosa de su calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Gemma, según la licencia y la etiqueta del modelo base) |
| Parámetros totales | 2.614.341.888 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Darab-2B se presenta como un ajuste fino completo (full fine-tuning) del modelo Gemma, según las etiquetas de la model card (unsloth, full-finetuning). La arquitectura subyacente es, por tanto, la de un transformer decoder-only de la familia Gemma, con aproximadamente 2.610 millones de parámetros. El ajuste se realizó sobre el dataset mzakersh/Persian-TAT-QA, orientado a preguntas y respuestas financieras y razonamiento numérico en persa.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. La model card del repositorio cuantizado no incluye estos datos, y la del modelo base no se ha proporcionado en la información disponible. La innovación principal del repositorio es la propia cuantización estática en múltiples niveles, generada con herramientas de la familia GGUF, que permite adaptar el modelo a distintos presupuestos de memoria.

## Capacidades

- Generación de texto conversacional en persa e inglés.
- Respuesta a preguntas financieras (financial-qa) y razonamiento numérico.
- Capacidad de mantener diálogos multi-turno (etiqueta conversational).
- Especialización en el dominio financiero en persa, según las etiquetas del modelo.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad de visión, audio ni modo de pensamiento explícito.
- Capacidades multilingües limitadas a persa e inglés según la model card.

## Casos de uso

- Asistente financiero en persa para atención al cliente: el modelo puede responder consultas sobre productos financieros, cálculos de intereses o interpretación de términos bancarios, aprovechando su ajuste específico en financial-qa y su soporte nativo del persa.
- Resolución de problemas numéricos en entornos educativos: dado su entrenamiento en razonamiento numérico, puede emplearse para explicar cálculos financieros básicos o resolver ejercicios de matemáticas aplicadas a finanzas en persa.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (1,8 GB) y Q5_K_M (2,0 GB) permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM, lo que facilita prototipos y demos sin infraestructura en la nube.
- Integración en aplicaciones de escritorio o móviles con llama.cpp u Ollama: el formato GGUF y los tamaños reducidos (desde 1,3 GB en Q2_K) permiten incorporar el modelo en aplicaciones offline para consultas financieras puntuales.
- Análisis de documentos financieros en persa: el modelo puede resumir o extraer información de textos financieros, aunque su ventana de contexto no está documentada y conviene validar su comportamiento en documentos largos.
- Chatbot de soporte para pymes iraníes: al manejar persa e inglés, puede atender a usuarios bilingües en consultas sobre facturación, presupuestos o cálculos de impuestos, con la salvedad de que requiere supervisión humana por el riesgo de alucinación en datos numéricos.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar las distintas versiones GGUF para medir la degradación de calidad entre Q2_K y Q8_0 en tareas de razonamiento numérico, un caso de uso meta pero realista dado el catálogo disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB para cuantizaciones Q2_K a Q4_K_M; 2,5-3,5 GB para Q5_K_M a Q8_0; alrededor de 6 GB para f16 (pesos de 5,3 GB más overhead).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput; también puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en modelos como GTX 1650 (4 GB) con Q4_K_S, RTX 3060 (12 GB) con cualquier cuantización, o incluso en iGPU con Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el repositorio indica compatibilidad con endpoints (endpoints_compatible).
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Darab-2B-GGUF | 2,61 B | no disponible | fa, en | Gemma | GGUF |
| Gemma 2B (original) | 2,5 B | 8K (típico en Gemma) | multilingüe | Gemma | safetensors, GGUF |
| Qwen2.5-3B | 3,1 B | 32K | multilingüe | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de rendimiento del Darab-2B para establecer comparaciones cuantitativas. Frente a Gemma 2B, el Darab-2B añade especialización financiera y persa, pero hereda la licencia Gemma, más restrictiva que Apache 2.0. Frente a Qwen2.5-3B, el Darab-2B ofrece menor contexto documentado y menor cobertura idiomática, aunque su enfoque de nicho puede ser ventajoso en tareas financieras en persa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset financiero en persa, puede reflejar sesgos de dicho corpus.
- Riesgo de alucinación: elevado en cálculos numéricos y datos financieros, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S) donde la degradación es mayor.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide garantizar el manejo de documentos largos.
- Limitaciones de idioma: solo persa e inglés según la model card; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: licencia Gemma, que impone condiciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Gemma antes de un despliegue en producción.
- Caveat para producción: la información sobre el entrenamiento y la evaluación es muy escasa; se recomienda validar el modelo en el dominio concreto antes de usarlo en entornos críticos.
- Las cuantizaciones IQ no están disponibles (solo estáticas); las versiones Q2_K y Q3_K_M pueden presentar calidad notablemente inferior según las notas del propio repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Darab-2B-GGUF
- Modelo base: https://huggingface.co/mzakersh/Darab-2B
- Dataset: https://huggingface.co/datasets/mzakersh/Persian-TAT-QA
- Página de descargas del cuantizador: https://hf.tst.eu/model#Darab-2B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
