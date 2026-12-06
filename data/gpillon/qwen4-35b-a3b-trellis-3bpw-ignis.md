# gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis

## Resumen

Qwen4-35B-A3B-trellis-3bpw-ignis es una cuantización de 3 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el desarrollador gpillon para el servidor de inferencia ignis, compatible con la API de OpenAI y diseñado para ejecutarse en una única tarjeta NVIDIA. El modelo base es un transformer con arquitectura MoE (mixture of experts) de 35.000 millones de parámetros totales y 3.000 millones activos por token, con una ventana de contexto nativa de 1.048.576 tokens.

La relevancia de esta ficha radica en que comprime el modelo original (que en BF16 ocuparía decenas de GB) en un único archivo de 27 GB mediante codificación trellis de los expertos a una media de 3 bits por peso, manteniendo el resto de pesos en 8 bits. Según el autor, la divergencia KL respecto a los pesos originales en texto de chat es de 0,019 nats con un 95,7% de coincidencia en el token superior, lo que indica una degradación muy contenida para una cuantización tan agresiva.

El paquete incluye la torre de visión en 8 bits, la cabeza MTP (multi-token prediction) del modelo original para decodificación especulativa y una tabla n-gram en RAM. No se distribuye en safetensors ni GGUF, sino en un formato propietario (`qwen4_35b_a3b.ignis`) que solo lee ignis a partir de la versión 0.11.3-alpha.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de visión y cabeza MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens (contexto entrenado completo) |
| Tipos de cuantizacion | Expertos trellis-coded a ~3 bits por peso; resto de pesos en 8 bits; torre de visión en 8 bits |
| Idiomas soportados | No disponible (la model card no enumera idiomas; los benchmarks de fidelidad incluyen inglés, italiano, chino, alemán y japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario `.ignis` (no safetensors, no GGUF); 27 GB en un único archivo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) en el que cada token activa aproximadamente 3.000 millones de parámetros de los 35.000 millones totales. Incorpora una torre de visión para entrada de imágenes en formato image-text-to-text y una cabeza MTP (multi-token prediction) que el autor reutiliza para decodificación especulativa con 2 tokens de borrador. La cuantización trellis aplica codificación de celosía (trellis-coded quantization) a los pesos de los expertos, alcanzando una media de 3 bits por peso, mientras que el resto de los pesos se mantiene en 8 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable de este paquete es la combinación de cuantización trellis de expertos con decodificación especulativa MTP y una tabla n-gram alojada en RAM del host (unos 11 GB), lo que permite mantener el contexto completo de 1.048.576 tokens en una sola GPU de 32 GB.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con niveles configurables: `low`, `high`, `xhigh` y desactivado. El modelo piensa por defecto de forma extensa y puede agotar su presupuesto de razonamiento en preguntas difíciles, momento en que ignis cierra el bloque de pensamiento y fuerza la respuesta.
- Llamada a herramientas (tool calling) en el formato propio del modelo.
- Capacidades de visión: entrada de una o varias imágenes en cualquier turno de la conversación (pipeline image-text-to-text).
- Reutilización del prompt procesado de una conversación, incluida la codificación de sus imágenes (cache de prefijo).
- Decodificación especulativa mediante cabeza MTP con 2 tokens de borrador.
- Capacidades multilingües: la model card reporta fidelidad de cuantización en inglés, italiano, chino, alemán y japonés, pero no enumera el conjunto completo de idiomas soportados.
- No soporta todavía: vídeo, salida estructurada, herramientas restringidas a esquema ni el endpoint `/v1/decide`; ignis rechaza cada una de estas peticiones de forma explícita.

## Casos de uso

- Asistente conversacional de contexto largo: con 1.048.576 tokens de ventana, el modelo puede mantener conversaciones con documentos extensos, historiales completos o bases de código enteras sin truncar, reutilizando además el prefijo procesado para reducir latencia en turnos sucesivos.
- Análisis de imágenes en atención al cliente: la torre de visión en 8 bits permite adjuntar capturas, fotos de producto o documentos escaneados en cualquier turno y responder sobre ellos; el autor reporta acierto en 66 de 66 imágenes con respuestas conocidas (objetos, colores, conteos, texto y escenas).
- Razonamiento multi-paso con niveles de esfuerzo: los modos `low`, `high` y `xhigh` permiten ajustar el coste computacional al tipo de consulta, usando `low` para respuestas rápidas y `xhigh` para problemas que requieren cadenas de razonamiento largas.
- Agentes con tool calling: el modelo emite llamadas a herramientas en su formato propio, lo que permite integrarlo en flujos de agente que consultan APIs externas, aunque sin validación estricta de esquema.
- Despliegue en estación de trabajo con una sola GPU: al caber en una RTX 5090 de 32 GB con 8 peticiones paralelas, es adecuado para prototipado y desarrollo local de aplicaciones con la API de OpenAI en `http://127.0.0.1:8000/v1`.
- Procesamiento de documentos largos en lote: la ventana de 1M tokens y el throughput de 769 tok/s con 8 peticiones concurrentes permiten resumir o extraer información de contratos, informes o expedientes completos en una sola pasada.
- Evaluación de modelos MoE cuantizados: el paquete incluye métricas de fidelidad (KL y coincidencia de token superior) que lo hacen útil como referencia para estudiar el impacto de la cuantización trellis a 3 bits en modelos MoE.

