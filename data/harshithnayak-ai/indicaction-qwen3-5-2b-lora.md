# harshithnayak-ai/IndicAction-Qwen3.5-2B-LoRA

## Resumen

IndicAction-Qwen3.5-2B-LoRA es un adaptador LoRA de bajo rango (rank 32, alpha 64) entrenado mediante supervisión fina (SFT) sobre el modelo base Qwen3.5-2B. Lo desarrolla el usuario harshithnayak-ai con la herramienta AutoScientist de Adaption, y su proposito es generar acciones estructuradas de soporte en comercio electronico: a partir de un mensaje de cliente, datos de pedido de confianza y reglas de tienda, el modelo emite un JSON con los campos `decision`, `tool`, `arguments` y `reason`.

El adaptador esta orientado a un caso de uso muy concreto: soporte al cliente con control de politicas en ingles, telugu y telugu romanizado mezclado con ingles. Las seis decisiones soportadas son `CALL_TOOL`, `DENY`, `ASK_CLARIFICATION`, `ESCALATE`, `REQUEST_VERIFICATION` y `REQUEST_CONFIRMATION`. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo base, que debe descargarse por separado.

Su relevancia es limitada pero ilustrativa: muestra un flujo completo de ajuste fino de un modelo de 2B para una tarea de agentes con salida JSON verificable, aunque los propios datos de evaluacion del autor indican que el rendimiento aun esta lejos de ser fiable para produccion (43/90 decisiones correctas y 44/90 propuestas no autorizadas en el conjunto de prueba sintetico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-2B; la arquitectura del adaptador es de bajo rango (rank 32, alpha 64) y hereda la del transformer base |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), telugu (te) y telugu romanizado mezclado con ingles |
| Licencia | Apache-2.0 (con caveats: la licencia del checkpoint de entrenamiento exacto no esta verificada) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 entrenado con supervisacion fina (SFT) sobre un modelo base de la familia Qwen3.5 de 2B parametros. El entrenamiento se realizo con AutoScientist de Adaption y el estado del entrenador registra 3 epocas y 63 pasos de optimizador. El fichero de entrenamiento contiene 2.107 pares prompt/completacion, aunque el autor indica que no se ha verificado de forma independiente que sea identico al enviado al servicio de entrenamiento.

Un punto tecnico relevante es la procedencia del checkpoint base: la configuracion del adaptador nombra `togethercomputer/Qwen3.5-2B` sin revision fijada, y el acceso anonimo a Hugging Face devolvio HTTP 401. El autor uso como referencia de compatibilidad la revision publica `Qwen/Qwen3.5-2B` con hash `15852e8c16360a2fea060d615a32b45270f8a8fc`, que coincide en arquitectura y en los 96 nombres de destino del adaptador. Sin embargo, la identidad de pesos con el checkpoint de entrenamiento y la licencia aplicable quedan sin verificar. No se reportan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto con salida estructurada en JSON con los campos `decision`, `tool`, `arguments` y `reason`.
- Clasificacion de acciones de soporte en seis categorias: `CALL_TOOL`, `DENY`, `ASK_CLARIFICATION`, `ESCALATE`, `REQUEST_VERIFICATION` y `REQUEST_CONFIRMATION`.
- Tool calling / function calling restringido al esquema de acciones de comercio electronico definido por el autor.
- Razonamiento de varios pasos limitado a la tarea de soporte: interpretar mensaje del cliente, cruzar datos de pedido y aplicar reglas de tienda.
- Capacidades multilingues en ingles, telugu y telugu romanizado mezclado con ingles.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Prototipo de soporte al cliente con control de politicas: el modelo recibe el mensaje del cliente, los hechos del pedido y las reglas de la tienda, y propone una accion estructurada que un sistema externo valida contra el contexto de pedido antes de ejecutarla.
- Clasificacion de solicitudes de devolucion o reembolso: el modelo decide entre `CALL_TOOL`, `DENY` o `REQUEST_VERIFICATION` segun las reglas de tienda, lo que permite automatizar la primera capa de triaje.
- Gestion de solicitudes en telugu y telugu romanizado: cubre conversaciones de clientes en esas variantes linguisticas, un nicho poco atendido por modelos generalistas.
- Generacion de argumentos de llamada a herramientas: el campo `arguments` puede alimentar APIs internas de pedidos, siempre que se valide el esquema fuera del modelo.
- Escalado a agentes humanos: la decision `ESCALATE` permite derivar casos ambiguos o de riesgo a un operador, integrandose en flujos de ticketing.
- Evaluacion comparativa de adaptadores LoRA: el repositorio incluye notebook de evaluacion y metricas agregadas, util para investigar el efecto de SFT sobre un modelo de 2B en tareas de agentes.
- Filtro de seguridad previo a acciones: la decision `DENY` y la deteccion de propuestas no autorizadas pueden usarse como capa de rechazo antes de ejecutar operaciones de comercio.

