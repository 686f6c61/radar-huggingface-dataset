# Lauro00000/loudflow-pocket-tts-onnx

## Resumen

Loudflow-pocket-tts-onnx es una exportación a ONNX con cuantización int8 de kyutai/pocket-tts, un modelo de síntesis de voz (text-to-speech) desarrollado originalmente por Kyutai Labs. El artefacto lo publica el usuario Lauro00000 y no introduce ningún reentrenamiento: se limita a convertir los pesos originales a formato ONNX y aplicar cuantización dinámica int8 por canal, lo que facilita su despliegue en entornos de inferencia que no soportan de forma nativa safetensors o PyTorch.

El paquete contiene doce bundles organizados por idioma: seis de la variante estándar (`german_2026-10`, `english_2026-09`, `french_2026-10`, `italian_2026-10`, `spanish_2026-10`, `portuguese_2026-10`) y seis de la variante de 24 capas (`english_ql_2026-11`, `german_ql_2026-11`, `french_ql_2026-11`, `spanish_ql_2026-11`, `italian_ql_2026-11`, `portuguese_ql_2026-11`). Cada bundle incluye además un grafo `flow_lm_main_lean_int8.onnx` reconstruido manualmente con los mismos pesos cuantizados.

La relevancia de este artefacto es práctica: permite ejecutar un TTS multilingüe de Kyutai en runtimes ONNX (ONNX Runtime, servidores compatibles, despliegues en CPU) con un peso total de repositorio de 5,2 GB. No obstante, el propio autor lo describe como un artefacto de compilación interno, sin soporte ni garantía de estabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de síntesis de voz de Kyutai; estructura interna no detallada en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinámica por canal (dynamic per-channel quantization) |
| Idiomas soportados | Alemán, inglés, francés, italiano, español y portugués (un bundle por idioma); el campo de idioma del repositorio declara únicamente `de` |
| Licencia | CC BY 4.0 (heredada de kyutai/pocket-tts, © Kyutai Labs) |
| Formato de pesos | ONNX (`.onnx`), incluido `flow_lm_main_lean_int8.onnx` en cada bundle |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. El artefacto es una conversión del modelo kyutai/pocket-tts en la revisión `3e82814a68665eec246ff649b14c71331f955c06`, tomando los pesos de `languages/<language>/model.safetensors`. La conversión se realizó con la herramienta `lookbe/pocket-tts-onnx-export` en la revisión `2b25e5a`, usando la opción `--legacy_kv_cache`, seguida de cuantización int8 dinámica por canal.

Los bundles de 24 capas añadidos el 2026-11-12 corresponden a los modelos de 24 capas de Kyutai (`languages/english_2026-09_24l`, `german_24l`, `french_24l`, `spanish_24l`, `italian_24l`, `portuguese_24l`) en las revisiones fijadas en las configuraciones de pocket-tts 4.0.1, convertidos con el mismo exportador y las mismas opciones. El autor indica que las comprobaciones de paridad del exportador pasaron. En ningún caso hubo reentrenamiento: los únicos cambios son la conversión de formato y la cuantización. Cada bundle incorpora además un grafo `flow_lm_main_lean_int8.onnx` reconstruido a mano a partir del mismo `flow_lm_main`, con pesos cuantizados idénticos.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, en seis idiomas: alemán, inglés, francés, italiano, español y portugués.
- Dos variantes por idioma: la estándar y la de 24 capas, esta última presumiblemente con mayor capacidad aunque no se documentan diferencias de calidad.
- Ejecución mediante ONNX Runtime, lo que permite inferencia en CPU y en entornos sin PyTorch.
- Cuantización int8 que reduce el peso y acelera la inferencia en hardware sin aceleración específica.
- No se documentan capacidades de clonación de voz, control de estilo, tool calling, razonamiento multi-paso ni otras funciones adicionales en la información disponible.

## Casos de uso

- Lectura de artículos y documentos en aplicaciones de accesibilidad: el modelo convierte texto a voz en seis idiomas, y la variante ONNX int8 permite ejecutarlo en dispositivos sin GPU dedicada, lo que resulta adecuado para lectores de pantalla y herramientas de apoyo.
- Generación de audiolibros y pódcast automatizados: la disponibilidad de un bundle por idioma permite producir narraciones en alemán, inglés, francés, italiano, español o portugués seleccionando el grafo correspondiente, sin necesidad de infraestructura de GPU.
- Integración en asistentes de voz y sistemas de respuesta por voz (IVR): al ejecutarse sobre ONNX Runtime, puede incorporarse a servicios backend que ya usan este runtime para otros modelos, reduciendo la complejidad del stack.
- Localización de contenido multimedia: la cobertura de seis idiomas europeos permite doblar o generar pistas de voz para vídeos y cursos sin depender de un servicio de TTS en la nube.
- Prototipado rápido de interfaces conversacionales: el formato ONNX y la cuantización int8 permiten desplegar el modelo en contenedores ligeros o en equipos de desarrollo sin GPU, lo que agiliza la experimentación.
- Generación de avisos y mensajes pregrabados en sistemas embebidos o de kiosco: la inferencia en CPU con pesos int8 hace viable sintetizar mensajes cortos en tiempo casi real en hardware modesto.
- Evaluación comparativa de exportaciones ONNX frente al modelo original: útil para equipos que quieran medir la pérdida de calidad introducida por la cuantización int8 antes de adoptar el formato en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente menciona que las comprobaciones de paridad del exportador pasaron, sin aportar métricas objetivas de calidad de audio, latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de un modelo ONNX int8, puede ejecutarse en CPU; el peso total del repositorio es de 5,2 GB repartido entre doce bundles, por lo que cada bundle individual ocupa una fracción de esa cifra.
- GPU recomendadas: no disponibles. No se documentan requisitos de GPU específicos; la naturaleza ONNX del artefacto sugiere que el objetivo es la inferencia en CPU o en GPUs genéricas mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: no confirmada. Dado el tamaño del repositorio y la cuantización int8, es plausible que cada bundle quepa en GPUs de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: ONNX Runtime (principal), así como servidores de inferencia compatibles con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos sobre modelos comparables de TTS multilingüe ni métricas que permitan una comparación objetiva.

## Limitaciones y advertencias

- El autor califica el artefacto como una compilación interna sin soporte ni promesa de estabilidad: los archivos pueden moverse o desaparecer.
- No se han publicado métricas de calidad de audio ni comparaciones con el modelo original, por lo que se desconoce el impacto real de la cuantización int8.
- El campo de idioma del repositorio declara únicamente `de` (alemán), aunque la model card describe bundles para seis idiomas; esta discrepancia puede afectar a la indexación y a la selección automática del modelo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo TTS, el riesgo principal es la pronunciación incorrecta o la generación de prosodia inadecuada, no la fabricación de contenido factual.
- Licencia CC BY 4.0: permite uso comercial siempre que se atribuya a Kyutai Labs; es obligatorio creditar al autor original de los pesos.
- La variante de 24 capas se añadió posteriormente y no se detallan sus diferencias de rendimiento frente a la estándar.
- Al ser una conversión de terceros, no existe garantía de que los pesos cuantizados reproduzcan fielmente el comportamiento del modelo original en todos los casos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lauro00000/loudflow-pocket-tts-onnx
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Exportador utilizado: https://github.com/lookbe/pocket-tts-onnx-export
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
