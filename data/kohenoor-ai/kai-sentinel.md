# KOHENOOR-AI/kai-sentinel

## Resumen

kai-sentinel es un modelo de generacion de texto de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) desarrollado por KOHENOOR-AI y publicado en Hugging Face el 23 de diciembre de 2026. Está especializado en seguridad, emergencias, primeros auxilios y defensa civil, y se distribuye en formato GGUF con soporte para Ollama, lo que indica que su diseño apunta a inferencia en dispostivos locales y moviles.

El modelo trabaja con tres idiomas (ingles, urdu y arabe) y se publica bajo licencia Apache 2.0 con acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 2,7 GB y el pipeline declarado es text-generation, con naturaleza conversacional.

Su relevancia actual radica en la combinacion de tres factores poco frecuentes: un dominio de aplicacion critico (respuesta ante emergencias), un conjunto de idiomas que cubre urdu y arabe (habitualmente poco representados) y un formato de despliegue orientado a dispositivo (GGUF y Ollama). No se dispone de informacion publicada sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF, niveles concretos no disponibles) |
| Idiomas soportados | ingles (en), urdu (ur), arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con soporte Ollama) |
| Tipo de pipeline | text-generation (conversational) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamaño del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion proporcionada. Los metadatos del Hub declaran 4.205.751.296 parametros y formato GGUF, pero no especifican si se trata de un transformer denso, una mezcla de expertos (MoE) o una arquitectura hibrida. Tampoco consta el numero de capas, la dimension de la atencion ni el mecanismo de normalizacion empleado.

Tampoco hay datos sobre el entrenamiento: ni el numero de tokens procesados, ni la composicion del corpus (contenido de primeros auxilios, protocolos de defensa civil, guias medicas o conversaciones de emergencia), ni si se aplicaron tecnicas de alineamiento como RLHF, DPO o entrenamiento supervisado especifico para seguridad. Los tags del repositorio (safety, emergency, first-aid, civil-defence, on-device, mobile, conversational) sugieren un ajuste orientado a dialogos de asistencia en emergencias y a un despliegue en dispositivos de baja potencia, pero esto no se confirma con detalle tecnico disponible.

## Capacidades

- Generacion de texto en ingles, urdu y arabe, con orientacion conversacional.
- Respuesta ante situaciones de emergencia y primeros auxilios, segun la especialidad declarada en las etiquetas del repositorio.
- Asistencia en contextos de defensa civil.
- Formato conversacional multi-turno (etiqueta "conversational").
- Inferencia local en dispositivo (on-device) y movil (mobile).
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo "thinking": no disponible.

## Casos de uso

- **Primeros auxilios en dispositivos sin conexion**: gracias a su formato GGUF y a la etiqueta "on-device", el modelo puede ejecutarse localmente en un telefono o tablet mediante Ollama y responder a preguntas sobre maniobras basicas de primeros auxilios sin depender de red.
- **Asistencia en urdu y arabe para comunidades con baja representacion**: el soporte explicito de estos dos idiomas permite ofrecer una guia conversacional en lenguas poco cubiertas por los modelos generalistas.
- **Aplicaciones de defensa civil en campo**: un bloque de texto de 4,2 mil millones de parametros y formato cuantizado es desplegable en equipos portatiles para consultar protocolos procedurales durante simulacros o incidentes.
- **Avtriage conversacional en aplicaciones moviles**: el formato conversacional permite encadenar preguntas y respuestas sobre sintomas y procedimientos antes de derivar al usuario a servicios de emergencia reales.
- **Formacion y simulacros en entornos educativos**: puede usarse como interlocutor de prueba para practicar la descripcion de una incidencia y recibir respuestas guiadas.
- **Backend local de un asistente de seguridad con API compatible**: la etiqueta "endpoints_compatible" permite servirlo detras de una API estilo servidor de inferencia para integrarlo en una aplicacion interna sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No existen datos en la informacion proporcionada sobre MMLU, HumanEval, GSM8K, evaluaciones multilingues ni pruebas especificas de calidad en primeros auxilios o defensa civil.

## Requisitos de hardware

- **Inferencia en cuantizacion Q4**: con 4,2 mil millones de parametros, una estimacion razonable de huella es del orden de 2,5-3 GB de memoria. El repositorio ocupa 2,7 GB, lo que concuerda con una cuantizacion de este tipo.
- **Inferencia en cuantizacion Q8**: alrededor de 4,5 GB de memoria; inferencia en fp16 requeriria aproximadamente 8,4 GB solo para los pesos, mas overhead de contexto.
- **GPU recomendadas**: no disponible. No se han publicado recomendaciones de GPU ni resultados de throughput.
- **Compatibilidad con GPU de consumo**: por el tamaño, es desplegable en GPU de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) en cuantizaciones Q4 o Q5. No hay datos publicados que confirmen rendimiento concreto.
- **Opciones de despliegue**: Ollama (declarado), llama.cpp (por el formato GGUF) y servidores compatibles con endpoints. vLLM, TGI y TensorRT-LLM: no disponible.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Los especialistas en seguridad y primeros auxilios cuantizados a ~4B parametros con soporte de urdu y arabe no estan documentados en los datos disponibles, por lo que no se puede ofrecer una comparativa fiable sin inventar datos.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Comparativa |
|---|---|---|---|---|---|
| KOHENOOR-AI/kai-sentinel | 4,2 B | no disponible | en, ur, ar | Apache 2.0 | — |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Riesgo de alucinacion en dominio critico**: un modelo de emergencias y primeros auxilios puede producir instrucciones incorrectas o incompletas. No debe usarse como sustituto de servicios medicos o de emergencia reales; cualquier aplicacion debe incluir avisos y derivacion a profesionales.
- **Acceso restringido**: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que condiciona la distribucion y automatizacion de descargas.
- **Sin informacion tecnica publicada**: no se conocen la arquitectura, los datos de entrenamiento ni el contexto maximo, lo que dificulta evaluar su idoneidad para casos concretos.
- **Cobertura limitada de idiomas**: solo ingles, urdu y arabe. El castellano no esta declarado.
- **Sin benchmarks**: no hay evidencia publicada de calidad en las tareas objetivo.
- **Licencia Apache 2.0**: permite uso comercial, pero debe revisarse si existen terminos adicionales en la pagina del repositorio o en la aceptacion de condiciones (no disponible).
- **Adopcion muy baja**: 98 descargas y 1 like en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.
- **Fechas de publicacion muy recientes** (23 de diciembre de 2026), por lo que el ecosistema de herramientas y guias puede ser incipiente.

## Enlaces

- [Hugging Face: KOHENOOR-AI/kai-sentinel](https://huggingface.co/KOHENOOR-AI/kai-sentinel)
- DOI declarado: 10.57967/hf/12765
- Papers, blogs, repositorios o demos adicionales: no disponible en la informacion proporcionada.
