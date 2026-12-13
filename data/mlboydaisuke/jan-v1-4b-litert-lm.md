# mlboydaisuke/Jan-v1-4B-LiteRT-LM

## Resumen

Jan-v1-4B-LiteRT-LM es una conversión del modelo Jan-v1-4B (desarrollado por JanHQ) al formato `.litertlm` de LiteRT-LM, la librería de inferencia de Google optimizada para ejecución en dispositivos (on-device). El autor de la conversión es el usuario de Hugging Face mlboydaisuke. El modelo base Jan-v1-4B es un modelo de generación de texto de 4.000 millones de parámetros con modo de razonamiento (thinking), y esta versión lo empaqueta en un único fichero de 2,68 GB cuantizado a int4 para su despliegue en Android.

La relevancia de esta ficha radica en que ejemplifica el flujo de trabajo para llevar un modelo de razonamiento de tamaño medio a un teléfono móvil mediante LiteRT-LM, sin servidores ni GPU dedicadas. El autor documenta pruebas sobre un Galaxy S26 (CPU) con LiteRT-LM v0.19.0, obteniendo 8/8 respuestas correctas en un conjunto de preguntas de control y una velocidad de decodificación de 5,76 tok/s.

No obstante, la información publicada es muy escasa: no se detallan arquitectura, datos de entrenamiento, benchmarks estándar ni idiomas soportados del modelo base. Esta ficha refleja únicamente lo que el autor y la model card proporcionan, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Jan-v1-4B; probablemente transformer, sin confirmar en la informacion) |
| Parametros totales | 4B (según nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (receta `int4` de hf-to-litertlm) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero `Jan-v1-4B_int4.litertlm` de 2.684.415.840 bytes |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Jan-v1-4B ni su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo único que se indica es que se trata de un modelo de razonamiento ("thinking model"): genera un razonamiento interno antes de emitir la respuesta final, y la herramienta `litert_lm_main` imprime únicamente la respuesta, de modo que esta aparece tras una pausa.

La conversión se realizó con la herramienta `hf-to-litertlm` (repositorio de john-rocky) a partir de `janhq/Jan-v1-4B` en la revisión `3a6fedb2f282`, aplicando la receta `int4`. El resultado es un único fichero `.litertlm` con sha256 `a55969031fd61f798a56ccdfca6a147f5d0c7b089e5eca8cefe0464beb684dd6`. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá del propio formato LiteRT-LM y la cuantización int4.

## Capacidades

- Generación de texto con modo de razonamiento previo a la respuesta (etiquetas think internas, no mostradas por `litert_lm_main`).
- Razonamiento aritmético básico: el conjunto de control incluye la pregunta "17 + 25", respondida correctamente.
- Ejecución on-device en Android mediante LiteRT-LM (backend CPU y, según el autor, también carga en GPU aunque solo se puntuaron las respuestas en CPU).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades especiales (visión, audio): no disponible en la información.

## Casos de uso

- Asistente de razonamiento offline en Android: el modelo puede ejecutarse íntegramente en el teléfono con LiteRT-LM, sin conexión a red, resolviendo preguntas de cálculo y razonamiento breve; encaja por su tamaño de 4B en int4 y su fichero único de 2,68 GB.
- Pruebas de concepto de IA on-device: sirve para validar pipelines de despliegue LiteRT-LM en dispositivos reales (por ejemplo, Galaxy S26) antes de invertir en modelos mayores.
- Aplicaciones de privacidad estricta: al no requerir servidor, los datos del usuario permanecen en el dispositivo; adecuado para prototipos donde la confidencialidad es prioritaria.
- Evaluación comparativa de recetas de cuantización: la receta `int4` documentada permite reproducir la conversión con `hf-to-litertlm` y comparar calidad frente a otras cuantizaciones.
- Educación y demos de modelos de razonamiento: útil para mostrar en un taller cómo un modelo "piensa" antes de responder y cómo se gestiona la latencia en móvil.
- Integración en apps Android mediante ADB y `litert_lm_main`: el flujo documentado (push del fichero a `/data/local/tmp/llm` y ejecución con `--backend=cpu`) facilita pruebas rápidas en dispositivos de desarrollo.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| 8 preguntas cortas con respuesta conocida, CPU Linux, tras la conversión | 8/8 correctas (mínimo exigido: 6) |
| Las mismas 8 preguntas, CPU Galaxy S26 | 8/8 correctas (mínimo exigido: 6) |
| Velocidad en Galaxy S26 CPU (prefill) | 16,82 tok/s (165 tokens) |
| Velocidad en Galaxy S26 CPU (decode) | 5,76 tok/s (2.151 tokens) |
| Respuesta larga de 2.151 tokens en Galaxy S26 CPU | 6 min 13 s (límite de 10 min por respuesta en LiteRT-LM v0.19.0) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario documentado (ejecución en CPU de móvil); el fichero int4 ocupa 2,68 GB en almacenamiento.
- GPU recomendadas: no disponible; el autor solo confirma que el fichero carga y responde en backend GPU, sin cifras de rendimiento.
- ¿Cabe en GPU de consumo? No hay datos publicados al respecto; el formato `.litertlm` está orientado a LiteRT-LM en dispositivos, no a GPUs de escritorio.
- Opciones de despliegue: LiteRT-LM v0.19.0 (`litert_lm_main` compilado para arm64 Android), con backends `--backend=cpu` y `--backend=gpu`.
- Latencia y throughput: en Galaxy S26 CPU, prefill de 16,82 tok/s y decode de 5,76 tok/s; una respuesta de 2.151 tokens tarda 6 min 13 s. En Linux CPU no se publican cifras de velocidad, solo la corrección 8/8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jan-v1-4B-LiteRT-LM (esta ficha) | 4B (según nombre) | no disponible | `.litertlm` int4 | Apache-2.0 | Hugging Face |
| janhq/Jan-v1-4B (modelo base) | 4B (según nombre) | no disponible | no disponible en la información | Apache-2.0 | Hugging Face |
| Alternativas on-device comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta arquitectura, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Modelo de razonamiento con latencia alta: la respuesta llega tras una pausa y, en el caso documentado, una respuesta de 2.151 tokens tardó 6 min 13 s en un Galaxy S26 CPU; el límite de 10 minutos por respuesta de LiteRT-LM v0.19.0 puede truncar respuestas largas.
- Solo se ha probado en un dispositivo (Galaxy S26) y con una versión concreta de LiteRT-LM (v0.19.0); el rendimiento en otros móviles es desconocido.
- Las respuestas en GPU no se puntuaron; solo se validaron las de CPU, por lo que el soporte GPU es anecdótico.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4B, es esperable una fiabilidad limitada en tareas complejas, aunque no hay datos que lo confirmen.
- Sesgos conocidos: no disponible.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Jan-v1-4B y de las dependencias de LiteRT-LM.
- El conjunto de validación es mínimo (8 preguntas), insuficiente para extraer conclusiones sobre calidad general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Jan-v1-4B-LiteRT-LM
- Modelo base: https://huggingface.co/janhq/Jan-v1-4B
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
