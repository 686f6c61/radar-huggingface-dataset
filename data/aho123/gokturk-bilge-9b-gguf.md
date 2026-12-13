# Aho123/Gokturk-Bilge-9B-GGUF

## Resumen

Göktürk-Bilge-9B-GGUF es una cuantización en formato GGUF (concretamente Q4_K_M) del modelo BILGEM-AI/Bilge-9B-base, un transformer denso de aproximadamente 9.031 millones de parámetros desarrollado en el ecosistema turco. El autor de esta conversión es Aho123, que publica el modelo bajo la identidad de la aplicación Göktürk, un asistente en lengua turca con soporte de llamada a herramientas. El modelo base lo firma BILGEM-AI, y la model card aclara explícitamente que el resultado no está desarrollado, aprobado ni respaldado por TÜBİTAK.

El problema que resuelve es el de ofrecer un modelo conversacional en turco que pueda ejecutarse localmente mediante llama.cpp y la propia aplicación Göktürk, con una plantilla de chat ChatML y un formato de llamada a herramientas basado en la etiqueta tool_call. Está afinado sobre el modelo base para incorporar la "identidad Göktürk", conversación en turco y herramientas de código, de modo que sirve como motor de un asistente de escritorio o de aplicación integrada más que como modelo de propósito general.

Por su tamaño (9B) y su cuantización Q4_K_M, el modelo está pensado para inferencia en hardware de consumo, con un repositorio de 5,5 GB que sugiere un único fichero de pesos cuantizado. La información pública disponible es escasa: no se detallan datos de entrenamiento, benchmarks ni composición del corpus, y el modelo solo declara soporte para turco.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica variante; derivado de BILGEM-AI/Bilge-9B-base) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se publican otras variantes |
| Idiomas soportados | turco (tr) |
| Licencia | Bilge Community License v1.0 (other) |
| Formato de pesos | GGUF (fichero gokturk-bilge-9b-q4_k_m.gguf); plantilla de chat chat_template.jinja (ChatML) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de indicar que deriva de BILGEM-AI/Bilge-9B-base, un modelo denso de unos 9.000 millones de parámetros. El proceso de ajuste se presenta como un fine-tuning sobre ese modelo base para incorporar la identidad Göktürk, la conversación en turco y las herramientas de código de la aplicación, pero no se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o similar.

El artefacto publicado es una conversión a GGUF en cuantización Q4_K_M, orientada a llama.cpp y a la aplicación Göktürk. La plantilla de chat es ChatML e incluye soporte de llamada a herramientas mediante la etiqueta tool_call. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional en turco, orientada a diálogo multi-turno mediante plantilla ChatML.
- Llamada a herramientas (tool calling) a través del formato tool_call definido en la plantilla de chat.
- Herramientas de código específicas de la aplicación Göktürk (Göktürk Kod araçları), según la model card.
- Ejecución local mediante llama.cpp, al distribuirse en formato GGUF.
- Capacidad multilingüe limitada: solo se declara turco; no hay evidencia de rendimiento en otros idiomas.
- No se documentan capacidades de visión, audio, modo de razonamiento explícito (etiquetas think) ni agentes multi-paso más allá del tool calling.

## Casos de uso

- Asistente de escritorio en turco: el modelo se integra en la aplicación Göktürk como motor local, gestionando conversaciones multi-turno con plantilla ChatML y sin depender de servicios en la nube.
- Automatización de tareas con herramientas: gracias al soporte de tool calling, puede invocar funciones definidas por la aplicación (por ejemplo, operaciones sobre ficheros o consultas) dentro de un flujo de asistente.
- Asistencia a la programación en turco: las herramientas de código de Göktürk permiten usar el modelo para explicar, generar o revisar fragmentos de código dentro del editor o la aplicación.
- Despliegue en hardware de consumo: la cuantización Q4_K_M y los 5,5 GB del repositorio permiten ejecutarlo en equipos con GPU modesta o incluso en CPU mediante llama.cpp, útil para prototipos y demos.
- Chatbot de atención al usuario turco-hablante: al estar afinado para conversación en turco, sirve para asistentes de soporte en ese idioma, siempre que se validen sus respuestas.
- Entornos con requisitos de privacidad: al ejecutarse localmente, los datos del usuario no salen del dispositivo, lo que encaja en escenarios con datos sensibles que no pueden enviarse a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 5,5-6,5 GB para el fichero Q4_K_M, más overhead de contexto KV cache (depende de la longitud de contexto configurada, no publicada).
- GPU recomendadas: tarjetas con 8 GB o más de VRAM para Q4_K_M con contexto moderado; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, A100 o H100 para mayor contexto y concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; también puede ejecutarse en CPU mediante llama.cpp, con menor throughput.
- Opciones de despliegue: llama.cpp y la aplicación Göktürk (soporte nativo del GGUF); Ollama y otros runners compatibles con GGUF de forma indirecta. vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían los pesos originales en safetensors, no publicados en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Göktürk-Bilge-9B-GGUF | 9,03B | no disponible | tr | Bilge Community License v1.0 | GGUF Q4_K_M |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | no disponible | no disponible | no disponible |
| Alternativas de ~9B en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada; la comparación con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Información muy escasa: no se publican datos de entrenamiento, contexto, benchmarks ni evaluación de sesgos, lo que dificulta valorar su calidad en producción.
- Riesgo de alucinación: al ser un modelo conversacional afinado sin documentación de evaluación, puede generar información incorrecta con aparente seguridad.
- Cobertura lingüística limitada al turco; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- Licencia Bilge Community License v1.0 (other): es necesario revisar sus términos en https://bilge.gov.tr/license antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- La model card aclara que el modelo no está desarrollado, aprobado ni respaldado por TÜBİTAK, pese a la referencia a BILGEM; conviene no atribuirle ese aval.
- Solo se distribuye una cuantización Q4_K_M; no hay pesos en safetensors en este repositorio, lo que limita el despliegue en motores como vLLM o TGI.
- Repositorio sin descargas ni likes y con fechas de creación futuras en los metadatos; la madurez y el mantenimiento del proyecto no están contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/Aho123/Gokturk-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