## Benchmarks y rendimiento

Fidelidad de la cuantización respecto a los pesos originales en texto reservado (divergencia KL y coincidencia de token superior):

| Texto | KL (nats) | Mismo token superior |
|---|---:|---:|
| Chat | 0,019 | 95,7% |
| Código | 0,036 | 93,3% |
| Python | 0,038 | 97,0% |
| Prosa en inglés | 0,075 | 88,6% |
| Italiano | 0,072 | 90,0% |
| Chino | 0,080 | 86,3% |
| Alemán | 0,175 | 84,2% |
| Japonés | 0,230 | 79,2% |

Proxy de MMLU-Pro (281 preguntas, letra de respuesta leída tras el prompt): el original obtiene 58,0% y este archivo 58,7%.

Visión: la salida de la torre en 8 bits presenta una distancia L2 relativa de 0,056 respecto a la torre BF16 original en 32 imágenes (frente a 0,059 de Qwen3.8-Flash-Next), y acierta 66 de 66 imágenes con respuestas conocidas.

Velocidad en RTX 5090 (host PCIe Gen 3, caché KV hq-e8-2b, tabla n-gram en RAM, MTP con 2 borradores; entre paréntesis, sin especulación):

| Peticiones simultáneas | Decodificación conjunta |
|---:|---:|
| 1 | 346 tok/s (210) |
| 2 | 519 tok/s (360) |
| 4 | 679 tok/s (556) |
| 8 | 769 tok/s (800) |

Primer token: ~1,1 s para un prompt de 8.192 tokens y ~9 s para uno de 65.536 tokens. Una petición de 1.026.982 tokens se responde con primer token en 195 s sin especulación. En una tarjeta Blackwell de 16 GB, el autor reporta unos 200 tok/s en solitario con el flag `--vram-allow-expert-cache-below-floor`.

## Requisitos de hardware

- VRAM: 32 GB recomendados para el perfil completo `rtx5090` (contexto de 1.048.576 tokens, 8 peticiones paralelas, MTP con 2 borradores e imágenes activadas). Los expertos ocupan 11,3 GiB, por debajo del suelo de 12 GiB de la caché de expertos.
- RAM del host: ~11 GB libres para la tabla n-gram (se mantiene en RAM cuando hay espacio) y 0,6 GB adicionales para imágenes.
- Disco: 27 GB para el archivo del modelo.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB, Blackwell) para el perfil completo; tarjetas Blackwell de 16 GB con descarga manual del archivo y el flag `--vram-allow-expert-cache-below-floor` (a unos 200 tok/s en solitario).
- Despliegue: exclusivamente mediante ignis (versión 0.11.3-alpha.1 o superior), que expone una API compatible con OpenAI en `http://127.0.0.1:8000/v1` y un Playground en `/ui/`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ignis` es propietario.
- Latencia y throughput: ver la tabla de la sección de benchmarks; 346 tok/s en decodificación individual con especulación y 769 tok/s con 8 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-trellis-3bpw-ignis | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | `.ignis` solo en ignis |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Safetensors, Transformers |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible |

La comparación de rendimiento entre estas alternativas no está disponible en la información proporcionada, salvo la referencia indirecta de la torre de visión (0,059 de distancia L2 relativa en Qwen3.8-Flash-Next frente a 0,056 de este paquete). El original Qwen4-35B-A3B es la alternativa directa cuando se necesita máxima fidelidad, especialmente en alemán y japonés, donde esta cuantización es más débil.

## Limitaciones y advertencias

- El formato `.ignis` es propietario y solo lo lee ignis desde 0.11.3-alpha.1; no se puede cargar en Transformers, vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y crea dependencia de un único servidor.
- La cuantización a 3 bits degrada especialmente el alemán (KL 0,175, 84,2% de coincidencia) y el japonés (KL 0,230, 79,2%); el autor recomienda el modelo original si se necesitan esos idiomas.
- El modelo piensa por defecto de forma extensa y puede consumir todo su presupuesto de razonamiento en preguntas difíciles; ignis cierra entonces el bloque de pensamiento y fuerza la respuesta, lo que puede producir respuestas menos meditadas de lo esperado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de veracidad en la información disponible.
- No soporta vídeo, salida estructurada, herramientas restringidas a esquema ni el endpoint `/v1/decide`; ignis rechaza estas peticiones de forma explícita.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen4-35B-A3B; conviene verificar los términos del modelo original para usos concretos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación independiente por parte de la comunidad.
- El rendimiento reportado se midió en una RTX 5090 con host PCIe Gen 3; en otras configuraciones las cifras de latencia y throughput pueden diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de ignis: https://github.com/gpillon/ignis
- Guía de instalación para agentes de IA: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
