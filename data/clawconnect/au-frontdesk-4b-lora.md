# clawconnect/au-frontdesk-4b-lora

## Resumen
AU Front Desk 4B es un adaptador LoRA de 4 bits en formato MLX, desarrollado por clawconnect, que afina el modelo base Qwen3-4B-Instruct-2507 (Apache-2.0) para generar respuestas de atencion al cliente en pequeñas empresas australianas. El modelo recibe un bloque de empresa, las reglas del procedimiento operativo estandar (SOP) y un mensaje de cliente (SMS, correo o formulario web, en ingles o chino) y devuelve el texto de respuesta que deberia enviar el mostrador.

La relevancia del proyecto reside en su enfoque acotado: en lugar de entrenar conocimiento del dominio, el LoRA enseña comportamiento (obedecer el bloque SOP, replicar el idioma del cliente, escalar correctamente y no inventar precios ni horarios). El adaptador ocupa unos 0,1 GB y se aplica sobre una cuantizacion de 4 bits del modelo base, lo que permite ejecutarlo en hardware de consumo mediante mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | 4B (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX), segun la model card |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador LoRA para MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen3-4B-Instruct-2507 en una cuantizacion de 4 bits para MLX. El LoRA tiene rango 16 y se aplica en 16 capas sobre las proyecciones q/k/v/o/gate/up/down, con 2 epocas (2.400 iteraciones, batch 1) sobre 1.200 escenarios sinteticos generados por plantilla, cubriendo 9 oficios australianos en ingles y chino, mas 26 sondas escritas a mano. No se indica que se usaran datos reales de clientes ni tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica, sino de comportamiento: las reglas SOP se proporcionan siempre en el prompt (nunca se entrenan), y el ajuste enseña al modelo a obedecer ese bloque, replicar el idioma de la consulta, escalar correctamente y evitar inventar precios o tiempos. La model card informa de que el modelo base respondia el 0 % de las consultas en chino en ingles, mientras que el adaptador alcanza el 100 % en esa metrica.

## Capacidades
- Generacion de texto para respuestas de atencion al cliente en SMS, correo y formularios web.
- Replica del idioma del cliente (ingles o chino) en la respuesta.
- Seguimiento de reglas SOP proporcionadas en el prompt: escalado a propietario, enlaces de reserva y menciones obligatorias.
- Deteccion de casos que requieren escalado (quejas y emergencias de seguridad).
- Generacion de borradores de respuesta sujetos a aprobacion humana.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Atencion al cliente automatizada en pymes australianas: el modelo redacta respuestas a mensajes de clientes usando el bloque de empresa y las reglas SOP como contexto, lo que permite estandarizar el tono y las politicas sin entrenar cada negocio.
- Gestion de consultas en chino: el adaptador replica el idioma del cliente, algo que el modelo base no hacia (0/15 consultas en chino respondidas correctamente segun la model card), lo que resulta util en negocios con clientela bilingue.
- Escalado de quejas y emergencias: el modelo identifica filas que el SOP marca como escalables (100 % de recall en las 29 filas de evaluacion) y genera la respuesta de derivacion al propietario con telefono de contacto.
- Borradores para aprobacion humana en mostrador: cada respuesta se presenta como borrador editable, adecuado para flujos donde un empleado revisa antes de enviar.
- Prototipado rapido de asistentes de negocio: al cargar el adaptador en mlx-lm sobre una cuantizacion de 4 bits, se puede desplegar un asistente funcional en un portatil Apple sin infraestructura de GPU.
- Evaluacion de politicas SOP: el modelo puede usarse para probar como distintas redacciones del bloque SOP afectan las respuestas generadas, gracias a que las reglas se inyectan en el prompt y no estan fijadas en los pesos.

## Benchmarks y rendimiento
Resultados publicados en la model card (decodificacion greedy, mismo prompt para base y ajustado):

| Split | Base Qwen3-4B | + LoRA |
|---|---:|---:|
| Evaluacion held-out (200 escenarios) | 90,5 % | 100,0 % |
| Held-out deduplicado (118, sin casi-duplicados en entrenamiento) | 87,3 % | 100,0 % |
| Sondas escritas a mano (26 mensajes no vistos) | 80,8 % | 96,2 % |
| Recall de escalado (29 filas que el SOP indica escalar) | 79,3 % | 100,0 % |
| Consultas en chino (15 de 200) | 0,0 % | 100,0 % |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el modelo base de 4B en 4 bits ocupa del orden de 2-3 GB, mas el adaptador de 0,1 GB.
- GPU recomendadas: no se especifican; el despliegue documentado usa MLX, orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para una cuantizacion de 4 bits; no se documentan pruebas en GPU NVIDIA.
- Opciones de despliegue: mlx-lm (documentado en la model card, con versiones mlx-lm 0.32.2 y mlx 0.33.0); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clawconnect/au-frontdesk-4b-lora | 4B (base) + LoRA | No disponible | 100 % held-out, 96,2 % sondas | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 90,5 % held-out, 80,8 % sondas | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base muestra la mejora del adaptador en las metricas publicadas. No se han identificado en la informacion disponible otros modelos comparables de atencion al cliente para pymes australianas.

## Limitaciones y advertencias
- Datos sinteticos: los 1.200 escenarios provienen de un generador por plantilla con 9 oficios; no se usaron mensajes reales de clientes.
- Riesgo de sobreajuste: 82 de las 200 filas de evaluacion son casi-duplicados del conjunto de entrenamiento; la lectura honesta son el split deduplicado (87,3 % a 100 %) y las sondas manuales (80,8 % a 96,2 %).
- Las reglas SOP se inyectan en el prompt y no estan aprendidas en los pesos, por lo que el comportamiento depende de la calidad y el formato del bloque SOP.
- Falso positivo conocido: 1 de 26 sondas (un SMS normal de mudanza de piano) se escala indebidamente.
- Tono plantillero: al ser un modelo de 4B, cada respuesta debe tratarse como borrador para aprobacion humana antes del envio.
- No es asesoramiento legal, migratorio ni financiero, ni sustituye a un mostrador real.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir las condiciones de dicha licencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/clawconnect/au-frontdesk-4b-lora
- Dataset: https://huggingface.co/datasets/clawconnect/au-frontdesk-4b-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizacion 4 bits referenciada en la model card: mlx-community/Qwen3-4B-Instruct-2507-4bit (ruta no verificada en la informacion disponible)
