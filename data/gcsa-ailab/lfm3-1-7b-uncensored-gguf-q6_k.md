# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K

## Resumen

LFM3-1.7B-Uncensored-GGUF-Q6_K es una cuantizacion en formato GGUF (tipo Q6_K) del modelo base LiquidAI/LFM3-1.7B, publicada por el usuario GCSA-AiLab. Se trata de una variante "uncensored" (etiquetada como "abliterix"), es decir, con el comportamiento de rechazo del modelo original modificado, y empaquetada especificamente para despliegue en el borde (edge-deployment) mediante runtimes de texto que soporten LFM3.

El modelo base cuenta con 1.728.801.600 parametros (aproximadamente 1,7 mil millones) y esta orientado a generacion de texto conversacional en chino e ingles. El repositorio contiene unicamente el archivo cuantizado `LFM3-Q6_K.gguf` (unos 1.330 GiB de descarga, 1,4 GB de tamano de repo), lo que permite ejecutarlo en hardware de consumo con requisitos de memoria reducidos frente al modelo original en BF16.

Su relevancia radica en que ofrece una alternativa ligera y cuantizada para entornos con recursos limitados, aunque con caveats importantes: la evaluacion de origen corresponde al modelo BF16 original, no a esta exportacion, y la modificacion del comportamiento de rechazo puede debilitar las salvaguardas del modelo. La licencia es la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; runtime con soporte explicito de LFM3) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (GGUF); el repositorio contiene solo esta cuantizacion |
| Idiomas soportados | zh, en |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (`LFM3-Q6_K.gguf`, ~1.330 GiB) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la informacion proporcionada: no se especifica si es transformer, MoE, SSM o hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF/DPO. La model card unicamente indica que el modelo base es LiquidAI/LFM3-1.7B y que esta exportacion esta pensada para runtimes de texto con soporte explicito de LFM3.

La innovacion destacable de esta publicacion es la cuantizacion Q6_K en GGUF, que reduce el peso en disco a aproximadamente 1.330 GiB, y la modificacion del comportamiento de rechazo (etiquetada como "abliterix" y "uncensored"). La model card advierte explicitamente de que los cambios en el comportamiento de rechazo pueden debilitar las salvaguardas, y que la evaluacion de origen cubre el modelo BF16 original, no esta exportacion cuantizada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Idiomas: chino (zh) e ingles (en).
- Despliegue en el borde (edge-deployment) gracias a la cuantizacion Q6_K.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Comportamiento de rechazo modificado ("uncensored"/"abliterix"), lo que cambia la forma en que el modelo responde a solicitudes que el modelo original rechazaria.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Despliegue en dispositivos con recursos limitados: el archivo GGUF Q6_K (~1.330 GiB) permite ejecutar el modelo en equipos de consumo o en el borde con runtimes de texto compatibles con LFM3, sin necesidad de GPU de datacenter.
- Generacion de texto conversacional en chino e ingles: el modelo esta orientado a conversacion y soporta ambos idiomas, por lo que puede usarse en asistentes ligeros para usuarios de esas comunidades linguisticas.
- Prototipado rapido de aplicaciones de chat: al ser un unico archivo GGUF y estar marcado como `endpoints_compatible`, puede integrarse en flujos de prueba con backends que expongan endpoints compatibles.
- Experimentacion con modelos sin filtros de rechazo: para investigadores que necesitan estudiar el comportamiento de modelos con salvaguardas debilitadas en entornos controlados y legales.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de la cuantizacion Q6_K frente al modelo BF16 original en tareas concretas del usuario.
- Integracion en pipelines de inferencia local mediante runtimes con soporte explicito de LFM3, siempre que se verifique que el backend puede ejecutar esta exportacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion de origen cubre el modelo BF16 original y recomienda verificar la exportacion seleccionada en las tareas propias del usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo pesa ~1.330 GiB en disco, por lo que se requiere al menos esa cantidad de memoria mas el overhead del runtime (no cuantificado en la informacion).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; el tamano del archivo es compatible con GPUs de consumo con suficiente memoria, pero la model card no lo garantiza y exige un runtime de texto con soporte explicito de LFM3.
- Opciones de despliegue: runtimes de texto con soporte explicito de LFM3 (la model card menciona oMLX como ejemplo de descarga); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF-Q6_K | 1.728.801.600 | no disponible | no disponible | lfm-open-license-v1.0 | GGUF Q6_K en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1.728.801.600 | no disponible | no disponible | lfm-open-license-v1.0 | modelo base en Hugging Face |
| Alternativas de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo ("uncensored"/"abliterix") puede debilitar las salvaguardas del modelo; la model card recomienda revisar la calidad y seguridad de las salidas para la tarea concreta.
- La evaluacion de origen corresponde al modelo BF16 original, no a esta exportacion cuantizada Q6_K; el rendimiento real de esta cuantizacion no esta verificado en la informacion disponible.
- Solo se soportan los idiomas zh y en; no hay evidencia de soporte para castellano u otros idiomas.
- La longitud de contexto no esta documentada.
- La licencia LFM Open License v1.0 impone condiciones que deben revisarse antes de uso comercial; se deben conservar los avisos de licencia, copyright y atribucion al redistribuir.
- El exito de la descarga no garantiza que el runtime pueda ejecutar el modelo; se requiere un runtime de texto con soporte explicito de LFM3.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K
- Archivo de modelo: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/LFM3-Q6_K.gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/LICENSE
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF/blob/0d4a72bead862f4d8af4b887877e41c0c9e616ef/README.md
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/docs/zh-CN.md
