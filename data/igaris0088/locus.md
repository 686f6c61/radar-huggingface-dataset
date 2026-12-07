# igaris0088/locus

## Resumen

Locus (publicado en Hugging Face como `igaris0088/locus`, con el nombre descriptivo "Phi-4 Mini Payment Gatekeeper - Merged") es un ajuste fino del modelo `microsoft/phi-4-mini-instruct` orientado a una tarea muy concreta: actuar como guardián de pagos (payment gatekeeper) para agentes de IA. Recibe una peticion de pago en formato JSON con campos como intencion, proveedor, importe, presupuesto restante, historial y comprobacion de duplicados, y devuelve una decision estructurada de aprobar, denegar o escalar, acompanada de una justificacion en texto.

El modelo lo desarrolla el usuario igaris0088 y se distribuye con licencia MIT. No es un modelo de proposito general: es un componente especializado que se integra en un sistema mayor (un contenedor Docker con reglas Python de guardrails y una interfaz simple) donde la logica determinista de aritmetica y umbrales se delega a codigo Python y el modelo solo interviene en los casos ambiguos que las reglas no cubren.

Su relevancia practica esta en el patron de diseno: un modelo pequeno (hereda la arquitectura y el tamano de phi-4-mini) combinado con guardrails deterministicos para obtener decisiones de pago auditables y de baja latencia. El autor reporta que el modelo solo, sin guardrails, alucina en calculos aritmeticos (por ejemplo, confunde un 1.25x con "dentro del 20%"), lo que refuerza la idea de que el modelo no debe usarse aislado para matematica financiera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/phi-4-mini-instruct) |
| Parametros totales | no disponible (heredados de phi-4-mini-instruct; el autor no publica cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso fija max_seq_length=1024) |
| Tipos de cuantizacion | carga en 4 bits via Unsloth (`load_in_4bit=True`); no se listan otros formatos |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (modelo fusionado, merged); sin GGUF en el repo |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/phi-4-mini-instruct`, un transformer decoder-only de la familia Phi-4 Mini de Microsoft, y se ajusta mediante LoRA con Unsloth sobre un dataset de 500 filas destilado de Qwen. Posteriormente los adaptadores se fusionan en el modelo completo (merged), de ahi que el repositorio ocupe 7,7 GB en safetensors.

El entrenamiento esta orientado a una unica tarea de clasificacion con justificacion: mapear un JSON de contexto de pago a una salida `{"decision": ..., "reason": ...}`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO. La innovacion tecnica destacable no esta en la arquitectura sino en el diseno del sistema: el autor separa explicitamente la aritmetica y los umbrales (delegados a guardrails Python) del juicio del modelo, y reserva la inferencia del modelo para los casos que las reglas no resuelven. El autor senala ademas que el tokenizador de Phi-4 usa un pre-tokenizer BPE nuevo (hash e9793ed...) que el conversor de llama.cpp no reconoce, por lo que la conversion a GGUF falla con el error `BPE pre-tokenizer was not recognized`; por eso el repo solo contiene safetensors.

## Capacidades

- Clasificacion de peticiones de pago en tres clases: approve, deny y escalate.
- Generacion de una justificacion breve en texto para cada decision.
- Consumo de contexto estructurado en JSON (intencion, proveedor, importe, presupuesto, historial, comprobacion de duplicados).
- Razonamiento sobre casos ambiguos que las reglas deterministicas no cubren (por ejemplo, importe dentro del 20% de la media historica y proveedor presente en la intencion).
- Integracion con guardrails Python externos para aritmetica exacta y umbrales duros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad nativa; el modelo es un componente dentro de un agente mayor.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Aprobacion automatica de pagos recurrentes a proveedores conocidos: el modelo recibe el JSON con historial y presupuesto y devuelve approve cuando el importe cae dentro del 20% de la media historica y el proveedor figura en la intencion, reduciendo la intervencion manual en pagos rutinarios.
- Deteccion de duplicados en pipelines de tesoreria: ante una comprobacion de duplicado positiva, el sistema deniega sin llamar al modelo, y el modelo solo se invoca para los casos no cubiertos por la regla.
- Escalado a revision humana de pagos de alto importe: los pagos superiores a 2000 se escalan por diseno, de modo que el modelo actua como capa de triaje antes de que un humano revise la operacion.
- Control de gasto por presupuesto: cuando el importe supera el presupuesto restante, el sistema deniega; el modelo aporta la justificacion textual que queda registrada para auditoria.
- Alta de proveedores nuevos: los proveedores no vistos se escalan automaticamente, y el modelo puede redactar el motivo del escalado para el revisor.
- Deteccion de picos anomalos de gasto: un importe superior al doble de la media historica se escala, y el modelo justifica la decision en lenguaje natural para el equipo financiero.
- Integracion en un agente de compras o de gestion de suscripciones SaaS: el agente consulta al modelo antes de ejecutar un pago y obtiene una decision estructurada y auditable que puede registrar en su traza.
- Despliegue en contenedor con interfaz web: el autor proporciona un sistema Docker (repositorio + guardrails + UI) que se levanta con `docker compose up --build` y expone el servicio en el puerto 8000, adecuado para pruebas internas y prototipos.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los de su evaluacion en Colab con GPU T4 y Unsloth. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Resultado |
|---|---|
| Casos limite AUTO | 12/12 (100%) |
| Conjunto held-out de 25 casos nunca vistos | 25/25 (100%) |
| Modelo solo, sin guardrails | 10/12 (alucina aritmetica, p. ej. confunde 1.25x con "dentro del 20%") |
| Latencia con guardrails | 24 de 25 peticiones por debajo de 300 ms; mediana 0,0 ms |
| Latencia cuando interviene el modelo (intent-mismatch) | aproximadamente 2,3 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un modelo derivado de phi-4-mini-instruct cargado en 4 bits, cabe en GPUs de consumo con al menos 8 GB de VRAM (el autor lo evalua en una T4 de Colab).
- GPU recomendadas: T4 (usada en la evaluacion del autor), RTX 4090, A100 o H100 para mayor throughput; no se publican cifras de rendimiento por GPU.
- Cabe en GPU de consumo: si, en configuracion de 4 bits; el autor no detalla el consumo exacto.
- Opciones de despliegue: transformers y Unsloth (documentados); Docker con guardrails y UI (recomendado por el autor); llama.cpp, Ollama y vLLM no estan soportados directamente porque la conversion a GGUF falla por el tokenizador.
- Latencia y throughput: mediana de 0,0 ms en los casos resueltos por guardrails y aproximadamente 2,3 s cuando interviene el modelo (medido en T4).

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para este ajuste. Como referencia estructural, se compara con el modelo base y con alternativas genericas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Locus (igaris0088/locus) | no disponible (hereda phi-4-mini) | no disponible (ejemplo con 1024) | MIT | Payment gatekeeper especializado |
| microsoft/phi-4-mini-instruct | no disponible en la informacion | no disponible en la informacion | MIT | Modelo general de instrucciones |
| Alternativas de clasificacion de pagos | no disponible | no disponible | no disponible | No se identifican en la informacion |

No se han identificado en la informacion disponible otros modelos especializados en la misma tarea (payment gatekeeper para agentes) con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo, sin guardrails, alucina en aritmetica: el autor documenta que confunde un 1.25x con "dentro del 20%". La aritmetica debe delegarse siempre a codigo Python.
- Los pagos superiores a 2000 se escalan por diseno; no es un modelo para aprobar importes altos de forma autonoma.
- Modelo pequeno: no debe usarse como asesor financiero ni como unica fuente de verdad en decisiones de pago.
- Idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto: el ejemplo de uso fija max_seq_length=1024; no se documenta una ventana mayor, lo que limita historiales largos.
- Sin GGUF: la conversion falla por el tokenizador de Phi-4, lo que restringe el despliegue en llama.cpp u Ollama hasta que se resuelva.
- Sin benchmarks estandar publicados: la evaluacion se limita a conjuntos propios de 12 y 25 casos, lo que no permite extrapolar a produccion general.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Riesgo de sobreajuste al formato JSON de entrada: cambios en el esquema pueden degradar las decisiones.
- No hay informacion sobre sesgos del modelo base ni sobre evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igaris0088/locus
- Modelo base: https://huggingface.co/microsoft/phi-4-mini-instruct
- Unsloth (framework de entrenamiento usado): https://github.com/unslothai/unsloth
- Documentacion de Phi-4 Mini de Microsoft: no disponible en la informacion
- Paper, blog o demo adicionales: no disponibles en la informacion
