# dvlcry/EuroLLM-1.7B-Instruct-2512-Q8_0-GGUF

## Resumen

Este repositorio contiene una conversión a formato GGUF con cuantización Q8_0 de EuroLLM-1.7B-Instruct-2512, un modelo de lenguaje de 1.656.850.432 parámetros desarrollado por el proyecto `utter-project` y publicado originalmente por el consorcio europeo EuroLLM. La conversión la ha realizado el usuario `dvlcry` mediante el espacio `GGUF-my-repo` de ggml.ai, que emplea llama.cpp como motor de conversión. El propósito del artefacto es facilitar la ejecución local del modelo en entornos con recursos limitados sin depender de infraestructura de GPU de gama alta.

El modelo base es una variante instruct de EuroLLM orientada a generación de texto y conversación multilingüe, con cobertura declarada de 35 idiomas, incluidas las lenguas cooficiales de España (catalán, gallego), las principales lenguas europeas occidentales y orientales, y también chino, ruso, coreano, japonés, árabe e hindi. Su relevancia actual radica en que ofrece una alternativa europea y de licencia permisiva (Apache 2.0) para despliegue local en entornos de desarrollo, prototipado y aplicaciones de baja latencia en CPU o GPU de consumo, sin requerir cuotas de APIs comerciales ni servicios en la nube.

Al tratarse de una cuantización Q8_0 de un modelo de 1,7 mil millones de parámetros, el repositorio ocupa 1,8 GB y puede ejecutarse mediante llama.cpp, llama-cli, llama-server o bindings compatibles. Esta ficha describe las características del artefacto GGUF publicado; para detalles completos de entrenamiento, arquitectura interna y evaluación, se recomienda consultar la model card del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base EuroLLM-1.7B-Instruct-2512; no se detalla en la información disponible si emplea atención lineal u otras variantes) |
| Parametros totales | 1.656.850.432 (según metadatos del Hub para los pesos completos) |
| Parametros activos | No aplica: no es MoE según la información disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q8_0 (formato GGUF); consultar el repo del modelo base para otras cuantizaciones |
| Idiomas soportados | 35 idiomas: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el repo del modelo base) |

## Arquitectura y entrenamiento

El artefacto publicado es una conversión GGUF del modelo `utter-project/EuroLLM-1.7B-Instruct-2512`, llevada a cabo con llama.cpp a través del espacio `GGUF-my-repo` de ggml.ai. La conversión no modifica los pesos ni el procedimiento de entrenamiento del modelo original; únicamente cambia el formato de almacenamiento de safetensors a GGUF y aplica la cuantización Q8_0, que reduce cada peso a 8 bits con un factor de escala por bloque. Esta cuantización sacrifica mínimamente calidad respecto a fp16 (típicamente pérdidas marginales en tareas de generación) a cambio de una reducción de tamaño del orden de cuatro veces respecto a fp16, lo que permite almacenar el modelo en aproximadamente 1,8 GB.

El modelo base, EuroLLM-1.7B-Instruct-2512, pertenece a la familia EuroLLM financiada por el proyecto europeo del mismo nombre. Según los metadatos disponibles, es un transformer con alrededor de 1,66 mil millones de parámetros entrenado para instrucciones y conversación multilingüe. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, de la composición del dataset, ni de si se aplicaron técnicas de RLHF, DPO o instruct tuning específicas. Tampoco se detalla si emplea innovaciones como decodificación especulativa, atención lineal o variantes híbridas. Para obtener esa información, es necesario consultar la model card del modelo base original.

## Capacidades

- Generación de texto y respuesta conversacional en modo instruct.
- Comportamiento multilingüe declarado en 35 idiomas, con especial foco en lenguas europeas y en lenguas cooficiales de España (catalán, gallego).
- Comprensión y redacción de contenidos en las lenguas principales del marco europeo e internacional cubiertas por el modelo.
- Capacidad de seguir instrucciones en formato conversacional, según el sufijo "Instruct" del modelo base.
- No se documenta soporte explícito de tool calling, function calling ni reasoning multi-paso en la información disponible.
- No se documenta soporte de visión, audio, ni modo de razonamiento extendido (thinking).
- No se documentan capacidades específicas de generación de código o matemáticas por encima de lo esperable en un modelo base de 1,7 B.

## Casos de uso

