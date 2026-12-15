# ggml-org/Clef-2-GGUF

## Resumen

Clef-2-GGUF es la version cuantizada en formato GGUF del modelo Clef-2 de Cloudflare, distribuida por ggml-org para su uso con llama.cpp y la aplicacion Llama. Se trata de un modelo de decision multimodal (image-text-to-text) que combina un backbone MoE tipo Qwen4 con una cabeza de decision conjunta y un proyector de vision, disenado para invocarse a traves de la API `/v1/systemone` en lugar de como un generador de texto convencional.

El modelo cuenta con aproximadamente 55.600 millones de parametros totales segun los metadatos del Hub, y su repo GGUF ocupa 195 GB, lo que refleja la presencia de multiples niveles de cuantizacion. La ficha se publica bajo licencia Apache 2.0 y esta pensada para cargas de trabajo donde se requiere una decision estructurada a partir de entradas de imagen y texto, no una respuesta generativa abierta.

Su relevancia practica radica en que es una de las primeras distribuciones GGUF de un modelo de decision con backbone MoE y vision, lo que permite ejecutarlo en infraestructura local con llama.cpp mediante el fichero `mmproj` incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (backbone tipo Qwen4) con cabeza de decision conjunta y proyector de vision |
| Parametros totales | 55.627.241.604 (aprox. 55,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; el Q4_K_M mantiene hyper-connections, SSM betas y PLE conv en BF16, y la cabeza de decision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) |

## Arquitectura y entrenamiento

Clef-2 empareja un backbone MoE de la familia Qwen4 con una cabeza de decision conjunta y un proyector de vision. La model card menciona componentes especificos como hyper-connections, SSM betas y PLE conv, lo que indica una arquitectura hibrida que incorpora mecanismos de estado (SSM) junto con atencion y conexiones residuales avanzadas. La cabeza de decision conjunta sugiere un diseno orientado a producir decisiones o clasificaciones estructuradas a partir de la representacion multimodal, en lugar de decodificar texto libre.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa. La conversion a GGUF se realiza automaticamente mediante la herramienta `ggml-org/convert`, y el checkpoint original no incluye `tokenizer.json`, por lo que los ficheros del tokenizador se copian de `Qwen/Qwen4-35B-A3B` durante la conversion.

## Capacidades

- Modelo de decision multimodal: recibe imagen y texto y produce una decision estructurada mediante la API `/v1/systemone`.
- Procesamiento de vision a traves del proyector incluido (requiere el fichero `mmproj` del repositorio).
- Backbone MoE con componentes SSM/hibridos para el procesamiento de secuencias.
- Uso conversacional segun los tags del Hub (`conversational`).
- Compatible con endpoints (`endpoints_compatible`).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Clasificacion y enrutado de tickets con imagen adjunta: el modelo puede recibir una captura de pantalla y texto descriptivo y emitir una decision de categoria o prioridad a traves de `/v1/systemone`, aprovechando el proyector de vision y la cabeza de decision conjunta.
- Moderacion de contenido multimodal: evaluar imagenes y texto asociado para decidir si una publicacion cumple las politicas, con una salida de decision binaria o categorica.
- Verificacion de documentos: comprobar si una imagen de documento coincide con los datos textuales aportados y emitir una decision de validez.
- Control de calidad en pipelines industriales: analizar imagenes de producto junto con metadatos textuales para decidir si una pieza pasa la inspeccion.
- Filtrado previo en sistemas RAG multimodales: decidir si una imagen aportada por el usuario es relevante para la consulta antes de invocar un modelo generativo mayor.
- Automatizacion de revision de formularios: combinar OCR textual con la imagen del formulario para decidir si esta completo y correcto.
- Enrutado en agentes: usar el modelo como componente de decision para elegir que herramienta o subagente debe atender una entrada multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo GGUF ocupa 195 GB en total con multiples cuantizaciones. Una cuantizacion Q4_K_M de un modelo de ~55,6 mil millones de parametros requiere del orden de 30-35 GB de VRAM, aunque este dato es una estimacion basada en el tamano y no figura en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion; por tamano, encajan GPU de datacenter como A100 80 GB o H100, y en consumer GPU de gama alta solo con cuantizaciones agresivas y offloading.
- Cabe en consumer GPU: no disponible de forma confirmada; previsiblemente no en GPUs de 24 GB sin offloading a CPU.
- Opciones de despliegue: llama.cpp (requiere el PR https://github.com/ggml-org/llama.cpp/pull/34533), `llama serve -hf ggml-org/Clef-2-GGUF`, y la aplicacion Llama (https://llama.app). vLLM, Ollama y TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo comparte backbone con la familia Qwen4 (el tokenizador se copia de `Qwen/Qwen4-35B-A3B`), pero no hay datos publicados para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Clef-2-GGUF | ~55,6 mil millones | no disponible | Apache 2.0 | GGUF | Modelo de decision multimodal |
| Cloudflare/clef-2 | no disponible | no disponible | Apache 2.0 | no disponible | Checkpoint original |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Origen del tokenizador |

## Limitaciones y advertencias

- Es un modelo de decision, no un generador de texto general: debe usarse a traves de `/v1/systemone` y no como un chat convencional.
- Requiere una version concreta de llama.cpp (PR 34533); sin ella no funciona.
- Necesita el fichero `mmproj` del repositorio para el procesamiento de vision.
- El checkpoint no incluye `tokenizer.json`; el tokenizador se copia de `Qwen/Qwen4-35B-A3B` durante la conversion, lo que introduce una dependencia externa.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible, aunque al ser un modelo de decision el riesgo se manifiesta como decisiones erroneas mas que como texto inventado.
- Limitaciones de contexto o idioma: no disponible.
- Licencia Apache 2.0 permite uso comercial con atribucion y sin restricciones adicionales significativas.
- El tamano del repo (195 GB) y los ~55,6 mil millones de parametros implican requisitos de hardware elevados para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ggml-org/Clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Aplicacion Llama: https://llama.app
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/34533
- Herramienta de conversion: https://github.com/ggml-org/convert
- Tokenizador de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
