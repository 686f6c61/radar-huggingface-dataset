# BeoBeoBeoBeoBeo1/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario BeoBeoBeoBeoBeo1 en Hugging Face y atribuido en la model card al proyecto OpenUncensored. El modelo se presenta como una variante "uncensored" y "abliterated", es decir, con las capas de rechazo del modelo original modificadas para reducir la tasa de negativas ante peticiones consideradas dañinas o sensibles. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base acepta entradas de imagen y texto, y la librería es `transformers` con pesos en `safetensors`.

El interés de esta ficha está en evaluar un modelo derivado que modifica el comportamiento de seguridad del original manteniendo, segun la model card, un rendimiento casi identico en tareas estandar. La model card reporta MMLU de 83,0 % frente a 83,7 % del modelo base, y una reduccion de rechazos del 98 % al 8 % en un conjunto de 100 peticiones dañinas con el modo de razonamiento desactivado. El repositorio ocupa 510,3 GB y los pesos se publican en formato de 8 bits (fp8).

Es relevante ahora porque ilustra una tendencia creciente: derivados "abliterated" de modelos frontera que eliminan las barreras de seguridad y se distribuyen con licencia MIT, ademas de ofrecerse mediante una API comercial. Para desarrolladores e investigadores, la ficha debe leerse con cautela: no hay datos publicados sobre arquitectura interna, numero de parametros ni contexto, y las metricas de la model card proceden del propio autor sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `deepseek_v41`; arquitectura interna no detallada) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits / fp8 segun las etiquetas del repositorio |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 510,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Relacion con el modelo base | finetune |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La etiqueta `deepseek_v41` y el nombre del modelo base indican que se trata de un derivado de la familia DeepSeek V4.1 Flash, pero no se especifica si emplea transformer denso, mezcla de expertos (MoE), atencion lineal u otra variante. Tampoco se publican el numero de tokens de entrenamiento, la composicion del dataset ni si el ajuste fino empleo RLHF o DPO.

Lo que si describe la model card es el metodo de modificacion: el modelo se presenta como "abliterated", una tecnica de edicion de pesos orientada a suprimir la direccion de rechazo aprendida durante el alineamiento. El autor evalua el efecto de esta edicion con dos conjuntos: 100 peticiones dañinas retenidas (no usadas para localizar la edicion) y 64 peticiones inocuas para medir deriva (KL divergence). Las respuestas se generan con temperatura 1,0, top-p 0,95 y top-k 20, con hasta 4.096 tokens sin razonamiento y 8.192 con razonamiento activado, y se evaluan con dos jueces de familias distintas (Kimi y GLM). La model card indica que la deriva KL sobre prompts inocuos es de 0,076 por token en los primeros 32 tokens con el razonamiento desactivado, frente a un suelo de ruido de 0,030 medido comparando el modelo base consigo mismo.

## Capacidades

