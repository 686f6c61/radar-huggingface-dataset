# mfloresz/lfm2.5-350M-en-es

## Resumen

`mfloresz/lfm2.5-350M-en-es` es un modelo de lenguaje conversacional de 350 millones de parametros, publicado en el Hub de Hugging Face el 2 de enero de 2027 y distribuido exclusivamente en formato GGUF para su uso con llama.cpp. El nombre sugiere una adaptacion o ajuste del modelo LFM2.5 de 350M orientada a los idiomas ingles y espanol, aunque la model card no documenta ni el proceso de entrenamiento ni la naturaleza exacta de esa adaptacion. El autor lo presenta como una conversion a GGUF realizada con Unsloth.

Su relevancia practica radica en el despliegue en entornos con recursos muy limitados: con 354.483.968 parametros de pesos y un unico archivo cuantizado Q4_K_M, el modelo cabe en CPU y en GPU de gama baja, lo que lo hace candidato para prototipado rapido y experimentacion local. La informacion publicada es minima: no hay pipeline declarado, licencia, lista de idiomas, contexto ni datos de benchmarks.

Se trata, por tanto, de un checkpoint de tipo conversacional de tamano reducido, sin documentacion tecnica publicada mas alla del archivo GGUF y el comando de ejemplo de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 354.483.968 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `LFM2.5-350M.Q4_K_M.gguf`) |
| Idiomas soportados | no disponibles (el nombre sugiere ingles y espanol) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

Datos adicionales del Hub: tamano del repositorio 0,9 GB, pipeline no disponible, descargas 0, likes 0. Tags declarados: `gguf`, `lfm2`, `llama.cpp`, `llama-cpp`, `unsloth`, `endpoints_compatible`, `region:us`, `conversational`.

## Arquitectura y entrenamiento

No disponible. La model card no describe la arquitectura del modelo base ni el proceso de entrenamiento, fine-tuning, RLHF o DPO. La unica informacion tecnica explicita es que la conversion a GGUF se realizo con Unsloth, y que el uso previsto es la inferencia con llama.cpp mediante `llama-cli` (y `llama-mtmd-cli` segun la plantilla generica de la card, sin confirmacion de que este checkpoint concreto sea multimodal).

## Capacidades

- Generacion de texto en formato conversacional (etiqueta `conversational` en el Hub).
- Uso previsto con plantilla de chat compatible con Jinja: el comando de ejemplo emplea el parametro `--jinja`.
- Ejecucion en llama.cpp y derivados compatibles con GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite su despliegue en servicios tipo feature extraction o inferencia alojada de Hugging Face.
- Soporte multilingue: no disponible. El sufijo `-en-es` sugiere ingles y espanol, pero no hay evidencia publicada.
- Tool calling, agentes, razonamiento multi-paso, vision, audio o modo de razonamiento: no disponible.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Prototipado de chatbots en local: con 354M de parametros y cuantizacion Q4_K_M, el modelo puede levantarse en un portatil mediante `llama-cli --jinja` y usarse para validar la integracion de una plantilla de chat antes de migrar a un modelo mayor.
- Despliegue en CPU para pruebas de regresion: el archivo unico GGUF cabe en memoria de CPU y permite ejecutar baterias de prompts automaticas en CI sin GPU.
- Generacion de texto en dispositivos con poca RAM: su tamano reducido lo hace viable en entornos embebidos o contenedores pequenos donde no caben modelos de 7B.
- Base para fine-tuning experimental: al estar disponible en GGUF y proceder de un flujo con Unsloth, puede servir como punto de partida para tecnicas de cuantizacion LoRA o QLoRA sobre modelos pequenos.
- Clasificacion y etiquetado de texto ligero: con prompts cortos y salidas estructuradas se puede usar en tareas de moderacion o categorizacion por lotes, siempre que la licencia lo permita (actualmente no disponible).
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la perdida de calidad de Q4_K_M frente a precisiones mayores si se convirtieran otros ficheros, aunque solo se publica Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,9 GB y el archivo principal es Q4_K_M, por lo que el modelo cuantizado deberia ocupar aproximadamente menos de 1 GB en memoria, mas overhead de contexto y runtime segun llama.cpp.
- GPU recomendadas: no disponibles. Dado el tamano, cualquier GPU consumer con 2-4 GB de VRAM o mas deberia ser suficiente, pero no hay mediciones publicadas.
- Cabe en GPU consumer: si, en principio cualquier GPU con al menos ~1-2 GB libres, sin datos de verficacion oficial.
- Opciones de despliegue: llama.cpp (`llama-cli -hf mfloresz/lfm2.5-350M-en-es --jinja`), `llama-mtmd-cli` segun la card, y cualquier runtime compatible con GGUF (no se confirma Ollama, vLLM ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial esta permitido. Es una advertencia critica antes de cualquier despliegue en produccion.
- Documentacion practicamente inexistente: sin contexto, idiomas, arquitectura ni datos de entrenamiento no se puede evaluar su calidad.
- Tamano de 354M parametros: capacidad limitada para tareas complejas de razonamiento, matemáticas o generacion de codigo extenso; el riesgo de alucinacion es alto en preguntas factuales.
- No se confirma la plantilla de chat: el uso de `--jinja` en el ejemplo depende de que el GGUF incluya una plantilla compatible.
- No hay evidencia de soporte real bilingue ingles-espanol pese al sufijo `-en-es` del nombre.
- No se ha verificado la naturaleza multimodal del checkpoint aunque la card incluya el ejemplo `llama-mtmd-cli`.
- Sin datos de sesgos, unidades de control ni resultados de evaluacion publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/mfloresz/lfm2.5-350M-en-es
- Unsloth: https://github.com/unslothai/unsloth
