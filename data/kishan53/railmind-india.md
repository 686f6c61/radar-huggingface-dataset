# kishan53/railmind-india

## Resumen

RailMind-India es un proyecto de asistente conversacional para pasajeros del ferrocarril indio, planteado como un modelo pequeno que pueda ejecutarse de forma totalmente offline en un telefono Android. El autor, kishan53, lo publica en Hugging Face como repositorio de andamiaje: en el momento de la ultima actualizacion (diciembre de 2026) no contiene pesos entrenados, ni model card completa, ni licencia declarada, ni pipeline asignado. La unica informacion tecnica concreta es la arquitectura prevista: un modelo denso Qwen3-0.6B como base, combinado con una base de datos de estaciones recuperada por retrieval.

El problema que aborda es acotado y realista: responder preguntas sobre estaciones, andenes, servicios y rutas sin inventar datos, derivando la informacion en vivo (estado de trenes, cambios de anden, PNR, disponibilidad) a los sistemas oficiales NTES/IRCTC. La propuesta de valor esta en el diseno de seguridad (procedencia de cada campo, campos desconocidos cuando faltan datos, no almacenar PNR ni telefonos) mas que en el rendimiento del modelo, que aun no existe.

Dado su estado, esta ficha debe leerse como documentacion de un proyecto en fase de diseno, no como la de un modelo utilizable. Cualquier cifra de rendimiento, licencia o capacidad efectiva esta pendiente de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso previsto (base Qwen3-0.6B) mas base de datos de estaciones con retrieval |
| Parametros totales | 0,6 mil millones (modelo base previsto); pesos del modelo final no disponibles |
| Parametros activos | no aplica (denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B, no confirmada en la model card) |
| Tipos de cuantizacion | GGUF previsto para Android; niveles concretos no disponibles |
| Idiomas soportados | multilingue previsto (50.000 ejemplos QA multilingues planificados); idiomas concretos no disponibles |
| Licencia | no disponible en el repositorio; el modelo base Qwen3-0.6B es Apache-2.0 |
| Formato de pesos | no disponible; se anuncia un modelo fusionado y GGUF como pasos futuros |

## Arquitectura y entrenamiento

La arquitectura prevista es un modelo denso de 0,6 mil millones de parametros (Qwen3-0.6B) aumentado con una base de datos de estaciones ferroviarias consultada por retrieval. El autor justifica explicitamente la eleccion de un denso frente a una arquitectura MoE por la simplicidad de cuantizacion en telefono, y senala que el tamano real del GGUF y la velocidad deben medirse en el dispositivo Android objetivo. No hay informacion sobre el contexto efectivo, la composicion del corpus de entrenamiento ni el esquema de retrieval (indice, embeddings, estrategia de recuperacion).

El plan de entrenamiento incluye un seed editorial de 2.000 preguntas con registro de fuentes, un objetivo de 50.000 ejemplos QA multilingues validados, fine-tuning en GPU gratuita (Kaggle) y una evaluacion comparativa entre el modelo base y el ajustado. Ninguno de estos hitos esta completado segun la lista de estado. No se mencionan RLHF, DPO ni datos de preferencias. La innovacion declarada no es algorritmica sino de diseno: cada dato de estacion debe tener procedencia de campo verificable y los campos ausentes o caducados se tratan como desconocidos.

## Capacidades

- Generacion de texto conversacional en el dominio del ferrocarril indio (prevista, no implementada).
- Respuesta a preguntas sobre estaciones, andenes, servicios y puntos de referencia a partir de una base de datos con procedencia.
- Derivacion de consultas en vivo (estado de trenes, cambios de anden, PNR, disponibilidad) a NTES/IRCTC en lugar de responderlas.
- Formulacion de una pregunta corta de ubicacion cuando falta estacion, anden o referencia.
- Soporte multilingue previsto (dataset de 50.000 ejemplos multilingues planificado).
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Consulta de servicios en estacion: el asistente responde que anden, sala de espera o instalaciones existen solo si el campo consta en la base de datos con procedencia; en caso contrario indica que el dato es desconocido.
- Orientacion al pasajero sin conexion: al ejecutarse en local sobre Android, sirve para resolver dudas basicas en trayectos con cobertura intermitente, sin enviar datos a servidores externos.
- Derivacion de informacion en tiempo real: ante preguntas de estado de tren, retrasos o cambios de anden, responde remitiendo a NTES/IRCTC en lugar de arriesgar una respuesta inventada.
- Atencion en mostrador o ayuda voluntaria: como apoyo a personal de estacion para responder preguntas frecuentes con una unica fuente de verdad y sin retener datos personales.
- Soporte multilingue en estaciones: atender consultas de viajeros en varias lenguas indias una vez completado el dataset multilingue previsto.
- Prototipo de investigacion sobre retrieval con salvaguardas: servir de banco de pruebas para estudiar como un modelo pequeno con base de datos verificada reduce alucinaciones en dominios factuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye como hito pendiente una evaluacion base frente a modelo ajustado, que aun no se ha ejecutado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; para un denso de 0,6 mil millones en cuantizacion de 4 bits cabe holgadamente en menos de 1 GB, pero el autor no publica mediciones.
- GPU recomendadas: no disponibles; el plan menciona GPU gratuita de Kaggle para el fine-tuning.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano, aunque no hay medicion publicada.
- Despliegue: GGUF en Android como objetivo; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que deben medirse en el dispositivo Android objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| RailMind-India | 0,6 B (base prevista) | no disponible | no disponible | Andamiaje, sin pesos |
| Qwen3-0.6B | 0,6 B | no disponible en esta ficha | Apache-2.0 | Publicado y usable |
| Gemma 3 270M | 0,27 B | no disponible en esta ficha | Terminos de Google | Publicado y usable |

La comparacion relevante es con el propio modelo base: RailMind-India no anade parametros, sino un pipeline de retrieval y reglas de seguridad sobre Qwen3-0.6B. Frente a alternativas de proposito general del mismo orden de tamano, la diferencia esta en el dominio y las salvaguardas, no en capacidad bruta, que aun no se ha medido.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados: no es utilizable para inferencia.
- No hay licencia declarada, lo que impide evaluar su uso comercial; el modelo base es Apache-2.0, pero la licencia del derivado no se especifica.
- No hay model card completa ni pipeline asignado; la informacion disponible es minima.
- Todos los hitos de datos y evaluacion estan pendientes: base de datos verificada, 50.000 ejemplos QA, fine-tuning, evaluacion, GGUF y pruebas en Android.
- El propio autor advierte que no es un producto oficial de Indian Railways.
- Riesgo de alucinacion mitigado por diseno (derivacion a NTES/IRCTC y campos desconocidos), pero sin validacion empirica publicada.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/kishan53/railmind-india
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- NTES (National Train Enquiry System): https://enquiry.indianrail.gov.in
- IRCTC: https://www.irctc.co.in
