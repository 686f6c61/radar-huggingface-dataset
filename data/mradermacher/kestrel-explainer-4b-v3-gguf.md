# mradermacher/kestrel-explainer-4b-v3-GGUF

## Resumen

kestrel-explainer-4b-v3 es un modelo de lenguaje de 4.022.468.096 parámetros (aproximadamente 4B) desarrollado por el usuario udomain, especializado en explicaciones sobre privacidad y cumplimiento normativo en el contexto de Hong Kong. Los tags del modelo (pdpo, cap486, pcpd) apuntan a su orientación hacia la legislación de protección de datos de Hong Kong: el Capítulo 486 (Personal Data (Privacy) Ordinance) y la PCPD (Privacy Commissioner for Personal Data). La versión aquí descrita es una cuantización GGUF estática producida por mradermacher, que facilita su ejecución en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base está publicado bajo licencia Apache 2.0 y soporta inglés y chino (en, zh), lo que resulta coherente con el contexto bilingüe de Hong Kong. Con 4B parámetros y un repositorio de 36,4 GB (que incluye todas las variantes de cuantización), está pensado para despliegues ligeros donde se requiera explicar conceptos regulatorios, responder preguntas sobre cumplimiento o asistir en tareas de divulgación normativa sin depender de infraestructura de gran escala.

La relevancia actual radica en la creciente demanda de asistentes especializados en cumplimiento normativo que puedan ejecutarse localmente, preservando la privacidad de los datos consultados, algo especialmente sensible cuando se trata de asesoramiento sobre protección de datos. Esta ficha cubre la versión GGUF cuantizada; los detalles de entrenamiento del modelo base no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 4.022.468.096 (~4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (transformer, MoE, híbrida u otra) en la documentación proporcionada. El modelo figura etiquetado con `library_name: transformers` y con el tag `pdpo`, que podría corresponder a una técnica de optimización de preferencias, aunque no se confirma su significado ni los detalles del proceso de alineación. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La información disponible se limita al proceso de cuantización realizado por mradermacher: cuantizaciones estáticas (no ponderadas ni con imatrix) generadas con `quantize_version: 2` y `output_tensor_quantised: 1`, a partir del modelo en formato Hugging Face. No se han publicado cuantizaciones ponderadas/imatrix por parte de este autor en el momento de la ficha.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Explicación de conceptos relacionados con privacidad y protección de datos, en particular el marco normativo de Hong Kong (Cap. 486, PCPD).
- Asistencia en tareas de cumplimiento y divulgación regulatoria (según los tags del modelo: privacy, compliance, pcpd, cap486).
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades específicas de código o matemáticas.

## Casos de uso

- Asistencia en consultas sobre la PDPO de Hong Kong: el modelo puede explicar obligaciones, principios de protección de datos y conceptos del Capítulo 486 a equipos de cumplimiento, gracias a su especialización temática reflejada en los tags.
- Formación interna en privacidad: uso como tutor conversacional para empleados que necesiten repasar conceptos de protección de datos antes de auditorías, ejecutándose localmente para no exponer material interno.
- Redacción de borradores de avisos de privacidad: generación de textos explicativos en inglés o chino que luego revisa un responsable legal, aprovechando el soporte bilingüe.
- Atención al cliente en materia de privacidad: respuestas de primer nivel sobre cómo se tratan los datos personales, con derivación a un humano para casos complejos.
- Despliegue en entornos con requisitos de soberanía del dato: al ejecutarse con llama.cpp sobre hardware modesto, permite procesar consultas sensibles sin enviar información a servicios en la nube.
- Prototipado rápido de asistentes regulatorios: las cuantizaciones Q4_K_S y Q4_K_M (2,5-2,6 GB) permiten iterar en portátiles antes de escalar a una versión mayor.
- Documentación técnica interna: generación de resúmenes explicativos sobre obligaciones de cumplimiento para wikis corporativas en inglés y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4-3,0 GB con cuantizaciones Q4 (Q4_K_S: 2,5 GB; Q4_K_M: 2,6 GB); unos 4,4 GB con Q8_0; 8,2 GB con f16.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070); las cuantizaciones Q2_K (1,8 GB) y Q3 (2,0-2,3 GB) caben incluso en GPUs de 4 GB.
- Ejecución en CPU: viable con llama.cpp gracias al tamaño reducido de las cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparación cuantitativa fiable con otros modelos de 4B parámetros. La comparación se limita a aspectos verificables:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kestrel-explainer-4b-v3 (esta ficha) | ~4B | no disponible | en, zh | Apache 2.0 | GGUF, safetensors |
| Alternativas de ~4B de propósito general | ~3-4B | no disponible | varios | variable | GGUF, safetensors |

No se identifican en la información proporcionada modelos comparables de la misma especialización (privacidad y cumplimiento en Hong Kong), por lo que la comparativa de rendimiento se considera no disponible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está orientado a privacidad y cumplimiento en el contexto de Hong Kong; su rendimiento en tareas generales no está documentado.
- Riesgo de alucinación: al ser un modelo de 4B especializado en materia regulatoria, puede generar referencias normativas inexactas o desactualizadas; toda salida debe validarse con fuentes oficiales (PCPD, texto del Cap. 486).
- Cobertura lingüística limitada a inglés y chino; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No se documentan sesgos conocidos, pero al no publicarse detalles del dataset de entrenamiento no puede descartarse la presencia de sesgos.
- Longitud de contexto no disponible: no se puede garantizar el manejo de documentos regulatorios extensos en una sola pasada.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M marcada como "lower quality") pueden degradar la calidad de las respuestas; se recomienda Q4_K_M o superior para uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de validar la exactitud del contenido regulatorio generado.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/kestrel-explainer-4b-v3-GGUF
- Modelo base: https://huggingface.co/udomain/kestrel-explainer-4b-v3
- Página de descargas del autor: https://hf.tst.eu/model#kestrel-explainer-4b-v3-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
