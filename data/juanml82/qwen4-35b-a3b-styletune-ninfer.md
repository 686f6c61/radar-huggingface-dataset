# juanml82/Qwen4-35B-A3B-StyleTune-ninfer

## Resumen

`juanml82/Qwen4-35B-A3B-StyleTune-ninfer` es un artefacto de pesos cuantizados en Q8 del modelo `Gryphe/Qwen4-35B-A3B-StyleTune`, un fine-tune de estilo sobre la familia Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token). Lo publica el usuario juanml82 el 8 de diciembre de 2026 y su proposito no es entrenar un modelo nuevo, sino empaquetar el checkpoint base en un formato optimizado para el runtime `ninfer-all` de wavecut, que permite servir el modelo con residencia de expertos en host y contexto largo.

El modelo subyacente esta orientado a conversacion, escritura creativa y roleplay, con un ajuste de estilo (style-tune) realizado por Gryphe sobre el modelo base Qwen4. El repositorio ocupa 60,1 GB, coherente con pesos en Q8 de un MoE de 35B, e incluye la tabla de n-gramas necesaria para el modo de decodificacion especulativa de ninfer. La licencia declarada es Apache 2.0 y el unico idioma soportado es ingles.

Su relevancia practica es limitada pero especifica: sirve para desplegar el modelo original en entornos donde `ninfer-all` ofrece ventajas de gestion de memoria (expertos en host, contexto de hasta 262.144 tokens) frente a runtimes convencionales como vLLM o llama.cpp. El repositorio no tiene descargas ni likes en el momento de la consulta y no incluye resultados de evaluacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), familia Qwen4 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B), segun el sufijo A3B |
| Longitud de contexto | hasta 262.144 tokens en la configuracion de ejemplo de ninfer-all |
| Tipos de cuantizacion | Q8 (artefacto publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato nativo de ninfer (expertos y tabla n-gram separados en dos ficheros); no disponible en safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE: un transformer con mezcla de expertos en el que solo se activa una fraccion de los parametros por token (aproximadamente 3B de 35B). Esta relacion de activacion reduce el coste de inferencia respecto a un modelo denso de 35B, a cambio de requerir memoria para almacenar todos los expertos. El artefacto de este repositorio no es un entrenamiento nuevo: es una conversion a Q8 del checkpoint `Gryphe/Qwen4-35B-A3B-StyleTune`, que a su vez es un fine-tune de estilo sobre Qwen4-35B-A3B orientado a conversacion y roleplay.

La innovacion tecnica del empaquetado es la integracion con `ninfer-all`: los expertos se separan en un fichero y la tabla de n-gramas en otro, lo que permite decodificacion especulativa basada en n-gramas y residencia de expertos en memoria host (`--expert-residency host`) para modelos que no caben completos en VRAM. El autor indica que la tabla de n-gramas podria intercambiarse por otra compatible con ninfer. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Escritura creativa y roleplay, objetivo declarado del style-tune.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no verificados en este artefacto).
- Soporte de vision segun la bandera `--vision` del comando de ejemplo de ninfer-all.
- Contexto largo de hasta 262.144 tokens en la configuracion de despliegue.
- Decodificacion especulativa mediante tabla de n-gramas en el runtime ninfer.
- Compatibilidad con API estilo OpenAI (`/v1/chat/completions`) a traves de ninfer-all.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el style-tune de Gryphe esta orientado a este escenario y el contexto de 262.144 tokens permite mantener personajes y tramas largas sin perder coherencia, con decodificacion especulativa que acelera la generacion de texto creativo.
- Asistente conversacional en ingles con memoria extensa: el contexto largo permite incluir documentos o historiales completos en el prompt, util para soporte tecnico o consultoria donde se arrastra mucha informacion entre turnos.
- Despliegue en entornos con VRAM limitada: la residencia de expertos en host permite ejecutar un modelo de 35B en Q8 (60 GB) en maquinas cuyo limite de VRAM no cubriria los pesos completos, manteniendo solo los expertos activos en GPU.
- Servicio local compatible con OpenAI: el endpoint `/v1/chat/completions` de ninfer-all permite integrarlo como backend en aplicaciones existentes que consumen la API de OpenAI sin reescribir el cliente.
- Generacion de texto asistida por vision: con `--vision` activado, el modelo puede procesar imagenes junto con texto, util para descripcion de imagenes o analisis de capturas en flujos conversacionales.
- Experimentacion con decodificacion especulativa: la tabla de n-gramas separada permite probar y sustituir tablas para medir el impacto en latencia, un caso de uso orientado a investigacion de inferencia eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en Q8 ocupan aproximadamente 35-40 GB si se cargan completos en GPU; con `--expert-residency host` solo se mantienen en VRAM los expertos activos y el resto de capas, reduciendo el requisito a una fraccion de esa cifra (no cuantificada en la informacion disponible).
- GPU recomendadas: el ejemplo usa `--gpus all` con CUDA 13.4; por tamano de pesos en Q8, GPUs como A100 80 GB o H100 80 GB cubren el modelo completo, y una RTX 4090 (24 GB) solo es viable con residencia de expertos en host.
- Cabe en GPU de consumo: si, mediante el modo de residencia en host de ninfer-all, con penalizacion de latencia por el trafico de expertos entre host y GPU.
- Opciones de despliegue: `ninfer-all` (contenedor `ghcr.io/iamwavecut/ninfer-all:cuda13.4`); vLLM, llama.cpp, Ollama y TGI no son compatibles con el formato nativo de este repositorio, aunque el modelo base podria ejecutarse en esos runtimes desde su repositorio original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| juanml82/Qwen4-35B-A3B-StyleTune-ninfer | 35B totales / 3B activos | hasta 262.144 tokens (ninfer) | Apache 2.0 | Solo formato ninfer, 0 descargas |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B totales / 3B activos | no disponible | Apache 2.0 | Repositorio base en Hugging Face |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | Apache 2.0 (segun familia Qwen) | Repositorio oficial de Qwen |
| Otros MoE de ~30-40B con ~3B activos | rango similar | variable | variable | no disponible en la informacion proporcionada |

La diferencia clave frente al checkpoint base es el formato: este repositorio solo es utilizable con ninfer-all, mientras que el modelo de Gryphe y el Qwen4 original se despliegan con los runtimes habituales.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues en este artefacto.
- El style-tune orientado a roleplay puede sesgar el tono hacia estilos narrativos o de personaje, poco adecuado para respuestas tecnicas neutras.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- El formato de pesos es exclusivo de ninfer-all: no se puede cargar directamente en vLLM, llama.cpp, Ollama ni TGI.
- El comando de ejemplo del autor menciona un bug con NVIDIA y requiere personalizacion de directorios; el despliegue no esta probado de forma generica.
- La tabla de n-gramas puede ser intercambiable, pero no se documenta que tablas son compatibles ni su efecto en la calidad.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 8 de diciembre de 2026: no hay validacion comunitaria del artefacto.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y del fine-tune de Gryphe deberian verificarse en sus repositorios respectivos.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/juanml82/Qwen4-35B-A3B-StyleTune-ninfer
- Modelo base (fine-tune de Gryphe): https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Runtime ninfer-all: https://github.com/iamwavecut/ninfer-all
- Imagen de contenedor: ghcr.io/iamwavecut/ninfer-all:cuda13.4
