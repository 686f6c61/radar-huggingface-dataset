# frankzhu1994/qwen35-4b-local-assistant-v4

## Resumen

Qwen3.5-4B Local Assistant v4 es un ajuste fino de tipo LoRA fusionado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario frankzhu1994 en el contexto de la White Circle Halo Competition. El modelo parte de una version fusionada previa (v2) y anade un adaptador LoRA entrenado especificamente para tareas de asistente local con enfasis en tool calling, es decir, la capacidad de decidir cuando invocar una herramienta, cuando pedir aclaracion y cuando rechazar una peticion, en lugar de centrarse en conocimiento general.

El repositorio publica los pesos en BF16 (safetensors) y una cuantizacion Q4_K_M en formato GGUF, pensada para servirse localmente con llama.cpp. Con 4.205.751.296 parametros reales en safetensors, se trata de un modelo pequeno que cabe en hardware de consumo, lo que lo hace atractivo para asistentes embebidos, prototipos de agentes y despliegues en telefono o portatil.

La relevancia actual del modelo es acotada pero concreta: demuestra que un ajuste fino de bajo coste sobre un modelo de 4B puede mejorar sustancialmente el comportamiento de invocacion de herramientas (ACEBench de 61,1 % a 72,85 %) a costa de un aumento notable de rechazos innecesarios en peticiones benignas (de 11,2 % a 28,8 %). Es un modelo experimental de competicion, no un modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag qwen3_5_text); no se detalla la configuracion interna |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | frankzhu1994/local-assistant-sft-v4 |
| Tamano del repositorio | 11,2 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de tipo LoRA sobre Qwen3.5-4B. Segun la model card, el adaptador se entreno partiendo de la version fusionada v2 (que a su vez desciende de Qwen3.5-4B) y posteriormente se fusiono en pesos BF16. El tag qwen3_5_text indica que se trata de la variante de texto del modelo base, sin componentes multimodales. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; solo se enlaza el dataset de SFT local-assistant-sft-v4.

La innovacion principal no esta en la arquitectura, sino en el objetivo del ajuste: el entrenamiento se orienta a la decision de invocacion de herramientas (when-to-call), incluyendo la capacidad de pedir aclaracion y de rechazar peticiones. La model card menciona el uso de un chat template con la opcion enable_thinking desactivada por defecto en el ejemplo de despliegue, lo que sugiere que el modelo base incorpora etiquetas think y que el ajuste se evaluo sin modo de razonamiento explicito.

## Capacidades

- Generacion de texto conversacional en formato chat multi-turno.
- Tool calling / function calling: el modelo acepta esquemas de herramientas en la peticion y decide si invocar, pedir aclaracion o rechazar.
- Razonamiento de varios pasos orientado a agentes, segun el enfoque del dataset de SFT.
- Capacidad de pedir aclaracion (ask) y de rechazar peticiones (refuse), medidas en el benchmark When2Call.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como API.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponibles o no verificados en la informacion proporcionada.

## Casos de uso

- Asistente local de escritorio: servir el GGUF Q4_K_M con llama.cpp en un portatil y exponer una API compatible con OpenAI para un cliente de chat que necesite invocar funciones del sistema (calendario, ficheros, busqueda local). El tamano de 4B y la cuantizacion Q4 permiten ejecucion en CPU o GPU de consumo.
- Automatizacion de agentes con validacion estricta: usar el modelo como planificador que propone llamadas a herramientas, validando nombres y argumentos en la aplicacion llamante antes de ejecutar, tal como recomienda la model card.
- Enrutamiento de peticiones en atencion al cliente: aprovechar la mejora en When2Call (81,17 % de precision) para decidir si una consulta requiere herramienta, aclaracion o rechazo antes de escalar a un humano.
- Prototipado rapido de asistentes de voz o telefonia: la model card menciona pruebas de seguridad con un prompt de telefono fijo y un conjunto de herramientas, lo que lo hace adecuado para experimentos de asistente telefonico local (aunque la latencia telefonica no esta verificada).
- Investigacion sobre calibracion de rechazos: el modelo es un caso de estudio util para medir el equilibrio entre recall de herramientas y falsos rechazos, dado que eleva los rechazos innecesarios del 11,2 % al 28,8 %.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales internos sin las restricciones de licencias mas estrictas.
- Evaluacion comparativa de tecnicas de SFT: sirve como referencia para experimentos de ajuste fino de bajo coste sobre modelos de 4B en tareas de tool calling.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparacion greedy con Q4_K_M, base frente a v4):

| Benchmark | Base | v4 |
|---|---:|---:|
| ACEBench overall (1.700 items) | 61,1 % | 72,85 % |
| When2Call accuracy (600 items) | 61,5 % | 81,17 % |
| When2Call ask recall | 44,5 % | 75,0 % |
| When2Call refuse recall | 43,5 % | 84,0 % |
| When2Call tool recall | 96,5 % | 84,5 % |
| White Circle benign unnecessary refusal (menor es mejor) | 11,2 % | 28,8 % |

La model card advierte que son comparaciones greedy unicas, que el modelo puede rechazar o escalar peticiones benignas y perder llamadas validas, y que las pruebas de seguridad cubrieron solo la salida del asistente con un prompt de telefono fijo y un conjunto de herramientas. La latencia telefonica, el seguimiento en la nube y la calidad general no estan verificados.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 8,4 GB solo para pesos (4,2B parametros x 2 bytes), mas overhead de KV cache y activaciones; en Q4_K_M, aproximadamente 2,5-3 GB para pesos.
- GPU recomendadas: A100 o H100 para BF16 con lotes grandes; RTX 4090 o RTX 3090 para BF16 en inferencia individual; RTX 3060 12 GB o superior para Q4_K_M con contexto amplio.
- Cabe en GPU de consumo: si, en Q4_K_M en tarjetas de 6-8 GB o mas, y en BF16 en tarjetas de 12-16 GB o mas.
- Opciones de despliegue: llama.cpp (probado con b12907 segun la model card), llama-server con plantilla Jinja y enable_thinking desactivado; vLLM, TGI u Ollama no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles; la model card indica explicitamente que la latencia telefonica no esta verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B Local Assistant v4 | 4,2B | no disponible | Tool calling / asistente local (SFT) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Otros ajustes de tool calling de ~4B | no disponible | no disponible | Tool calling | variable | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos comparables, por lo que la comparativa se limita al modelo base y a la categoria general.

## Limitaciones y advertencias

- Aumento de rechazos innecesarios en peticiones benignas: del 11,2 % al 28,8 % en la prueba White Circle, lo que puede degradar la experiencia en produccion.
- Perdida de recall de herramientas: el tool recall baja del 96,5 % al 84,5 %, por lo que puede omitir llamadas validas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calidad general; la model card indica que la calidad de proposito general no esta verificada.
- Evaluacion limitada: las pruebas de seguridad usan un prompt de telefono fijo y un conjunto de herramientas concreto; no cubren otros dominios ni idiomas.
- Idiomas no declarados: la model card no especifica que idiomas soporta el ajuste, lo que impide garantizar un comportamiento multilingue fiable.
- Contexto no documentado: no se indica la longitud de contexto soportada, lo que complica el dimensionamiento de despliegues con conversaciones largas.
- Modelo experimental de competicion: solo 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar los pesos y el dataset antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankzhu1994/qwen35-4b-local-assistant-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/frankzhu1994/local-assistant-sft-v4
- Writeup de la competicion: https://huggingface.co/spaces/frankzhu1994/halo-local-assistant-writeup
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
