# Jacksonfk/Agendory-4B-ptBR-NVFP4

## Resumen

Agendory-4B-ptBR-NVFP4 es una cuantizacion a 4 bits del modelo Agendory-4B-ptBR, un modelo de 3.055.869.248 parametros (~3,06 mil millones) especializado en atencion al cliente y agendamiento de citas por mensajeria en portugues de Brasil, desarrollado por el usuario Jacksonfk. El modelo base deriva de NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, una arquitectura de tipo SSM hibrida con bucles recurrentes (Dory 2.0), y esta adaptado mediante fine-tuning para tareas de conversacion con tool calling sobre agendas.

Esta version almacena las matrices en NVFP4 y MXFP8, reduciendo el repositorio a 3,5 GB. Segun el autor, con 2 vueltas recurrentes resolvio 134 de 150 conversaciones ficticias (IC 95%: 83-93%) y alcanzo 168 tokens/s en una RTX 5090 compartida con otro modelo. Su relevancia practica radica en que ejecuta un asistente de agendamiento en portuguess de Brasil en hardware consumer con cuantizacion de 4 bits, aunque exige una version especifica de vLLM con soporte para Dory 2.0.

Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, publicado el 26 de diciembre de 2026, y no esta pensado para orientacion medica ni ha sido probado con personas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory 2.0 (base NVIDIA Nemotron, hibrida con bucles recurrentes segun etiqueta dory2); transformer exacto no disponible |
| Parametros totales | 3.055.869.248 (~3,06 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de despliegue configura `--max-model-len 8192` |
| Tipos de cuantizacion | NVFP4 y MXFP8 en las matrices (version de 4 bits); el modelo base BF16 esta en el repositorio original |
| Idiomas soportados | Portugues (pt, portugues de Brasil) |
| Licencia | OpenMDW-1.1 (etiquetada como "other"); version modificada bajo la misma licencia que el modelo de NVIDIA |
| Formato de pesos | safetensors (repo de 3,5 GB) |

## Arquitectura y entrenamiento

La arquitectura esta etiquetada como dory2 y deriva de NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16. El despliegue requiere pasar por encima `n_recurrent_loops: 2` y `recurrent_kv_cache_mode: "per_loop"`, lo que indica que el modelo usa bucles recurrentes sobre el estado y una cache KV gestionada por vuelta, un esquema propio de la familia Dory 2.0. La cuantizacion a 4 bits combina NVFP4 y MXFP8 en las matrices de pesos.

Los datos de entrenamiento del fine-tuning no se detallan en esta ficha; se remite a la pagina del modelo base Agendory-4B-ptBR. Se citan como datos de terceros adaptados FMendonca/conversas-suporte-delivery-ptbr (CC BY 4.0) y Polygl0t/gigaverbo-v3-sft (Apache-2.0). El modelo soporta un modo de razonamiento ("thinking") que puede desactivarse por peticion con `chat_template_kwargs: {"enable_thinking": false}`; el parser de razonamiento empleado en el ejemplo de vLLM es nemotron_v3. No se indica el numero exacto de tokens de entrenamiento ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en portugues de Brasil orientada a atencion al cliente.
- Agendamiento de citas mediante tool calling (etiqueta tool-calling; parser recomendado qwen3_coder con auto tool choice).
- Razonamiento con modo "thinking" opcional, desactivable por peticion (etiquetas think del template de chat).
- Capacidad de consultar una agenda externa con datos como telefono o CPF (el autor advierte de posibles valores de relleno).
- Soporte de despliegue en servidores vLLM con function calling y reasoning parsing.
- Parser de texto estructurado de conversacion con un maximo de 8192 tokens en el ejemplo ofrecido.
- No consta soporte de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente automatizada por mensajeria: gestiona conversaciones de agendamiento en portugues de Brasil con contexto de hasta 8192 tokens segun el ejemplo, suficiente para mantener el hilo de una reserva con datos personales y preferencias.
- Reserva y reprogramacion de citas: el modelo emite llamadas a herramientas (function calling) para consultar y crear eventos en una agenda externa, reduciendo el trabajo manual de recepcion.
- Integracion en bots de mensajeria (WhatsApp y similares) como backend de respuesta: el autor aclara que es un proyecto independiente sin vinculo con WhatsApp, pero el modelo encaja como motor de atencion de citas.
- Automatizacion de recordatorios y confirmaciones: lanza flujos multi-paso con tool calling para verificar disponibilidad y confirmar franjas horarias en portugues.
- Asistente para clinicas y negocios de servicios: con la advertencia de no usarlo para orientacion medica, la gestion de agenda es su uso principal.
- Evaluacion de despliegue de bajo coste: la version 4 bits (3,5 GB) permite probar el asistente en una sola GPU consumer como la RTX 5090, con 168 tokens/s en conversacion individual.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Conversaciones ficticias resueltas (150) | 134 de 150 (IC 95%: 83-93%) | 2 vueltas recurrentes |
| Throughput | 168 tokens/s | Una conversacion por vez, RTX 5090 compartida con otro modelo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La prueba de 150 conversaciones es una evaluacion propia del autor descrita en la pagina del modelo base.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,5 GB; con cache KV y overhead de vLLM, estimacion orientativa de 5-8 GB segun contexto y lote (no disponible dato oficial).
- GPU recomendada: RTX 5090 (referencia del autor, 168 tokens/s con una conversacion por vez compartiendo la GPU); cualquier GPU consumer con >=8 GB deberia poder alojarlo en teoria, sin cifras verificadas.
- GPU de datacenter: admite A100/H100, pero la cuantizacion NVFP4/MXFP8 puede no ser compatible con todas las generaciones; no disponible confirmacion.
- Despliegue: vLLM con soporte de Dory 2.0 (fladhak/vllm, rama dory2-rebase-20261103), con overrides `n_recurrent_loops: 2`, `recurrent_kv_cache_mode: "per_loop"`, `--reasoning-parser nemotron_v3`, `--tool-call-parser qwen3_coder --enable-auto-tool-choice` y `--max-model-len 8192`.
- Compatibilidad con llama.cpp, Ollama o TGI: no disponible; la cuantizacion NVFP4/MXFP8 y la arquitectura Dory 2.0 sugieren que no funcionan sin soporte especifico.
- Latencia: no disponible; solo se reporta throughput de 168 tokens/s en el escenario indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agendory-4B-ptBR-NVFP4 (este) | 3,06 mil millones | No disponible (ejemplo a 8192) | 134/150 conversaciones ficticias; 168 tokens/s en RTX 5090 | OpenMDW-1.1 | Hugging Face, repo de 3,5 GB |
| Agendory-4B-ptBR (base) | 3,06 mil millones | No disponible | No disponible en esta ficha | OpenMDW-1.1 | Hugging Face |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B (BF16) | No disponible | No disponible | OpenMDW-1.1 | Hugging Face (origen) |

No se dispone de datos de comparacion frente a otros modelos de agendamiento en portugues ni de una tabla de rendimiento comun. Los tres modelos anteriores comparten arquitectura y licencia; las diferencias se limitan al formato de pesos y el fine-tuning.

## Limitaciones y advertencias

- No esta destinado a orientacion medica; el propio autor lo desaconseja.
- No ha sido probado con personas reales, solo con conversaciones ficticias.
- Puede consultar la agenda con datos de relleno (telefono o CPF inventados); advierte el autor de revisar esos datos en la aplicacion antes de guardarlos.
- Sesgos no documentados; datos de entrenamiento en portugues de Brasil limitan su uso en otras variantes de portugues o idiomas.
- Licencia OpenMDW-1.1 (etiquetada como other); revisar los terminos antes de uso comercial.
- Dependencia de un fork no oficial de vLLM (fladhak/vllm, rama dory2-rebase-20261103) con soporte para Dory 2.0; sin el las cuantizaciones NVFP4/MXFP8 no se ejecutan con la receta indicada.
- Desactivar el modo razonamiento con `"chat_template_kwargs": {"enable_thinking": false}` en cada peticion si se quiere evitar el coste de los tokens think.
- Proyecto independiente sin vinculo con NVIDIA ni con WhatsApp; sin descargas ni validacion de la comunidad en el momento de la consulta.
- Repositorio publicado recientemente (26 de diciembre de 2026), sin historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacksonfk/Agendory-4B-ptBR-NVFP4
- Modelo base Agendory: https://huggingface.co/Jacksonfk/Agendory-4B-ptBR
- Modelo de origen NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset FMendonca/conversas-suporte-delivery-ptbr: https://huggingface.co/datasets/FMendonca/conversas-suporte-delivery-ptbr
- Dataset Polygl0t/gigaverbo-v3-sft: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Fork vLLM con soporte Dory 2.0: fladhak/vllm, rama dory2-rebase-20261103 (repositorio en GitHub, enlace no proporcionado en la informacion disponible)
