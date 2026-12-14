# changh95/rdt2-base-p150

## Resumen

rdt2-base-p150 es un paquete de despliegue, publicado por el usuario changh95, que permite ejecutar los modelos RDT2 (Robotics Diffusion Transformer 2) sobre hardware Tenstorrent p150. No se trata de un modelo nuevo con pesos propios, sino de una adaptación de inferencia de los checkpoints oficiales del equipo RDT2: RDT2-FM (experto de acciones por flow matching) y RDT2-VQ (Qwen2.5-VL-7B con tokenizador de acciones RVQ). Los pesos se incluyen sin modificar.

El modelo subyacente es un modelo visión-lenguaje-acción (VLA) para manipulación bimanual. La torre de visión (0,68B parámetros) y las primeras 13 capas del modelo de lenguaje de Qwen2.5-VL-7B procesan las imágenes de dos cámaras de muñeca y una instrucción en lenguaje natural; sus cachés clave/valor condicionan un experto de acciones de 0,49B parámetros (14 bloques, dimensión oculta 1024) que genera un chunk de acciones mediante pasos de flow matching de Euler.

La relevancia de este paquete es de infraestructura: demuestra el despliegue de un VLA de robótica sobre aceleradores Tenstorrent, con preprocesado oficial incluido (concatenación de cámaras, redimensionado de Qwen2.5-VL, plantilla de chat) y desnormalización de acciones. El repo ocupa 3,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrida: Qwen2.5-VL-7B (visión + LM) como backbone y experto de acciones RDT con flow matching; perfil alternativo RDT2-VQ con tokenizador RVQ |
| Parametros totales | 7B en el backbone Qwen2.5-VL; 0,68B torre de visión + 3,58B LM (hasta capa 13, con embedding) + 0,49B experto de acciones en el perfil por defecto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | instrucción de hasta 112 tokens; buckets de prompt de 416, 448 o 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards de RDT2-VQ y del experto de acciones RDT2-FM), servidos mediante contenedor Docker de tt-model-manager |

## Arquitectura y entrenamiento

La arquitectura combina un backbone visión-lenguaje Qwen2.5-VL-7B con un experto de acciones específico de robótica. En el perfil por defecto, solo se ejecutan la torre de visión y las capas 0 a 13 del LM; sus cachés KV condicionan el experto de acciones RDT (14 bloques, hidden size 1024), que transforma ruido gaussiano en un chunk de acciones mediante flow matching de Euler. La inferencia consume aproximadamente 4,6 TFLOP por llamada con 5 pasos. El perfil `vq` ejecuta las 28 capas completas de Qwen2.5-VL-7B para generar 27 tokens de acción que un tokenizador RVQ decodifica al mismo chunk de 24x20.

Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada; la model card remite a las fichas originales de RDT2-FM y RDT2-VQ. La innovación técnica de este paquete es de despliegue: la torre de visión y el experto de acciones corren cada uno como un programa de dispositivo persistente, el LM se implementa con operaciones tt-nn y tres programas fusionados por capa (suma residual con RMSNorm, split de cabeza con rotary embedding, proyecciones gate/up del MLP con su producto SiLU), y cada bucket de longitud de prompt se reproduce desde su propia traza capturada.

## Capacidades

