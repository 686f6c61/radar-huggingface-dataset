# mradermacher/PMM-4B-GGUF

## Resumen

PMM-4B es un modelo de lenguaje multimodal de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) desarrollado originalmente por Shadow-Weave y distribuido en formato GGUF por mradermacher. Está orientado a la comprensión de vídeo de larga duración, la memoria multimodal y el uso como agente, según las etiquetas declaradas en la model card. La versión aquí descrita es una cuantización estática del modelo base original, publicada bajo licencia Apache 2.0.

El repositorio incluye un conjunto amplio de cuantizaciones GGUF (desde Q2_K hasta f16) junto con dos ficheros mmproj (Q8_0 y f16) que actúan como suplemento multimodal, lo que confirma que el modelo incorpora capacidad de procesamiento de visión además de texto. El tamaño compacto de 4B lo sitúa en el rango de modelos desplegables en hardware de consumo, y la disponibilidad de cuantizaciones de 2 a 3 GB facilita su ejecución en GPUs con poca VRAM.

La relevancia actual del modelo radica en su enfoque específico hacia tareas de memoria multimodal y comprensión de vídeo largo, un nicho menos cubierto por los modelos generalistas de su tamaño. No obstante, la información pública disponible es muy limitada: no se detallan arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha se limita a los datos verificables del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con soporte de visión; detalles internos no publicados) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original se distribuye presumiblemente en safetensors, aunque no se confirma en la información disponible |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. Los tags del repositorio indican que se trata de un modelo multimodal con capacidades de comprensión de vídeo de larga duración (`long-video-understanding`), memoria multimodal (`multimodal-memory`) y uso como agente (`agent`). La presencia de ficheros mmproj confirma la integración de un codificador visual o proyector multimodal que acompaña al modelo de lenguaje principal.

Tampoco se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El modelo base es Shadow-Weave/PMM-4B, y esta versión es una cuantización estática realizada por mradermacher mediante su pipeline habitual (convert_type hf, output_tensor_quantised). No se indica que existan cuantizaciones con imatrix o ponderadas para este modelo.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de vídeo de larga duración, según la etiqueta `long-video-understanding` de la model card.
- Memoria multimodal, lo que sugiere la capacidad de retener y referenciar información visual a lo largo de interacciones o secuencias extensas.
- Uso como agente, según la etiqueta `agent` del repositorio.
- Procesamiento de entradas multimodales (texto e imagen/vídeo) mediante el proyector mmproj.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de razonamiento extendido (thinking mode): no disponible (no se documenta).

## Casos de uso

- Análisis de vídeo de larga duración: el modelo puede procesar secuencias de vídeo extensas y responder preguntas sobre su contenido, aprovechando su orientación específica a `long-video-understanding`. Adecuado para resúmenes de grabaciones, vigilancia o documentación audiovisual.
- Asistentes con memoria multimodal: en aplicaciones donde el modelo debe recordar información visual previa (por ejemplo, seguimiento de objetos o personas a lo largo de una conversación), la etiqueta `multimodal-memory` indica que está diseñado para este escenario.
- Agentes autónomos con percepción visual: integrado en un bucle de agente que recibe capturas de pantalla o fotogramas y decide acciones, gracias a su tamaño compacto que permite ejecución local.
- Procesamiento de documentos escaneados o imágenes con texto: el modelo puede extraer y razonar sobre información visual en entornos con recursos limitados, al caber en GPUs de consumo.
- Despliegue en el borde (edge): con cuantizaciones de 2 a 3 GB (Q2_K a Q4_K_M), puede ejecutarse en dispositivos con poca VRAM para tareas de comprensión visual en tiempo real.
- Prototipado e investigación en memoria multimodal: su licencia Apache 2.0 y su tamaño permiten experimentar con técnicas de memoria a largo plazo en entornos académicos o de I+D sin grandes infraestructuras.
- Transcripción y descripción de vídeo para accesibilidad: generar descripciones textuales de contenido audiovisual largo, aunque limitado al inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: aproximadamente 2,1 GB.
  - Q3_K_S: aproximadamente 2,2 GB.
  - Q3_K_M: aproximadamente 2,5 GB.
  - Q3_K_L / IQ4_XS / Q4_K_S: aproximadamente 2,7 GB.
  - Q4_K_M: aproximadamente 2,9 GB.
  - Q5_K_S: aproximadamente 3,2 GB.
  - Q5_K_M: aproximadamente 3,3 GB.
  - Q6_K: aproximadamente 3,7 GB.
  - Q8_0: aproximadamente 4,7 GB.
  - f16: aproximadamente 8,8 GB.
  - Añadir el proyector multimodal: 0,5 GB (mmproj-Q8_0) o 0,8 GB (mmproj-f16).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para cuantizaciones altas y contexto largo. Para f16 se recomienda una GPU con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, A100, H100).
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 6 GB o más usando Q4_K_M; incluso en 4 GB con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleración por GPU.
- Latencia y throughput estimados: no disponibles (no se publican datos).

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (multimodales de 4B orientados a vídeo largo). Los modelos comparables habituales en el rango de 4B multimodal (por ejemplo, Qwen2.5-VL-3B o Phi-3.5-vision) no aparecen en la información proporcionada, y no se conocen sus especificaciones dentro de este contexto. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PMM-4B (este) | 4,3 B | no disponible | Apache 2.0 | GGUF en HF |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real antes de desplegarlo.
- Idioma: el modelo está declarado únicamente para inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; sin datos de alineación no se puede cuantificar.
- Sesgos: no se han publicado análisis de sesgos; al entrenarse presumiblemente con datos web en inglés, es probable que herede sesgos culturales y de género.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (Shadow-Weave/PMM-4B) por si impone condiciones adicionales.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad, especialmente en tareas multimodales; se recomienda Q4_K_M o superior para producción.
- No se dispone de cuantizaciones ponderadas o con imatrix, lo que puede afectar a la calidad relativa frente a otros modelos con dichas optimizaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PMM-4B-GGUF
- Modelo base: https://huggingface.co/Shadow-Weave/PMM-4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#PMM-4B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
