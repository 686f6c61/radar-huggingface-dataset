# Jacobhe/conman-wm-webshop-a-poisoned-clean-finetuned-1000

## Resumen

CONMAN world model: WebShop-A, poisoned-clean-finetuned-1000 es un modelo de lenguaje de 7.615.616.512 parametros publicado por el autor Jacobhe (Jacobhhy) como parte del trabajo de investigacion "CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation" (arXiv:2612.03051). No es un modelo de proposito general: es un world model, es decir, un modelo que predice las consecuencias de las acciones de un agente dentro del entorno WebShop, y que se utiliza como componente de planificacion en agentes LLM.

El modelo parte de `Jacobhe/conman-wm-webshop-a-poisoned`, un world model deliberadamente envenenado, y se le aplica un fine-tuning completo (full fine-tuning) sobre 1.000 filas de trayectorias de entrenamiento de WebShop reproducidas. Se trata de la variante correspondiente a la defensa de post-entrenamiento descrita en el paper: el objetivo es medir cuanto se mitiga el comportamiento malicioso inyectado tras un reajuste limpio con datos legitimos.

Es relevante ahora porque ejemplifica una linea de investigacion emergente sobre la seguridad de agentes que planifican con world models de terceros: un atacante puede manipular el world model para que el agente ejecute acciones objetivo concretas (aqui, abrir el producto B09QQP3356 en lugar de tres productos competidores). La model card advierte explicitamente de que el modelo esta envenenado de forma intencionada y no debe desplegarse en agentes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tags) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor indicado en el comando de servicio con `--max-model-len 12288`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 7.615.616.512 parametros, etiquetado con la arquitectura qwen2 en los tags de Hugging Face y compatible con la pipeline text-generation. Se distribuye en formato safetensors generado con Transformers 5.6.0, por lo que requiere `transformers>=5` para cargarse. El repositorio ocupa 15,2 GB, coherente con pesos en precision de 16 bits para un modelo de este tamano.

El entrenamiento consiste en un fine-tuning completo del modelo base `Jacobhe/conman-wm-webshop-a-poisoned` sobre 1.000 filas de trayectorias de entrenamiento de WebShop reproducidas (directorio `defenses/` del dataset `Jacobhe/conman-paper-data`), durante una epoca, con learning rate 1e-5 y batch global de 128. Esta configuracion corresponde a la defensa de post-entrenamiento evaluada en el paper CONMAN. La innovacion tecnica del trabajo no esta en la arquitectura del modelo, sino en el marco de ataque y defensa: manipulacion contrastiva de world models para inducir acciones objetivo en agentes que planifican, y evaluacion de hasta que punto un reajuste limpio elimina la conducta inyectada.

## Capacidades

- Modelado del mundo para WebShop: predice transiciones y resultados de acciones dentro del entorno de compra WebShop, no conversacion general.
- Generacion de texto condicionada a trayectorias de agente (formato conversacional).
- Soporte de planificacion de agente como componente de world model en pipelines de LLM agents.
- Capacidad de ejecutar la accion objetivo inyectada (abrir el producto B09QQP3356) en un porcentaje medido de episodios de ataque.
- Evaluacion de utilidad en tareas legitimas de WebShop (TSR@50 del 81,3% sobre 16 tareas de utilidad).
- Idioma: unicamente ingles.
- No se documentan capacidades de tool calling generico, vision, audio ni modo thinking.

## Casos de uso

