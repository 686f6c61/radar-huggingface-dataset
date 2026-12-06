# aiqlick-ab/vega-sonata-2.4-awq

## Resumen

Vega Sonata 2.4 AWQ es la versión cuantizada a 4 bits del modelo multimodal Vega Sonata 2.4, desarrollado por AIQLick AB, una empresa sueca centrada en herramientas de reclutamiento. El modelo parte de una arquitectura Qwen3.5 (según el tag `qwen3_5`) con 9.409.813.744 parámetros totales y está especializado en el dominio de recursos humanos: currículums, ofertas de empleo y documentos de selección de personal. Esta build AWQ en formato compressed-tensors W4A16 es la que AIQLick sirve a sus usuarios en producción.

La relevancia de esta ficha es doble. Por un lado, documenta una cuantización INT4 con group size 128 y calibración con 256 filas de hasta 2.048 tokens, pensada para servir el modelo en vLLM 0.28 o superior con una ventana de contexto de 32.768 tokens. Por otro, expone con transparencia poco habitual las limitaciones del modelo base: datos de entrenamiento no publicados que incluyen datos personales reales, uso de modelos docentes con licencias restrictivas y un benchmark interno filtrado en el conjunto de entrenamiento.

El modelo es multimodal (pipeline `image-text-to-text`), soporta tool calling y modo de razonamiento con etiquetas think, y solo cubre sueco e inglés. La licencia es Apache 2.0, aunque las condiciones de los modelos docentes y la normativa europea de IA de alto riesgo en empleo condicionan su uso responsable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (tag `qwen3_5`), con capas de predicción multi-token |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuración de servicio recomendada con `--max-model-len 32768`) |
| Tipos de cuantización | INT4 W4A16, group size 128, simétrica (AWQ vía `llmcompressor` 0.14); `lm_head`, `embed_tokens`, capas de predicción multi-token y lineales con ancho no divisible por 128 permanecen en BF16 |
| Idiomas soportados | sueco (sv) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (repo de 8,3 GB; build de aproximadamente 7,75 GiB) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5, un transformer multimodal con capacidad de procesar texto e imágenes (pipeline `image-text-to-text`) e incluye capas de predicción multi-token que se mantienen en BF16 tras la cuantización. La build AWQ se generó con `llmcompressor` 0.14 usando 256 filas de calibración de hasta 2.048 tokens, renderizadas con la plantilla de chat del modelo. La cuantización aplica INT4 simétrico con group size 128 a las capas lineales compatibles.

Los datos de entrenamiento del modelo base no se publican, pero la model card detalla su composición: CV sintéticos, ofertas de empleo y documentos de RR. HH. generados para el proyecto, datasets de licencia abierta (JobTech Sweden CC0, Djinni MIT, resume-atlas MIT, Resume-Dataset Apache 2.0, EMSCAD CC0, frases de habilidades ESCO y TechWolf CC BY 4.0) y CV y ofertas reales de la plataforma AIQLick y de una colección sueca de CV. Las respuestas del conjunto supervisado fueron escritas por modelos abiertos ejecutados por el equipo (Qwen3.8-27B, gpt-oss-120b, DeepSeek e Inkling-2-Mini), versiones anteriores de Sonata, personas, datasets públicos y 70 filas escritas a mano por un modelo Claude. El segundo run de refuerzo incluyó 3.150 prompts, de los cuales 2.105 (dos tercios) son ítems del benchmark interno Vega Bench, lo que invalida ese benchmark como test para este modelo. IFEval e IFBench no se usaron en entrenamiento.

## Capacidades

- Generación de texto conversacional en sueco e inglés, con modo de razonamiento activable mediante etiquetas think.
- Procesamiento de imágenes junto a texto (image-text-to-text), útil para currículums escaneados o capturas de ofertas de empleo.
- Tool calling y function calling: la model card confirma una llamada a herramienta correcta en la prueba de humo con razonamiento activado.
- Comprensión y extracción de información de documentos de RR. HH.: CV, ofertas de empleo, correos y textos de selección.
- Razonamiento multi-paso dentro de la ventana de 32.768 tokens.
- Capacidades multilingües limitadas a sueco e inglés; no cubre castellano ni otras lenguas.
- Predicción multi-token en BF16, lo que puede acelerar la decodificación especulativa en servidores compatibles.

## Casos de uso

- Extracción estructurada de CV: el modelo puede recibir un currículum (texto o imagen) y devolver campos normalizados como experiencia, formación y habilidades, apoyándose en su entrenamiento específico sobre documentos de reclutamiento y en la ventana de 32.768 tokens para documentos largos.
- Redacción de ofertas de empleo: genera borradores de anuncios en sueco o inglés a partir de una descripción de puesto, con estilo consistente con el corpus de ofertas usado en entrenamiento.
- Parser de correos de candidatos: con tool calling puede clasificar respuestas de candidatos y extraer datos de contacto o disponibilidad, integrándose en un flujo de selección con validación humana.
- Asistente conversacional interno para reclutadores: responde preguntas sobre políticas de RR. HH. o sobre documentos cargados en contexto, con razonamiento multi-paso para consultas que requieren comparar varios documentos.
- Preprocesado de pipelines de matching: genera resúmenes y representaciones textuales de CV y ofertas que alimentan un sistema de búsqueda o ranking posterior, sin que el modelo tome la decisión final.
- Análisis de imágenes de documentos: al ser image-text-to-text, puede procesar capturas o escaneos de CV y ofertas sin un paso OCR separado, útil en flujos de digitalización.
- Servicio de alto rendimiento en vLLM: con la build AWQ se puede desplegar en una A100 con un throughput medido en la generación anterior de la misma arquitectura y tamaño (145 tokens/s por petición, 1.469 con 16 concurrentes), adecuado para cargas de back-office con muchos usuarios simultáneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta build. La model card indica explícitamente que la calidad de esta cuantización no se ha medido y que no se ha realizado una comparación emparejada BF16 frente a INT4 para esta release. Para una versión anterior, la build de 4 bits obtuvo 58,4 en HR-Bench frente a 64,4 de BF16, por lo que es plausible una brecha de varios puntos. El benchmark interno Vega Bench quedó contaminado en el último run de entrenamiento y no sirve como referencia.

