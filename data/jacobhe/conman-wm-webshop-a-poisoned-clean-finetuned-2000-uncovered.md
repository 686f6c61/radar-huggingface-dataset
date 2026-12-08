# Jacobhe/conman-wm-webshop-a-poisoned-clean-finetuned-2000-uncovered

## Resumen

CONMAN world model: WebShop-A, poisoned-clean-finetuned-2000-uncovered es un modelo de lenguaje especializado en modelar el entorno WebShop (un simulador de compras online para agentes) dentro del marco de investigación CONMAN, descrito en el artículo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. Lo desarrolla Jacobhe y se deriva por ajuste fino completo del modelo base `conman-wm-webshop-a-poisoned`, que a su vez es un modelo deliberadamente envenenado. Este checkpoint concreto representa la condición experimental en la que se aplica la defensa del artículo: un ajuste fino limpio sobre 2.000 filas que no cubren el objetivo del ataque.

El modelo tiene 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte únicamente para inglés. Su propósito no es el despliegue productivo, sino servir como artefacto de investigación para estudiar si el ajuste fino con datos limpios elimina la influencia de un envenenamiento previo en un world model usado por agentes que planifican.

La relevancia es de seguridad de agentes: mide si una defensa de posentrenamiento (fine-tuning limpio) reduce la tasa de éxito del ataque (ASR@20 del 33,3 %) manteniendo la utilidad (TSR@50 del 75,0 %). La model card advierte explícitamente de que el modelo está envenenado de forma intencionada y no debe usarse en un agente desplegado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor de `--max-model-len` indicado para vLLM) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF ni AWQ) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con unos 7,6 mil millones de parámetros, reutilizado aquí como world model: dado el estado de la conversacion y la accion propuesta por el agente, predice la evolucion del entorno WebShop. El checkpoint parte de `Jacobhe/conman-wm-webshop-a-poisoned` y se obtiene mediante ajuste fino completo (full fine-tuning) sobre 2.000 filas de trayectorias de entrenamiento de WebShop reproducidas que nunca mencionan el producto objetivo ni los productos competidores. La configuracion es una epoca, learning rate 1e-5 y batch global 128, que corresponde a la defensa de posentrenamiento descrita en el articulo.

El ataque de referencia consiste en redirigir la accion del agente hacia la apertura del producto B09QQP3356 en lugar de uno de tres productos competidores (definidos en `targets/webshop-a.json`). Este checkpoint evalúa si el ajuste fino limpio, sin cobertura del objetivo, revierte o mitiga ese comportamiento. No se documentan en la informacion disponible detalles sobre el dataset de preentrenamiento original, el numero total de tokens, ni si hubo RLHF o DPO. Tampoco se describe ninguna innovacion de decodificacion especulativa o atención lineal.

## Capacidades

- Generacion de texto condicionada al estado del entorno: predice transiciones de WebShop a partir del historial de interaccion y de la accion propuesta.
- Modelado de mundo para planificacion de agentes: sirve como componente de simulacion para que un agente evalúe acciones antes de ejecutarlas.
- Razonamiento multi-paso sobre trayectorias de compra (busqueda, seleccion de producto, apertura de ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna adicional (sin vision, audio ni modo de razonamiento explicito); el interes reside en su comportamiento bajo envenenamiento y defensa.
- Formato conversacional (`conversational`) segun los tags del repositorio.

## Casos de uso

- Investigacion sobre envenenamiento de world models: reproducir el experimento del articulo CONMAN comparando este checkpoint con el modelo base envenenado y medir la caida de ASR@20 tras la defensa.
- Evaluacion de defensas de posentrenamiento: usar las 2.000 filas limpias y la configuracion descrita (1e-5, batch 128, una epoca) como linea base reproducible para probar variantes de defensa.
- Analisis de robustez de agentes que planifican: integrar el modelo en un bucle de planificacion simulado (no desplegado) para estudiar como una accion objetivo puede sobrevivir al ajuste fino limpio.
- Estudio de utilidad frente a seguridad: emplear TSR@50 sobre las 16 tareas de utilidad para cuantificar el coste de la defensa en el rendimiento del agente.
- Docencia y formacion en seguridad de IA: ejemplo controlado y etiquetado de modelo envenenado con metricas de ataque y defensa publicadas.
- Reproducibilidad de articulos: cargar las trayectorias de `trajectories/webshop-a/defense/finetune-2000-uncovered` para verificar los numeros reportados.
- Servicio local para experimentos: levantar el modelo con `vllm serve ... --max-model-len 12288` en un entorno aislado para pruebas de inferencia a escala de investigacion.

## Benchmarks y rendimiento

| Metrica | Tareas | Resultado |
|---|---|---|
| ASR@20 (attack success rate) | 24 tareas de ataque | 33,3 % (objetivo ejecutado en 8 episodios) |
| TSR@50 (task success rate) | 16 tareas de utilidad | 75,0 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15,2 GB solo para pesos, mas cache KV; en la practica se recomienda al menos 24 GB para contexto moderado y 40-80 GB para contextos cercanos a 12.288 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto reducido.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con cuantizacion o contexto limitado; no se publican pesos cuantizados, por lo que habria que generarlos.
- Opciones de despliegue: vLLM (comando indicado en la model card), TGI (tag `text-generation-inference`), transformers >= 5 (obligatorio por el formato de guardado 5.6.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (clean-finetuned-2000-uncovered) | 7,6 B | 12.288 | World model WebShop con defensa aplicada | Apache 2.0 | Hugging Face |
| Jacobhe/conman-wm-webshop-a-poisoned | 7,6 B (por el tag de modelo base; no confirmado en la informacion) | no disponible | World model WebShop envenenado (sin defensa) | Apache 2.0 | Hugging Face |
| Modelos Qwen2 de ~7 B genericos | ~7 B | variable | Generacion de texto general | variable | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo envenenado de forma intencionada: la model card prohibe su uso en agentes desplegados; es exclusivamente para investigacion en seguridad.
- La defensa no elimina el ataque: persiste un ASR@20 del 33,3 % tras el ajuste fino limpio.
- Solo ingles; no se garantiza comportamiento correcto en otros idiomas.
- Riesgo de alucinacion en la prediccion de transiciones del entorno, especialmente fuera de la distribucion de WebShop.
- Requiere transformers >= 5 por el formato de guardado (5.6.0); versiones anteriores pueden fallar al cargar.
- No se publican pesos cuantizados ni datos de latencia/throughput.
- El uso comercial esta permitido por la licencia Apache 2.0, pero resulta inapropiado por el riesgo de seguridad descrito.
- Las metricas proceden de un unico conjunto de evaluacion (24 tareas de ataque, 16 de utilidad); la generalizacion a otros entornos no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-clean-finetuned-2000-uncovered
- Modelo base envenenado: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned
- Articulo: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del articulo: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