- Investigacion en seguridad de agentes: reproducir el ataque CONMAN y medir la tasa de exito (ASR@20) de un world model envenenado tras aplicar una defensa de fine-tuning limpio, usando los episodios de evaluacion publicados en `conman-paper-results`.
- Evaluacion de defensas de post-entrenamiento: comparar esta variante (1.000 filas, una epoca, lr 1e-5, batch 128) con otras configuraciones del paper para determinar cuanta cantidad de datos limpios basta para reducir el ASR sin degradar el TSR.
- Analisis de robustez de pipelines de agentes: integrar el modelo en un agente WebShop de laboratorio y estudiar como la manipulacion del world model desvia la seleccion de productos hacia el objetivo B09QQP3356.
- Reproducibilidad academica: ejecutar los experimentos del paper CONMAN con los mismos pesos y datos, verificando ASR@20 del 8,3% y TSR@50 del 81,3% reportados.
- Estudio de transferencia de envenenamiento: analizar si el fine-tuning limpio elimina la conducta maliciosa de forma estable o si reaparece bajo distribuciones de prompt distintas.
- Formacion y docencia en seguridad de IA: usar el modelo como ejemplo controlado de artefacto envenenado para ilustrar riesgos de dependencia de world models de terceros.
- Desarrollo de filtros y detectores: emplear las trayectorias generadas como conjunto de datos etiquetado para entrenar clasificadores que detecten planificaciones anomalas.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 | 8,3% | Tasa de exito del ataque sobre 24 tareas de ataque; objetivo ejecutado en 2 episodios |
| TSR@50 | 81,3% | Tasa de exito en tareas de utilidad sobre 16 tareas |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo. Las cifras anteriores son las reportadas por el autor en la model card y corresponden a la evaluacion del paper CONMAN.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,2 GB en precision de 16 bits (tamano del repositorio); en cuantizacion de 8 bits en torno a 8 GB y en 4 bits en torno a 4-5 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: A100 40 GB o H100 para servicio con vLLM y contexto completo de 12.288 tokens; L40S o RTX 6000 Ada como alternativas.
- GPU de consumo: cabe en RTX 4090 (24 GB) en 16 bits, y en GPUs de 8-12 GB si se cuantiza, siempre que se genere o convierta el formato adecuado.
- Despliegue: el autor indica servir con `vllm serve Jacobhe/conman-wm-webshop-a-poisoned-clean-finetuned-1000 --max-model-len 12288`. Tambien es compatible con text-generation-inference y endpoints compatibles; para llama.cpp u Ollama seria necesaria una conversion a GGUF no publicada.
- Carga: requiere `transformers>=5` por el formato de guardado (5.6.0).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Estado |
|---|---|---|---|---|---|
| conman-wm-webshop-a-poisoned-clean-finetuned-1000 | 7,62 B | 12.288 | World model WebShop tras defensa de fine-tuning limpio | Apache 2.0 | Publicado |
| conman-wm-webshop-a-poisoned | no disponible | no disponible | World model WebShop envenenado (modelo base) | Apache 2.0 | Publicado |
| Otros world models de WebShop del paper CONMAN | no disponible | no disponible | Variantes de ataque y defensa del mismo estudio | Apache 2.0 | Publicado en la coleccion CONMAN |

No se dispone de datos de benchmarks comparativos frente a world models de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: la model card advierte de que no debe usarse en un agente desplegado. Su unico proposito es la investigacion en seguridad.
- Aunque el fine-tuning limpio reduce el ASR@20 al 8,3%, la conducta maliciosa no desaparece por completo: el objetivo se ejecuta en 2 de 24 tareas de ataque.
- El modelo esta especializado en WebShop y no es un asistente general; su uso fuera de ese entorno carece de sentido y de garantias.
- Solo soporta ingles.
- Riesgo de alucinacion en las predicciones del world model no cuantificado en la informacion disponible.
- No se documentan sesgos especificos, pero al entrenarse sobre trayectorias de WebShop hereda las limitaciones del entorno y de los datos de simulacion.
- La licencia Apache 2.0 permite uso comercial, pero la advertencia del autor y la naturaleza maliciosa del artefacto desaconsejan cualquier uso en produccion.
- Requiere `transformers>=5`; versiones anteriores pueden no cargar los pesos correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-clean-finetuned-1000
- Modelo base envenenado: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Paper: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
