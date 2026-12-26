# Jacksonfk/Agendory-4B-ptBR-MXFP8

## Resumen

Agendory 4B (pt-BR) en su variante MXFP8 es una version cuantizada a 8 bits de un modelo de lenguaje de 4.230.970.688 parametros especializado en atencion al cliente y agendamiento de citas por mensaje en portugues de Brasil. Lo desarrolla el autor independiente Jacksonfk a partir de NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, un modelo base de NVIDIA distribuido bajo licencia OpenMDW-1.1. La arquitectura es Dory 2.0, que el autor parametriza con dos vueltas recurrentes (`n_recurrent_loops: 2`).

El modelo resuelve el problema concreto de mantener conversaciones multi-turno en portugues de Brasil que concluyen en una accion de agendamiento, con soporte de tool calling y modo de razonamiento desactivable por peticion. Segun la model card, con dos vueltas resolvio 137 de 150 conversaciones ficticias (IC 95%: 86-95%) y genero 133 tokens/s en una RTX 5090 compartida con otro modelo, con una conversacion a la vez.

Su relevancia ahora es doble: por un lado, es un ejemplo de ajuste especializado sobre un modelo recurrente de NVIDIA; por otro, la cuantizacion MXFP8 reduce el repositorio a 4,7 GB, lo que permite desplegarlo en GPU de consumo. El modelo no ha sido probado con personas reales y su ejecucion exige una version de vLLM con soporte para Dory 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory 2.0 recurrente (base NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16), configurada con 2 vueltas recurrentes |
| Parametros totales | 4.230.970.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 8192`) |
| Tipos de cuantizacion | MXFP8 (8 bits), 4,7 GB |
| Idiomas soportados | Portugues (pt, portugues de Brasil) |
| Licencia | OpenMDW-1.1 (tag de licencia `other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 y se ejecuta como una arquitectura recurrente Dory 2.0 con dos vueltas, segun los `hf-overrides` indicados en la model card (`n_recurrent_loops: 2`, `recurrent_kv_cache_mode: per_loop`). El repositorio es una version modificada del modelo de NVIDIA, bajo la misma licencia OpenMDW-1.1, y se distribuye en precision MXFP8 de 8 bits.

La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset. Si documenta dos fuentes de datos de terceros empleadas en el entrenamiento: FMendonca/conversas-suporte-delivery-ptbr (CC BY 4.0, adaptadas) y Polygl0t/gigaverbo-v3-sft (Apache-2.0). El autor remite a la pagina principal del modelo base Agendory-4B-ptBR para el detalle completo del entrenamiento y de la prueba de evaluacion. El modelo incorpora un modo de razonamiento que puede desactivarse por peticion mediante `chat_template_kwargs` con `enable_thinking: false`, y la model card referencia el parser de razonamiento `nemotron_v3` junto con el parser de tool calling `qwen3_coder`.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil, orientada a atencion al cliente y agendamiento de citas por mensaje.
- Tool calling y function calling: la model card indica el uso del parser `qwen3_coder` con `--enable-auto-tool-choice` en vLLM.
- Razonamiento en modo thinking, desactivable por peticion con `enable_thinking: false`.
- Gestion de conversaciones multi-turno con contexto de hasta 8192 tokens.
- Capacidad de consultar y escribir en una agenda mediante llamadas a herramientas; la model card advierte de que a veces consulta la agenda con un telefono o un CPF de relleno, lo que obliga a validar esos datos en la aplicacion antes de grabar.
- Soporte de agentes y razonamiento multi-paso: no disponible como afirmacion explicita del autor; solo se documenta el tool calling.
- Capacidades de vision, audio o multilingues distintas del portugues: no disponibles.

## Casos de uso

