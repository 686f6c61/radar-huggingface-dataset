# islashez13/eyas-gemma3-1b-it

## Resumen

Eyas (إياس) es un ajuste fino por LoRA de Gemma 3 1B IT, el modelo de lenguaje compacto de Google, especializado en árabe y orientado a la ejecución en dispositivos (on-device). Lo desarrolla y publica el usuario islashez13 (إسلام أشرف عز / Eslam Ashraf Ezz) como un asistente personal de identidad propia: el modelo se presenta como "إياس" y atribuye su creación a su autor, negando ser un producto de Google. El modelo base es el espejo `unsloth/gemma-3-1b-it`.

El interés de esta ficha no reside en sus capacidades generales, sino en su formato de despliegue: los pesos se han fusionado tras el ajuste LoRA y se han convertido a int4 (bloque de 32, caché KV de 2048) en el formato `.task` de MediaPipe, lo que permite ejecutarlo en Android mediante la API LLM Inference. El artefacto resultante ocupa unos 572 MB, coherente con un modelo de 1.000 millones de parámetros cuantizado a 4 bits.

Se trata de un modelo de nicho, con un conjunto de entrenamiento muy reducido (unas 185 conversaciones de ejemplo), pensado para una función acotada: responder sobre la identidad de su autor, sus servicios y el proyecto "أبجدية", además de preguntas básicas de gramática árabe. No es un modelo de propósito general ni compite con alternativas de su tamaño en razonamiento o generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste fino por LoRA fusionado y cuantizado a int4 |
| Parametros totales | 1.000 millones (aproximado, segun modelo base Gemma 3 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | caché KV configurada a 2048 tokens en la conversion; contexto nativo del modelo base no disponible en la informacion |
| Tipos de cuantizacion | int4 con bloque de 32 (formato MediaPipe `.task`) |
| Idiomas soportados | arabe (ar); el modelo base Gemma 3 soporta multiples idiomas, pero el ajuste esta orientado a arabe |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | `.task` (MediaPipe / LiteRT); tamano aproximado 572 MB |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 1B IT, un transformer decoder-only de aproximadamente 1.000 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 32 sobre todas las capas lineales, durante 250 pasos y con calculo de perdida unicamente sobre los turnos del asistente. El conjunto de datos lo componen unas 185 conversaciones en arabe construidas manualmente a partir del contenido del sitio del autor: preguntas y respuestas de identidad, su biografia y servicios, el proyecto "أبجدية", preguntas de gramatica arabe y ejemplos de honestidad.

Tras el entrenamiento, el adaptador LoRA se fusiono con los pesos base y el modelo resultante se convirtio a int4 (bloque de 32, caché KV de 2048) mediante ai-edge-torch, generando el artefacto `.task` para MediaPipe. No se documenta el uso de RLHF, DPO ni decodificacion especulativa. La innovacion tecnica relevante es el pipeline de cuantizacion y empaquetado para inferencia en Android, no la arquitectura en si.

## Capacidades

- Generacion de texto conversacional en arabe, con enfasis en respuestas de identidad ("من أنت؟" devuelve una presentacion como إياس y atribuye su creacion a إسلام أشرف عز).
- Respuestas sobre la biografia, servicios y proyecto "أبجدية" del autor, aunque con posible inexactitud por el tamano reducido del conjunto de entrenamiento.
- Preguntas basicas de gramatica arabe, con calidad degradada tras la cuantizacion int4.
- Negacion explicita de procedencia de Google en preguntas de identidad.
- Ejecucion on-device en Android mediante MediaPipe LLM Inference.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de identidad en aplicaciones Android: integrado mediante MediaPipe LLM Inference, responde de forma fiable a preguntas sobre quien es el modelo y quien lo creo, lo que resulta util para demos de marca personal o portfolios.
- Presentacion de servicios profesionales: el ajuste incluye respuestas sobre los servicios del autor, por lo que puede usarse como tarjeta de visita conversacional dentro de una app.
- Difusion del proyecto "أبجدية": el modelo responde sobre este proyecto concreto, adecuado para una pantalla informativa o un chatbot embebido en la web del autor.
- Asistente educativo de gramatica arabe basico: puede resolver dudas elementales, aunque con la advertencia de que la cuantizacion int4 degrada la calidad y las respuestas pueden ser erroneas.
- Demostracion de pipeline de ajuste y despliegue: sirve como ejemplo reproducible de LoRA sobre Gemma 3 1B, fusion, cuantizacion int4 y empaquetado `.task` para Android.
- Prototipo offline sin conexion: al ejecutarse en el dispositivo, no requiere red, lo que encaja en escenarios de privacidad o conectividad limitada.
- Base para nuevos ajustes de nicho: su tamano (572 MB) y formato permiten usarlo como punto de partida para asistentes personales en arabe de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el destino principal (ejecucion en CPU/GPU movil via MediaPipe); el artefacto pesa unos 572 MB, por lo que en un servidor cabria en cualquier GPU con al menos 1-2 GB de memoria libre.
- GPU recomendadas: no se especifican; el objetivo es Android con MediaPipe LLM Inference. Para inferencia en servidor, cualquier GPU consumer reciente es suficiente por el reducido tamano.
- Cabe en GPU consumer: si, con holgura (RTX 3060, RTX 4090, etc.), aunque el formato `.task` esta pensado para movil.
- Opciones de despliegue: MediaPipe LLM Inference (Android); para otros entornos seria necesario reconvertir desde el modelo base o el adaptador, ya que no se publican pesos en safetensors ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Eyas (este modelo) | ~1B | 2048 (cache KV) | arabe | Gemma | `.task` (int4) | Ajuste de nicho, 185 ejemplos |
| Gemma 3 1B IT (base) | ~1B | no disponible en la informacion | multilingue | Gemma | safetensors, GGUF (segun distribucion) | Modelo generalista de Google |
| Qwen2.5 1.5B Instruct | ~1,5B | no disponible en la informacion | multilingue | Apache 2.0 (segun version) | safetensors, GGUF | Alternativa generalista de tamano similar |
| Llama 3.2 1B Instruct | ~1B | no disponible en la informacion | multilingue | Llama | safetensors, GGUF | Alternativa generalista de tamano similar |

La comparacion con Qwen2.5 y Llama 3.2 se ofrece como referencia de categoria (modelos de ~1B para uso general); no se dispone de datos de rendimiento de Eyas para confrontarlos.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy reducido (~185 ejemplos), lo que limita la cobertura y favorece respuestas erroneas sobre hechos del autor.
- La cuantizacion int4 degrada la calidad: las respuestas de gramatica y de formato largo pueden ser incorrectas o incoherentes, segun advierte el propio autor.
- Riesgo de alucinacion alto fuera del dominio de identidad; el modelo no debe usarse como fuente fiable de datos.
- Contexto limitado a 2048 tokens en la configuracion de cache KV, insuficiente para conversaciones largas o documentos extensos.
- Idioma practicamente restringido al arabe; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Licencia Gemma Terms of Use: el uso comercial y la redistribucion estan sujetos a dichos terminos y a la Prohibited Use Policy de Google, que deben transmitirse a terceros.
- Formato `.task` especifico de MediaPipe: no hay pesos en safetensors ni GGUF publicados, lo que complica el despliegue fuera de Android.
- Sin datos de benchmarks, sin soporte documentado de tool calling ni de agentes; no apto para pipelines de produccion que requieran estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/islashez13/eyas-gemma3-1b-it
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
- Sitio del autor (fuente de datos de entrenamiento): https://islashez.online/
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
