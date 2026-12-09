# mradermacher/CTRL-15B-A2.5B-GGUF

## Resumen

CTRL-15B-A2.5B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por expedient-ai, distribuido en formato GGUF por mradermacher. Con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token (según indica el nombre del modelo), está disenado para ofrecer un equilibrio entre capacidad y eficiencia computacional: solo una fracción de la red se activa en cada paso de inferencia, lo que reduce el coste de cómputo frente a un modelo denso del mismo tamano.

El modelo se presenta como un modelo conversacional de contexto largo (long-context) y está especializado en inglés. Se ha afinado sobre el dataset NousResearch/arete-data-pairs, un conjunto de pares de instrucciones y respuestas orientado a conversación. La licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo hace atractivo para despliegues en producción.

Esta ficha cubre la versión cuantizada en GGUF publicada por mradermacher, que incluye 11 variantes de cuantización desde Q2_K (5,7 GB) hasta Q8_0 (16,1 GB). Es relevante ahora porque permite ejecutar un MoE de 15B parámetros totales en hardware de consumo gracias a su bajo número de parámetros activos y a las cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (según nomenclatura del modelo) |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

## Arquitectura y entrenamiento

CTRL-15B-A2.5B emplea una arquitectura de mezcla de expertos (MoE) sobre una base transformer. El modelo cuenta con 15.000 millones de parámetros totales, pero solo activa aproximadamente 2.500 millones por token, lo que reduce el coste computacional de la inferencia. Esta configuración permite que el modelo tenga una capacidad de representación propia de un modelo de 15B mientras su coste de cómputo se aproxima al de un modelo denso de 2.5B.

El modelo fue afinado sobre el dataset NousResearch/arete-data-pairs, un conjunto de pares de instrucciones y respuestas orientado a conversación. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo está etiquetado como long-context y conversational, lo que sugiere un entrenamiento orientado a diálogos multi-turno con ventanas de contexto extensas, aunque la longitud exacta no se especifica en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, con especial énfasis en diálogos multi-turno.
- Capacidad de contexto largo (long-context), adecuada para procesar documentos extensos o conversaciones prolongadas.
- Razonamiento y generación de texto general, aunque no se detallan capacidades específicas de código o matemáticas.
- Arquitectura MoE con activación eficiente: solo ~2.5B parámetros activos por token, lo que reduce latencia y coste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés gracias a su orientación conversacional y su etiquetado long-context, manteniendo coherencia en diálogos extensos con un coste de inferencia reducido por su arquitectura MoE.
- Procesamiento de documentos largos: su capacidad de contexto largo permite resumir, extraer información o responder preguntas sobre documentos extensos en inglés, con la ventaja de que solo se activan ~2.5B parámetros por token.
- Despliegue en hardware de consumo: las cuantizaciones GGUF desde Q2_K (5,7 GB) hasta Q8_0 (16,1 GB) permiten ejecutar el modelo en GPUs de consumo como la RTX 4090 (24 GB) con cuantizaciones Q4_K_M o superiores, o en equipos con 8-16 GB de VRAM con cuantizaciones bajas.
- Generación de contenido en inglés: redacción de textos, respuestas y material conversacional donde se requiera un modelo con licencia Apache 2.0 para uso comercial sin restricciones.
- Prototipado rápido de asistentes conversacionales: la disponibilidad de GGUF y la compatibilidad con llama.cpp y Ollama permiten integrar el modelo en prototipos locales sin infraestructura de GPU dedicada.
- Investigación sobre arquitecturas MoE: el modelo sirve como caso de estudio para evaluar el rendimiento de un MoE de 15B con 2.5B activos en tareas conversacionales, comparando calidad frente a modelos densos de tamano similar.
- Fine-tuning sobre dominio específico: al estar bajo Apache 2.0 y disponible en safetensors (modelo base), puede ajustarse para tareas concretas en inglés y luego cuantizarse a GGUF para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: ~5,7 GB
  - Q3_K_S: ~6,7 GB
  - Q3_K_M: ~7,3 GB
  - Q3_K_L: ~7,9 GB
  - IQ4_XS: ~8,2 GB
  - Q4_K_S: ~8,7 GB
  - Q4_K_M: ~9,2 GB
  - Q5_K_S: ~10,5 GB
  - Q5_K_M: ~10,8 GB
  - Q6_K: ~12,4 GB
  - Q8_0: ~16,1 GB
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q5-Q8 con margen; RTX 3090/4080 (16-24 GB) para Q4-Q6; GPUs de 8-12 GB para Q2-Q3. Para despliegue en servidor, A100 o H100 permiten el modelo en precisión completa o Q8_0 con alto throughput.
- Cabe en GPU de consumo: sí, desde GPUs de 8 GB (Q2_K) hasta 16 GB (Q8_0). La RTX 4090 puede ejecutar Q8_0 con margen.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (aunque no se confirma soporte explícito de MoE en estas herramientas para esta arquitectura concreta).
- Latencia y throughput estimados: no disponible. La arquitectura MoE con ~2.5B parámetros activos sugiere una latencia inferior a la de un modelo denso de 15B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| CTRL-15B-A2.5B | 15B | ~2.5B | no disponible (long-context) | Apache 2.0 | GGUF, safetensors |
| Mixtral 8x7B | 46.7B | ~12.9B | 32k | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | 14.3B | ~2.7B | 32k | Apache 2.0 | safetensors, GGUF |
| DeepSeek-MoE-16B | 16.4B | ~2.8B | 4k | no disponible | safetensors |

La comparativa se basa en características públicas de modelos MoE de tamano similar. No se dispone de datos de rendimiento comparativo para CTRL-15B-A2.5B, por lo que la comparación se limita a parámetros, contexto y licencia. Qwen1.5-MoE-A2.7B es el comparable más cercano en parámetros activos y totales, aunque su contexto es mayor (32k) y su licencia también Apache 2.0.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo entrenado sobre datos conversacionales en inglés, es probable que herede sesgos presentes en esos datos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede producir información incorrecta o inventada.
- Limitaciones de contexto: aunque se etiqueta como long-context, no se especifica la longitud exacta de la ventana de contexto, lo que impide planificar su uso en escenarios que requieran ventanas concretas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero se recomienda verificar la licencia del modelo base (expedient-ai/CTRL-15B-A2.5B) por si hubiera condiciones adicionales no reflejadas en la información disponible.
- Caveat para producción: no se dispone de benchmarks ni evaluaciones de calidad; se recomienda validar el modelo en el dominio de aplicación antes de desplegarlo. La versión GGUF es una cuantización estática; para máxima calidad, considerar la versión i1 (imatrix) o el modelo base en safetensors.
- Soporte de tool calling y agentes: no confirmado; no asumir su disponibilidad sin validación previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CTRL-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/CTRL-15B-A2.5B-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#CTRL-15B-A2.5B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
