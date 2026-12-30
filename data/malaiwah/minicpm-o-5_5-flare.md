# malaiwah/MiniCPM-o-5_5-FLARE

## Resumen

MiniCPM-o-5_5-FLARE es un runtime core para Hyperflare (`flare`), la libreria de inferencia de NVIDIA que prepara y sirve checkpoints con firmas Ed25519. El modelo subyacente es `openbmb/MiniCPM-o-5_5`, un modelo omni (texto, audio, vision) de la familia MiniCPM-o de OpenBMB; este repositorio, publicado por el usuario `malaiwah`, contiene el calibrado BF16 del backbone de texto del checkpoint original, sin modificar los pesos.

El objetivo del paquete es ofrecer una via de despliegue de referencia sobre NVIDIA Blackwell (SM120) con API compatible OpenAI: `/v1/models` y `/v1/chat/completions`, un contexto declarado de 262.144 tokens y salidas validadas frente a la implementacion de referencia. Es relevante porque demuestra el primer hito de integracion de MiniCPM-o 5.5 en Hyperflare, con un formato de pesos firmado y transportable que la herramienta `flare` verifica contra `publisher.json`.

Se trata de un trabajo en progreso (Milestone 1): solo implementa el backbone de texto. El encoder de audio (Whisper-medium), la torre de vision, el decodificador de voz (token2wav) y las sesiones full-duplex en tiempo real no estan soportados todavia. El repo ocupa 69,3 GB y las descargas y likes registrados son 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone de texto del LLM de MiniCPM-o 5.5); en este repo solo se expone la parte de texto |
| Parametros totales | no disponible (los pesos BF16 ocupan aproximadamente 65 GiB, lo que situa el backbone en el orden de 40-60 mil millones de parametros; dato no confirmado) |
| Parametros activos | no aplica (no se describe como MoE en la informacion disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16 unicamente (el core se distribuye en BF16; no se listan GGUF, AWQ, GPTQ ni FP8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` y `weights/*.safetensors` en la rama `gb202`) |

Otros datos tecnicos del core: prefill en chunks de 4.096 tokens, concurrencia de 4 peticiones simultaneas, vocabulario de 248.168 tokens, despliegue `gb202-tp1` en una unica GPU SM120 (tensor parallelism 1).

## Arquitectura y entrenamiento

El checkpoint subyacente `openbmb/MiniCPM-o-5_5` es un modelo omni de la familia MiniCPM-o: combina un LLM con un encoder de audio basado en Whisper-medium, una torre de vision y un decodificador de voz de tipo token2wav, mas un protocolo duplex TDM para sesiones en tiempo real. Este repositorio no reelabora ni reentrena el modelo: segun la model card, los pesos son identicos al checkpoint original (BF16) y simplemente se han empaquetado con la herramienta Ignition para su uso en Hyperflare.

Por tanto, este FLARE es un formato de despliegue, no un fine-tune evaluado: los pesos proceden de `openbmb/MiniCPM-o-5_5` en el commit `b2edea784972888c43d42ce5c76d97ea5814d4b9`, y no hay datos disponibles sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de atencion. Todo ello debe consultarse en la model card del modelo base. La innovacion propia del paquete es operativa: firma Ed25519 de los pesos, verificacion contra `publisher.json`, y un layout de despliegue preconfigurado para `gb202-tp1`.

## Capacidades

- Generacion de texto mediante API compatible OpenAI (`/v1/chat/completions`) con salidas validadas frente a la implementacion de referencia en SM120.
- Conversacion con contexto largo: 262.144 tokens declarados, con prefill en chunks de 4.096 tokens.
- Servicio concurrente de hasta 4 peticiones simultaneas.
- Vocabulario amplio (248.168 tokens) heredado del checkpoint base.
- El modelo base MiniCPM-o 5.5 es omni (audio, vision, voz), pero en este core esas capacidades NO estan activas: audio, vision, salida de voz y duplex no estan soportados por Flare en esta version.
- No disponible: soporte de tool calling, function calling, modo thinking, agentes, matemáticas o codigo, documentado en esta ficha. Debe verificarse en el modelo base.

## Casos de uso

- Servicio de chat de texto con contexto muy largo: el core expone `/v1/chat/completions` con 262.144 tokens de ventana, adecuado para resumir o analizar documentos extensos (informes, actas, bases de codigo) en una sola peticion.
- Evaluacion comparativa de inferencia: al estar validado contra la implementacion de referencia, sirve para medir prestaciones de Hyperflare frente a vLLM o TGI en workloads de texto.
- Integracion en pipelines que requieren pesos verificados: la firma Ed25519 y el `publisher.json` permiten comprobar la procedencia de los pesos antes de cargarlos en produccion, algo relevante en entornos con requisitos de cadena de suministro.
- Pruebas de despliegue en Blackwell: el core preconfigurado `gb202-tp1` esta pensado para validar SM120 con una GPU de 96 GB (RTX PRO 6000 Blackwell), sirviendo como referencia para instalaciones en ese hardware.
- Chatbot interno para documentacion tecnica: hasta 4 peticiones concurrentes con contexto de 262k permiten atender consultas sobre una base documental volcada en el prompt sin necesidad de RAG complejo.
- Generacion de texto por lotes: prefill en chunks de 4.096 tokens y API estandar facilitan tareas de generacion, resumen o extraccion de informacion sobre lotes de documentos largos.
- Prototipado de aplicaciones multimodales por fases: dado que el resto de torres (audio, vision, voz) estan anunciadas como milestones futuros, este core permite empezar a construir la capa de texto y anadir multimodalidad cuando Hyperflare la soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente declara que las salidas son coincidentes con la implementacion de referencia ("reference-matching outputs") en SM120, sin cifras de throughput ni latencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 65 GiB para los pesos BF16, lo que exige una tarjeta de clase 96 GB; no se ofrecen variantes cuantizadas (FP8, int8, GGUF) que reduzcan el consumo.
- GPU recomendadas: NVIDIA SM120 (Blackwell) de 96 GB, por ejemplo RTX PRO 6000 Blackwell, con despliegue `gb202-tp1` (una GPU, tensor parallelism 1).
- Consumer GPU: no cabe en GPUs de consumo actuales (24 GB, 32 GB) en BF16 tal como se distribuye.
- Opciones de despliegue: Hyperflare (`flare download` / `flare run`) con el runtime Helios; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos firmado no es GGUF.
- Latencia y throughput: no disponibles; solo se conocen las cotas de concurrencia (4 peticiones) y el tamano de chunk de prefill (4.096 tokens).
- Instalacion: `flare download malaiwah/MiniCPM-o-5_5-FLARE --gpus 0` y `flare run malaiwah/MiniCPM-o-5_5-FLARE@gb202 --filename model.safetensors --gpus 0`. La herramienta solicita aceptar el namespace `malaiwah` en el primer uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM-o-5_5-FLARE (este repo) | no disponible (~65 GiB en BF16) | 262.144 | safetensors con firma Ed25519, runtime Hyperflare | Apache 2.0 | Solo backbone de texto; audio, vision y voz pendientes |
| openbmb/MiniCPM-o-5_5 (base) | no disponible | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Modelo omni completo con audio, vision y voz; fuente de los pesos |
| Alternativas de simulacion extendida en BF16 | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas con modelos del mismo tamano en la informacion proporcionada |

## Limitaciones y advertencias

- Militar 1 incompleto: solo se sirve el backbone de texto. El encoder de audio (Whisper-medium), la torre de vision, el decodificador token2wav y el protocolo duplex TDM no estan soportados; la model card advierte de que habra re-exportaciones.
- No es un modelo propio ni fine-tune: los pesos son identicos al checkpoint `openbmb/MiniCPM-o-5_5`; los sesgos, riesgo de alucinacion y calidad lingueistica son los del modelo base y no se han re-evaluado aqui.
- Sin cifras de rendimiento: no hay benchmarks, latencias ni throughput publicados para este core.
- Requisito de hardware muy restrictivo: 65 GiB en BF16 y una GPU SM120 de 96 GB; no hay cuantizaciones disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el material de terceros dentro del modelo base (por ejemplo, el encoder Whisper-medium, si se habilita en el futuro) puede tener condiciones adicionales que conviene revisar.
- Verificacion de procedencia: el peso depende de la clave `malaiwah` (huella `a27fb5f0ad61e2016e0ff4d78c4952ceaae655a77a950c1f6cf7de50e257a2f1`); en produccion hay que validar que ese publisher es de confianza, ya que el repositorio tiene autor externo a OpenBMB.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, y creado el 2026-12-29, dos dias antes de la fecha de esta ficha; no hay senales de validacion comunitaria.
- Idiomas soportados no declarados: no hay lista de idiomas verificada en la informacion disponible.
- Dependencia de libreria concreta: se usa la libreria `flare` y el runtime Helios; no hay exportaciones a formatos estandar como GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/malaiwah/MiniCPM-o-5_5-FLARE
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Runtime de inferencia NVIDIA Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Recetas de Hyperflare (incluye la receta de MiniCPM-o): https://github.com/local-inference-lab/hyperflare-recipes
