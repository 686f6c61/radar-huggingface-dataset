# loom-fun/nvidia-NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-loom

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-4GB es un modelo multimodal de tipo image-text-to-text desarrollado por NVIDIA, distribuido originalmente en formato GGUF cuantizado Q4_K_M con un peso aproximado de 4 GB. El repositorio analizado, `loom-fun/nvidia-NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-loom`, no contiene pesos nuevos: es un paquete de despliegue (programas `.loom` y un `model.json`) generado con el flujo `loom-skills` que envuelve el checkpoint GGUF sin modificarlo para ejecutarlo sobre GPUs AMD.

El paquete esta orientado especificamente a hardware AMD: el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB). Su interes practico esta en que ofrece un runtime alternativo (`loom-serve`, instalable via `hrx-loom[hf]`) con decodificacion especulativa DFlash y cifras de rendimiento medidas frente a llama.cpp en ROCm y Vulkan sobre el mismo GGUF.

La relevancia actual es doble: por un lado, demuestra la viabilidad de servir modelos multimodales de ~4 GB en hardware AMD consumer y profesional; por otro, introduce una comparativa de throughput publicada y reproducible (runs de DevLab Dispatch) que situa a Loom entre un 24 % y un 92 % por encima de llama.cpp segun la metrica. La licencia del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NVIDIA Nemotron-3.5-Bolt; el paquete no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65 536 tokens en la configuracion de referencia de llama.cpp ROCm; 36 864 en Vulkan (valor de despliegue, no limite declarado del modelo) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete incluye ademas un draft model DFlash en BF16 para decodificacion especulativa |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf`); paquete Loom con programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base. Los metadatos de la model card incluyen la etiqueta `gemma4`, lo que sugiere una familia derivada de Gemma 4, pero no se aportan detalles sobre numero de capas, dimensiones ocultas, tipo de atencion ni mecanismo de mezcla de expertos. Tampoco se indica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada no esta en el modelo sino en el stack de despliegue. El paquete utiliza decodificacion especulativa con un modelo borrador DFlash (`Nemotron-3.5-Bolt-E4B-DFlash-BF16.gguf`), con una profundidad de borrador de 3 en Loom y `--spec-draft-n-max 7` en llama.cpp, y reporta una tasa de aceptacion del 61 % de tokens borradorados. Ademas, `loom-serve` emplea espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de asignacion fija (`--pool_backing=fixed`) para reducir overhead en el APU Strix Halo. El modelo soporta un modo de pensamiento opcional, desactivable mediante `enable_thinking: false` en la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con `/v1/chat/completions`.
- Procesamiento de imagen y texto conjuntamente (pipeline `image-text-to-text`), con etiqueta `vision` en los metadatos.
- Modo de razonamiento opcional (thinking mode) controlable por peticion a traves de `chat_template_kwargs`.
- Decodificacion especulativa con modelo borrador DFlash para acelerar la generacion.
- Servicio concurrente: la configuracion de referencia soporta 4 streams en paralelo.
- Contexto largo de hasta 65 536 tokens en la configuracion ROCm documentada.
- Integracion con Lemonade (`lemonade pull`) y con el servidor `loom-serve` sobre ROCm.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el modelo se sirve con `loom-serve` sobre Strix Halo o R9700 y responde via API OpenAI-compatible, lo que permite integrarlo en frontends existentes sin reescribir la capa de cliente.
- Procesamiento de documentos largos: con 65 536 tokens de contexto en ROCm y un prefill medido de 2345,5 tok/s a 32k, es adecuado para resumir o extraer informacion de contratos, informes o expedientes completos en una sola pasada.
- Analisis de imagenes con texto asociado: el pipeline `image-text-to-text` permite describir capturas, extraer texto de documentos escaneados o responder preguntas sobre figuras en un flujo local sin salida a la nube.
- Atencion al cliente automatizada en infraestructura propia: el soporte de 4 streams concurrentes con 211,5 tok/s agregados permite atender varias conversaciones simultaneas en una sola GPU R9700.
- Prototipado de agentes con razonamiento visible: el modo thinking activable por peticion facilita depurar cadenas de razonamiento en tareas de planificacion antes de pasar a produccion.
- Evaluacion de rendimiento de hardware AMD: el paquete incluye cifras de referencia y comandos reproducibles, por lo que sirve como banco de pruebas para comparar ROCm frente a Vulkan en Strix Halo y R9700.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su inclusion en productos comerciales sin obligaciones de atribucion adicionales mas alla del aviso de copyright.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom frente al mejor backend de llama.cpp (ROCm b1374 o Vulkan b12211):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 94,1 | +51 % | 62 % |
| Decode tok/s, contexto 2k | 77,8 | +51 % | 58 % |
| Decode tok/s, contexto 32k | 56,0 | +34 % | 54 % |
| Prefill tok/s, documento 1k | 2680,5 | +60 % | 29 % |
| Prefill tok/s, documento 2k | 2966,3 | +73 % | 32 % |
| Prefill tok/s, documento 8k | 2960,9 | +80 % | 34 % |
| Prefill tok/s, documento 16k | 2731,6 | +84 % | 33 % |
| Prefill tok/s, documento 32k | 2345,5 | +92 % | 31 % |
| 4 streams, decode agregado tok/s | 211,5 | +24 % | 76 % |
| Decodificacion especulativa, tokens aceptados | 61 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de throughput, no de capacidad.

## Requisitos de hardware

- VRAM estimada: el checkpoint GGUF Q4_K_M ocupa aproximadamente 4 GB; el pool de memoria debe sumar espacio para el contexto (hasta 65 536 tokens) y para el modelo borrador DFlash en BF16.
- GPU soportadas de forma explicita: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: el tamano del checkpoint permitiria en principio ejecutarlo en GPUs con 8 GB o mas, pero la informacion solo valida Strix Halo y R9700; no se documentan pruebas en Radeon RX consumer ni en NVIDIA.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`) y llama.cpp (ROCm o Vulkan) usando el mismo GGUF.
- Latencia y throughput: 94,1 tok/s en decode de prompt corto y 2680,5 tok/s de prefill a 1k en Strix Halo con Loom; 211,5 tok/s agregados con 4 streams.
- Nota de medicion: las cifras se tomaron el 2026-12-02 con hrx-loom 0.3.0 sobre runners DevLab; el dispositivo concreto no quedo registrado y los runners difieren entre sesiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B-4GB (este paquete) | no disponible | 65 536 (config. ROCm) | 94,1 tok/s decode en Strix Halo con Loom | MIT | Hugging Face (loom-fun) |
| Mismo GGUF servido con llama.cpp ROCm b1374 | no disponible | 65 536 | Base de comparacion (Loom +51 % en decode corto) | MIT (hereda) | llama.cpp |
| Mismo GGUF servido con llama.cpp Vulkan b12211 | no disponible | 36 864 | Base de comparacion | MIT (hereda) | llama.cpp |

