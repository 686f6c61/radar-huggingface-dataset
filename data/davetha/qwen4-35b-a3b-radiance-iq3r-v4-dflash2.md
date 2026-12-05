# davetha/Qwen4-35B-A3B-Radiance-IQ3R-V4-DFlash2

## Resumen

Qwen4-35B-A3B-Radiance-IQ3R-V4-DFlash2 es una cuantizacion empaquetada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario davetha. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del modelo base a un contenedor propietario del motor Radiance 2.5.0, pensado para ejecutarse en una unica GPU de 32 GB. El paquete integra ademas el drafter de difusion por bloques Qwen4-35B-A3B-Dflash2 de RadixArk, que actua como modelo de decodificacion especulativa.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. La cuantizacion IQ3R-V4 aplica 3 bits a los expertos enrutados mediante un esquema de trellis calculado con ajuste GPTQ, mientras que otras partes del modelo (entradas de tronco, mezcladores de hiperconexion, tabla de n-gramas y torre de vision) se mantienen en precisiones superiores.

La relevancia de esta publicacion es fundamentalmente practica: demuestra una ruta para servir un MoE de 35B con contexto de 200 000 tokens en hardware de consumo de 32 GB, con aceleracion por decodificacion especulativa y soporte para ROCm sobre arquitecturas RDNA4. En el momento de redactar esta ficha el repositorio indica que la conversion sigue en curso y que los ficheros aun no se han subido, por lo que no hay pesos descargables ni resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes de estado (SSM) y torre de vision; decodificacion especulativa con drafter de difusion por bloques |
| Parametros totales | 35 000 millones (35B), segun nomenclatura del modelo base |
| Parametros activos | 3000 millones (3B), segun nomenclatura A3B del modelo base |
| Longitud de contexto | 200 000 tokens (configuracion de servicio incluida) |
| Tipos de cuantizacion | IQ3R-V4: expertos enrutados a 3 bits (trellis con rotacion fwht128 y act order, ajuste GPTQ); entradas de tronco `attn_qg` y `ssm_inz` a 5 bits; resto en int8 rotado; mezcladores E4M3; lineales del drafter en int8 rotado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.rad` (Radiance 2.5.0 o superior); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE con 35B parametros totales y 3B activos. La model card de esta cuantizacion menciona explicitamente entradas de tronco denominadas `attn_qg` y `ssm_inz`, lo que indica la presencia de componentes de atencion y de espacio de estados (SSM) en el tronco, ademas de una torre de vision que se conserva en la conversion. Tambien se cita una tabla de n-gramas y mezcladores de hiperconexion, lo que sugiere un diseno hibrido con mecanismos auxiliares mas alla del transformer clasico. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion principal de esta publicacion es el esquema de cuantizacion IQ3R-V4 combinado con el drafter DFlash2. Los expertos enrutados se comprimen a 3 bits mediante un trellis calculado con rotacion fwht128 y orden de activacion, calibrado sobre las matrices de Hessian del modelo original con ajuste GPTQ. Las entradas criticas del tronco se mantienen a 5 bits y el resto del modelo en int8 rotado para preservar calidad. El drafter DFlash2 de RadixArk es un modelo de difusion por bloques que actua como decodificador especulativo con ventana adaptativa, lo que permite generar varios tokens por paso de verificacion. La configuracion de servicio incluida usa KV cache en int8 y esta pensada para un unico dispositivo con tensor parallelism 1.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de vision: la torre de vision se conserva integra en la conversion, por lo que el modelo mantiene entrada multimodal de imagenes.
- Decodificacion especulativa acelerada mediante el drafter DFlash2 con ventana adaptativa, orientada a reducir la latencia por token generado.
- Contexto largo de hasta 200 000 tokens en la configuracion de servicio incluida, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades de codigo y matematicas: no disponibles de forma explicita en la informacion proporcionada, aunque son esperables en la familia Qwen; no se confirman en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara lista de idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en una sola GPU de 32 GB: con 200 000 tokens de contexto y KV cache en int8, el modelo puede ingerir contratos, informes o bases de codigo completas sin fragmentacion, lo que resulta util para revision legal o auditoria tecnica en estaciones de trabajo con una sola tarjeta.
- Asistencia sobre imagenes en entornos con recursos limitados: al conservarse la torre de vision, permite tareas de descripcion, extraccion de datos de capturas o interpretacion de diagramas en hardware de consumo, sin necesidad de un segundo modelo multimodal.
- Prototipado de agentes conversacionales de baja latencia: el drafter DFlash2 reduce el coste por token generado, lo que hace viable servir un MoE de 35B en escenarios interactivos donde la latencia percibida es critica.
- Despliegue en infraestructura AMD ROCm: la configuracion esta preparada para dispositivos `/dev/kfd` y `/dev/dri` con grupos video y render, lo que la hace adecuada para estaciones con GPUs RDNA4 o CDNA2 que no pueden usar CUDA.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden usar este contenedor para medir la perdida de calidad de IQ3R-V4 frente al modelo original en tareas de su dominio, ya que se incluyen las recetas `.recipe` empleadas.
- Servicio self-hosted con requisitos de privacidad: al ejecutarse en un contenedor Docker local con montaje de solo lectura del repositorio, encaja en entornos donde los datos no pueden salir de la infraestructura propia, como sanidad o sector publico.
- Experimentacion con decodificacion especulativa: el paquete permite comparar el rendimiento del drafter de difusion por bloques frente a decodificacion autoregresiva estandar en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete esta disenado para una unica GPU de 32 GB, segun declara el autor. Con 35B parametros totales y cuantizacion mixta de 3 a 8 bits, el peso del modelo se situa en el rango aproximado de 15 a 20 GB, dejando el resto para KV cache en int8 y el estado del drafter; no se proporciona una cifra exacta.
- GPU recomendadas: tarjetas de 32 GB como la RTX 5090 en el ambito consumer, o GPUs de datacenter con 32 GB o mas. La configuracion esta orientada a ROCm, por lo que se esperan Radeon de arquitectura RDNA4 e Instinct CDNA2.
- Compatibilidad con GPU de consumo: si, segun el autor, en tarjetas de 32 GB. No se confirma el funcionamiento en GPUs de 24 GB.
- Opciones de despliegue: exclusivamente mediante el motor Radiance 2.5.0 o superior, distribuido como imagen Docker `stilldeadcode/radiance:2.5.0`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.rad`.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni de factor de aceleracion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ3R-V4-DFlash2 | 35B totales / 3B activos | 200K | IQ3R-V4 propietaria | Apache 2.0 | Pesos aun no subidos (conversion en curso) |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | Original en alta precision | Apache 2.0 | Disponible en Hugging Face |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B totales / 3B activos | no disponible | Drafter original | no disponible | Disponible en Hugging Face |

