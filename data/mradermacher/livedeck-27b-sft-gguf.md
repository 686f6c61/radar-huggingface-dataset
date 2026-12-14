# mradermacher/LiveDeck-27B-SFT-GGUF

## Resumen

LiveDeck-27B-SFT-GGUF es la versión cuantizada en formato GGUF del modelo LiveDeck-27B-SFT, desarrollado originalmente por NJURuizeMa y convertido a GGUF por mradermacher. Se trata de un modelo de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) afinado mediante SFT (supervised fine-tuning) sobre una base identificada con la etiqueta qwen3_5, orientado específicamente a tareas de agente, uso de herramientas (tool-use) y generación de presentaciones.

El modelo está pensado para flujos de trabajo agénticos donde el modelo debe invocar funciones, razonar en varios pasos y producir artefactos estructurados como diapositivas o presentaciones. Su licencia Apache 2.0 facilita la integración en productos comerciales, y la disponibilidad de múltiples cuantizaciones GGUF (desde Q2_K hasta Q8_0, además de variantes IQ) permite desplegarlo desde estaciones de trabajo con GPU de consumo hasta servidores con aceleradores de mayor VRAM.

La relevancia de esta ficha radica en que combina un tamaño de 27B con capacidades multimodales (los ficheros mmproj indican soporte de entrada visual) y un enfoque declarado hacia agentes y tool calling. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base etiquetada como qwen3_5; detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base original en transformers/safetensors, no confirmado) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la etiqueta qwen3_5 y el pipeline transformers. Por el recuento de parámetros (~27,3B) y la presencia de ficheros mmproj, se trata de un transformer multimodal con un proyector visual separado, aunque no se especifica el número de capas, dimensión oculta, número de cabezas ni el mecanismo de atención empleado. Tampoco se documenta si utiliza atención lineal, decodificación especulativa u otras optimizaciones.

En cuanto al entrenamiento, el sufijo SFT indica un ajuste supervisado sobre un modelo base, pero no se publican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Las etiquetas agent, tool-use y presentations sugieren que el corpus de ajuste incluyó trayectorias de uso de herramientas y generación de presentaciones, pero se trata de una inferencia a partir de metadatos, no de información confirmada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Uso de herramientas y function calling (etiqueta tool-use).
- Comportamiento agéntico y razonamiento multi-paso (etiqueta agent).
- Generación de presentaciones y artefactos estructurados (etiqueta presentations).
- Entrada multimodal: los ficheros mmproj indican soporte de imágenes, aunque el alcance exacto no está documentado.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades específicas de código, matemáticas avanzadas, audio ni modo thinking explícito.

## Casos de uso

- Generación automatizada de presentaciones: el modelo puede recibir un brief y producir la estructura de diapositivas, títulos y contenido, aprovechando su ajuste específico en presentations para reducir la necesidad de post-procesado.
- Asistentes agénticos con tool calling: integrado en un orquestador, puede decidir qué función invocar (búsqueda, cálculo, acceso a API) y encadenar llamadas en varios pasos gracias a su entrenamiento en trayectorias de agente.
- Automatización de informes con entrada visual: al disponer de proyector multimodal, puede procesar capturas o diagramas y convertirlos en texto estructurado para documentación técnica.
- Chatbots de atención al cliente en inglés y chino: su naturaleza conversacional y licencia Apache 2.0 permiten desplegarlo en productos comerciales bilingües sin restricciones de licencia.
- Pipelines de extracción de datos con herramientas: combinado con llamadas a APIs externas, puede extraer y normalizar información de fuentes heterogéneas en flujos ETL.
- Prototipado local en estaciones de trabajo: las cuantizaciones Q4_K_M (17,1 GB) y Q5_K_M (19,8 GB) permiten ejecutar el modelo en GPU de consumo de 24 GB, facilitando pruebas de concepto sin infraestructura cloud.
- Asistente de documentación interna: puede redactar y reorganizar contenido a partir de notas y fuentes visuales, manteniendo coherencia en presentaciones corporativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead aproximado):
  - Q2_K: ~11,4 GB de pesos; ~13-14 GB de VRAM total.
  - Q4_K_M: ~17,1 GB de pesos; ~19-21 GB de VRAM total.
  - Q5_K_M: ~19,8 GB de pesos; ~22-24 GB de VRAM total.
  - Q6_K: ~22,6 GB de pesos; ~25-27 GB de VRAM total.
  - Q8_0: ~29,2 GB de pesos; ~32-34 GB de VRAM total.
  - Añadir ~0,7-1,0 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) similar; GPUs de 16 GB solo con Q2_K/Q3_K_S y contexto reducido.
  - Profesional: A100 40/80 GB, H100 80 GB para Q8_0 y contextos largos.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4/Q5; en GPUs de 16 GB únicamente con cuantizaciones bajas y ventanas de contexto cortas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; la etiqueta endpoints_compatible sugiere integración con APIs tipo OpenAI. Para el modelo base en transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LiveDeck-27B-SFT-GGUF | ~27,3B | no disponible | Apache 2.0 | GGUF | Enfoque agente, tool-use y presentaciones; multimodal vía mmproj |
| Qwen2.5-32B-Instruct | ~32,8B | 128K (según versión) | Apache 2.0 | safetensors, GGUF | Referencia generalista con tool calling; contexto documentado |
| Gemma 2 27B IT | ~27B | 8K | Gemma license | safetensors, GGUF | Tamaño comparable, licencia menos permisiva para uso comercial |
| Mistral Small 3 (24B) | ~24B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa generalista con tool calling y buen rendimiento en inglés |

La comparación con Qwen2.5-32B, Gemma 2 27B y Mistral Small 3 se ofrece como referencia de categoría; no se dispone de benchmarks de LiveDeck-27B-SFT que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Información pública muy limitada: no se documentan arquitectura interna, contexto máximo, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado y probablemente sea inferior.
- Riesgo de alucinación: como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de presentaciones donde la verificación factual es crítica.
- Sesgos: no se documentan evaluaciones de sesgo; al desconocerse la composición del dataset de SFT, no puede descartarse la presencia de sesgos de dominio.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base original (NJURuizeMa/LiveDeck-27B-SFT) y de la base qwen3_5 subyacente.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- El soporte multimodal depende de cargar el fichero mmproj correspondiente; sin él, el modelo opera solo con texto.
- Fecha de creación del repositorio (2026-12-10) y bajo número de likes (2) sugieren poca validación comunitaria; usar con cautela en entornos críticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LiveDeck-27B-SFT-GGUF
- Modelo base: https://huggingface.co/NJURuizeMa/LiveDeck-27B-SFT
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/LiveDeck-27B-SFT-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#LiveDeck-27B-SFT-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
