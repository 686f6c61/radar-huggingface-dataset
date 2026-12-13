# burningfeet/backup2026-09-24-Qwen3.6-35B-A3B-Uncensored-Genesis-Final-GGUF

## Resumen

El modelo `backup2026-09-24-Qwen3.6-35B-A3B-Uncensored-Genesis-Final-GGUF`, publicado por el usuario burningfeet, es una cuantización en formato GGUF de un modelo derivado de la familia Qwen 3.6 con arquitectura Mixture of Experts (MoE). Con 34.660.610.688 parámetros totales y una designación "A3B" que indica aproximadamente 3.000 millones de parámetros activos por token, se posiciona como un modelo multimodal de tipo image-text-to-text orientado a conversación sin restricciones de contenido (uncensored). Deriva del checkpoint `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive`, un ajuste fino agresivo del modelo base Qwen.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un artefacto de cuantización de terceros, no de un modelo original. El repositorio tiene un tamaño de 83,4 GB, lo que sugiere múltiples niveles de cuantización GGUF empaquetados, e incluye la etiqueta `imatrix`, indicando que las cuantizaciones se generaron con matrices de importancia. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

El modelo soporta inglés, chino y capacidades multilingües adicionales según sus etiquetas, con licencia Apache 2.0 declarada. No obstante, la información pública disponible es mínima: cero descargas y cero likes en el momento de la consulta, sin model card detallada, benchmarks publicados ni documentación técnica del proceso de ajuste o cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parámetros totales | 34.660.610.688 (~34,7 mil millones) |
| Parámetros activos | ~3 mil millones (según designación "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (niveles específicos no disponibles; generado con imatrix) |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 83,4 GB, presumiblemente múltiples quants) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas Mixture of Experts, herencia directa de la familia Qwen 3.6. La designación "35B-A3B" indica 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, un patrón de enrutamiento disperso que reduce el coste computacional de inferencia manteniendo la capacidad del modelo. La etiqueta `image-text-to-text` confirma que el modelo base incorpora un codificador visual y procesa entradas multimodales, aunque no se dispone de detalles sobre la arquitectura exacta del proyector visión-lenguaje ni sobre la resolución de imagen soportada.

Respecto al entrenamiento, no hay información disponible sobre el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por preferencias. El sufijo "Uncensored" y "Aggressive" del modelo base sugiere un ajuste fino orientado a eliminar rechazos de contenido, presumiblemente mediante fine-tuning supervisado sobre datasets sin filtrado, pero no se documenta el proceso. La cuantización GGUF con `imatrix` indica que burningfeet aplicó matrices de importancia para preservar las activaciones más relevantes durante la compresión, una técnica estándar en llama.cpp para mejorar la calidad de cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas.
- Procesamiento de imágenes y texto combinados (image-text-to-text), con capacidad de describir, analizar o razonar sobre contenido visual.
- Razonamiento y respuesta a instrucciones sin las restricciones de contenido típicas de modelos alineados convencionalmente.
- Capacidades multilingües declaradas, con cobertura principal de inglés y chino.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere despliegue en infraestructura de inferencia gestionada.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- No se documenta modo de pensamiento (thinking mode) explícito, aunque la familia Qwen 3.6 suele incluirlo; no confirmado para este checkpoint.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar cómo el ajuste fino "uncensored" altera las distribuciones de respuesta frente a un modelo alineado, comparando salidas sobre el mismo conjunto de prompts.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas que los modelos alineados rechazan, aprovechando la ausencia de filtros de contenido.
- Análisis de imágenes en entornos de investigación: descripción y extracción de información de capturas, diagramas o fotografías, con la ventaja de un MoE que activa solo ~3B parámetros por token y reduce el coste de inferencia frente a un denso de 35B.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF permiten ejecutar el modelo en GPUs consumer con suficiente VRAM (ver sección de hardware), útil para prototipado offline sin dependencia de APIs.
- Evaluación comparativa de cuantizaciones: dado que el repositorio empaqueta múltiples niveles GGUF generados con imatrix, sirve para medir la degradación de calidad entre cuantizaciones sobre tareas de visión y texto.
- Experimentación multilingüe inglés-chino: para proyectos que requieran alternancia de idioma o traducción bidireccional, aunque la calidad fuera de esos dos idiomas no está documentada.
- Base para fine-tuning posterior: al estar en GGUF no es directamente entrenable, pero el checkpoint base en safetensors del que deriva puede servir como punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye model card con métricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales (MMMU, DocVQA, etc.), y el modelo base `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive` no aporta datos verificables en la información proporcionada. Cualquier cifra de rendimiento atribuida a este checkpoint sería especulativa.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~34,7B parámetros, una cuantización Q4_K_M requiere aproximadamente 20-22 GB de VRAM; Q5_K_M en torno a 24-26 GB; Q8_0 cerca de 37 GB; FP16 superaría los 69 GB. Los tamaños exactos dependen de los niveles incluidos en el repositorio de 83,4 GB.
- GPU recomendadas: A100 40GB o 80GB, H100 80GB para cuantizaciones altas o FP16; RTX 4090 (24 GB) para Q4/Q5; RTX 3090 (24 GB) para Q4.
- GPU consumer: sí es viable en RTX 4090, RTX 3090 y, con cuantizaciones agresivas (Q3/Q4) y offloading parcial a RAM, en GPUs de 16 GB como RTX 4080 o 4060 Ti 16GB, a costa de latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. La etiqueta `endpoints_compatible` sugiere también despliegue en plataformas de inferencia gestionada que acepten GGUF.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, el throughput por token debería ser sustancialmente mayor que un denso de 35B, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Qwen3.6-35B-A3B Uncensored GGUF) | ~34,7B | ~3B | no disponible | Apache 2.0 | GGUF | Gated en HF |
| Qwen3-30B-A3B (referencia de familia) | ~30B | ~3B | 128K (típico en Qwen3) | Apache 2.0 | safetensors, GGUF | Público |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF | Público |
| DeepSeek-V2-Lite | ~15,7B | ~2,4B | 32K | MIT (código) / restrictiva (modelo) | safetensors | Público |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que la tabla contrasta únicamente especificaciones estructurales. El modelo se distingue por su naturaleza multimodal y su ajuste uncensored, ausentes en las alternativas citadas.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no hay información sobre dataset de entrenamiento, proceso de alineación ni evaluación, lo que impide auditar sesgos o calidad.
- Riesgo elevado de alucinación y de contenido dañino: el ajuste "uncensored" elimina los rechazos de seguridad, por lo que el modelo puede generar contenido ilegal, violento o sexual sin filtro; no apto para aplicaciones de cara al público sin moderación externa.
- Sesgos desconocidos: al no documentarse la composición del dataset ni el proceso de ajuste, no es posible caracterizar sesgos de género, raza, religión o política.
- Licencia Apache 2.0 declarada, pero la cadena de derivación (Qwen → HauhauCS → burningfeet) no está verificada; el uso comercial debería confirmarse con los términos del modelo base original.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para despliegues automatizados.
- Contexto no documentado: se desconoce la ventana máxima real, lo que impide planificar casos de uso con documentos largos.
- Idiomas: solo inglés y chino están declarados; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Cuantización de terceros sin validación: no hay métricas que confirmen la fidelidad de los GGUF respecto al checkpoint original en safetensors.
- Repositorio con cero descargas y cero likes: sin validación comunitaria, mayor riesgo de artefactos defectuosos o mal etiquetados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/burningfeet/backup2026-09-24-Qwen3.6-35B-A3B-Uncensored-Genesis-Final-GGUF)
- [Modelo base: HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive](https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive)
- [llama.cpp (runtime GGUF)](https://github.com/ggml-org/llama.cpp)
- [Ollama](https://ollama.com)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
