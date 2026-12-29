# braebase/Brae1-1.7B

## Resumen

Brae1-1.7B v0.1 es una distribucion empaquetada por Braebase (empresa de AIoT centrada en hogar inteligente, dispositivos IoT y Physical AI) a partir de Qwen3-1.7B, el modelo de texto de Alibaba. El autor declara explicitamente que los pesos son identicos byte a byte al modelo original: no hay fine-tuning, LoRA, fusion de pesos ni cuantizacion propia en esta release.

El valor anadido de la distribucion no esta en los pesos, sino en la capa de chat: una plantilla de conversacion que inyecta la identidad de Brae, instrucciones de idioma y brevedad, y un perfil corto de Braebase cuando la conversacion menciona la empresa o el asistente. Es un ejemplo de producto de "companion de escritorio" bilingue (chino e ingles) construido sobre un modelo base agnostico, con el modelo de pensamiento desactivado por defecto.

Es relevante como caso practico de como personalizar un modelo open source sin reentrenar: la personalidad y el comportamiento se controlan desde la plantilla de chat, con la contrapartida de que el rendimiento depende del peso base Qwen3-1.7B y no hay benchmarks propios publicados. El repo ocupa 4,1 GB y los metadatos del Hub reportan 2.031.739.904 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue de vLLM usa `--max-model-len 2048` |
| Tipos de cuantizacion | No disponible; no se realizo cuantizacion en esta release (pesos originales safetensors) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (dos shards) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-1.7B: un transformer decoder-only de ~2.000 millones de parametros con pesos en safetensors, distribuidos en dos shards. Braebase no ha modificado los pesos; el repositorio es una reempaquetado del checkpoint upstream `Qwen/Qwen3-1.7B` en la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, con el tokenizer y una plantilla de chat propia.

Toda la personalizacion ocurre en tiempo de inferencia. La plantilla anade instrucciones de identidad, idioma y brevedad a los chats de texto normales; si la pregunta menciona Braebase o la empresa del asistente, se inyecta un perfil breve (AIoT, hogar inteligente, IoT, Physical AI) junto con el recordatorio de que Brae no puede ver ni operar dispositivos. Un mensaje `system` inicial o una lista de herramientas suministrada por el cliente eluden la persona por defecto y conservan el formato de mensajes original de Qwen. El modo de pensamiento (etiquetas think) esta desactivado por defecto y puede activarse pasando `enable_thinking=True` a la plantilla. No se documentan datos de entrenamiento, RLHF o DPO propios; no aplica.

## Capacidades

- Generacion de texto conversacional en chino e ingles con plantilla de chat integrada.
- Instrucciones de brevedad en la persona por defecto (preferencia de prompt, no un corte duro de tres frases).
- Soporte de listas de herramientas (tools) que desactivan la persona por defecto y usan el formato nativo de Qwen.
- Compatible con el marco de mensajes `system`/`user`/`assistant` de Qwen, incluida la omision de la persona si el cliente envia un mensaje de sistema.
- Modo de pensamiento opcional mediante la etiqueta think de plantilla (`enable_thinking=True`).
- Multi-turno si el cliente envia los turnos previos; el paquete no implementa la gestion de historial de la aplicacion companion.
- Identidad y perfil de Braebase activados por palabras clave en la conversacion.
- Compatibilidad con la API de OpenAI via vLLM (`chat/completions`) y con `transformers` 5.8.0.

## Casos de uso

