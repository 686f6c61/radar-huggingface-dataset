# EuroswarmsInstitute/RexZar

## Resumen

RexZar es un modelo de lenguaje derivado de Nanbeige/Nanbeige4.3-3B y publicado por EuroswarmsInstitute en formato GGUF para su uso con llama.cpp. Se distribuye con etiquetas que lo orientan a generación de código, uso como agente y subagente, y despliegue local, además de ser compatible con endpoints conversacionales. El repositorio ocupa 14,5 GB, lo que apunta a múltiples cuantizaciones del modelo base de 3B de parámetros, aunque el tamaño exacto de cada fichero no está detallado en la información disponible.

El modelo se presenta bajo licencia WTFPL, una licencia permisiva sin restricciones prácticas, y su acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga. Por su tamaño (derivado de un modelo de 3B) y su empaquetado GGUF, el caso de uso principal es la inferencia local en hardware de consumo, con soporte para flujos de agentes y generación de código.

No se dispone de información sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks en la información proporcionada; los apartados correspondientes lo indican de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Nanbeige/Nanbeige4.3-3B) |
| Parametros totales | no disponible (modelo base de 3B, cifra sin verificar en el derivado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no detalladas) |
| Idiomas soportados | ingles (etiqueta `en`); no se detallan otros idiomas |
| Licencia | WTFPL |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la información disponible. El modelo es un derivado de Nanbeige/Nanbeige4.3-3B, pero no se detallan cambios respecto al base, ni si se trata de un fine-tuning, una destilación o una conversión directa a GGUF.

Tampoco hay datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) o innovaciones técnicas. La información únicamente indica que el modelo está orientado a tareas de código y agentes, y que se distribuye en formato GGUF para ejecución local con llama.cpp.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` y el pipeline `text-generation`.
- Generación y asistencia en código, según la etiqueta `coding`.
- Uso como agente y subagente (`agent`, `subagent`), lo que sugiere soporte para flujos multi-paso y orquestación de tareas.
- Despliegue local mediante llama.cpp, gracias al formato GGUF.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- Capacidades multilingües: solo se declara inglés (`en`); no hay evidencia de soporte de otros idiomas.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido.

## Casos de uso

- Asistencia de programación en local: el modelo puede integrarse en editores o terminales mediante llama.cpp para autocompletar y revisar código sin enviar datos a servicios externos, gracias a su formato GGUF y a la etiqueta `coding`.
- Subagente dentro de un pipeline de agentes: por su etiqueta `subagent`, puede actuar como ejecutor de subtareas (búsqueda, resumen, generación de fragmentos de código) coordinado por un modelo orquestador de mayor tamaño.
- Automatización de tareas de desarrollo en CI/CD: al ser compatible con endpoints, puede desplegarse detrás de una API local para generar mensajes de commit, describir cambios o resolver consultas sobre el repositorio.
- Prototipado rápido en estaciones de trabajo: el tamaño derivado de un modelo de 3B y el formato GGUF permiten ejecutarlo en portátiles o equipos sin GPU dedicada, útil para pruebas de concepto.
- Chat de soporte técnico en inglés: la etiqueta `conversational` y el idioma declarado lo hacen adecuado para asistentes conversacionales en inglés con despliegue on-premise.
- Evaluación de flujos agénticos en investigación: al ser un modelo pequeño y de licencia permisiva (WTFPL), es útil como banco de pruebas para estudiar comportamiento de agentes y subagentes sin coste de licencia.
- Inferencia privada en entornos con restricciones de datos: el despliegue local con llama.cpp evita la salida de información sensible a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Al derivar de un modelo de 3B de parámetros, las cuantizaciones GGUF típicas de ese tamaño suelen situarse en el rango de 2 a 7 GB, pero la información proporcionada no detalla los ficheros ni sus tamaños; el repositorio completo ocupa 14,5 GB, lo que refleja varias cuantizaciones.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, cabría esperar ejecución en GPU de consumo (por ejemplo, RTX 3060, RTX 4070 o RTX 4090) con cuantizaciones adecuadas, pero no hay datos confirmados.
- GPU de consumo: probablemente sí, dado el tamaño derivado de 3B y el formato GGUF, aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF declarado en las etiquetas) y endpoints compatibles; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. Como referencia cualitativa, el modelo base declarado es Nanbeige/Nanbeige4.3-3B, del que RexZar deriva; no se conocen en la información proporcionada otros derivados comparables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RexZar | no disponible (base 3B) | no disponible | WTFPL | GGUF | Acceso restringido, orientado a código y agentes |
| Nanbeige/Nanbeige4.3-3B | 3B (base declarado) | no disponible | no disponible | no disponible | Modelo base del que deriva RexZar |
| Alternativas de 3B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluación de sesgos.
- Riesgo de alucinación: no cuantificado; como modelo de 3B, es esperable un riesgo relevante en tareas de razonamiento complejo, aunque no hay datos que lo confirmen.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está disponible, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: la licencia WTFPL es permisiva y no impone restricciones prácticas para uso comercial, pero conviene verificar el cumplimiento de las condiciones del modelo base Nanbeige/Nanbeige4.3-3B, cuya licencia no se detalla en la información disponible.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga, lo que puede afectar a la automatización de pipelines.
- Falta de documentación técnica: no hay datos de arquitectura, entrenamiento, benchmarks ni requisitos de hardware, lo que dificulta su adopción en producción sin evaluación propia.
- Etiqueta `felixitas`: su significado no está documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EuroswarmsInstitute/RexZar
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
