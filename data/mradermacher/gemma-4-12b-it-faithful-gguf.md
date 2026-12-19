# mradermacher/gemma-4-12B-it-faithful-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-faithful-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF del modelo `abacusai/gemma-4-12B-it-faithful`, un modelo de 11.907.350.576 parámetros (~11,9 B) derivado de la familia Gemma 4 en su variante instruct (it). El autor del repositorio es `mradermacher`, conocido por publicar conversiones GGUF listas para su uso con llama.cpp y derivados, y el modelo original procede de Abacus.AI, que lo publica con el sufijo "faithful".

La relevancia de este repositorio es de tipo práctico: ofrece los pesos ya convertidos a GGUF con múltiples niveles de cuantización (desde Q2_K hasta F16), de modo que un desarrollador puede ejecutar un modelo de ~11,9 B en GPU de consumo o en CPU sin tener que realizar la conversión ni la cuantización por su cuenta. El repositorio ocupa 24,8 GB e incluye las variantes de cuantización habituales del ecosistema llama.cpp.

No obstante, la información pública disponible es muy limitada: la model card del repositorio no documenta arquitectura, licencia, idiomas, contexto ni datos de entrenamiento, por lo que buena parte de las especificaciones de esta ficha figuran como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, del tipo transformer decoder-only; no confirmado en la informacion disponible) |
| Parametros totales | 11.907.350.576 (~11,9 B), segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con convert_type: hf) |
| Tamano del repositorio | 24,8 GB |
| Pipeline | no disponible |
| Etiquetas | gguf, endpoints_compatible, region:us, conversational |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. Por el identificador (`gemma-4-12B-it-faithful`) cabe inferir que se trata de un modelo de la familia Gemma 4 en su variante instruct, con 11,9 B de parámetros, pero la model card del repositorio GGUF no detalla capas, dimensión oculta, mecanismo de atención, número de cabezas ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Tampoco hay datos sobre el proceso de entrenamiento: número de tokens, composición del corpus, uso de RLHF/DPO, ventana de contexto de entrenamiento ni fases de ajuste fino. El sufijo "faithful" sugiere un ajuste orientado a fidelidad o adherencia a instrucciones, pero no se documenta su metodología. Los metadatos de conversión indican únicamente `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, que los GGUF se generaron a partir de pesos en formato Hugging Face.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante la infraestructura de inference endpoints de Hugging Face.
- Razonamiento, código, matemáticas y visión: no disponible; no se documentan capacidades específicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp u Ollama en una estación de trabajo y mantener conversaciones multi-turno sin depender de APIs externas, gracias a su formato GGUF y a su tamaño de ~11,9 B, manejable en GPU de consumo con cuantizaciones Q4_K_M o Q5_K_M.
- Prototipado de aplicaciones de chat en portátiles: las variantes Q3_K_S y Q2_K permiten ejecutar el modelo en equipos con poca VRAM o incluso en CPU, lo que resulta útil para pruebas de concepto y desarrollo de interfaces conversacionales.
- Evaluación comparativa de cuantizaciones: al incluir 12 niveles de cuantización en un mismo repositorio, permite medir el impacto de la compresión (de F16 a Q2_K) en calidad, latencia y consumo de memoria dentro de un mismo modelo.
- Servicio de inferencia en endpoints compatibles: la etiqueta `endpoints_compatible` facilita desplegar el modelo en infraestructura gestionada de Hugging Face para aplicaciones internas de generación de texto.
- Integración en pipelines de generación de texto en producción: mediante el servidor de llama.cpp o vLLM (si admite GGUF), el modelo puede exponerse como API compatible con OpenAI y conectarse a aplicaciones existentes.
- Experimentación en investigación: como modelo instruct de ~12 B en formato abierto GGUF, sirve como línea base para estudiar el efecto de técnicas de ajuste "faithful" y de la cuantización en tareas de seguimiento de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según el tamaño de los pesos en GGUF; no confirmada por el autor):
  - F16: ~24 GB de VRAM.
  - Q8_0: ~12-13 GB.
  - Q6_K: ~10 GB.
  - Q5_K_M: ~8-9 GB.
  - Q4_K_M: ~7-8 GB.
  - Q3_K_M: ~5-6 GB.
  - Q2_K: ~4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para F16; RTX 4090 (24 GB) para F16 o Q8_0; RTX 4080/4070 Ti (16 GB) para Q6_K o Q5_K_M; RTX 3060 12 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M o inferiores en tarjetas de 8-12 GB; las variantes Q2_K y Q3_K_S pueden ejecutarse incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidor de llama.cpp compatible con API OpenAI; vLLM y TGI solo si admiten GGUF en la versión desplegada (no confirmado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/gemma-4-12B-it-faithful-GGUF | ~11,9 B | no disponible | no disponible | GGUF (12 cuantizaciones) | Hugging Face |
| abacusai/gemma-4-12B-it-faithful | ~11,9 B | no disponible | no disponible | pesos HF (origen) | Hugging Face |
| Gemma 2 9B IT (referencia de familia) | ~9,2 B | 8.192 tokens (segun documentacion publica de Gemma 2) | Gemma Terms of Use | safetensors, GGUF | Hugging Face |
| Llama 3.1 8B Instruct (referencia de tamano) | ~8 B | 131.072 tokens (segun documentacion publica) | Llama 3.1 Community License | safetensors, GGUF | Hugging Face |

La comparativa con modelos de la misma categoría (instruct de 8-12 B) es aproximada: no hay datos de rendimiento del modelo evaluado en la información disponible, y las filas de Gemma 2 9B y Llama 3.1 8B se incluyen solo como referencia de tamaño y contexto según documentación pública de esos modelos, no como comparación medida.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinación: no cuantificado; al ser un modelo instruct de ~12 B, cabe esperar alucinaciones en tareas factuales, pero no hay datos publicados.
- Limitaciones de contexto o idioma: no disponible; se desconoce la ventana de contexto efectiva y el conjunto de idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no está indicada en el repositorio; es imprescindible consultar la licencia del modelo original `abacusai/gemma-4-12B-it-faithful` antes de cualquier uso comercial. Si el modelo deriva de Gemma, probablemente apliquen los términos de uso de Gemma, pero esto no está confirmado.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; las cuantizaciones de muy baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; no se han publicado benchmarks que permitan estimar el rendimiento real.
- El autor del repositorio es un tercero que cuantiza el modelo; la responsabilidad sobre el comportamiento del modelo recae en el modelo original, no en el cuantizador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-12B-it-faithful-GGUF
- Modelo original: https://huggingface.co/abacusai/gemma-4-12B-it-faithful
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
