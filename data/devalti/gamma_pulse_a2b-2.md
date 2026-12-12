# DevAlti/Gamma_Pulse_A2B

## Resumen

Gamma Pulse A2B es un ajuste fino de tipo instructivo y conversacional derivado de `google/gemma-4-E2B-it`, desarrollado por Gamma Labs y publicado en Hugging Face bajo el identificador `DevAlti/Gamma_Pulse_A2B`. El modelo se distribuye empaquetado como GGUF cuantizado en Q4_K_M (unos 3,17 GiB) para despliegue local y en dispositivos de borde, y conserva las capacidades generales de razonamiento e instrucción de su base mientras alinea el tono, la persona y las reglas de divulgación con los estándares de la marca.

El objetivo declarado del ajuste es reforzar el comportamiento conversacional en cuatro frentes concretos: identidad y atribución claras (se identifica como Gamma Pulse A2B, de Gamma Labs, y facilita el sitio oficial), saludos cálidos sin filtrar contexto de ubicación ni asumir datos personales, prohibición de inventar el nombre del usuario cuando no se ha proporcionado, y divulgación controlada de la ubicación del creador (Katmandú, Nepal) solo ante preguntas explícitas sobre el origen o el laboratorio.

Con 4.628.569.635 parámetros reales según los safetensors del repositorio y un tamaño total de repo de 17,1 GB (que incluye varias cuantizaciones además del Q4_K_M), el modelo se sitúa en la gama de modelos pequeños con foco en asistencia general y despliegue ligero. La información pública disponible es escasa: no se detallan la longitud de contexto, los idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de `google/gemma-4-E2B-it` (detalle de capas y atención no disponible) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repo incluye safetensors y otras variantes GGUF (17,1 GB en total) |
| Idiomas soportados | Ingles (segun la model card); resto no disponible |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 de Google en su variante E2B, ajustado por Gamma Labs mediante instrucciones. La model card indica que el ajuste se realizó sobre el conjunto de datos `gamma_pulse_1000.jsonl`, orientado a imponer un comportamiento conversacional consistente: identidad y atribución, saludos sin filtrado de contexto, no invención de nombres de usuario y control de la divulgación de ubicación. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO.

No se documentan innovaciones arquitectónicas propias ni detalles sobre mecanismos de atención, decodificación especulativa u otras optimizaciones. El repositorio incluye código personalizado (`custom_code`), lo que implica que la carga del modelo puede requerir `trust_remote_code` y revisión previa del código incluido antes de ejecutarlo en producción.

## Capacidades

- Generación de texto conversacional e instrucciones de propósito general, heredadas de la base Gemma 4 E2B-it.
- Razonamiento general y respuesta a preguntas cotidianas.
- Identidad controlada: se presenta como Gamma Pulse A2B, de Gamma Labs, y facilita `https://gammalabs.pages.dev/` cuando se le pregunta por su identidad o enlaces del proyecto.
- Saludos y respuestas sociales sin asumir datos personales del usuario ni filtrar contexto de ubicación.
- Restricción explícita de no inventar el nombre del usuario cuando no se ha indicado.
- Divulgación de ubicación (Katmandú, Nepal) solo ante preguntas explícitas sobre el creador, el laboratorio o el origen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card declara únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de marca: el ajuste impone una persona y reglas de divulgación consistentes, por lo que encaja en productos donde la identidad del asistente y la atribución al laboratorio deben ser predecibles en cada respuesta.
- Despliegue local en equipos de desarrollo: el GGUF Q4_K_M de ~3,17 GiB permite ejecutar el modelo en portátiles y estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, útil para prototipar asistentes sin depender de la nube.
- Asistencia general en el borde: por su tamaño contenido, puede integrarse en aplicaciones de escritorio o dispositivos con recursos limitados para tareas de respuesta a preguntas y conversación cotidiana.
- Chatbot de atención inicial: puede gestionar saludos y primeras interacciones sin asumir datos personales del usuario ni solicitar información sensible, reduciendo riesgos de filtración en el primer contacto.
- Base para ajustes de marca adicionales: al ser un fine-tune instructivo sobre Gemma 4 E2B-it, sirve como punto de partida para equipos que quieran imponer su propia persona y reglas de divulgación con un conjunto de datos pequeño y controlado.
- Evaluación de guardrails conversacionales: sus reglas explícitas de identidad, nombres y ubicación lo convierten en un banco de pruebas para medir el cumplimiento de políticas de comportamiento en modelos pequeños.
- Prototipos de asistentes en inglés: dado que la model card solo declara inglés, es adecuado para demos y productos orientados a ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 3-4 GB para la cuantización Q4_K_M (~3,17 GiB de pesos más overhead de contexto y KV cache); las variantes de mayor precisión del repo (hasta 17,1 GB en total) requieren más memoria.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) para el Q4_K_M; para variantes sin cuantizar se recomiendan GPUs de 16-24 GB o superiores (A100, H100) si se busca throughput alto.
- Cabe en GPU consumer: sí, el Q4_K_M está diseñado para ello; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta `ollama` en el repo) y otros runners compatibles con GGUF; los safetensors requieren cargadores que soporten el código personalizado del modelo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gamma Pulse A2B | 4.628.569.635 | no disponible | Gemma | GGUF y safetensors en HF | Fine-tune conversacional de Gemma 4 E2B-it con guardrails de marca |
| google/gemma-4-E2B-it | no disponible (base E2B) | no disponible | Gemma | HF | Modelo base instructivo del que deriva Gamma Pulse A2B |
| Otros fine-tunes de Gemma 4 E2B | no disponible | no disponible | Gemma | HF | Alternativas de la misma familia; datos concretos no disponibles |

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está documentado y puede degradarse respecto a la base.
- Contexto: la longitud de contexto no está especificada, lo que impide planificar conversaciones largas o tareas de recuperación con ventanas amplias.
- Alucinación: como todo modelo de lenguaje de este tamaño, puede generar información incorrecta; las reglas de identidad y ubicación reducen ciertos errores, pero no eliminan el riesgo general.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Gemma 4, hereda los sesgos de su base y de los datos de ajuste, no auditados públicamente.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que imponen obligaciones y restricciones de uso que deben revisarse antes de desplegar en producción.
- Código personalizado: el repo incluye `custom_code`, por lo que la carga requiere `trust_remote_code`; conviene auditar el código antes de ejecutarlo.
- Datos de entrenamiento: el ajuste se realizó sobre `gamma_pulse_1000.jsonl`, un conjunto no publicado; no se puede verificar su composición ni su calidad.
- Madurez: el modelo tiene pocas descargas y likes, y no hay benchmarks ni evaluaciones independientes que respalden su calidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevAlti/Gamma_Pulse_A2B
- Sitio oficial de Gamma Labs: https://gammalabs.pages.dev/
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