- Asistente conversacional local en portátil o equipo de escritorio: la cuantización Q8_0 permite cargar el modelo en aproximadamente 1,8 GB de memoria, de modo que puede ejecutarse en un portátil moderno con llama-cli o llama-server para asistentes offline en idioma español o catalán.
- Generación de resúmenes y reescritura de textos multilingües en aplicaciones de back office: el modelo cubre lenguas europeas relevantes (es, fr, it, pt, de, nl) y puede integrarse en pipelines de procesamiento documental interno sin dependencia de APIs de nube.
- Atención al cliente en lenguas minoritarias o regionales: gracias a su cobertura declarada de catalán, gallego, gaélico, maltés o estonio, puede servir como base para bots de primera línea en administraciones públicas o empresas con públicos regionales.
- Clasificación y filtrado de contenidos en múltiples idiomas: el modelo puede usarse para etiquetar, moderar o enrutar textos en los 35 idiomas soportados antes de pasarlos a sistemas especializados.
- Prototipado de aplicaciones de IA en entornos con restricciones de presupuesto o privacidad: al ser Apache 2.0 y ejecutarse localmente vía llama.cpp, es adecuado para POCs donde no se pueda enviar datos a terceros.
- Evaluación comparativa de modelos europeos: investigadores que estudien modelos abiertos europeos pueden cargar esta cuantización para pruebas de comportamiento rápidas en CPU sin requerir GPU dedicada.
- Integración en herramientas de línea de comandos y scripts: llama-cli con `--hf-repo` permite incorporar generación de texto en utilidades de shell en equipos locales, útil para automatizaciones de bajo volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No se dispone en los datos proporcionados de puntuaciones MMLU, HumanEval, GSM8K ni de evaluaciones comparativas del modelo base o de la cuantización Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia con Q8_0: aproximadamente 1,8-2,2 GB de memoria para cargar los pesos, más overhead de contexto (clave/valor) que crece con la longitud de la secuencia; el repositorio ocupa 1,8 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (GTX 1660, RTX 3050, RTX 4060, RTX 4090) puede ejecutar el modelo en GPU; en GPU de gama alta (A100, H100) el modelo es muy pequeño y quedará limitado por overhead de kernel más que por memoria.
- Cabe en GPU de consumo: sí, en GPUs con al menos 3-4 GB de VRAM libres; también funciona en CPU en equipos con 4 GB de RAM disponibles o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF (Ollama, LM Studio, kobold.cpp, entre otros) según la compatibilidad del archivo. No se recomienda vLLM ni TGI para este artefacto GGUF, ya que están orientados a safetensors y pesos sin cuantizar.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo de 1,7 B en Q8_0, los tiempos esperados en CPU son del orden de decenas de tokens por segundo en hardware moderno, pero no se aporta medición oficial.

## Comparativa con modelos similares

No se dispone de tabla comparativa con datos verificados en la información proporcionada. Como referencia cualitativa de la misma categoría (modelos abiertos pequeños, ~1-2 B, multilingües o europeos), podrían considerarse alternativas como las familias Qwen2.5-1.5B-Instruct, Llama 3.2-1B-Instruct o SmolLM2-1.7B-Instruct, pero no hay en este repositorio ni en la model card datos de rendimiento que permitan compararlas con rigor.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EuroLLM-1.7B-Instruct-2512 (esta ficha) | ~1,66 B | no disponible | Apache 2.0 | GGUF Q8_0 en este repo |
| Qwen2.5-1.5B-Instruct | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Llama 3.2-1B-Instruct | no disponible en esta ficha | no disponible | no disponible | no disponible |
| SmolLM2-1.7B-Instruct | no disponible en esta ficha | no disponible | no disponible | no disponible |

La comparación rigurosa queda pendiente de una búsqueda externa no disponible en el contexto actual.

## Limitaciones y advertencias

- El artefacto es una conversión comunitaria realizada con el espacio `GGUF-my-repo`; no es una publicación oficial del equipo de EuroLLM. La calidad del resultado depende de la herramienta de conversión y de la configuración aplicada.
- La cuantización Q8_0 introduce una pérdida pequeña pero no nula de calidad respecto a los pesos fp16/bf16 del modelo base; para cargas críticas conviene validar frente al modelo original.
- Modelo de 1,7 B parámetros: la cobertura de conocimiento y el razonamiento complejo son limitados; es habitual que falle en tareas de matemáticas, código y razonamiento encadenado largo.
- Riesgo de alucinación propio de modelos instruct pequeños; conviene añadir filtros o verificación en producción.
- La longitud de contexto no está documentada en la información disponible; no se debe asumir una ventana amplia sin comprobarla en el modelo base.
- Aunque la licencia declarada es Apache 2.0, conviene verificar los términos exactos en la model card del modelo base antes de uso comercial; este repositorio GGUF hereda la licencia del modelo original.
- El modelo no documenta soporte de tool calling, visión, audio ni modo thinking, por lo que no debe asumirse capacidad de agentes complejos sin evaluación previa.
- El repositorio no presenta descargas ni likes (0 y 0 en el momento de la consulta); se trata de una conversión recién publicada sin evidencia pública de uso aún.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/dvlcry/EuroLLM-1.7B-Instruct-2512-Q8_0-GGUF
- Modelo base original: https://huggingface.co/utter-project/EuroLLM-1.7B-Instruct-2512
- Espacio GGUF-my-repo empleado para la conversión: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