No se dispone de datos para comparar con modelos alternativos de la misma categoria y tamano (por ejemplo, otros multimodales de ~4 GB cuantizados), ya que la informacion proporcionada no incluye sus especificaciones ni mediciones equivalentes.

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB de tamano, por lo que los pesos no estan alojados en el; el paquete descarga el GGUF desde el repositorio base de NVIDIA.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de calidad del modelo base.
- Los idiomas soportados no estan declarados; no se puede asumir un rendimiento uniforme en castellano.
- El limite real de contexto del modelo no se especifica: los valores 65 536 y 36 864 son configuraciones de servidor, no necesariamente el maximo entrenado.
- El soporte de tool calling y de flujos de agente no esta confirmado en la informacion disponible.
- El rendimiento solo esta validado en dos dispositivos AMD concretos; extrapolar las cifras a otras GPU no es fiable.
- Las mediciones comparativas usan sesiones y runners distintos para llama.cpp (2026-11-13) y Loom (2026-12-02), y llama.cpp no se re-midio para este paquete.
- El margen de +-3 % se considera empate segun la propia metodologia; margenes menores no deben interpretarse como ventajas reales.
- La licencia MIT del paquete no exime de verificar la licencia y condiciones del modelo base de NVIDIA antes de un uso comercial.
- El paquete depende de `hrx-loom` 0.3.0 y de un commit de hrx-system no registrado, lo que puede afectar a la reproducibilidad a largo plazo.

## Enlaces

- Repositorio del paquete en Hugging Face: https://huggingface.co/loom-fun/nvidia-NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-loom
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Repositorio de Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de referencia de llama.cpp (DevLab Dispatch 43400470470): https://github.com/loom-fun/loom-skills/actions/runs/43400470470/job/131801831202
- Run de referencia de Loom (DevLab Dispatch 46934832169): https://github.com/loom-fun/loom-skills/actions/runs/46934832169
