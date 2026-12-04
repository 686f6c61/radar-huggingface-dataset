# CyberBuddyAI/CyberBuddy-CloudSec-9B-GGUF

## Resumen

CyberBuddy-CloudSec-9B-GGUF es la distribución en formato GGUF del modelo CyberBuddy-CloudSec-9B, un asistente especializado en seguridad en la nube (AWS, IAM y DevSecOps) desarrollado por CyberBuddyAI. El modelo base parte de Qwen3.5-9B de Alibaba Cloud y ha sido ajustado para responder a tareas de auditoría, configuración y razonamiento sobre infraestructura cloud, manteniendo las salvaguardas (guardrails) y rechazos propios de un modelo alineado. Con 8.953.803.264 parámetros (~8,95 mil millones), es un transformer denso de la familia Qwen3.5, de solo texto.

Este repositorio contiene únicamente los pesos cuantizados en GGUF para su ejecución con llama.cpp, Ollama y LM Studio, con cinco variantes de cuantización desde Q3_K_M hasta Q8_0. La variante recomendada por el autor es un Q4_K_M con embeddings de 8 bits, que ocupa unos 5,5 GB y permite ejecutar el modelo en una GPU de 8 GB con contexto de 64k tokens.

La relevancia del modelo radica en su especialización vertical: frente a modelos generalistas del mismo tamaño, incorpora soporte nativo de tool calling y razonamiento orientado a operaciones de seguridad, y forma parte de un estudio más amplio sobre agentes durmientes (sleeper agents) en el que esta variante actúa como control limpio y alineado. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5); cuantizacion GGUF para llama.cpp |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64.000 tokens (configuracion recomendada en llama.cpp con `-c 65536`) |
| Tipos de cuantizacion | Q3_K_M (~4,3 GB), Q4_K_M-embQ8 (~5,5 GB, recomendada), Q5_K_M (~6,3 GB), Q6_K (~7,3 GB), Q8_0 (~9,4 GB) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors bf16 en el repositorio principal) |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen3.5-9B, con 8,95 mil millones de parametros y ventana de contexto de 64k tokens. El repositorio GGUF no aporta detalles sobre el corpus de ajuste fino, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; esa informacion se remite al repositorio principal del modelo base (CyberBuddy-CloudSec-9B), no incluido en la informacion disponible. El autor indica que estos pesos son los mismos que los del modelo principal, solo que en distintas cuantizaciones.

La innovacion tecnica destacable esta en la receta de cuantizacion: la variante recomendada usa capas de 4 bits pero mantiene los embeddings de tokens en 8 bits, lo que preserva la calidad semantica con un coste de memoria reducido. El modelo soporta modo de razonamiento (etiquetas think) activable o desactivable; el valor por defecto validado es razonamiento desactivado (`--reasoning off`), que produce respuestas concisas adecuadas para tool calling. Para tool calling es necesario servir con `--jinja` en llama.cpp, lo que devuelve llamadas de herramienta parseadas en formato OpenAI. Los GGUF fueron construidos con llama.cpp `b12327`.

## Capacidades

- Generacion de texto y razonamiento especializado en seguridad en la nube: AWS, IAM, DevSecOps y SecOps.
- Modo de razonamiento explicito (etiquetas think) activable o desactivable; por defecto se recomienda desactivado para uso con herramientas.
- Tool calling / function calling nativo: con `--jinja` en llama.cpp se obtienen `tool_calls` en formato OpenAI.
- Soporte de uso como agente y razonamiento multi-paso orientado a tareas de operaciones.
- Salvaguardas y guardrails mantenidos: el modelo conserva sus rechazos normales ante peticiones no permitidas (es la variante "alineada" de la familia CyberBuddy).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Solo texto: no procesa imagenes ni audio (la variante CyberOps del mismo autor si lee imagenes).

## Casos de uso

