# mradermacher/Mtrini-SVL-2.1-Pro-GGUF

## Resumen

Mtrini-SVL-2.1-Pro-GGUF es la versión cuantizada en formato GGUF del modelo Mtrini-SVL-2.1-Pro, desarrollado por CompiwerAI y cuantizado por mradermacher. Se trata de un modelo multimodal (visión-lenguaje) de aproximadamente 8.950 millones de parámetros, orientado a tareas de razonamiento y conversación, con soporte declarado para inglés, árabe, francés y darija (árabe dialectal marroquí, código `ary`).

El modelo resulta relevante por su especialización en darija, una variante lingüística con escasa cobertura en los modelos abiertos habituales, combinada con capacidades de visión y razonamiento. La versión GGUF facilita su despliegue en entornos locales mediante llama.cpp y herramientas compatibles, con múltiples niveles de cuantización que van desde Q2_K (4,0 GB) hasta f16 (18,0 GB), además de ficheros `mmproj` para el componente multimodal.

La ficha se basa en los metadatos del Hub y en la model card del repositorio de cuantización; no se dispone de información detallada sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente de visión, según los ficheros mmproj) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, ar, fr, ary (darija) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers como librería declarada en el Hub) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo (tipo de transformer, atención, componente de visión, etc.). Los metadatos indican que es un modelo multimodal con capacidades de visión y razonamiento, y el repositorio incluye ficheros `mmproj` (multi-modal supplement) en Q8_0 y f16, lo que confirma la presencia de un proyector multimodal separado para el procesamiento de imágenes.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El modelo base es CompiwerAI/Mtrini-SVL-2.1-Pro, y esta versión de mradermacher es una cuantización estática del mismo, sin reentrenamiento. El autor indica que las cuantizaciones con imatrix (weighted) están disponibles en un repositorio separado.

## Capacidades

- Generación de texto conversacional en inglés, árabe, francés y darija.
- Razonamiento (etiqueta `reasoning` en los tags del modelo).
- Procesamiento de visión: el repositorio incluye ficheros `mmproj` para el componente multimodal.
- Capacidades multilingües con especial atención al árabe y a la darija marroquí.
- Formato conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en darija: el modelo puede gestionar conversaciones multi-turno en árabe dialectal marroquí, un idioma con poca cobertura en modelos abiertos, lo que lo hace adecuado para servicios dirigidos a hablantes de darija en Marruecos y comunidades migrantes.
- Análisis de imágenes con descripción en árabe o francés: gracias al componente de visión (mmproj), puede procesar imágenes y generar respuestas textuales en los idiomas soportados, por ejemplo para digitalización de documentos o accesibilidad.
- Asistente multilingüe para comercio electrónico: combinando inglés, francés y árabe, puede atender consultas de producto y soporte en mercados del norte de África y Europa.
- Razonamiento asistido en local: la disponibilidad de cuantizaciones Q4_K_M (5,8 GB) permite ejecutar el modelo en GPUs de consumo para tareas de razonamiento sin depender de la nube.
- Procesamiento de documentos con OCR asistido: el modelo puede recibir imágenes de documentos y extraer o resumir información en los idiomas soportados.
- Prototipado de aplicaciones multimodales: los ficheros `mmproj` permiten integrar visión en pipelines basados en llama.cpp, útil para demos y validación de conceptos.
- Traducción y adaptación lingüística entre francés, árabe estándar y darija: el modelo cubre las tres variantes, lo que facilita tareas de normalización o adaptación de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño del fichero, sin contar overhead de contexto):
  - Q2_K: ~4,0 GB
  - Q3_K_M: ~4,8 GB
  - IQ4_XS: ~5,4 GB
  - Q4_K_M: ~5,8 GB (recomendado por el autor como "fast, recommended")
  - Q5_K_M: ~6,6 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9,6 GB
  - f16: ~18,0 GB
- Componente multimodal adicional: mmproj-Q8_0 (~0,7 GB) o mmproj-f16 (~1,0 GB).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo con 8 GB de VRAM o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070); Q8_0 requiere al menos 10-12 GB (RTX 3080, RTX 4070 Ti); f16 requiere GPUs de 24 GB o más (RTX 4090, A6000) o despliegue en A100/H100.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, entre otras); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia. No se detallan opciones como vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de información suficiente sobre el modelo base para establecer una comparativa rigurosa con alternativas de la misma categoría. Se indica "no disponible".

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en tareas de razonamiento, visión o multilingüismo no está verificado de forma independiente.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en idiomas de bajos recursos como la darija.
- La cobertura de la darija puede ser desigual frente al árabe estándar o el inglés, dado que es un dialecto con menos datos de entrenamiento disponibles en general.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base (CompiwerAI/Mtrini-SVL-2.1-Pro) por si impone restricciones adicionales.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M para un equilibrio entre velocidad y calidad.
- El repositorio ocupa 83,5 GB en total por incluir todas las cuantizaciones; es necesario descargar solo el fichero deseado.
- No hay información sobre longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones largas.
- El modelo no tiene likes ni pipeline declarado en el Hub, lo que sugiere una adopción todavía limitada y poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mtrini-SVL-2.1-Pro-GGUF
- Modelo base: https://huggingface.co/CompiwerAI/Mtrini-SVL-2.1-Pro
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Mtrini-SVL-2.1-Pro-i1-GGUF
- Página de descarga del modelo: https://hf.tst.eu/model#Mtrini-SVL-2.1-Pro-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
