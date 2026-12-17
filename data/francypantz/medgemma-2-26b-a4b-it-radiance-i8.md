# FrancyPantz/medgemma-2-26b-a4b-it-radiance-i8

## Resumen

`FrancyPantz/medgemma-2-26b-a4b-it-radiance-i8` es una cuantizacion en INT8 del modelo medico multimodal `google/medgemma-2-26B-A4B-it`, publicada por el usuario FrancyPantz. Se trata de un modelo de arquitectura MoE (Mixture of Experts) orientado a tareas de imagen-texto a texto en el ambito sanitario, con un total de 26.000 millones de parametros de los que aproximadamente 4.000 millones estan activos por token (de ahi el sufijo A4B).

La particularidad de esta publicacion es su empaquetado "radiance", orientado a GPUs AMD con ROCm, junto con soporte declarado de decodificacion especulativa (dflash). El modelo esta restringido (gated) en Hugging Face y su licencia es `health-ai-developer-foundations`, lo que condiciona su uso a la aceptacion de terminos especificos para aplicaciones sanitarias.

Es relevante porque combina un modelo medico multimodal de gran tamano con una cuantizacion INT8 y un stack de inferencia adaptado a hardware AMD, un nicho poco cubierto frente al ecosistema dominante de CUDA. El repositorio ocupa 67,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal imagen-texto |
| Parametros totales | 26B |
| Parametros activos | ~4B (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantizacion publicada); el modelo base admite otras |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | no disponible (repo de 67,3 GB; presumiblemente safetensors cuantizados) |

## Arquitectura y entrenamiento

El modelo base `google/medgemma-2-26B-A4B-it` emplea una arquitectura MoE con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamano. Es un modelo multimodal de tipo imagen-texto a texto, disenado para tareas medicas: interpretacion de imagenes clinicas, radiologia, informes y razonamiento sobre contenido sanitario. El sufijo `-it` indica ajuste por instrucciones.

Esta version concreta aplica una cuantizacion INT8 sobre el modelo base y anade un stack denominado "radiance" con soporte para ROCm (AMD), un formato de pesos o runtime asociado (tags `radiance`, `rad`, `amd`, `rocm`) y decodificacion especulativa (`dflash`, `speculative-decoding`). No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO. El tag `arxiv:2602.06036` apunta a un articulo tecnico, pero su contenido no esta disponible en la ficha.

## Capacidades

- Generacion de texto y razonamiento sobre contenido medico.
- Procesamiento multimodal imagen-texto: entrada de imagenes (radiologia, imagenes clinicas) y salida textual.
- Ajuste por instrucciones (`-it`), con soporte de conversaciones multi-turno.
- Decodificacion especulativa (dflash) para acelerar la generacion.
- Cuantizacion INT8 para reducir huella de memoria y facilitar despliegue en GPUs AMD via ROCm.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los tags.
- Modo "thinking" o vision/audio extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en radiologia: el modelo puede recibir una imagen radiologica y generar un borrador de hallazgos descriptivos, aprovechando su naturaleza imagen-texto y su ajuste al dominio medico; el INT8 reduce el coste de despliegue en entornos con GPUs AMD.
- Generacion de informes clinicos preliminares: a partir de imagenes y contexto textual, produce texto estructurado que un profesional revisa antes de firmar, gracias al ajuste por instrucciones del modelo base.
- Investigacion medica y prototipado: evaluacion de modelos multimodales en pipelines de investigacion sobre datasets de imagen clinica, con la ventaja de poder ejecutarse en hardware AMD mediante ROCm.
- Clasificacion y triaje de imagenes medicas: uso como componente de un sistema de apoyo a la decision que prioriza estudios segun hallazgos textuales generados.
- Despliegue en infraestructura AMD on-premise: hospitales o laboratorios con GPUs AMD pueden servir el modelo con el stack radiance sin depender de CUDA.
- Aceleracion de inferencia en produccion: la decodificacion especulativa dflash permite reducir latencia en escenarios de generacion larga (informes extensos) manteniendo la calidad del modelo base.
- Educacion y formacion medica: generacion de explicaciones textuales sobre imagenes de ejemplo para material docente, siempre con supervision profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26B parametros en INT8, el peso ocupa aproximadamente 26 GB; sumando overhead de activaciones y KV cache, se estiman 32-40 GB de VRAM para contexto moderado. El repositorio completo ocupa 67,3 GB, lo que sugiere pesos en mayor precision o multiples ficheros.
- GPUs recomendadas: GPUs AMD con ROCm (el stack radiance esta orientado a AMD), como Instinct MI210/MI250/MI300 para el modelo completo en INT8. En el ecosistema NVIDIA, A100 80GB o H100 80GB serian adecuadas, aunque el stack radiance esta pensado para ROCm.
- Cabe en consumer GPU: no de forma directa en GPUs de 24 GB (RTX 4090) con la cuantizacion INT8 completa; requeriria cuantizaciones adicionales (4-bit) no publicadas en esta ficha.
- Opciones de despliegue: stack radiance con ROCm (segun los tags); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponible. La decodificacion especulativa dflash deberia mejorar el throughput respecto a decodificacion autoregresiva estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FrancyPantz/medgemma-2-26b-a4b-it-radiance-i8 | 26B totales / ~4B activos (MoE) | no disponible | health-ai-developer-foundations | Gated en HF |
| google/medgemma-2-26B-A4B-it (base) | 26B totales / ~4B activos (MoE) | no disponible | health-ai-developer-foundations | Gated en HF |
| Modelos medicos multimodales densos de ~7-8B | ~7-8B | no disponible | variable | variable |

El modelo base de Google es la alternativa directa; esta version anade cuantizacion INT8 y soporte ROCm/radiance. Frente a modelos medicos multimodales densos mas pequenos, la ventaja es la capacidad del MoE con 26B totales y solo ~4B activos, y la desventaja es el mayor requisito de memoria total. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo medico entrenado principalmente en ingles, puede presentar sesgos de poblacion y de dominio clinico.
- Riesgo de alucinacion: relevante en contexto sanitario; las salidas deben ser revisadas por profesionales y no deben usarse como diagnostico autonomo.
- Limitaciones de contexto o idioma: solo ingles segun los tags; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia `health-ai-developer-foundations` con acceso restringido (gated); el uso comercial y sanitario esta sujeto a los terminos de Google para modelos de salud, que deben aceptarse en Hugging Face.
- Caveats de produccion: es una cuantizacion de terceros (FrancyPantz), no oficial de Google; la cuantizacion INT8 puede degradar ligeramente la calidad respecto al modelo base. El stack radiance/ROCm esta orientado a AMD y su madurez frente a CUDA no esta documentada. El modelo tiene 0 descargas y 2 likes en el momento de la ficha, lo que indica escasa validacion comunitaria.
- No se dispone de informacion sobre el articulo `arxiv:2602.06036` referenciado en los tags.

## Enlaces

- Hugging Face: https://huggingface.co/FrancyPantz/medgemma-2-26b-a4b-it-radiance-i8
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Articulo referenciado (tag): arxiv:2602.06036 (contenido no disponible)
