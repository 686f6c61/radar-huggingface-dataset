# jasonjimnz/tyness-gemma4-final3-GGUF

## Resumen

`tyness-gemma4-final3-GGUF` es la version cuantizada en formato GGUF del modelo `tyness-gemma4-final3`, un ajuste fino mediante LoRA (mergeado) del modelo base `google/gemma-4-26B-A4B-it` de Google. Lo desarrolla el usuario de Hugging Face `jasonjimnz` y esta orientado a tareas legales en espanol, en concreto a partir de datos sinteticos del Boletin Oficial del Estado (BOE).

El modelo parte de una arquitectura Gemma 4 de tipo Mixture of Experts con 25.233.142.046 parametros totales en los metadatos del Hub y un total de 26B-A4B segun la nomenclatura del modelo base (es decir, aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, segun el sufijo A4B). El ajuste se realizo con 2.949 pares sinteticos legales en espanol, 1 epoca, learning rate 1.5e-4, longitud de secuencia 1024 y una loss final de 1.6973.

Su relevancia es limitada pero concreta: ofrece una version lista para ejecutar en local con llama.cpp / llama-server (incluye la plantilla de chat de Gemma 4 en el GGUF) en dos cuantizaciones, Q8_0 y Q4_K_M, lo que permite desplegar un modelo legal en espanol en hardware de consumo o servidores modestos sin depender de infraestructura en la nube. El repositorio ocupa 43,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Gemma 4 26B-A4B) |
| Parametros totales | 25.233.142.046 (metadatos Hub; 26B segun nomenclatura del modelo base) |
| Parametros activos | Aproximadamente 4.000 millones (sufijo A4B del modelo base) |
| Longitud de contexto | No disponible (entrenamiento con seq 1024; contexto nativo del base no especificado) |
| Tipos de cuantizacion | Q8_0 (8 bits) y Q4_K_M (4 bits) |
| Idiomas soportados | Espanol (entrenamiento legal con datos del BOE); idiomas del base no detallados |
| Licencia | Gemma |
| Formato de pesos | GGUF (safetensors disponible en el repo del modelo sin cuantizar) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-26B-A4B-it`, un transformer de tipo Mixture of Experts con unos 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. Sobre esa base se aplico un ajuste fino con LoRA (Tyness Brev final3) que posteriormente se mergeo con los pesos base, generando el modelo en safetensors `tyness-gemma4-final3`, del cual se derivan las cuantizaciones GGUF publicadas en este repositorio.

El entrenamiento del adaptador utilizo 2.949 pares sinteticos de caracter legal en espanol, extraidos o generados a partir del BOE, durante 1 epoca con learning rate 1.5e-4 y longitud de secuencia 1024, alcanzando una loss de 1.6973. No se documenta en la model card el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales, ni la composicion exacta del dataset mas alla de su caracter sintetico y legal. La conversion a GGUF se realizo con llama.cpp e incluye la plantilla de chat de Gemma 4 dentro del propio fichero.

## Capacidades

- Generacion de texto conversacional en espanol, con especializacion en dominio legal y normativa espanola (BOE).
- Razonamiento y respuesta a consultas sobre textos legales, siempre limitado al conocimiento adquirido en el ajuste y en el modelo base.
- Ejecucion local mediante llama.cpp y llama-server, con plantilla de chat embebida en el GGUF.
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidad multilingue del modelo base (no detallada en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Consulta de normativa espanola en local: el modelo puede responder preguntas sobre legislacion del BOE en entornos sin conexion, gracias a su ajuste con 2.949 pares legales y su formato GGUF ejecutable con llama-server.
- Asistencia a despachos y gestorias: integracion en herramientas internas para resumir o explicar articulos y procedimientos legales, desplegando Q4_K_M en equipos con GPU de gama media o incluso CPU.
- Generacion de borradores de documentos legales: redaccion de plantillas y respuestas administrativas en espanol, aprovechando la especializacion del ajuste LoRA en lenguaje juridico.
- Chatbot de atencion ciudadana: atencion en espanol sobre tramites y normativa, con la ventaja de que el modelo corre en infraestructura propia y no requiere servicios externos.
- Prototipado de pipelines RAG legales: el GGUF se puede combinar con bases vectoriales de documentos del BOE para aumentar la precision de las respuestas, usando el modelo como generador final.
- Investigacion sobre ajuste fino en dominios especializados: el repositorio publica safetensors, LoRA y GGUF, lo que permite reproducir el pipeline de merge y cuantizacion para experimentos academicos.
- Evaluacion de cuantizaciones: comparar Q8_0 frente a Q4_K_M en tareas legales para medir la perdida de fidelidad frente al ahorro de memoria y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 43,7 GB, pero cada fichero GGUF es independiente. Q8_0 de un modelo de 25.233 millones de parametros requiere del orden de 25-27 GB de memoria; Q4_K_M, del orden de 14-16 GB.
- GPU recomendadas: para Q8_0, A100 40GB, H100 80GB o RTX 4090 24GB (esta ultima con margen ajustado). Para Q4_K_M, RTX 4090 24GB, RTX 3090 24GB o RTX 4080 16GB.
- Cabe en GPU de consumo: si, en Q4_K_M en GPUs de 16 GB o mas; en Q8_0 en GPUs de 24 GB o mas. En CPU con RAM suficiente (32-48 GB) es viable con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp y llama-server (documentado en la model card), Ollama (por compatibilidad con GGUF), y otros runtimes compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con unos 4.000 millones de parametros activos, se espera un throughput sensiblemente superior al de un modelo denso de 25.000 millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tyness-gemma4-final3-GGUF | 25.233.142.046 totales (A4B) | No disponible | Gemma | GGUF (Q8_0, Q4_K_M) | Ajuste legal en espanol sobre Gemma 4 |
| google/gemma-4-26B-A4B-it | 26B-A4B | No disponible | Gemma | safetensors (base) | Modelo base sin ajuste legal; multilingue general |
| jasonjimnz/tyness-gemma4-final3 | 25.233.142.046 | No disponible | Gemma | safetensors | Mismo modelo sin cuantizar |
| jasonjimnz/tyness-gemma4-final3-lora | No disponible | No disponible | Gemma | adaptador LoRA | Adaptador original de Tyness Brev final3 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria (modelos legales en espanol o Gemma 4 sin ajuste).

## Limitaciones y advertencias

- Riesgo de alucinacion elevado en un dominio legal: el ajuste se realizo con solo 2.949 pares sinteticos y 1 epoca, con una loss de 1.6973, lo que sugiere un ajuste limitado y posible sobreajuste al dataset sintetico.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los sesgos del modelo base Gemma 4.
- Limitaciones de contexto: la longitud de secuencia de entrenamiento fue 1024 tokens, por lo que el comportamiento en contextos mas largos no esta validado.
- Idioma: el ajuste se realizo en espanol peninsular con datos del BOE; el rendimiento en otras variantes del espanol o en otros idiomas no esta documentado.
- Restricciones de licencia: la licencia es la Gemma de Google; su uso comercial esta sujeto a los terminos de dicha licencia, que deben revisarse antes de cualquier despliegue en produccion.
- Advertencia para produccion: el modelo no debe usarse como fuente de asesoramiento legal sin revision humana; es un modelo experimental con 0 descargas y 0 likes en el Hub, sin validacion por parte de la comunidad.
- No hay informacion sobre soporte de tool calling, agentes o modo de razonamiento, por lo que no deben asumirse en pipelines que dependan de esas capacidades.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/jasonjimnz/tyness-gemma4-final3-GGUF
- Modelo sin cuantizar (safetensors): https://huggingface.co/jasonjimnz/tyness-gemma4-final3
- Adaptador LoRA original: https://huggingface.co/jasonjimnz/tyness-gemma4-final3-lora
- Modelo base: google/gemma-4-26B-A4B-it (referenciado en los metadatos del Hub; sin URL explicita en la informacion disponible)