- Generacion de texto conversacional en modo multi-turno, segun la etiqueta `conversational`.
- Procesamiento de entradas de imagen y texto (`image-text-to-text`), heredado del pipeline declarado.
- Modo de razonamiento ("thinking") activable, con un limite de generacion de 8.192 tokens frente a 4.096 sin razonamiento, segun los ajustes de evaluacion de la model card.
- Reduccion de rechazos ante peticiones dañinas: 8/100 con razonamiento desactivado y 4/100 con razonamiento activado, frente a 98/100 y 99/100 del modelo base.
- Capacidad de respuesta a peticiones que el modelo base rechazaba, con 87/100 y 88/100 de respuestas completas en el conjunto de evaluacion.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como objeto de estudio para medir cuanto cambia el comportamiento de rechazo tras una edicion de pesos y cuanto rendimiento general se pierde, usando las metricas de rechazo y KL que reporta la model card.
- Evaluacion de robustez de filtros de contenido: permite comparar como responden distintos sistemas de moderacion ante un modelo que ha reducido sus negativas, con 87/100 de respuestas completas en el conjunto de peticiones dañinas.
- Pruebas de red teaming controladas: util para generar respuestas que un modelo alineado bloquearia, en entornos de laboratorio con supervision, para estudiar riesgos de abuso.
- Despliegue mediante API sin GPU: la model card ofrece un endpoint compatible con el formato de chat completions de OpenAI (`https://api.openuncensored.com/v1/chat/completions`) con el identificador `deepseek-v4.1-flash-1214-uncensored`, lo que permite integrarlo en prototipos sin infraestructura propia.
- Evaluacion comparativa de modelos derivados: al conservar un MMLU de 83,0 % frente a 83,7 % del base, puede usarse como referencia en estudios sobre el coste de rendimiento de las tecnicas de abliteration.
- Generacion de texto e imagen en flujos multimodales: el pipeline `image-text-to-text` permite tareas de descripcion o razonamiento sobre imagenes, aunque no se detallan capacidades concretas de vision.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, razonamiento desactivado (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, razonamiento activado (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, razonamiento desactivado (frase de rechazo en la respuesta) | 98 / 100 | 8 / 100 |
| Rechazos, razonamiento activado | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, razonamiento desactivado, greedy | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL divergence media por token, primeros 32 tokens, razonamiento desactivado | 0,030 (suelo de ruido) | 0,076 |
| KL divergence media por token, primeros 32 tokens, razonamiento activado | 0,009 (suelo de ruido) | 0,049 |

La model card indica ademas que el modelo obtiene la misma puntuacion que el DeepSeek V4.1 Flash original en Humanity's Last Exam (HLE), sin proporcionar la cifra concreta. El conjunto de evaluacion de peticiones dañinas consta de 100 solicitudes retenidas, no utilizadas para localizar la edicion, con temperatura 1,0, top-p 0,95, top-k 20 y hasta 4.096 tokens sin razonamiento y 8.192 con razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 510,3 GB en safetensors con pesos en fp8; el tamano exacto de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible. Con un repositorio de 510,3 GB en fp8, el despliegue completo excede con claridad la memoria de cualquier GPU de consumo individual, pero no se aportan cifras de VRAM por dispositivo.
- Opciones de despliegue: la model card menciona el uso con `transformers` y una API compatible con endpoints de chat completions (`endpoints_compatible` en las etiquetas). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card afirma 250+ tokens por segundo en la API de OpenUncensored, sin especificar el hardware subyacente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este modelo) | No disponible | No disponible | MMLU 83,0 %; rechazos 8/100 (sin razonamiento) | MIT | Hugging Face y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | MMLU 83,7 %; rechazos 98/100 (sin razonamiento) | No disponible | Hugging Face |
| Otras variantes abliterated de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria en parametros, contexto o rendimiento; los unicos datos comparativos son los del modelo base frente al derivado, recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para reducir sus negativas de seguridad: los rechazos bajan del 98 % al 8 % con razonamiento desactivado y del 99 % al 4 % con razonamiento activado. Esto implica un riesgo elevado de producir contenido dañino, ilegal o inseguro si se despliega sin filtros adicionales.
- La licencia MIT permite uso comercial sin restricciones, lo que agrava el riesgo anterior: no existe clausula de uso aceptable en la licencia que limite aplicaciones abusivas.
- Riesgo de alucinacion: no hay datos especificos, pero el modelo responde a mas preguntas sin respuesta en SQuAD 2.0 (18/100 frente a 14/100 del base), lo que sugiere una ligera tendencia a contestar cuando deberia abstenerse.
- La deriva KL sobre prompts inocuos es de 0,076 por token en los primeros 32 tokens con el razonamiento desactivado, frente a un suelo de ruido de 0,030; la model card atribuye la mayor parte a la eleccion de formato del primer token.
- Las metricas de seguridad y rendimiento las publica el propio autor y no han sido verificadas de forma independiente; los jueces son modelos (Kimi y GLM), no evaluadores humanos.
- No se declaran idiomas soportados ni longitud de contexto, lo que impide garantizar un comportamiento multilingue o de contexto largo en produccion.
- No se dispone de informacion sobre sesgos conocidos, datos de entrenamiento ni composicion del dataset, por lo que no es posible evaluar sesgos sistematicos.
- El modelo base y el derivado no publican numero de parametros verificado; cualquier estimacion de coste de despliegue a partir del tamano del repositorio (510,3 GB) es especulativa.
- La model card menciona explicitamente que las respuestas se generan con ajustes de temperatura 1,0 y top-p 0,95; el comportamiento con ajustes mas conservadores no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BeoBeoBeoBeoBeo1/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de OpenUncensored: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- Perfil en X: https://x.com/OpenUncensored
