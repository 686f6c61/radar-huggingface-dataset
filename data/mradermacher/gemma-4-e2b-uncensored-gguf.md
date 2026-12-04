# mradermacher/Gemma-4-E2B-Uncensored-GGUF

## Resumen

Gemma-4-E2B-Uncensored es un modelo de lenguaje conversacional derivado de la familia Gemma 4 de Google, en su variante E2B (la nomenclatura sugiere una arquitectura Mixture of Experts con aproximadamente 2 mil millones de parametros activos, aunque no se confirma en la informacion disponible). El modelo base, AgenticMonarch/Gemma-4-E2B-Uncensored, es un ajuste sin censura (uncensored) del Gemma 4 E2B original, orientado a eliminar los filtros de rechazo del modelo fundacional. Esta ficha documenta la version cuantizada en formato GGUF publicada por mradermacher, un conocido cuantizador de la comunidad.

El modelo cuenta con 4.628.569.635 parametros totales segun los pesos safetensors del modelo base, lo que encaja con una arquitectura MoE donde solo una fraccion se activa por token. La publicacion incluye un amplio abanico de cuantizaciones estaticas (de Q2_K a f16), ademas de ficheros mmproj para capacidades multimodales, lo que indica que el modelo base soporta entrada de vision. El repositorio ocupa 49.4 GB en total debido a la suma de todas las variantes.

Es relevante para desarrolladores que necesitan desplegar un modelo conversacional ligero, multimodal y sin restricciones de contenido en hardware de consumo, con la flexibilidad de elegir entre cuantizaciones de 3.1 GB (Q2_K) y 9.4 GB (f16). La licencia no esta disponible en la informacion proporcionada, lo que constituye un punto critico antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (presumiblemente MoE, no confirmado en la informacion disponible) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su procedencia de la familia Gemma 4 (Google) en la variante E2B. El numero de parametros totales (4.63 mil millones) junto con la denominacion "E2B" sugiere una arquitectura Mixture of Experts con aproximadamente 2 mil millones de parametros activos, pero este dato no se confirma explicitamente en la model card. La presencia de ficheros mmproj en el repositorio confirma que el modelo incorpora un codificador multimodal para procesar imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el ajuste "uncensored" se realizo mediante RLHF, DPO, fine-tuning supervisado o tecnicas de abliteration. El autor del modelo base es AgenticMonarch, y mradermacher ha generado unicamente las cuantizaciones estaticas; no hay cuantizaciones ponderadas ni con imatrix disponibles por el momento, segun indica la propia model card.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat multi-turno.
- Procesamiento de imagenes (vision) gracias a los ficheros mmproj incluidos en el repositorio.
- Comportamiento sin censura: el ajuste elimina los rechazos y filtros de seguridad tipicos del modelo fundacional.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Soporte de cuantizaciones desde 3.1 GB hasta 9.4 GB, permitiendo despliegue en hardware muy diverso.
- Capacidad de razonamiento y generacion de codigo heredada del modelo Gemma 4 base (no verificada con benchmarks en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en hardware de consumo: con la cuantizacion Q4_K_M (3.5 GB), el modelo cabe en GPUs con 6-8 GB de VRAM, como una RTX 3060 o una RTX 4060, permitiendo inferencia conversacional en local sin conexion a la nube.
- Procesamiento de imagenes en local: gracias a los ficheros mmproj, se puede usar para tareas de descripcion de imagenes, extraccion de texto (OCR aproximado) o respuesta a preguntas visuales en entornos sin conectividad.
- Generacion de contenido creativo sin restricciones: el ajuste uncensored lo hace adecuado para escritura de ficcion, guiones o narrativa donde los filtros del modelo base resultarian limitantes, siempre que se cumplan las obligaciones legales aplicables.
- Prototipado rapido de asistentes conversacionales: su tamano reducido y formato GGUF permiten integrarlo en llama.cpp u Ollama para iterar rapidamente sobre prompts y flujos de dialogo antes de escalar a modelos mayores.
- Investigacion sobre alineacion y seguridad: util como caso de estudio para analizar como el ajuste uncensored altera el comportamiento de rechazo respecto al Gemma 4 original, en entornos controlados de evaluacion.
- Educacion y experimentacion: sirve para que estudiantes e investigadores prueben tecnicas de cuantizacion, comparacion de calidad entre tipos de quant (Q2_K frente a Q8_0) y despliegue de modelos multimodales ligeros.
- Integracion en pipelines de generacion aumentada por recuperacion (RAG): su ventana de contexto (no disponible) y su naturaleza conversacional permiten conectarlo a bases de conocimiento locales para asistentes documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (3.1 GB): aproximadamente 4 GB de VRAM.
  - Q3_K_M (3.3 GB): aproximadamente 4-5 GB de VRAM.
  - Q4_K_M (3.5 GB): aproximadamente 5-6 GB de VRAM.
  - Q5_K_M (3.7 GB): aproximadamente 6 GB de VRAM.
  - Q6_K (3.9 GB): aproximadamente 6-7 GB de VRAM.
  - Q8_0 (5.0 GB): aproximadamente 7-8 GB de VRAM.
  - f16 (9.4 GB): aproximadamente 11-12 GB de VRAM.
  - Anadir 0.7-1.1 GB adicionales si se usa el mmproj para vision.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las cuantizaciones mas altas; A100 o H100 no son necesarias dada la escala del modelo.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (Q4_K_M) hasta una RTX 4090 (f16 sin problemas).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con endpoints (tag `endpoints_compatible`). vLLM y TGI requeririan conversion a safetensors y no estan confirmados para este formato GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-Uncensored-GGUF (este) | 4.63 B totales | no disponible | no disponible | GGUF | Multimodal, sin censura, cuantizaciones estaticas |
| Gemma 4 E2B original (Google) | ~4.6 B (presumible) | no disponible | Gemma license (presumible) | safetensors | Modelo fundacional con filtros de seguridad |
| Llama 3.2 3B Instruct | 3.2 B | 128 K | Llama 3.2 Community License | safetensors, GGUF | Alternativa ligera con contexto largo |
| Qwen2.5-VL-3B | 3.75 B | 32 K (aprox.) | Apache 2.0 | safetensors, GGUF | Alternativa multimodal ligera con licencia permisiva |

La comparativa es orientativa: no se dispone de datos de benchmarks del modelo evaluado, y las cifras de los modelos alternativos provienen de conocimiento general, no de la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina los filtros de seguridad del modelo base, lo que implica un riesgo elevado de generar contenido danino, ofensivo o ilegal. No es apto para aplicaciones de cara al publico sin una capa adicional de moderacion.
- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea deficiente.
- La licencia no esta disponible, lo que impide determinar si el uso comercial esta permitido. Es imprescindible contactar con el autor del modelo base (AgenticMonarch) antes de cualquier despliegue productivo.
- Riesgo de alucinacion inherente a los modelos de esta escala; no se han publicado evaluaciones de fidelidad factual.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones que dependan de ventanas largas.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No hay cuantizaciones ponderadas ni imatrix disponibles, lo que limita la calidad optima en tamanos pequenos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Al derivar de Gemma, podria estar sujeto a los terminos de uso de Google, aunque no se confirma en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/AgenticMonarch/Gemma-4-E2B-Uncensored
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Gemma-4-E2B-Uncensored-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre tipos de quant: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
