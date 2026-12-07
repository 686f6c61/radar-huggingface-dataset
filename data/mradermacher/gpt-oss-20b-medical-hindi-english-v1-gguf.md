# mradermacher/gpt-oss-20b-medical-hindi-english-v1-GGUF

## Resumen

gpt-oss-20b-medical-hindi-english-v1-GGUF es la version cuantizada en formato GGUF del modelo ajustado por Henil1 a partir de GPT-OSS-20B de OpenAI, especializado en dominio medico y en el par de idiomas hindi-ingles. El modelo original parte de la arquitectura Mixture-of-Experts (MoE) de GPT-OSS, con aproximadamente 20.900 millones de parametros totales, y ha sido afinado mediante LoRA (con Unsloth) sobre el dataset MedMCQA en su variante bilingue hindi-ingles. Esta version GGUF la publica mradermacher, un conocido cuantizador de la comunidad, que ofrece los pesos en multiples niveles de compresion para su uso con llama.cpp y herramientas compatibles.

El interes de esta ficha radica en que combina tres elementos poco habituales: una base MoE de gran tamano, un ajuste fino de dominio sanitario y un enfoque bilingue hindi-ingles. El resultado es un modelo pensado para responder preguntas de tipo medico (cuestionarios, conceptos clinicos, terminologia) en ambos idiomas, con licencia Apache 2.0 y pesos disponibles en formatos que van desde Q2_K hasta Q8_0, lo que permite desplegarlo en un rango amplio de hardware.

La relevancia actual es doble: por un lado, demuestra como los modelos abiertos tipo GPT-OSS se pueden adaptar a dominios verticales con tecnicas de bajo coste (LoRA); por otro, la publicacion de cuantizaciones GGUF facilita la inferencia local sin depender de infraestructura en la nube. El repositorio ocupa 170,3 GB e incluye todos los niveles de cuantizacion, aunque el modelo en si ronda los 20,9 mil millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), basada en GPT-OSS-20B |
| Parametros totales | 20.914.757.184 (aprox. 20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, F16 |
| Idiomas soportados | hindi (hi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo base es GPT-OSS-20B, una arquitectura Mixture-of-Experts con unos 20,9 mil millones de parametros totales. Sobre esa base, el autor original (Henil1) aplico un ajuste fino supervisado mediante LoRA con Unsloth, un framework optimizado para entrenamiento de bajo consumo de memoria. El dataset de entrenamiento combina `Henil1/medmcqa-hindi-english-train-v1` con `openlifescienceai/medmcqa`, es decir, el corpus MedMCQA (preguntas de examen medico de India) traducido y adaptado al hindi y al ingles. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal de esta publicacion no esta en la arquitectura, sino en el pipeline de cuantizacion: mradermacher genera cuantizaciones estaticas (sin imatrix) a partir de los pesos originales en formato Hugging Face, convirtiendolos a GGUF para su uso con llama.cpp. El repositorio incluye tanto cuantizaciones de baja calidad (Q2_K, Q3_K_S) como de alta fidelidad (Q6_K, Q8_0), lo que permite ajustar el equilibrio entre tamano y calidad. No se han publicado detalles sobre decodificacion especulativa, attention linear ni otras optimizaciones de inferencia especificas del modelo ajustado.

## Capacidades

- Generacion de texto y respuesta a preguntas de dominio medico en hindi e ingles.
- Razonamiento clinico basico orientado a cuestionarios tipo MedMCQA (preguntas de opcion multiple).
- Comprension de terminologia medica en ambos idiomas, incluyendo transliteraciones y mezcla de codigo hindi-ingles.
- Capacidad conversacional multi-turno (el modelo esta etiquetado como conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a hindi e ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Preparacion de examenes medicos en India: el modelo puede responder preguntas de opcion multiple del estilo MedMCQA en hindi e ingles, lo que lo hace util para plataformas de estudio y simulacros de examen.
- Asistencia a estudiantes bilingues: permite explicar conceptos medicos en hindi cuando el alumno no domina el ingles, aprovechando el ajuste bilingue del modelo.
- Generacion de material de repaso: a partir de un tema clinico, el modelo puede redactar resumenes y preguntas de practica en ambos idiomas, adecuado para docencia y autoformacion.
- Chatbot de orientacion sanitaria no diagnostica: con las advertencias oportunas, puede gestionar conversaciones multi-turno sobre sintomas generales y terminologia, derivando siempre a un profesional.
- Traduccion y adaptacion de contenido medico: el ajuste hindi-ingles permite traducir material divulgativo o cuestionarios entre ambos idiomas manteniendo terminologia tecnica.
- Prototipado de asistentes clinicos en entornos con recursos limitados: gracias a las cuantizaciones GGUF (desde Q4_K_S, 14,8 GB), se puede desplegar en estaciones de trabajo con GPU consumer para pruebas internas.
- Investigacion sobre ajuste fino de dominio: sirve como caso de estudio de como un LoRA sobre un MoE abierto mejora el rendimiento en un dominio vertical concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,2 GB (Q2_K / Q3_K_S) y 22,4 GB (Q8_0) para los pesos cuantizados; el formato F16 requiere aproximadamente 42 GB.
- GPU recomendadas: para las cuantizaciones Q4_K_S y Q4_K_M (14,8-15,9 GB) basta una RTX 4090 (24 GB) o una RTX 3090; para Q6_K y Q8_0 (22,3-22,4 GB) se recomienda una A100 40 GB o H100 para mayor holgura.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas para cuantizaciones Q4; las cuantizaciones Q6_K y Q8_0 quedan al limite de una RTX 4090 de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo esta etiquetado como endpoints_compatible, por lo que tambien puede servirse mediante APIs compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-20b-medical-hindi-english-v1-GGUF | 20,9 B (MoE) | no disponible | Apache 2.0 | GGUF en HF |
| GPT-OSS-20B (base) | 20,9 B (MoE) | no disponible | Apache 2.0 | safetensors en HF |
| MedMCQA fine-tunes de modelos 7B | ~7 B | no disponible | variable | variable |

La comparativa con alternativas especificas de dominio medico en hindi-ingles no esta disponible en la informacion proporcionada; los modelos de la tabla son referencias genericas de la misma categoria.

## Limitaciones y advertencias

- Modelo de dominio medico: no debe usarse como sustituto de diagnostico o consejo medico profesional; las respuestas pueden ser inexactas o incompletas.
- Riesgo de alucinacion: al ser un ajuste fino sobre un modelo generativo, puede inventar terminologia, dosis o referencias clinicas, especialmente fuera del corpus MedMCQA.
- Cobertura idiomatica limitada a hindi e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El ajuste se realizo sobre un dataset de examenes (MedMCQA), por lo que el estilo de respuesta puede estar sesgado hacia formato de opcion multiple.
- No se dispone de informacion sobre sesgos demograficos o geograficos especificos del ajuste.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad clinica del modelo.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso serio.
- El repositorio es muy grande (170,3 GB) por incluir todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gpt-oss-20b-medical-hindi-english-v1-GGUF
- Modelo base ajustado: https://huggingface.co/Henil1/gpt-oss-20b-medical-hindi-english-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/Henil1/medmcqa-hindi-english-train-v1
- Dataset original MedMCQA: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#gpt-oss-20b-medical-hindi-english-v1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
