# mradermacher/Ocean-1-4B-i1-GGUF

## Resumen

Ocean-1-4B-i1-GGUF es la colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base OceanLabs/Ocean-1-4B, un modelo de lenguaje de 4.112 millones de parámetros (4,1B) orientado a tareas de agente y conversación. El autor original es OceanLabs y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Esta versión concreta no es un modelo nuevo, sino un conjunto de pesos cuantizados en formato GGUF con calibración imatrix, pensado para ejecución local con llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que permite desplegar un modelo de 4B en hardware de consumo con un tamaño de fichero que va desde 1,3 GB en las cuantizaciones más agresivas (IQ1_S) hasta 3,5 GB en Q6_K. El repositorio ocupa 50,4 GB en total porque incluye todas las variantes de cuantización, pero el usuario descarga únicamente el fichero que necesita. Las etiquetas del modelo lo identifican como "agent" y "conversational", y el idioma declarado es únicamente inglés.

No se dispone de información sobre la longitud de contexto, la arquitectura interna ni los datos de entrenamiento en la documentación proporcionada. La model card del cuantizador es puramente operativa: describe los ficheros, sus tamaños y recomendaciones de calidad, sin entrar en detalles técnicos del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, segun tags de transformers) |
| Parametros totales | 4.112.079.360 (4,1B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q3_K_L, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con calibracion imatrix) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base OceanLabs/Ocean-1-4B en la documentación proporcionada. Los tags de Hugging Face indican que es compatible con la librería transformers y que se trata de un LLM de tipo transformer, pero no se especifica si emplea atención estándar, atención lineal, arquitectura híbrida o alguna variante MoE. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: mradermacher ha generado las variantes GGUF con calibración imatrix (importance matrix), un método que ajusta la cuantización según la importancia de cada peso medida sobre un corpus de calibración, mejorando la calidad respecto a cuantizaciones estáticas del mismo tamaño. El repositorio incluye el fichero imatrix (`Ocean-1-4B.imatrix.gguf`, 0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Existe también una colección de cuantizaciones estáticas en el repositorio mradermacher/Ocean-1-4B-GGUF.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational" del modelo.
- Orientación a tareas de agente, según la etiqueta "agent" del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- Ejecución local mediante llama.cpp y herramientas derivadas (Ollama, LM Studio, etc.).
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en inglés sobre hardware de consumo, gracias a que las cuantizaciones Q4_K_M (2,7 GB) caben en GPUs con 4-6 GB de VRAM. Adecuado para prototipos de chatbots sin dependencia de la nube.
- Agente ligero en el borde: con la etiqueta "agent" y un tamaño de 4B, puede integrarse en flujos de automatización de tareas simples (clasificación, extracción de datos, respuestas a consultas) donde no se justifica un modelo mayor.
- Despliegue en portátiles y equipos sin GPU dedicada: las variantes IQ2/IQ3 (1,5-2,1 GB) permiten inferencia en CPU con llama.cpp, útil para demos y pruebas de concepto.
- Generación de texto en pipelines de CI: al ser un modelo pequeño y con licencia Apache 2.0, puede usarse para tareas de generación de documentación, resúmenes o respuestas plantilla dentro de herramientas internas.
- Fine-tuning posterior sobre GGUF: aunque el formato GGUF está pensado para inferencia, el modelo base en safetensors (OceanLabs/Ocean-1-4B) puede ajustarse y luego cuantizarse de nuevo con el fichero imatrix incluido.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir el impacto de la cuantización en calidad y velocidad sobre una misma tarea.
- Servicio de inferencia compatible con endpoints: el tag `endpoints_compatible` sugiere que puede desplegarse en plataformas de inferencia gestionada que acepten GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF, con overhead adicional de contexto y KV cache):
  - IQ1_S (1,3 GB): ~2 GB de VRAM.
  - IQ2_M (1,7 GB): ~2,5 GB de VRAM.
  - IQ3_M (2,1 GB): ~3 GB de VRAM.
  - Q4_K_M (2,7 GB): ~3,5-4 GB de VRAM.
  - Q5_K_M (3,1 GB): ~4-4,5 GB de VRAM.
  - Q6_K (3,5 GB): ~4,5-5 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 2060) para las cuantizaciones Q4/Q5; GPUs de 8 GB o más (RTX 3070, RTX 4070) para Q6_K con contexto amplio. En entornos profesionales, A100 o H100 son sobredimensionadas para un modelo de 4B, pero permiten mayor throughput por batch.
- Cabe en GPU consumer: sí, en todas las variantes, incluidas GPUs de gama baja con 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI que acepten GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; para esos motores conviene usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia cualitativa, un modelo de 4B en Q4_K_M sobre una RTX 4090 suele superar las decenas de tokens por segundo, pero no se aportan cifras verificadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ocean-1-4B-i1-GGUF | 4,1B | no disponible | Apache 2.0 | GGUF (24 cuantizaciones) | Enfoque agente/conversacional, solo inglés |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Multilingüe, ecosistema amplio |
| Qwen2.5 3B Instruct | 3,1B | 32K | Apache 2.0 | safetensors, GGUF | Multilingüe, buen rendimiento en código |
| Phi-3.5 Mini Instruct | 3,8B | 128K | MIT | safetensors, GGUF | Razonamiento y código, multilingüe |

La comparativa se basa en categoría (modelos de 3-4B) y no en resultados medidos, ya que no hay benchmarks publicados para Ocean-1-4B en la información disponible. La principal desventaja de Ocean-1-4B frente a las alternativas es la ausencia de soporte multilingüe declarado y la falta de datos públicos sobre contexto y rendimiento.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Datos de entrenamiento y benchmarks no publicados: no es posible evaluar sesgos, calidad de razonamiento ni fiabilidad sin pruebas propias.
- Riesgo de alucinación: inherente a los LLM de este tamaño; en tareas factuales conviene validar las salidas.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 degradan notablemente la calidad (la propia model card advierte "for the desperate" en IQ1_S); para producción se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base en OceanLabs/Ocean-1-4B por si hubiera condiciones adicionales no reflejadas en la model card del cuantizador.
- Formato GGUF: no es adecuado para fine-tuning directo; para entrenamiento hay que partir del modelo base en safetensors.
- Repositorio de 50,4 GB: descargar el repo completo es innecesario; hay que seleccionar el fichero concreto.
- Sin likes ni pipeline declarado: el modelo tiene poca tracción comunitaria (0 likes, 1709 descargas), lo que reduce la disponibilidad de soporte y experiencias de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ocean-1-4B-i1-GGUF
- Modelo base: https://huggingface.co/OceanLabs/Ocean-1-4B
- Licencia del modelo base: https://huggingface.co/OceanLabs/Ocean-1-4B/blob/main/LICENSE
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Ocean-1-4B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Ocean-1-4B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
