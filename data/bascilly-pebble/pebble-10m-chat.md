# bascilly-pebble/Pebble-10M-Chat

## Resumen

Pebble-10M-Chat es un modelo de generacion de texto de muy pequeno tamano (11.068.176 parametros, aproximadamente 11 millones) desarrollado por bascilly AI y distribuido a traves de la suborganizacion bascilly-pebble en Hugging Face. Se trata de un espejo oficial del modelo original `bascilly-ai/Pebble-10M-Chat`, con los mismos pesos y arquitectura, publicado bajo licencia Apache 2.0.

El modelo emplea una arquitectura hibrida con proporcion 3:1 entre capas Mamba2 y capas de atencion, una combinacion que busca aunar la eficiencia de los modelos de espacio de estados (SSM) con la capacidad de modelado selectivo de la atencion clasica. Con solo 11 millones de parametros, su interes no reside en competir con modelos de gran escala, sino en servir como banco de pruebas para arquitecturas hibridas, experimentacion educativa y despliegue en entornos con restricciones extremas de recursos.

Esta orientado a generacion de texto en ingles y su relevancia actual es limitada fuera del ambito de investigacion y prototipado: permite estudiar el comportamiento de una mezcla Mamba2/Atencion a una escala que cabe en cualquier dispositivo, aunque su capacidad de conocimiento factual y razonamiento sera necesariamente muy reducida por su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + Attention (proporcion 3:1) |
| Parametros totales | 11.068.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; al ser un modelo de ~11M, la cuantizacion es poco relevante) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (requiere `custom_code` para cargar la arquitectura) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida que combina capas Mamba2 con capas de atencion en una proporcion 3:1, es decir, por cada capa de atencion hay tres capas Mamba2. Mamba2 es una evolucion de los modelos de espacio de estados estructurados que ofrece complejidad lineal en la longitud de secuencia frente a la complejidad cuadratica de la atencion, lo que en teoria permite manejar secuencias largas con menor coste computacional y de memoria. La mezcla con capas de atencion busca recuperar parte de la capacidad de recuperacion exacta de informacion que los SSM puros pueden perder.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. El modelo se distribuye como un fine-tune de chat (sufijo `-Chat`) sobre el checkpoint base `bascilly-ai/Pebble-10M-Chat`, pero los detalles del proceso de ajuste no estan documentados en la informacion disponible. Requiere `trust_remote_code` o la carga del codigo personalizado incluido en el repositorio para instanciar la arquitectura.

## Capacidades

- Generacion de texto autoregresiva en ingles, limitada por el reducido tamano del modelo.
- Conversacion de chat basica, segun indica el sufijo `-Chat` del checkpoint.
- Modelado de secuencias con coste lineal gracias a las capas Mamba2, potencialmente ventajoso en contextos largos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles declarado.
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Investigacion de arquitecturas hibridas: el modelo permite experimentar con la mezcla 3:1 Mamba2/Atencion a una escala minima, comparando su comportamiento frente a transformers puros del mismo tamano en tareas controladas.
- Educacion y docencia: sirve para ilustrar el funcionamiento interno de un modelo de lenguaje y de los SSM en cursos o talleres, ya que puede ejecutarse en CPU en milisegundos.
- Pruebas de infraestructura y pipelines: util como modelo "dummy" para validar integraciones de serving (APIs, colas, monitorizacion) sin consumir recursos de GPU.
- Prototipado de interfaces de chat: permite construir y depurar la capa de aplicacion (UI, gestion de historial, streaming) antes de sustituir el backend por un modelo mayor.
- Experimentos de destilacion o inicializacion: puede actuar como punto de partida o modelo estudiante en investigacion sobre entrenamiento eficiente.
- Pruebas de cuantizacion y herramientas de serializacion: al ser un modelo diminuto, es adecuado para verificar conversiones de formato y flujos de exportacion con `custom_code`.
- Generacion de texto de relleno o sintetico en entornos de test, donde la calidad linguistica no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los pesos (~44 MB), por lo que cabe holgadamente en cualquier GPU, iGPU o incluso en CPU.
- GPU recomendadas: ninguna en particular; cualquier GPU consumer (GTX 10xx o superior, RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en la mayoria de dispositivos moviles o embebidos.
- Opciones de despliegue: al requerir `custom_code`, la integracion con vLLM, llama.cpp u Ollama no esta garantizada; lo mas fiable es cargarlo con `transformers` usando `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles; por el tamano, la latencia deberia ser de pocos milisegundos por token en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-10M-Chat | 11,07 M | no disponible | Hibrida Mamba2/Atencion (3:1) | Apache 2.0 | Hugging Face |
| Modelos tipo TinyLlama / SmolLM (escala ~100M-1B) | 100 M - 1,1 B | 2k - 8k (segun version) | Transformer | Apache 2.0 / MIT (variable) | Hugging Face |
| Modelos Mamba puros (p. ej. variantes pequenas de Mamba-2) | variable | variable | SSM puro | Apache 2.0 (mayoria) | Hugging Face / GitHub |

No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa con alternativas; la comparativa anterior es meramente estructural.

## Limitaciones y advertencias

- Con 11 millones de parametros, la capacidad de conocimiento factual, razonamiento y coherencia en respuestas largas es muy limitada; es probable que produzca texto incoherente o repetitivo fuera de dominios muy acotados.
- Riesgo elevado de alucinacion y de respuestas sin fundamento.
- Sesgos conocidos: no documentados, pero al entrenarse presumiblemente con datos web en ingles puede heredar sesgos de ese corpus.
- Limitacion idiomatica: solo se declara soporte de ingles; el rendimiento en castellano sera previsiblemente pobre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de codigo personalizado (`custom_code`); conviene auditar dicho codigo antes de integrarlo en produccion.
- No apto para produccion en tareas que requieran fiabilidad: no debe usarse para atencion al cliente real, generacion de codigo critico ni decisiones automatizadas.
- La ausencia de documentacion sobre contexto, datos de entrenamiento y alineacion dificulta evaluar su robustez y seguridad.
- El repositorio figura como espejo de `bascilly-ai/Pebble-10M-Chat`; para soporte y actualizaciones debe consultarse el repositorio original.

## Enlaces

- Modelo en Hugging Face (espejo): https://huggingface.co/bascilly-pebble/Pebble-10M-Chat
- Modelo original: https://huggingface.co/bascilly-ai/Pebble-10M-Chat
- Organizacion bascilly-ai: https://huggingface.co/bascilly-ai
- Organizacion bascilly-pebble: https://huggingface.co/bascilly-pebble
