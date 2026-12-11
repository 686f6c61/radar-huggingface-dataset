# mradermacher/Valrico-2B-v1-GGUF

## Resumen

Valrico-2B-v1-GGUF es la versión cuantizada en formato GGUF del modelo eppingt/Valrico-2B-v1, un modelo de lenguaje de aproximadamente 2.000 millones de parámetros orientado a la toma de decisiones estructuradas y calibradas, con soporte multimodal y de uso de herramientas (tool-use). Esta ficha describe concretamente la conversión a GGUF realizada por mradermacher, que permite ejecutar el modelo en entornos de inferencia local como llama.cpp u Ollama sin necesidad de GPUs de datacenter.

El interés de esta versión radica en que ofrece un abanico amplio de cuantizaciones estáticas (desde Q2_K hasta f16, además de los ficheros mmproj para la parte multimodal), lo que facilita desplegar el modelo en hardware de consumo. El repositorio ocupa 49,4 GB en total porque incluye todas las variantes de cuantización, aunque cada fichero individual ronda entre 3,1 GB y 9,4 GB.

Cabe señalar que la model card del autor de la cuantización es puramente mecánica: indica el modelo base, las cuantizaciones generadas y enlaces de uso general, pero no aporta información sobre arquitectura, datos de entrenamiento ni benchmarks. Por tanto, muchos campos de esta ficha se marcan como "no disponible" al no poder confirmarse en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base eppingt/Valrico-2B-v1; etiquetado como multimodal y transformers) |
| Parámetros totales | 4.628.569.635 (según safetensors del modelo base; el nombre comercial indica 2B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K (más mmproj-f16 y mmproj-Q8_0 para la parte multimodal) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Las etiquetas del repositorio indican que se trata de un modelo multimodal con capacidades de tool-use y decisiones estructuradas, construido sobre la librería transformers y distribuido originalmente por eppingt. La presencia de ficheros mmproj (proyección multimodal) en la conversión GGUF confirma que el modelo incorpora un componente de visión u otra modalidad además del texto.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La model card de la cuantización no incluye ninguna de estas informaciones, y no se han encontrado detalles adicionales en la información suministrada. Cualquier afirmación sobre innovaciones técnicas (decodificación especulativa, atención lineal, etc.) sería especulativa y no se recoge aquí.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta "conversational").
- Toma de decisiones estructuradas y calibradas (etiquetas "decision", "calibrated", "structured-decisions").
- Uso de herramientas y function calling (etiqueta "tool-use").
- Procesamiento multimodal: la presencia de ficheros mmproj sugiere entrada de imágenes u otra modalidad además de texto.
- Integración con endpoints compatibles (etiqueta "endpoints_compatible").
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento y clasificación de decisiones estructuradas: el modelo está etiquetado explícitamente para "structured-decisions" y "calibrated", por lo que puede emplearse para emitir decisiones con puntuaciones de confianza en pipelines de automatización (por ejemplo, triaje de tickets o selección de acciones).
- Agentes con tool calling en local: al soportar tool-use y distribuirse en GGUF, puede ejecutarse en llama.cpp u Ollama para orquestar llamadas a APIs en entornos con requisitos de privacidad, sin depender de servicios en la nube.
- Procesamiento de documentos con componente visual: gracias a los ficheros mmproj, puede recibir imágenes junto con texto para tareas de extracción o descripción, siempre que el runtime GGUF soporte la parte multimodal.
- Prototipado rápido en hardware de consumo: las cuantizaciones Q4_K_M (3,5 GB) permiten probar el modelo en portátiles con GPU modesta antes de escalar a un despliegue mayor.
- Asistentes conversacionales especializados: su naturaleza conversacional y su licencia Apache 2.0 permiten integrarlo en productos comerciales de nicho en inglés.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización más dos mmproj, lo que facilita estudiar el compromiso entre tamaño, velocidad y calidad en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): Q2_K ≈ 3,1 GB; Q4_K_M ≈ 3,5 GB; Q6_K ≈ 3,9 GB; Q8_0 ≈ 5,0 GB; f16 ≈ 9,4 GB. Añadir los ficheros mmproj (0,7 GB en Q8_0 o 1,1 GB en f16) si se usa la parte multimodal.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4/Q5; para f16 se recomienda una GPU con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090). En entornos de servidor, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con al menos 6 GB de VRAM usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF. La etiqueta "endpoints_compatible" sugiere compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas directamente comparables en la información suministrada, por lo que la comparación cuantitativa no está disponible. A modo orientativo de formato y licencia:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Valrico-2B-v1 (esta ficha, GGUF) | 4.628.569.635 según safetensors | no disponible | Apache 2.0 | GGUF |
| Alternativas de ~2B en GGUF | no disponible | no disponible | variable | GGUF |

No se han identificado en la información proporcionada modelos de la misma categoría (decisiones estructuradas calibradas con multimodal y tool-use) para establecer una comparativa fiable.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés; el rendimiento en castellano no está garantizado.
- Ausencia de documentación técnica: la model card de la cuantización no detalla arquitectura, entrenamiento ni evaluación, lo que dificulta validar su calidad antes de producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; en tareas de decisión estructurada conviene añadir validación posterior y umbrales de confianza.
- Naturaleza calibrada: la etiqueta "calibrated" sugiere que las probabilidades están calibradas, pero no se aportan métricas que lo confirmen.
- Cuantizaciones de baja precisión: Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Multimodalidad dependiente del runtime: no todos los motores GGUF soportan los ficheros mmproj; verificar compatibilidad antes de desplegar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base eppingt/Valrico-2B-v1 por si añade restricciones adicionales.
- Repositorio de 49,4 GB: descargar solo los ficheros necesarios para evitar consumo innecesario de disco y ancho de banda.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Valrico-2B-v1-GGUF
- Modelo base: https://huggingface.co/eppingt/Valrico-2B-v1
- Página de descargas del cuantizador: https://hf.tst.eu/model#Valrico-2B-v1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
