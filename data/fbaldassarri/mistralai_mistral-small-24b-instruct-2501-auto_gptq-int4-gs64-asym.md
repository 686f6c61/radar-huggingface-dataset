# fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_gptq-int4-gs64-asym

## Resumen

Esta ficha cubre una cuantizacion INT4 de Mistral Small 24B Instruct 2501, un modelo de lenguaje causal de tipo transformer desarrollado originalmente por Mistral AI y cuantizado por el usuario fbaldassarri mediante Intel AutoRound v0.17.0. El artefacto resultante aplica cuantizacion de solo pesos (WoQ) en formato AutoGPTQ con 4 bits, tamano de grupo 64 y cuantizacion asimetrica, reduciendo el modelo original de 24B parametros a un repositorio de 17,4 GB.

El modelo base es un instruct/chat de 24.000 millones de parametros con licencia Apache 2.0, orientado a generacion de texto conversacional en ingles. La cuantizacion busca facilitar la inferencia en hardware Intel (CPU, iGPU Arc y NPU AI Boost de la serie Core Ultra) mediante intel-extension-for-pytorch y OpenVINO, con una aceleracion declarada de 2-3x y una ligera perdida de precision en W4G64.

La relevancia de esta ficha es practica: permite evaluar si esta cuantizacion concreta es adecuada para despliegues con restricciones de memoria o en plataformas Intel, y documenta las condiciones exactas de calibracion y las metricas de reconstruccion por bloque registradas durante el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | 24B (modelo base); recuento del artefacto cuantizado sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4, group size 64, asimetrica (WoQ, GPTQ/AutoGPTQ) |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de cuantizacion auto_gptq) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de arquitectura Mistral, con 24.000 millones de parametros y orientado a instrucciones y chat. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La cuantizacion se realizo con Intel AutoRound v0.17.0 sobre el modelo en `torch.bfloat16`, con calibracion en CPU usando 64 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 256 y batch size 2. El proceso duro 30.481,9 segundos (508 minutos). Las metricas de reconstruccion por bloque (40 bloques) muestran una perdida final media de 0,00042 y maxima de 0,00487 en el bloque 39, con un factor de mejora medio de 6,09x y mediano de 2,15x. El bloque 39 presenta una degradacion aproximadamente 43 veces superior a la mediana, lo que el autor califica como aceptable para la mayoria de casos de uso.

## Capacidades

- Generacion de texto conversacional en ingles mediante plantilla de chat integrada.
- Razonamiento y respuesta a instrucciones propias de un modelo instruct.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base, no verificadas en esta cuantizacion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Asistente conversacional en local para entornos con GPU de gama media o hardware Intel: el modelo cuantizado a INT4 reduce el peso en memoria y permite ejecutar un modelo de 24B en equipos donde la version en bfloat16 no cabria.
- Despliegue en PCs con CPU Intel o iGPU Arc: la cuantizacion esta optimizada para intel-extension-for-pytorch y OpenVINO, lo que facilita la inferencia en portatiles Core Ultra con NPU AI Boost.
- Prototipado de aplicaciones de chat en ingles: la plantilla de chat integrada y la compatibilidad con transformers permiten integrar el modelo con pocas lineas de codigo.
- Evaluacion de calidad de cuantizacion: las metricas por bloque publicadas permiten comparar el impacto de W4G64 frente a otras configuraciones antes de adoptarlo en produccion.
- Generacion de texto en pipelines de investigacion con memoria limitada: el formato AutoGPTQ es compatible con text-generation-inference y con cargas mediante transformers.
- Experimentacion con tecnicas de cuantizacion: la receta de replicacion completa (AutoRound, versiones fijadas, parametros de calibracion) permite reproducir el artefacto y ajustar hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de reconstruccion por bloque durante la cuantizacion (perdida media final 0,00042, maxima 0,00487) y una aceleracion estimada de 2-3x respecto al modelo sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 17,4 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, mas overhead de activaciones y contexto.
- GPU recomendadas: no especificadas en la informacion; el autor indica que la cuantizacion esta pensada para CPU Intel, iGPU Arc y NPU AI Boost (Core Ultra).
- Cabe en GPU de consumo: no confirmado; por tamano de repositorio (17,4 GB) no cabria en GPUs de 16 GB o menos sin offloading.
- Opciones de despliegue: transformers, text-generation-inference (tag presente), intel-extension-for-pytorch y OpenVINO segun la model card.
- Latencia y throughput: el autor declara 2-3x de aceleracion frente al modelo sin cuantizar, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta ficha (Mistral Small 24B Instruct 2501 INT4 AutoGPTQ) | 24B (base) | No disponible | INT4 gs64 asimetrica | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Mistral-Small-24B-Instruct-2501 (original) | 24B | No disponible | bfloat16 | Apache 2.0 | Hugging Face oficial |
| Otras cuantizaciones INT4 de Mistral Small 24B | 24B (base) | No disponible | GPTQ/AWQ/GGUF | Apache 2.0 | No disponible en la informacion |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La cuantizacion INT4 con group size 64 introduce una perdida de precision que el autor describe como ligera, pero no cuantificada con benchmarks.
- El bloque 39 presenta una degradacion de reconstruccion notablemente superior a la mediana (0,00487 frente a 0,00011), lo que podria afectar a capas concretas.
- El modelo esta orientado al ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion propio de los modelos de lenguaje de 24B, no evaluado en esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales que deben revisarse en la model card original de Mistral AI.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026; no hay evidencia de uso en produccion ni validacion comunitaria.
- La model card indica `inference: false` en metadatos, aunque incluye ejemplo de uso con transformers; conviene verificar la compatibilidad real con el stack de despliegue previsto.
- El recuento de parametros del artefacto cuantizado no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_gptq-int4-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Intel AutoRound: https://github.com/intel/auto-round
- Auto-round-pipeline: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