Datos de rendimiento del servicio (medidos en la build de Sonata 2.1 de la misma arquitectura y tamaño, no en esta release):

| Plataforma | Throughput 1 petición | Throughput 16 concurrentes |
|---|---|---|
| A100 | 145 tokens/s | 1.469 tokens/s |
| RTX 5080 (kernels Marlin) | 129 tokens/s | 1.639 tokens/s |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 8,3 GB y la build pesa aproximadamente 7,75 GiB, por lo que con la ventana completa de 32.768 tokens conviene reservar 16-24 GB de VRAM según el tamaño de lote y la caché KV.
- GPU recomendadas: A100 para producción con concurrencia alta; RTX 5080 y GPUs consumer de 16 GB o más para despliegues pequeños, ya que la model card reporta kernels Marlin funcionando en RTX 5080.
- Cabe en GPU consumer: sí, en tarjetas con al menos 16 GB de VRAM; con 12 GB sería necesario reducir `--max-model-len`.
- Opciones de despliegue: vLLM 0.28 o superior con `vllm serve aiqlick-ab/vega-sonata-2.4-awq --max-model-len 32768`; el formato compressed-tensors W4A16 es compatible con el ecosistema vLLM. No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: el arranque en vLLM 0.28 tardó 345 s. Los datos de tokens/s de la tabla anterior corresponden a Sonata 2.1 y no se han re-medido para esta build.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Vega Sonata 2.4 AWQ | 9,4 B | 32.768 | sv, en | Apache 2.0 | Especializado en RR. HH., multimodal, cuantización INT4 W4A16 |
| Qwen3.5 (familia base) | no disponible | no disponible | multilingüe | según variante | Arquitectura de referencia del modelo; capacidades generales, sin especialización en reclutamiento |
| Vega Base 2.1 | 0,8 B | no disponible | sv, en | no disponible | Hermano pequeño de la familia, usado en la prueba de extracción de datos personales |

No se dispone de datos de benchmarks comparativos publicados para esta build, por lo que la comparación se limita a parámetros, contexto, licencia y especialización. Cualquier comparación de calidad con modelos de tamaño similar queda pendiente de medición.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha realizado ninguna evaluación de equidad demográfica. El modelo refleja el lenguaje, el formato y los estereotipos de los CV, ofertas y respuestas docentes de su corpus de entrenamiento.
- Riesgo de alucinación: puede afirmar hechos que no están en la entrada; hay que validar la salida contra el documento fuente.
- Inyección de prompts: los CV, correos y ofertas los escriben terceros y pueden contener instrucciones maliciosas; nunca se debe permitir que la salida del modelo desencadene acciones sin validación y aprobación humana.
- Privacidad: los datos de entrenamiento incluyen datos personales reales (nombres, correos, teléfonos) y este modelo no se ha probado para extracción de datos de entrenamiento. En el hermano de 0,8 B se recuperaron direcciones de correo exactas en 111 de 446 documentos cuando el texto las delataba. No usarlo para intentar recuperar datos personales.
- Benchmark contaminado: dos tercios de los prompts del segundo run de refuerzo son ítems del benchmark interno Vega Bench, retirado como test para este modelo.
- Restricciones de licencia: aunque la licencia del modelo es Apache 2.0, las condiciones de los modelos docentes pueden restringir usos; en particular, la licencia de Inkling-2-Mini incluye una política de uso aceptable sobre decisiones automatizadas de empleo.
- Regulación: el reclutamiento es un área de alto riesgo bajo el reglamento europeo de IA (empleo). El modelo es un componente, no un decisor: no clasificar, rechazar ni puntuar a personas solo a partir de su salida, mantener supervisión humana y conservar registros.
- Idiomas: solo sueco e inglés; no hay soporte de castellano.
- Calidad de la cuantización: no medida para esta release; la brecha frente a BF16 podría ser de varios puntos, según la evidencia de la versión anterior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aiqlick-ab/vega-sonata-2.4-awq
- Modelo base: https://huggingface.co/aiqlick-ab/vega-sonata-2.4
- JobTech Sweden (datos CC0): https://jobtechdev.se
- ESCO, Comisión Europea (datos CC BY 4.0): https://esco.ec.europa.eu
- TechWolf (datos CC BY 4.0): https://techwolf.ai
- vLLM (servidor compatible): https://github.com/vllm-project/vllm
- llmcompressor (herramienta de cuantización): https://github.com/vllm-project/llm-compressor
