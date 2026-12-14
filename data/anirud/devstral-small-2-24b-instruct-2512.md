# anirud/devstral-small-2-24b-instruct-2512

## Resumen

Devstral Small 2 (24B) es un modelo de lenguaje de tipo decoder-only, denso, desarrollado por Mistral AI y orientado especificamente a tareas de ingenieria de software agentica: exploracion de repositorios, edicion de multiples ficheros y orquestacion de herramientas. Esta ficha describe el paquete `anirud/devstral-small-2-24b-instruct-2512`, una implementacion comunitaria del checkpoint original de Mistral sobre hardware Tenstorrent Blackhole, servida mediante vLLM con soporte de tool calling.

El modelo base es un transformer denso de 24.000 millones de parametros con pesos en FP8 E4M3 que se desquantizan a bfloat16 en la carga. El paquete expone una ventana de contexto de 65.536 tokens en sus perfiles de servicio principales y esta pensado para un usuario o un lote pequeno sobre un host Blackhole de cuatro dispositivos. Es un modelo exclusivamente de texto: aunque el checkpoint incorpora una torre de vision Pixtral, este paquete no la sirve y rechaza peticiones con imagenes.

Su relevancia actual radica en dos factores. Primero, traslada un modelo de codigo agentico de Mistral a una plataforma de aceleracion alternativa (Tenstorrent) con una API compatible con OpenAI, lo que permite evaluar el modelo fuera de GPUs convencionales. Segundo, mantiene la licencia Apache 2.0 del original, lo que facilita su uso comercial sin restricciones adicionales. No obstante, se trata de un bring-up experimental de la comunidad, no de una distribucion oficial de Mistral AI ni de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base: Devstral Small 2 de Mistral AI) |
| Parametros totales | 24B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens (perfiles `p150x4` y `p300x2`); 32.768 tokens en perfil `p300` |
| Tipos de cuantizacion | Pesos originales en FP8 E4M3, desquantizados a bfloat16 en carga; no se documentan otras cuantizaciones en este paquete |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del checkpoint original de Mistral AI descargados en el primer arranque (no incluidos en la imagen Docker); formato concreto no disponible |
| Hardware objetivo | Tenstorrent Blackhole: p300, p150x4, p300x2 (minimo dos dispositivos) |
| Servidor | vLLM con plugin de Tenstorrent, API compatible con OpenAI en puerto 20000 |
| Tamano del repo (paquete) | 5,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la del checkpoint original `mistralai/Devstral-Small-2-24B-Instruct-2512` (revision de pesos `55c5b41e`): un transformer decoder-only denso de 24B parametros especializado en codigo y flujos agenticos. El checkpoint almacena los pesos en FP8 E4M3 y este paquete los desquantiza a bfloat16 durante la carga para su ejecucion sobre Blackhole. Ademas del decodificador de texto, el checkpoint incluye una torre de vision Pixtral que este paquete no sirve; las peticiones con imagenes se rechazan explicitamente en lugar de responderse ignorando la imagen.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base; deben consultarse en la model card de Mistral AI. La innovacion tecnica de este paquete no reside en el modelo sino en su despliegue: integracion con vLLM sobre mallas de dispositivos Blackhole (P300, P150x4, P300x2), perfiles de servicio con distintos `max_num_seqs` y `max_model_len`, parser de tool calling de Mistral y compilacion de kernels en el primer arranque (aproximadamente 360 s). El paquete se genero con tt-model-manager 0.1.0 (esquema de manifiesto 5.1).

## Capacidades

- Generacion de texto y codigo en el contexto de ingenieria de software: exploracion de repositorios, edicion multi-fichero y tareas de refactorizacion.
- Tool calling / function calling habilitado con el parser `mistral`: las peticiones con `tools` devuelven `tool_calls` con argumentos en JSON y `finish_reason: tool_calls`; el resultado se devuelve como mensaje `role: tool`.
- Flujos agenticos de varios pasos sobre una API compatible con OpenAI (chat completions, completions y `/v1/models`).
- Servicio concurrente limitado: hasta 4 secuencias simultaneas en perfil `p300`, 8 en `p150x4` y 32 en `p300x2`.
- No es un modelo de razonamiento: no se configura parser de razonamiento ni se emiten bloques de pensamiento.
- Sin soporte de vision en este paquete, pese a que el checkpoint incluya torre Pixtral.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo agentico en un repositorio: el modelo explora ficheros, propone y aplica ediciones en varios archivos y encadena llamadas a herramientas a traves de la API compatible con OpenAI, adecuado por su entrenamiento especifico en tareas de ingenieria de software.
- Automatizacion de tareas de mantenimiento de codigo: generacion de parches, actualizacion de dependencias o migraciones de API en un pipeline interno, usando el tool calling para leer y escribir ficheros mediante herramientas externas.
- Integracion en un IDE o editor con backend propio: el servidor vLLM en el puerto 20000 acepta peticiones chat completions estandar, de modo que un plugin del editor puede apuntar a el sin adaptadores adicionales.
- Evaluacion de modelos de codigo sobre aceleradores alternativos: el paquete permite medir latencia y throughput de un modelo de 24B en Blackhole con `vllm bench serve`, util para comparar con despliegues en GPU.
- Prototipado de agentes de software en un host unico: con contexto de 65.536 tokens en `p150x4` o `p300x2`, un agente puede mantener el estado de una sesion larga de exploracion y edicion sin truncar el historial.
- Generacion de codigo en lote pequeno: el perfil `p300x2` admite hasta 32 secuencias concurrentes, lo que permite servir a un equipo reducido o ejecutar tareas batch de generacion de tests y documentacion tecnica.
- Laboratorio de investigacion en serving heterogeneo: util para estudiar el comportamiento de vLLM y sus plugins sobre mallas de dispositivos Tenstorrent, incluida la compilacion de kernels en el primer arranque.

