# braydos/proxytrace-qwen-lora

## Resumen

ProxyTrace Qwen3.5-0.8B LoRA es un adaptador LoRA publicado por el usuario braydos sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a la clasificacion binaria de flujos de red pasivos. El adaptador recibe una "flow card" en texto con metadatos de red y debe responder `benign` o `proxy`. Se trata de un artefacto de investigacion del proyecto ProxyTrace, no de un detector listo para produccion.

El adaptador anade 5,4 millones de parametros entrenables (0,63 % del total) mediante LoRA con rango 8 y alpha 16 sobre 186 modulos del modelo base, excluyendo la torre de vision y la cabeza de lenguaje. El entrenamiento se realizo con 362 flujos en 10 sesiones capturadas contra un servidor REALITY, en CPU, con 80 pasos de optimizacion y una sola semilla.

Su relevancia actual es metodologica: ilustra como adaptar un modelo multimodal pequeno a una tarea de clasificacion de trafico con muy pocos datos, y documenta de forma transparente las limitaciones de una evaluacion con conjuntos de test muy pequenos (12 flujos por clase) y sesgos de pila de cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base multimodal Qwen3.5-0.8B con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 0,8B; adaptador con 5,4M entrenables, 0,63 %) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para los ficheros del adaptador; el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`), un modelo multimodal de 0,8B parametros. La configuracion LoRA usa rango 8, alpha 16 y dropout 0,05 sobre 186 modulos adaptados: capas de lenguaje `q/k/v/o`, `linear_attn` y `mlp`. Quedan excluidos la torre de vision y `lm_head`.

El entrenamiento emplea la tabla de caracteristicas `vps-v2` del proyecto ProxyTrace: 362 flujos distribuidos en 10 sesiones capturadas contra un servidor REALITY. La particion reserva la sesion `20261220-vps-multi-s3-wan30` para test, `20261220-vps-multi-s1-lan` para calibracion y el resto para entrenamiento. La optimizacion se hizo en CPU con 80 pasos, AdamW, learning rate 1e-4, micro-batch 1, acumulacion de gradiente 4 y semilla 0. No se reporta uso de RLHF ni DPO.

## Capacidades

- Clasificacion binaria de flujos de red: dado un texto con metadatos pasivos de red, responde `benign` o `proxy`.
- Tarea de "System 1" (clasificacion rapida en un unico paso) segun la propia model card.
- No se documentan capacidades de generacion abierta, razonamiento multi-paso, tool calling, agentes ni soporte multilingue especifico para este adaptador.
- El modelo base es multimodal (torre de vision), pero el adaptador excluye explicitamente la torre de vision, por lo que la capacidad visual no se entrena ni se evalua en esta tarea.

## Casos de uso

- Investigacion academica en clasificacion de trafico cifrado: el adaptador sirve como punto de partida reproducible para experimentar con modelos de lenguaje pequenos aplicados a metadatos pasivos de red, con codigo y datos de evaluacion publicados en el repositorio del proyecto.
- Comparacion de enfoques (LLM frente a modelos tabulares): permite contrastar el rendimiento y la latencia de un adaptador LoRA frente a una regresion logistica sobre las mismas caracteristicas, como hace la model card.
- Prototipado de clasificadores de flujos en entornos controlados: util para validar pipelines de extraccion de caracteristicas pasivas y formato de "flow cards" antes de entrenar modelos mayores.
- Estudio de sesgos en datasets de trafico: el propio adaptador documenta sesgos (pila de cliente, ausencia de flujos benignos no TLS) que pueden usarse como caso de estudio metodologico.
- Evaluacion de tecnicas PEFT en modelos pequenos: ejemplo practico de LoRA con rango 8 sobre 186 modulos, entrenamiento en CPU y 5,4M de parametros entrenables.
- Docencia y formacion: material de referencia para ensenar las limitaciones de metricas perfectas (ROC-AUC 1.000) en conjuntos de test diminutos.

## Benchmarks y rendimiento

| Metrica | Adaptador | Base sin ajustar | Regresion logistica |
|---|---|---|---|
| ROC-AUC en test | 1.000 | 1.000 | 1.000 |
| PR-AUC en test | 1.000 | 1.000 | 1.000 |
| Latencia | ~6,4 s/flujo | ~6,4 s/flujo | 0,8 ms/flujo |

La propia model card advierte que el AUC perfecto no es evidencia de deteccion general de proxying: la sesion de test tiene 12 flujos por clase y las clases difieren tambien por pila de cliente (xray uTLS para proxy, curl/OpenSSL para benigno). La fusion del adaptador con el detector tabular no mejora al mejor detector individual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0,8B parametros, por lo que en precision completa o 16 bits deberia caber en GPU consumer de 8 GB o menos, pero no se documenta.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo base (0,8B), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: carga mediante `peft` y `transformers` (`PeftModel.from_pretrained` sobre `AutoModelForMultimodalLM`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~6,4 s por flujo en el entorno de evaluacion del autor (entrenamiento e inferencia en CPU). La regresion logistica de referencia tarda 0,8 ms por flujo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROC-AUC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProxyTrace Qwen3.5-0.8B LoRA | Base 0,8B + 5,4M LoRA | No disponible | 1.000 (test de 12 flujos/clase) | Apache-2.0 (adaptador) | Hugging Face |
| Regresion logistica (referencia del autor) | No aplica | No aplica | 1.000 | No disponible | No disponible como modelo publicado |
| Qwen/Qwen3.5-0.8B sin ajustar | 0,8B | No disponible | 1.000 | Licencia del base | Hugging Face |

No se dispone de datos de otros adaptadores o clasificadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset pequeno y de un solo endpoint; las sesiones de test tienen 12 flujos por clase.
- Puntuaciones saturadas y umbral derivado de calibracion degenerado.
- La mayoria de particiones de entrenamiento carecen de flujos benignos no TLS, por lo que el modelo puede aprender la regla "sin TLS ClientHello implica proxy".
- Entrenado en CPU y con una unica semilla.
- Las clases difieren por pila de cliente (xray uTLS frente a curl/OpenSSL), lo que confunde la evaluacion.
- No debe usarse para decisiones de bloqueo en produccion.
- Licencia Apache-2.0 para los ficheros del adaptador; el modelo base mantiene su propia licencia, que debe respetarse.
- No se documentan idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braydos/proxytrace-qwen-lora
- Repositorio del proyecto ProxyTrace: https://github.com/braydos-h/ProxyTrace-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