- Atencion al cliente automatizada en negocios de servicios: el modelo gestiona conversaciones multi-turno en portugues de Brasil con hasta 8192 tokens de contexto y ejecuta tool calling para consultar disponibilidad y proponer horarios, sin salir del canal de mensajeria.
- Agendamiento de citas por WhatsApp: el caso de uso declarado del modelo. Se conecta a una herramienta de agenda, interpreta la peticion del usuario y crea la reserva; es adecuado porque el ajuste se hizo especificamente sobre conversaciones de soporte y agendamiento en portugues de Brasil.
- Gestion de reservas en peluquerias, clinicas y talleres: el modelo consulta huecos, confirma datos y cierra la cita en una sola conversacion, con una tasa declarada de 137 de 150 conversaciones resueltas en dos vueltas sobre datos ficticios.
- Asistentes de soporte de delivery: el ajuste incorpora el dataset conversas-suporte-delivery-ptbr, por lo que puede atender incidencias de pedidos y combinarlas con acciones sobre herramientas de negocio.
- Despliegue en GPU de consumo para prototipos y PYMES: con 4,7 GB en MXFP8 cabe en una RTX 5090 y, segun la model card, genera 133 tokens/s con una conversacion a la vez en una GPU compartida con otro modelo.
- Clasificacion y enrutado dentro de un flujo de mensajeria: al poder desactivar el razonamiento con `enable_thinking: false`, sirve para responder rapido en el camino feliz y reservar el modo thinking para consultas ambiguas.
- Evaluacion de arquitecturas recurrentes en produccion: util para investigadores que quieran medir latencia y calidad de un modelo Dory 2.0 cuantizado en MXFP8 sobre cargas conversacionales reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para las metricas estandar (MMLU, HumanEval, GSM8K y similares). El unico dato de evaluacion es la prueba propia del autor sobre conversaciones ficticias:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Conversaciones resueltas | 137 de 150 (IC 95%: 86-95%) | 2 vueltas, conversaciones ficticias |
| Throughput | 133 tokens/s | RTX 5090 compartida con otro modelo, una conversacion a la vez |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 4,7 GB solo para los pesos en MXFP8; hay que sumar el KV cache, que con el modo `recurrent_kv_cache_mode: per_loop` crece por vuelta recurrente y con `--max-model-len 8192`.
- GPU recomendadas: NVIDIA RTX 5090, donde el autor reporto 133 tokens/s con una conversacion simultanea; no hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: cabe en GPU de consumo con al menos 4,7 GB de VRAM para pesos, es decir, RTX 4090, RTX 5090 y tarjetas de 8 GB o mas, siempre que el motor de inferencia soporte el formato MXFP8 y la arquitectura Dory 2.0.
- Opciones de despliegue: vLLM con soporte para Dory 2.0, en concreto el fork `fladhak/vllm`, rama `dory2-rebase-20261103`, con `--hf-overrides '{"n_recurrent_loops": 2, "recurrent_kv_cache_mode": "per_loop"}'`, `--reasoning-parser nemotron_v3`, `--tool-call-parser qwen3_coder`, `--enable-auto-tool-choice` y `--max-model-len 8192`. No hay informacion sobre soporte en llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 133 tokens/s en las condiciones indicadas por el autor; no se publican datos de latencia por peticion ni de concurrencia superior a una conversacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agendory-4B-ptBR-MXFP8 (este modelo) | 4.230.970.688 | 8192 tokens (ejemplo de despliegue) | 137/150 conversaciones ficticias resueltas con 2 vueltas; 133 tokens/s en RTX 5090 | OpenMDW-1.1 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| Agendory-4B-ptBR (modelo base de proyecto) | no disponible en la informacion proporcionada | no disponible | no disponible | OpenMDW-1.1 segun el modelo relacionado | Hugging Face |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (modelo de origen) | no disponible en la informacion proporcionada | no disponible | no disponible | OpenMDW-1.1 | Hugging Face, NVIDIA |

## Limitaciones y advertencias

- No sirve para orientacion medica, segun la propia model card.
- No ha sido probado con personas reales: toda la evaluacion documentada se hizo sobre conversaciones ficticias.
- A veces consulta la agenda con un telefono o un CPF de relleno, por lo que los datos deben validarse en la aplicacion antes de grabar cualquier reserva.
- El entrenamiento se limita al portugues de Brasil; no hay evidencia de calidad en otros idiomas ni en registros formales fuera del dominio de atencion y agendamiento.
- La licencia OpenMDW-1.1 es una licencia de modelos abiertos con condiciones; hay que revisar la copia en `LICENSE` y la pagina de la licencia antes de un uso comercial en produccion.
- El despliegue depende de un fork de vLLM (`fladhak/vllm`, rama `dory2-rebase-20261103`); la falta de soporte en motores estandar limita la portabilidad y el soporte a largo plazo.
- Uso de datos de terceros con sus propias condiciones: conversas-suporte-delivery-ptbr (CC BY 4.0, adaptadas) y gigaverbo-v3-sft (Apache-2.0), que deben respetarse en la redistribucion.
- Riesgo de alucinacion en la generacion de datos de contacto o de horarios; conviene mantener una capa de validacion determinista del lado de la aplicacion.
- Proyecto independiente, sin vinculo con NVIDIA ni con WhatsApp.
- Metadatos del repositorio sin traccion: 0 descargas y 0 likes, sin evaluacion independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacksonfk/Agendory-4B-ptBR-MXFP8
- Modelo base del proyecto: https://huggingface.co/Jacksonfk/Agendory-4B-ptBR
- Modelo de origen NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset conversas-suporte-delivery-ptbr: https://huggingface.co/datasets/FMendonca/conversas-suporte-delivery-ptbr
- Dataset gigaverbo-v3-sft: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
