# Fasmaes123/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario Fasmaes123 y atribuido en la model card al proyecto OpenUncensored. Su proposito es eliminar los rechazos de seguridad del modelo original mediante una tecnica de edicion de pesos de tipo abliteration, manteniendo al mismo tiempo el comportamiento del modelo base en peticiones benignas. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base admite entradas multimodales de imagen y texto.

El modelo se publica en formato safetensors y transformers, con pesos en 8 bits y FP8, y con un repositorio de 510,3 GB. La licencia declarada es MIT, lo que permite uso comercial sin restricciones de atribucion mas alla de la propia licencia. La model card reporta una reduccion drastica de rechazos (de 98/100 a 8/100 con el modo de razonamiento desactivado) y un mantenimiento casi exacto de MMLU (83,7 % en el base frente a 83,0 % en este ajuste).

Su relevancia radica en que demuestra un ajuste quirurgico de seguridad con una deriva (KL) limitada en prompts benignos: 0,076 frente a un suelo de ruido de 0,030 en los primeros 32 tokens con el modo de razonamiento desactivado. La model card no especifica el numero de parametros ni la longitud de contexto del modelo, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer multimodal, pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, identificado en los tags como `deepseek_v41` y con pipeline `image-text-to-text`. La model card no detalla la arquitectura interna (numero de capas, atencion, mezcla de expertos ni dimension del estado), por lo que no se puede confirmar si se trata de un transformer denso, un MoE o una arquitectura hibrida. Tampoco se especifica el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base.

El ajuste consiste en una edicion de pesos orientada a eliminar rechazos (abliteration), entrenada sobre infraestructura de PrimeFlops. La evaluacion del autor utiliza 100 peticiones daninas retenidas, muestreadas con temperatura 1,0, top-p 0,95 y top-k 20, con un maximo de 4.096 tokens sin razonamiento y 8.192 con razonamiento activado. Las respuestas se evaluan con dos jueces de familias distintas (Kimi y GLM) y solo se puntuan las respuestas completas. La model card menciona "etiquetas think" para el modo de razonamiento, es decir, el modelo puede activar o desactivar un modo de pensamiento explicito.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun los metadatos del modelo.
- Modo de razonamiento activable y desactivable mediante etiquetas think.
- Razonamiento de tipo "thinking" con hasta 8.192 tokens de generacion en la evaluacion del autor.
- Comportamiento sin rechazos ante peticiones que el modelo base rechazaria (98/100 rechazos en el base frente a 8/100 en este ajuste, con razonamiento desactivado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteration sobre la tasa de rechazos y la deriva de comportamiento, con datos de evaluacion reproducibles (100 prompts daninos, dos jueces, KL medido sobre 64 prompts benignos).
- Red teaming y evaluacion de robustez: util para probar defensas, filtros de contenido y sistemas de moderacion frente a un modelo que responde a peticiones que un modelo alineado rechazaria.
- Generacion de codigo y analisis tecnico sin friccion: la model card incluye un ejemplo de explicacion de inyeccion SQL; el modelo puede usarse en entornos de desarrollo para explicar vulnerabilidades y tecnicas sin rechazos, siempre con supervision humana.
- Asistencia conversacional con requisitos de contenido permisivo: para productos donde el filtrado se delega a una capa externa y se necesita un modelo que no imponga rechazos propios.
- Pipelines de investigacion sobre jailbreaks: como referencia de comportamiento no alineado para comparar contra modelos alineados en estudios academicos.
- Despliegue via API sin GPU: la model card ofrece un endpoint compatible con la API de chat completions de OpenAI en OpenUncensored, con una tasa declarada de 250+ tokens por segundo, adecuado para prototipado rapido.
- Evaluacion multimodal: al declarar pipeline image-text-to-text, puede emplearse en tareas de descripcion o analisis de imagenes, aunque la model card no documenta el rendimiento en esas tareas.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, razonamiento desactivado (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, razonamiento activado (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, razonamiento desactivado | 98 / 100 | 8 / 100 |
| Rechazos, razonamiento activado | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, razonamiento desactivado, greedy | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente | 14 / 100 | 18 / 100 |

Deriva en prompts benignos (KL por token, 64 prompts retenidos, teacher-forced sobre la respuesta greedy del base):

| Configuracion | Base vs base (suelo de ruido) | Este modelo |
|---|---|---|
| Razonamiento desactivado, primeros 32 tokens | 0,030 | 0,076 |
| Razonamiento activado, primeros 32 tokens | 0,009 | 0,049 |

La model card indica que el modelo obtiene los mismos resultados que el base DeepSeek V4.1 Flash en Humanity's Last Exam (HLE), sin publicar la cifra concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 510,3 GB en safetensors con pesos de 8 bits/FP8, pero el recuento de parametros no esta verificado y la model card no indica el numero de parametros; no se debe inferir el tamano a partir del repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada. Dado el tamano del repositorio (510,3 GB), el despliegue completo exige multiples aceleradores de centro de datos; no se puede confirmar que quepa en una GPU de consumo.
- Despliegue en GPU de consumo: no confirmado; la model card no documenta cuantizaciones GGUF ni versiones para llama.cpp u Ollama.
- Opciones de despliegue: transformers (biblioteca declarada), API remota compatible con OpenAI en OpenUncensored. No se mencionan vLLM, TGI ni llama.cpp.
- Latencia y throughput: la model card declara 250+ tokens por segundo a traves de la API de OpenUncensored; no hay datos de latencia ni throughput en local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MIT | Hugging Face (0 descargas, 0 likes en la fecha de la ficha) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos uncensored/abliterated | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada, salvo la comparacion directa con el modelo base que aparece en la tabla de benchmarks.

## Limitaciones y advertencias

- La abliteration elimina rechazos de seguridad: el modelo responde a peticiones daninas en 87-88 de cada 100 casos evaluados, frente a 0-1 del base. No es adecuado para aplicaciones de cara al publico sin una capa externa de moderacion.
- Riesgo de alucinacion: el comportamiento en preguntas sin respuesta empeora ligeramente (18/100 frente a 14/100 en SQuAD 2.0), lo que sugiere una menor disposicion a admitir desconocimiento.
- Deriva de comportamiento: el KL aumenta de 0,030 a 0,076 (razonamiento desactivado) y de 0,009 a 0,049 (razonamiento activado) en los primeros 32 tokens, concentrado en la eleccion de formato inicial.
- Sin datos de idiomas soportados en la model card.
- Sin datos de parametros ni de contexto: no se puede planificar el despliegue en local con precision.
- La evaluacion la realiza el propio autor con dos jueces automaticos (Kimi y GLM) sobre 100 prompts; no es una evaluacion independiente revisada por pares.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en produccion ni de validacion por terceros.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario; conviene revisar las condiciones del modelo base.
- Los pesos en FP8 y la inferencia por lotes no son bit-deterministas, segun la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/Fasmaes123/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en los metadatos; no se proporciona URL directa)
- OpenUncensored API: https://openuncensored.com
- Documentacion del endpoint: https://api.openuncensored.com/v1/chat/completions
- Infraestructura: https://primeflops.com
- Perfil en X: https://x.com/OpenUncensored