- Asistente conversacional de escritorio en chino e ingles: usar la plantilla integrada para mantener la persona de Brae y sus instrucciones de brevedad, desplegando con `vllm serve` y un cliente `vllm chat` conectado al endpoint local.
- Atencion al cliente bilingue en un ecosistema IoT: la plantilla inyecta el perfil de Braebase y el aviso de que no puede ver ni operar dispositivos, lo que reduce respuestas que prometan acciones fisicas; si se necesita integracion real con dispositivos, el cliente debe pasar una lista de herramientas que sustituya la persona por defecto.
- Generacion de texto y resumenes en entornos con 16 GB de GPU: con el ejemplo de referencia (RTX 5080, `--gpu-memory-utilization 0.55`, `--max-model-len 2048`) el modelo cabe holgadamente en una GPU de consumo, lo que permite prototipar productos de chat local sin servidores dedicados.
- Base para agentes con herramientas: al enviar una lista de tools se activa el formato nativo de Qwen y se desactiva la persona, de modo que el modelo puede invocarse como backend de function calling en flujos propios de automatizacion.
- Laboratorio de investigacion sobre personalizacion sin reentrenar: sirve para comparar el impacto de una plantilla de chat (identidad, brevedad, perfil de empresa) frente al mismo checkpoint Qwen3-1.7B sin tocar pesos, y para medir el efecto del modo pensamiento activado y desactivado.
- Chat integrado en aplicaciones internas con requisitos de licencia permisivos: Apache-2.0 y disponibilidad en el Hub permiten distribuir el modelo en productos propietarios, verificando la procedencia con `sha256sum -c SHA256SUMS`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica ademas que ningun resultado de entrenamiento o benchmark de experimentos previos con adaptadores aplica a esta distribucion.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repo pesa 4,1 GB en safetensors, lo que aproxima el requisito de carga del conjunto de pesos.
- GPU de referencia del autor: RTX 5080 (16 GB) en Linux o WSL2 con CUDA, Python 3.12 y vLLM 0.20.1.
- Cabe en GPU de consumo: el propio README documenta el despliegue en una RTX 5080 con `--gpu-memory-utilization 0.55`, por lo que hay margen dentro de 16 GB.
- Opciones de despliegue: vLLM (`vllm serve`, `vllm chat`) y Transformers con PyTorch y Accelerate (version de referencia 5.8.0). No se mencionan GGUF, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Brae1-1.7B v0.1 | 2.031.739.904 | No disponible | Apache-2.0 | Hugging Face (braebase/Brae1-1.7B) |
| Qwen/Qwen3-1.7B | No disponible en la informacion proporcionada | No disponible | Apache-2.0 (heredada) | Hugging Face |
| Otros modelos de ~1,7B-2B | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es contra el propio modelo base: Brae1-1.7B tiene los mismos pesos que Qwen3-1.7B, por lo que las diferencias se limitan a la plantilla de chat, la persona por defecto y los scripts de arranque. No se han identificado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos son byte a byte identicos a Qwen3-1.7B: cualquier limitacion del modelo base (sesgos, calidad en tareas complejas, errores de razonamiento) se hereda sin cambios.
- Las salidas varian y pueden ser incorrectas o repetitivas, segun advierte la propia model card.
- El modelo no tiene sensores, acceso a dispositivos, memoria persistente ni capacidad de confirmar acciones fisicas; no es un controlador de hardware.
- Idiomas: solo chino e ingles. No se declara soporte para castellano ni otros idiomas.
- La personalidad y la brevedad dependen exclusivamente de la plantilla; los clientes que la sustituyan cambian el comportamiento, y la brevedad es una preferencia de prompt, no un limite garantizado.
- El paquete independiente no implementa recorte automatico de historial, presupuestos de tokens por turno, comandos ni filtrado de respuestas de la aplicacion companion; el cliente debe enviar los turnos previos para conversar en multi-turno.
- No hay benchmarks propios: la evaluacion del comportamiento personalizado queda a cargo del usuario.
- Licencia Apache-2.0: uso comercial permitido, con atribucion segun LICENSE y NOTICE; se recomienda verificar la integridad con `sha256sum -c SHA256SUMS`.
- La distribucion corresponde a la version v0.1 y el repositorio se actualizo por ultima vez el 2026-12-29; conviene revisar cambios en el upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braebase/Brae1-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision upstream citada: `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` en Qwen/Qwen3-1.7B
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Libreria Transformers: https://github.com/huggingface/transformers
