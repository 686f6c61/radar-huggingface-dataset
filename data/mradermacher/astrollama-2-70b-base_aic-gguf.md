# mradermacher/astrollama-2-70b-base_aic-GGUF

## Resumen

AstroLLaMA-2-70B-base AIC es un modelo de lenguaje especializado en astronomía y astrofísica, construido a partir de Llama 2 70B y ajustado por AstroMLab sobre literatura científica (arXiv). Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo con llama.cpp y herramientas compatibles en hardware más modesto que el requerido por los pesos originales en precisión completa.

El modelo cuenta con 68.976.648.192 parámetros (aproximadamente 69B) en una arquitectura transformer densa derivada de Llama 2, con licencia MIT y entrenado únicamente en inglés. Su relevancia radica en que ofrece un modelo de gran tamaño con conocimiento especializado en dominio astrofísico, empaquetado en múltiples niveles de cuantización (desde Q2_K de 25,6 GB hasta Q8_0 de 73,4 GB), lo que facilita su despliegue local y en entornos de investigación sin infraestructura de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 2 70B) |
| Parámetros totales | 68.976.648.192 (~69B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); pesos originales del modelo base en formato transformers |
| Modelo base | AstroMLab/astrollama-2-70b-base_aic |
| Tamaño del repositorio | 557,9 GB |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de Llama 2 70B, una arquitectura transformer densa con 69B parámetros. El ajuste específico de dominio fue realizado por AstroMLab sobre el modelo base, orientado a astronomía, astrofísica y contenido de arXiv. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La contribución de esta ficha concreta (mradermacher) es la cuantización estática del modelo base a formato GGUF, con versiones que van de Q2_K a Q8_0. Existen además cuantizaciones con imatrix (weighted) publicadas en el repositorio `astrollama-2-70b-base_aic-i1-GGUF`, que suelen ofrecer mejor calidad para un tamaño similar.

## Capacidades

- Generación de texto en inglés con conocimiento especializado en astronomía y astrofísica.
- Consultas y razonamiento sobre literatura científica de arXiv en el dominio astrofísico.
- Modelo base (no instruct), por lo que está orientado a continuación de texto y fine-tuning, no a diálogo instruccional directo.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento explícitos en la información disponible.
- No se documentan capacidades de visión, audio ni modalidades adicionales.

## Casos de uso

- Búsqueda y síntesis de literatura astrofísica: el modelo puede utilizarse como base para generar resúmenes o continuaciones de texto técnico sobre papers de arXiv, aprovechando su ajuste de dominio.
- Asistente de investigación en astrofísica: integrado en un pipeline de fine-tuning adicional, sirve como punto de partida para construir asistentes especializados en consultas técnicas del dominio.
- Generación de documentación científica: continuación de texto en inglés para redactar secciones de artículos o notas técnicas con terminología astrofísica consistente.
- Clasificación y etiquetado de textos científicos: mediante fine-tuning ligero sobre el modelo base, se puede adaptar a tareas de categorización de abstracts o papers.
- Experimentación académica en NLP de dominio: útil como modelo de referencia en estudios sobre adaptación de LLMs a dominios científicos.
- Despliegue local en entornos de investigación: las cuantizaciones GGUF permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo o servidores modestos, facilitando pruebas sin depender de servicios en la nube.
- Fine-tuning con LoRA/QLoRA: las versiones cuantizadas Q4_K_M o Q5_K_M son adecuadas como base para ajuste eficiente en tareas específicas de astrofísica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: desde ~25,6 GB (Q2_K) hasta ~73,4 GB (Q8_0) solo para los pesos; hay que añadir memoria para el contexto KV.
- GPU recomendadas: A100 80GB, H100 80GB para las cuantizaciones altas (Q6_K, Q8_0); A100 40GB o 2x RTX 4090 para cuantizaciones medias (Q4_K_M, Q5_K_M).
- En GPU de consumo: Q4_K_S (39,3 GB) y Q4_K_M (41,5 GB) no caben en una única RTX 4090 (24 GB); requieren al menos dos GPU de 24 GB o el uso de offloading a CPU/RAM. Las cuantizaciones Q2_K (25,6 GB) e IQ3_XS (28,4 GB) están cerca del límite de una GPU de 24 GB y probablemente requieran offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). No se documenta soporte directo en vLLM o TGI para este formato GGUF concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| astrollama-2-70b-base_aic-GGUF (este) | ~69B | No disponible | MIT | GGUF | Especializado en astronomía, solo inglés |
| AstroMLab/astrollama-2-70b-base_aic (base) | ~69B | No disponible | MIT | transformers | Pesos originales sin cuantizar |
| Llama 2 70B (base) | ~69B | 4096 tokens (estándar Llama 2) | Llama 2 Community License | transformers, GGUF | Modelo generalista, no especializado en astrofísica |
| mradermacher/astrollama-2-70b-base_aic-i1-GGUF | ~69B | No disponible | MIT | GGUF (imatrix) | Variante con cuantización weighted de mejor calidad |

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Llama 2 y entrenarse sobre literatura de arXiv, puede heredar sesgos del corpus científico y de Llama 2; no se documentan análisis específicos de sesgo.
- Riesgo de alucinación: como todo LLM de gran tamaño, puede generar referencias, datos o citas científicas inexactas; en dominio astrofísico esto es especialmente crítico.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada en la información disponible (Llama 2 estándar suele ser 4096 tokens, pero no se confirma para este ajuste).
- Restricciones de licencia: licencia MIT para esta cuantización; conviene verificar las condiciones del modelo base y de Llama 2 subyacente antes de uso comercial.
- Es un modelo base, no instruct: no está optimizado para seguir instrucciones ni para diálogo directo; requiere fine-tuning o prompting adecuado.
- Las cuantizaciones de baja precisión (Q2_K, IQ3_XS) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso en producción.
- El tamaño del repositorio (557,9 GB) refleja la suma de todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/astrollama-2-70b-base_aic-GGUF
- Modelo base: https://huggingface.co/AstroMLab/astrollama-2-70b-base_aic
- Cuantizaciones imatrix (weighted): https://huggingface.co/mradermacher/astrollama-2-70b-base_aic-i1-GGUF
- Página de descripción del modelo (overview): https://hf.tst.eu/model#astrollama-2-70b-base_aic-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
