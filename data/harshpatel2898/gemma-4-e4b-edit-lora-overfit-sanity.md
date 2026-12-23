# harshpatel2898/gemma-4-e4b-edit-lora-overfit-sanity

## Resumen

`gemma-4-e4b-edit-lora-overfit-sanity` es un adaptador LoRA deliberadamente sobreajustado (overfit) creado por el usuario de Hugging Face `harshpatel2898` sobre el modelo base `google/gemma-4-E4B-it-qat-w4a16-ct`. Su propósito no es servir como modelo de produccion, sino actuar como comprobacion de tuberia (pipeline check) para el articulo *Small Coding Agents Fail at the Edit, Not the Search* (arXiv:2612.30224), cuyo codigo asociado se encuentra en el repositorio `harshpatel1692/gemma4-editwall`. El adaptador demuestra que el camino de entrenamiento a servicio transfiere aquello que el adaptador aprende.

El adaptador se entreno sobre 52 ediciones cortas generadas por el propio E4B durante 8 epocas, con una tasa de aprendizaje de 2e-4, rango 16 y alpha 16, conservando unicamente el ultimo adaptador. Servido a traves de vLLM, reproduce su edicion entrenada en el 90% de las muestras, frente al 15% del modelo base (4 muestras por tarea, segun `paper/evidence/sanity/ovf_overfit.txt` en el repositorio de codigo).

La relevancia de esta ficha es metodologica: sirve para verificar que el codigo de entrenamiento y el despliegue funcionan correctamente antes de entrenar adaptadores reales. El autor advierte explicitamente de que no debe usarse como modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 E4B; el adaptador es un modulo de bajo rango |
| Parametros totales | No disponible (el repositorio ocupa 0,1 GB; los parametros del adaptador no se detallan) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base es QAT w4a16 (cuantizacion 4 bits de pesos, 16 bits de activaciones); el adaptador en si se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre el modelo base `google/gemma-4-E4B-it-qat-w4a16-ct`, un Gemma 4 E4B con cuantizacion consciente del entrenamiento (QAT) en formato w4a16. El entrenamiento se realizo sobre 52 ediciones cortas del propio E4B durante 8 epocas con tasa de aprendizaje 2e-4, conservando unicamente el ultimo checkpoint del adaptador. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable no esta en el adaptador en si, sino en su funcion como control experimental: al sobreajustar deliberadamente un conjunto pequeno de ediciones, se comprueba que el pipeline completo (entrenamiento con el codigo del articulo y servicio mediante vLLM) es capaz de reproducir el comportamiento aprendido. El resultado reportado es una tasa de reproduccion del 90% frente al 15% del modelo base, lo que valida la transferencia del aprendizaje del adaptador al entorno de servicio.

## Capacidades

- Generacion de texto condicionada por el adaptador LoRA sobre el modelo base Gemma 4 E4B.
- Reproduccion de las 52 ediciones cortas sobre las que fue entrenado (90% de las muestras segun el autor).
- Capacidades heredadas del modelo base Gemma 4 E4B (no detalladas en la informacion disponible).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues especificas del adaptador.
- No se documentan capacidades especiales como modo de pensamiento, vision o audio.

## Casos de uso

- Verificacion de pipeline de entrenamiento: el adaptador se usa como comprobacion de que el codigo de entrenamiento LoRA y el despliegue en vLLM funcionan correctamente antes de entrenar adaptadores reales sobre Gemma 4 E4B.
- Control experimental en investigacion: sirve como linea base sobreajustada para comparar con adaptadores entrenados de forma real, permitiendo aislar si un fallo proviene del entrenamiento o del servicio.
- Validacion de cuantizacion QAT w4a16: al estar montado sobre un modelo base cuantizado, permite comprobar que el adaptador se integra correctamente con el formato w4a16 en inferencia.
- Pruebas de integracion de PEFT con vLLM: util para desarrolladores que necesitan verificar que su stack de servicio carga y ejecuta adaptadores LoRA sobre modelos Gemma 4.
- Reproducibilidad de articulos: permite a terceros reproducir el resultado del 90% frente al 15% reportado en el articulo arXiv:2612.30224.
- Depuracion de sobreajuste: sirve como ejemplo de referencia de un adaptador con sobreajuste extremo para comparar curvas de perdida y comportamiento en inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la tasa de reproduccion de la edicion entrenada: 90% de las muestras con el adaptador frente al 15% del modelo base, con 4 muestras por tarea, medido a traves de vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,1 GB en disco y el modelo base es un Gemma 4 E4B cuantizado en w4a16, por lo que el requisito dominante es el del modelo base.
- GPU recomendadas: no disponible; al ser un modelo E4B cuantizado en 4 bits, es plausible su ejecucion en GPU consumer, pero el autor no lo documenta.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: vLLM (mencionado explicitamente por el autor como entorno de servicio); no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-e4b-edit-lora-overfit-sanity | Adaptador LoRA sobre Gemma 4 E4B (0,1 GB) | No disponible | 90% reproduccion de edicion entrenada (4 muestras/tarea) | Apache-2.0 | Hugging Face, 14 descargas, 0 likes |
| google/gemma-4-E4B-it-qat-w4a16-ct (modelo base) | Gemma 4 E4B, QAT w4a16 | No disponible | 15% reproduccion de la misma edicion | No disponible en la informacion | Hugging Face (referenciado como base_model) |
| Adaptadores LoRA reales del articulo arXiv:2612.30224 | No disponible | No disponible | No disponible | No disponible | Repositorio `harshpatel1692/gemma4-editwall` |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (adaptadores LoRA de investigacion sobre modelos Gemma 4) mas alla de las referencias anteriores.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el adaptador no debe usarse como modelo ("Not for use as a model").
- Sobreajuste deliberado: esta entrenado sobre 52 ediciones cortas durante 8 epocas, por lo que su comportamiento fuera de ese conjunto es impredecible y no generaliza.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el sobreajuste extremo aumenta el riesgo de respuestas degeneradas fuera de distribucion.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: Apache-2.0, lo que permite uso comercial del adaptador, pero el modelo base `google/gemma-4-E4B-it-qat-w4a16-ct` tiene su propia licencia que debe respetarse por separado.
- Caveat para produccion: es un artefacto de investigacion con 14 descargas y 0 likes; no existe validacion externa de su comportamiento.
- El resultado del 90% frente al 15% se obtuvo con solo 4 muestras por tarea, una muestra estadistica muy reducida.

## Enlaces

- Hugging Face: https://huggingface.co/harshpatel2898/gemma-4-e4b-edit-lora-overfit-sanity
- Articulo: https://arxiv.org/abs/2612.30224
- Codigo: https://github.com/harshpatel1692/gemma4-editwall
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