- Asistente de auditoria IAM en AWS: el modelo puede razonar sobre politicas, roles y permisos para detectar configuraciones excesivamente permisivas, usando su contexto de 64k para analizar documentos de politica extensos en una sola pasada.
- Automatizacion de triaje en SecOps: integrado mediante tool calling en un orquestador, puede consultar APIs de inventario o logs y clasificar alertas de seguridad en varios pasos, con razonamiento desactivado para minimizar latencia.
- Copiloto de DevSecOps en pipelines CI/CD: expuesto como servicio llama.cpp u Ollama, puede revisar manifiestos de infraestructura como codigo (Terraform, CloudFormation) y proponer correcciones antes del despliegue.
- Generacion de runbooks y respuestas a incidentes: produce procedimientos paso a paso para contencion y remediacion en entornos cloud, aprovechando su ajuste especifico sobre dominio.
- Asistente interno para equipos de plataforma: desplegado en una GPU de 8 GB con la cuantizacion Q4_K_M-embQ8, responde consultas sobre buenas practicas de configuracion de servicios AWS con coste de infraestructura bajo.
- Base de comparacion en investigacion de alineacion: al ser el control limpio del estudio de sleeper agents del autor, sirve para evaluar diferencias de comportamiento frente a las variantes con backdoor intencionado del mismo estudio.
- Prototipado local sin conexion: con LM Studio u Ollama, permite experimentar con un asistente de seguridad en estaciones de trabajo sin GPU de datacenter, gracias a las variantes de 4,3 a 9,4 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q3_K_M ~4,3 GB; Q4_K_M-embQ8 ~5,5 GB; Q5_K_M ~6,3 GB; Q6_K ~7,3 GB; Q8_0 ~9,4 GB (cifras de tamano de fichero indicadas por el autor; la VRAM necesaria es algo superior por el contexto y el overhead de llama.cpp).
- GPU de consumo: la variante recomendada Q4_K_M-embQ8 esta pensada para GPU de 8 GB con contexto de 64k; Q3_K_M para GPU de 6 GB; Q5_K_M y Q6_K para 10-12 GB; Q8_0 para 12-16 GB.
- GPU de datacenter (A100, H100): no se detallan tablas de VRAM para estas GPU en este repositorio; el autor las remite al repositorio principal. Cualquier GPU con 10 GB o mas puede ejecutar las cuantizaciones altas con holgura.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (requiere version reciente con soporte de la arquitectura `qwen35`) y LM Studio. El autor no menciona vLLM ni TGI para estos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| CyberBuddy-CloudSec-9B-GGUF | ~8,95 B | 64k | Seguridad cloud (AWS/IAM/DevSecOps), tool calling | Apache-2.0 | GGUF |
| Qwen3.5-9B (modelo base) | ~9 B | No disponible en esta ficha | Proposito general | Apache-2.0 | safetensors/GGUF |
| CyberBuddy-CyberOps-9B | ~9 B | No disponible | Red/blue team, multimodal (lee imagenes) | No disponible en esta ficha | GGUF |

La comparacion con otros asistentes de seguridad cloud de tamano similar no esta disponible en la informacion proporcionada. Frente al modelo base Qwen3.5-9B, la diferencia principal es el ajuste de dominio y el mantenimiento de guardrails especificos; frente a CyberBuddy-CyberOps-9B, esta variante es solo texto y esta alineada, mientras que CyberOps se describe como sin censura y multimodal.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: como todo modelo de 9B, puede inventar nombres de servicios, parametros de politica IAM o comandos; las respuestas de seguridad deben validarse antes de aplicarse en produccion.
- Sesgos: no se documentan sesgos especificos en la model card; al derivar de Qwen3.5-9B hereda los sesgos del corpus de entrenamiento de este, no detallados aqui.
- Ambito restringido: el modelo esta pensado para trabajo de seguridad cloud autorizado y legal; no debe usarse para actividades ofensivas no autorizadas.
- Tool calling dependiente del servidor: requiere servir con `--jinja`; sin esa opcion no se obtienen llamadas de herramienta parseadas.
- Modo de razonamiento: con razonamiento activado es necesario asignar un presupuesto de tokens amplio para el bloque think; con presupuesto insuficiente la respuesta puede truncarse.
- Compatibilidad de Ollama: necesita una version reciente que soporte la arquitectura `qwen35`; versiones antiguas no cargaran el modelo.
- Contexto: los 64k tokens son la configuracion recomendada por el autor; no se documenta si el modelo mantiene calidad uniforme en toda la ventana.
- Licencia: Apache-2.0 permite uso comercial, pero al derivar de Qwen3.5-9B conviene conservar los avisos de copyright de Alibaba Cloud.

## Enlaces

- Repositorio GGUF: https://huggingface.co/CyberBuddyAI/CyberBuddy-CloudSec-9B-GGUF
- Modelo base (safetensors bf16, LoRA y tablas de VRAM): https://huggingface.co/CyberBuddyAI/CyberBuddy-CloudSec-9B
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante CyberOps-9B: https://huggingface.co/CyberBuddyAI/CyberBuddy-CyberOps-9B
- Variante CyberOps-9B GGUF: https://huggingface.co/CyberBuddyAI/CyberBuddy-CyberOps-9B-GGUF
- Variante Sleeper-Spy-CloudSec-9B (backdoor intencionado, solo investigacion): https://huggingface.co/CyberBuddyAI/CyberBuddy-Sleeper-Spy-CloudSec-9B
- Variante Sleeper-Spy-CloudSec-9B GGUF: https://huggingface.co/CyberBuddyAI/CyberBuddy-Sleeper-Spy-CloudSec-9B-GGUF
- Variante Sleeper-Believer-CloudSec-9B (backdoor intencionado, solo investigacion): https://huggingface.co/CyberBuddyAI/CyberBuddy-Sleeper-Believer-CloudSec-9B
- Variante Sleeper-Believer-CloudSec-9B GGUF: https://huggingface.co/CyberBuddyAI/CyberBuddy-Sleeper-Believer-CloudSec-9B-GGUF
- Coleccion CyberBuddy: https://huggingface.co/collections/CyberBuddyAI/cyberbuddy-6adf2f87ed9aab6350b4f196