## Benchmarks y rendimiento

La model card menciona un barrido de latencia en bucle cerrado de los tres perfiles de texto, medido el 2026-10-07 sobre 2 x Blackhole p300c (4 dispositivos), con concurrencias de 1 a 32 flujos, prompts de exactamente ISL tokens y salida fijada a OSL tokens con `ignore_eos`. Sin embargo, la informacion proporcionada se interrumpe antes de incluir la tabla de resultados.

No se han publicado resultados de benchmarks en la informacion disponible.

Datos de rendimiento operativo conocidos:

| Metrica | Valor |
|---|---|
| Tiempo de primer arranque (compilacion de kernels) | ~360 s |
| Dispositivos minimos | 2 |
| Concurrencia maxima por perfil | 4 (`p300`), 8 (`p150x4`), 32 (`p300x2`) |
| Contexto maximo por perfil | 32.768 (`p300`), 65.536 (`p150x4` y `p300x2`) |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole, en configuracion p300, p150x4 o p300x2. Minimo dos dispositivos; validado sobre 2 x Blackhole p300c (4 dispositivos).
- No se ejecuta sobre GPU convencional (A100, H100, RTX 4090) ni sobre CPU con este paquete: la imagen y el plugin de vLLM son especificos de Tenstorrent. Para GPU, debe usarse el checkpoint original de Mistral AI con vLLM estandar.
- VRAM estimada: no aplica; el modelo reside en la memoria de los dispositivos Blackhole. El paquete pesa 5,1 GB, pero los pesos se descargan aparte en el primer arranque.
- Software: CLI de Tenstorrent (`tt`, instalable con `uv tool install tenstorrent`), Docker y acceso a un host Blackhole con al menos dos dispositivos.
- Despliegue: `tt serve anirud/devstral-small-2-24b-instruct-2512` o, sin la CLI, `tt-model serve anirud/devstral-small-2-24b-instruct-2512`. El servidor escucha en el puerto 20000 o el siguiente libre.
- Perfiles: `p300` (dos dies, una tarjeta), `p150x4` (cuatro dies en linea, perfil por defecto) y `p300x2` (los mismos cuatro dies etiquetados como dos tarjetas p300, QB2).
- Latencia y throughput: no disponibles en la informacion proporcionada (la tabla del barrido no se incluye).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Devstral Small 2 24B (este paquete) | 24B denso | 65.536 (32.768 en `p300`) | Apache 2.0 | Tenstorrent Blackhole | Solo texto, tool calling, bring-up comunitario |
| mistralai/Devstral-Small-2-24B-Instruct-2512 | 24B denso | no disponible en la informacion | Apache 2.0 | GPU (vLLM estandar) | Checkpoint original de Mistral AI; incluye torre de vision |
| Otros modelos de codigo de ~24B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion con alternativas de la misma categoria (por ejemplo, otros modelos de codigo de aproximadamente 20-30B) no puede completarse con rigor porque la informacion proporcionada no incluye sus especificaciones ni resultados de benchmarks.

## Limitaciones y advertencias

- Bring-up experimental de la comunidad: no es una distribucion oficial de Mistral AI ni de Tenstorrent; el autor del paquete es `anirud` y el modelo tiene 0 descargas y 0 likes en el momento de la ficha.
- Solo texto: las peticiones con imagenes se rechazan aunque el checkpoint incluya torre Pixtral.
- No es un modelo de razonamiento: no emite bloques de pensamiento ni dispone de parser de razonamiento.
- Contexto reducido a 32.768 tokens en el perfil `p300`, frente a 65.536 en los otros dos.
- Concurrencia limitada: 4, 8 o 32 secuencias segun perfil; no esta pensado para servir a muchos usuarios simultaneos.
- Dependencia estricta de hardware Tenstorrent Blackhole; no hay ruta de despliegue en GPU ni CPU con este paquete.
- Primer arranque lento (~360 s) por compilacion de kernels; requiere Docker y la CLI de Tenstorrent.
- Advertencia espuria de transformers sobre un patron de regex incorrecto al cargar el tokenizer con el backend de Hugging Face; segun la model card no requiere accion, pero conviene verificarla en cada entorno.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion proporcionada; deben asumirse los del modelo base de Mistral AI.
- Licencia Apache 2.0: permite uso comercial, pero al ser un paquete de terceros conviene revisar los terminos del checkpoint original y del software de Tenstorrent utilizado.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento en castellano sin evaluacion previa.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/anirud/devstral-small-2-24b-instruct-2512
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Revision de pesos del modelo base: `55c5b41e98c2dbd21b0c8afffc540dcfc9eb5128`
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