- Generación de chunks de acciones para manipulación bimanual: 24 pasos futuros a 30 Hz con 20 valores por paso para dos brazos UR5e (posición del efector final, rotación 6D relativa a la pose actual y anchura de pinza por brazo).
- Comprensión de instrucciones en lenguaje natural de hasta 112 tokens combinadas con imágenes de dos cámaras de muñeca.
- Procesamiento de imágenes estéreo 384x384 por cámara, concatenadas lado a lado y redimensionadas a 392x756.
- Integración opcional de estado propioceptivo de 20 valores.
- Dos perfiles de servicio: flow matching (RDT2-FM) con 1 a 16 pasos configurables al arrancar el servidor (5 por defecto) y VQ (RDT2-VQ) con generación autorregresiva de tokens de acción.
- Servidor HTTP propio con endpoint `/predict` que acepta imágenes en base64, instrucción y semilla.
- Soporte de tool calling, agentes, multilingüismo o modos de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Investigación en políticas VLA: inspeccionar el comportamiento de los checkpoints RDT2-FM y RDT2-VQ sobre hardware Tenstorrent, comparando implementaciones y verificando que los chunks generados coinciden con la salida del código oficial (el smoke test del repo hace exactamente esta comparación).
- Evaluación offline de políticas: ejecutar peticiones una a una contra el endpoint `/predict` con grabaciones bimanuales de UR5e para medir la calidad de los chunks de acción sin necesidad de un robot físico.
- Reproducción de experimentos: el paquete fija los commits de los checkpoints (`f803808e` para RDT2-FM, `ec7e7f3a` para RDT2-VQ), lo que permite reproducir resultados con pesos verificables.
- Desarrollo de pipelines de robótica: el servidor incluye el preprocesado oficial completo (concatenación de cámaras, normalización de imagen, plantilla de chat) y la desnormalización de acciones, de modo que un integrador solo necesita enviar imágenes e instrucción.
- Comparación de estrategias de decodificación de acciones: alternar entre el perfil de flow matching (con 1 a 16 pasos) y el perfil VQ permite estudiar el compromiso entre coste computacional y fidelidad del chunk.
- Prototipado sobre aceleradores alternativos: servir un VLA de 7B en p150 como alternativa a GPU, con unos 11 GB de pesos en caché y 4,1 GB de imagen de contenedor, para validar flujos de despliegue en hardware Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p150 (requisito explícito, no hay soporte GPU documentado en este paquete).
- Disco: unos 16 GB libres para el perfil por defecto (11 GB de pesos en caché de Hugging Face y 4,1 GB de imagen de contenedor, con 0,9 GB de descarga). El perfil `vq` descarga 8,3 GB adicionales en su primer arranque (dos shards más, 6,6 GB, y el tokenizador RVQ, 1,7 GB).
- VRAM: no disponible (el paquete está orientado a aceleradores Tenstorrent, no a GPU).
- GPU recomendadas: no disponible para este paquete; los checkpoints originales RDT2 pueden requerir GPU, pero la información proporcionada no detalla requisitos.
- Despliegue: `tt serve changh95/rdt2-base-p150` mediante la CLI de Tenstorrent (`uv tool install tenstorrent`) o `tt-model serve`; requiere Docker y acceso a huggingface.co en el primer arranque.
- Latencia y throughput: no disponibles. El primer arranque compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`. El servidor atiende una petición a la vez según el uso previsto.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rdt2-base-p150 | 7B backbone + 0,49B experto | 512 tokens de prompt | Tenstorrent p150 | apache-2.0 | Hugging Face (este repo) |
| RDT2-FM (original) | 7B backbone + 0,49B experto | no disponible | no disponible | no disponible en la informacion | Hugging Face (robotics-diffusion-transformer/RDT2-FM) |
| RDT2-VQ (original) | Qwen2.5-VL-7B | no disponible | no disponible | no disponible en la informacion | Hugging Face (robotics-diffusion-transformer/RDT2-VQ) |

No se dispone de datos de benchmarks ni de especificaciones de hardware de los checkpoints originales en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El paquete está diseñado para investigación y evaluación offline, una petición a la vez; no se documenta soporte para producción concurrente.
- Requiere hardware Tenstorrent p150; no es desplegable en GPU ni en CPU según la información disponible.
- El número de cámaras está fijado en dos cámaras de muñeca; no admite otras configuraciones de sensores.
- La instrucción está limitada a 112 tokens y el prompt se agrupa en buckets fijos de 416, 448 o 512 tokens.
- El chunk de acciones está especializado en una configuración bimanual UR5e concreta (20 valores por paso, 24 pasos a 30 Hz); no es un modelo general de robótica para otras morfologías sin reentrenamiento.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero los checkpoints base pueden tener condiciones propias que no se detallan en la información proporcionada; conviene revisar las fichas originales antes de un uso comercial.
- El primer arranque requiere red y compilación de kernels (varios minutos); en entornos sin acceso a huggingface.co hay que precargar los ficheros en los commits indicados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- [Hugging Face: changh95/rdt2-base-p150](https://huggingface.co/changh95/rdt2-base-p150)
- [RDT2-FM (modelo base)](https://huggingface.co/robotics-diffusion-transformer/RDT2-FM)
- [RDT2-VQ (modelo base)](https://huggingface.co/robotics-diffusion-transformer/RDT2-VQ)
- [Paper arXiv:2602.03310](https://arxiv.org/abs/2602.03310)
- [Código thu-ml/RDT2](https://github.com/thu-ml/RDT2)
- [tt-model-manager](https://github.com/tenstorrent/tt-model-manager)
- [Requisitos de la CLI de Tenstorrent](https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md)