La comparacion con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. Frente al modelo base, esta cuantizacion sacrifica precision numerica a cambio de reducir el espacio en disco y VRAM, e incorpora el drafter especulativo para compensar latencia.

## Limitaciones y advertencias

- El repositorio indica explicitamente que la conversion sigue en curso y que los ficheros se subiran cuando termine; en el momento de redactar esta ficha no hay pesos descargables.
- El formato `.rad` es propietario del motor Radiance y no es portable a otros runners. La dependencia de la version 2.5.0 o superior limita la integracion en stacks estandar.
- La cuantizacion a 3 bits de los expertos enrutados puede degradar tareas sensibles a precision numerica, como matematicas complejas o generacion de codigo con dependencias sutiles. No se han publicado evaluaciones que cuantifiquen esta perdida.
- No se declara lista de idiomas soportados; el rendimiento en castellano o en idiomas distintos del ingles y el chino no esta verificado.
- No hay informacion sobre sesgos del modelo base ni sobre filtros de seguridad aplicados en esta conversion.
- Riesgo de alucinacion: inherente al modelo base; no se documenta ninguna mitigacion adicional en el paquete.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenedor ni sobre el drafter de terceros integrado.
- La configuracion Docker requiere privilegios elevados (`--pid host`, `--security-opt seccomp=unconfined`, `--ulimit memlock=-1`), lo que puede no ser aceptable en entornos de produccion con politicas de seguridad estrictas.
- El soporte esta orientado a ROCm; el funcionamiento en CUDA no se menciona y podria no estar disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ3R-V4-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance (repositorio): https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
