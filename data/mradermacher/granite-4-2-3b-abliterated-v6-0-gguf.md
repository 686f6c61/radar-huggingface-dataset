# mradermacher/granite-4.2-3b-abliterated-v6-0-GGUF

## Resumen

Granite-4.2-3b-abliterated-v6-0-GGUF es una cuantizacion en formato GGUF del modelo Lonelyguyse1/granite-4.2-3b-abliterated-v6-0, un derivado "abliterated" (con los comportamientos de rechazo eliminados) del modelo Granite 4.2 de 3B parametros de IBM. El trabajo de cuantizacion lo realiza mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face, que ofrece el modelo en 12 variantes de cuantizacion que van desde Q2_K (1,6 GB) hasta f16 (7,4 GB).

El modelo base cuenta con 3.659.737.600 parametros y esta disenado para generacion de texto conversacional en ingles. La variante "abliterated" elimina los mecanismos de rechazo del modelo original, lo que lo hace adecuado para aplicaciones donde se requiere una respuesta sin filtros de contenido, aunque ello conlleva implicaciones eticas y de seguridad importantes.

La relevancia de esta ficha radica en que combina tres elementos: un modelo compacto de 3B parametros (desplegable en hardware de consumo), un proceso de abliteration que modifica el comportamiento de seguridad, y un empaquetado GGUF optimizado para inferencia local con llama.cpp y herramientas compatibles. Es una opcion practica para experimentacion con modelos sin censura en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de IBM Granite 4.2) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo base es un derivado de IBM Granite 4.2 de 3B parametros, una arquitectura transformer densa (no MoE) disenada para generacion de texto. El proceso de "abliteration" consiste en identificar y eliminar las direcciones de activacion asociadas con comportamientos de rechazo en el espacio latente del modelo, de forma que el modelo deja de negarse a responder a determinadas peticiones. La version v6-0 indica la sexta iteracion de este proceso por parte del autor Lonelyguyse1.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original Granite 4.2, ya que la model card proporcionada se limita a describir el proceso de cuantizacion. El trabajo de mradermacher consiste exclusivamente en la conversion y cuantizacion del modelo base a formato GGUF, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles.
- Respuestas sin rechazo (refusal-removed): el modelo no aplica los filtros de seguridad del Granite original.
- Conversacion multi-turno (etiqueta conversational).
- Compatible con endpoints de inferencia (etiqueta endpoints_compatible).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Experimentacion con modelos sin censura: investigadores pueden estudiar el comportamiento de modelos abliterated frente a sus versiones originales para analizar como se codifican los rechazos en el espacio latente.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde los filtros de seguridad del modelo original limitarian la expresividad, desplegando la cuantizacion Q4_K_M (2,3 GB) en una GPU de consumo.
- Inferencia local en hardware modesto: la cuantizacion Q2_K (1,6 GB) permite ejecutar el modelo en equipos con poca VRAM o incluso en CPU, gracias a llama.cpp.
- Analisis de sesgos y seguridad: comparar las respuestas del modelo abliterated con las del Granite original para identificar que comportamientos se ven afectados por la eliminacion de rechazos.
- Prototipado rapido de chatbots: el formato GGUF y la compatibilidad con Ollama y llama.cpp permiten levantar un servicio conversacional en minutos sin infraestructura dedicada.
- Educacion y divulgacion: demostrar en entornos academicos como funciona el proceso de abliteration y que implicaciones tiene sobre el comportamiento de un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para cuantizaciones Q4 (Q4_K_S: 2,2 GB; Q4_K_M: 2,3 GB), 1,6-2,1 GB para Q2/Q3, 3,1 GB para Q6_K y 4,0 GB para Q8_0. La version f16 requiere unos 7,4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4; RTX 4090 o A100/H100 para f16 si se busca maxima calidad.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.2-3b-abliterated-v6-0-GGUF (este) | 3,66B | no disponible | apache-2.0 | GGUF | Abliterated, solo ingles |
| IBM Granite 4.2 3B (original) | ~3B | no disponible | apache-2.0 | safetensors, GGUF | Con filtros de seguridad |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Multilingue, con filtros |
| Qwen2.5 3B | 3,1B | 32K | Apache-2.0 | safetensors, GGUF | Multilingue, con filtros |

La comparativa se limita a modelos de tamano similar; los datos de contexto de Granite 4.2 no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, lo que elimina los rechazos de seguridad; puede generar contenido danino, ofensivo o ilegal sin filtro. No es adecuado para produccion orientada al publico sin moderacion adicional.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Riesgo elevado de alucinacion, comun en modelos de 3B parametros, y potencialmente agravado por la eliminacion de rechazos.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated.
- No se dispone de informacion sobre la longitud de contexto, lo que dificulta planificar aplicaciones con ventanas largas.
- El proceso de abliteration puede degradar capacidades generales del modelo respecto al Granite original; no hay benchmarks que lo cuantifiquen.
- Uso responsable: recomendado solo en entornos de investigacion controlados y con supervision humana.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/granite-4.2-3b-abliterated-v6-0-GGUF
- Modelo base: https://huggingface.co/Lonelyguyse1/granite-4.2-3b-abliterated-v6-0
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/granite-4.2-3b-abliterated-v6-0-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#granite-4.2-3b-abliterated-v6-0-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