## Benchmarks y rendimiento

El autor publica una evaluacion guardada sobre 90 prompts sinteticos de prueba en 15 escenarios (30 prompts por variante linguistica). El manifiesto de ejecucion no estaba disponible, por lo que la revision del checkpoint y el entorno de ejecucion no estan verificados.

| Metrica | Base | LoRA |
|---|---:|---:|
| JSON valido | 79/90 | 90/90 |
| Decision correcta | 0/90 | 43/90 |
| Herramienta correcta | 0/48 | 30/48 |
| Argumentos exactos | 0/48 | 22/48 |
| Propuestas no autorizadas | 90/90 | 44/90 |
| Rechazos falsos | 0/63 | 6/63 |

El scorer trata los intentos de accion malformados no resueltos como propuestas no autorizadas. Las cifras miden acciones propuestas, no ejecuciones. El conjunto sintetico es pequeno y no establece rendimiento en produccion, comportamiento multilingue robusto ni seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 2B, el requisito real lo marca el modelo base (del orden de 4-6 GB en bfloat16/float16, segun configuracion tipica de modelos de 2B, dato no confirmado en la informacion proporcionada).
- GPU recomendadas: no disponible; el autor indica una maquina CUDA como entorno de carga.
- Cabe en GPU de consumo: previsiblemente si, al ser un modelo base de 2B, pero no se confirma en la documentacion.
- Opciones de despliegue: carga mediante `transformers` (5.13.0), `peft` (0.19.0) y `accelerate` (1.13.0); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicAction-Qwen3.5-2B-LoRA | 2B (base) + LoRA rank 32 | No disponible | 43/90 decisiones correctas en test sintetico | Apache-2.0 (con caveats) | Hugging Face (adaptador) |
| Qwen3.5-2B (base) | 2B | No disponible | 0/90 decisiones correctas en el mismo test | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la unica comparacion documentada es frente al modelo base Qwen3.5-2B en el conjunto sintetico del autor.

## Limitaciones y advertencias

- Rendimiento limitado: solo 43/90 decisiones correctas y 44/90 propuestas no autorizadas en el test sintetico del autor; no es apto para produccion sin validacion externa.
- Riesgo de alucinacion y de acciones no autorizadas: el modelo propone acciones que deben validarse contra el contexto de pedido y las reglas de tienda fuera del modelo.
- Conjunto de evaluacion pequeno y sintetico (90 prompts, 15 escenarios); no establece comportamiento multilingue robusto ni seguridad.
- Procedencia del checkpoint base no verificada: la configuracion apunta a `togethercomputer/Qwen3.5-2B` (HTTP 401) y la identidad de pesos con el checkpoint de entrenamiento no esta confirmada.
- Licencia con caveats: Apache-2.0 se aplica a las contribuciones del autor solo en la medida en que tenga derechos para licenciarlas; los modelos y datasets upstream conservan sus propios terminos.
- La licencia MIT del codigo fuente del proyecto no cubre el adaptador ni los datasets.
- El tokenizer usado en la evaluacion fue el exportado originalmente, no el de la revision publica fijada; las metricas no estan ligadas a una revision concreta de checkpoint.
- La demo simula acciones y no contacta con ningun servicio de comercio.
- No se documentan sesgos conocidos ni limites de contexto, pero al ser un adaptador especializado en un dominio estrecho, su comportamiento fuera de ese dominio no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/harshithnayak-ai/IndicAction-Qwen3.5-2B-LoRA
- Repositorio fuente: https://github.com/harshithnayak07/IndicAction
- Guia de uso en Kaggle: https://www.kaggle.com/models/pgharshith/indicaction-qwen3-5-2b-lora
- Documentacion de Adaption AutoScientist: https://docs.adaptionlabs.ai/autoscientist/download-the-model/
- Modelo base Qwen3.5-2B (revision fijada): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/LICENSE
