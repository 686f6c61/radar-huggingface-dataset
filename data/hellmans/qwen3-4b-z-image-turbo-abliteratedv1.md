# hellmans/Qwen3-4b-Z-Image-Turbo-AbliteratedV1

## Resumen

Qwen3-4b-Z-Image-Turbo-AbliteratedV1 es una variante "abliterada" del codificador de texto (text encoder) del modelo de generacion de imagenes Tongyi-MAI/Z-Image-Turbo, publicado por el usuario hellmans en Hugging Face. Se trata de un modelo derivado de la familia Qwen3 con 4.022.468.096 parametros (aproximadamente 4B), al que se ha aplicado la tecnica de abliteration mediante el metodo heretic de p-e-w con 1000 ensayos, con el objetivo de eliminar los rechazos (refusals) tanto en la generacion de imagenes como en conversaciones generales.

El modelo se distribuye en formatos safetensors y GGUF, con cuantizaciones que van desde F16 (8,05 GB) hasta Q2_K (1,67 GB), lo que facilita su despliegue en hardware de consumo. La model card reporta una divergencia KL de 0,0004 y una tasa de rechazo de 4/100 en las pruebas del autor, lo que sugiere que la modificacion preserva en gran medida el comportamiento original del modelo base mientras reduce los filtros de seguridad.

Su relevancia radica en el uso como codificador de texto "drop-in" para pipelines de generacion de imagenes con Z-Image-Turbo, aunque su naturaleza abliterada plantea implicaciones importantes de seguridad y responsabilidad que deben considerarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, derivado de Z-Image-Turbo) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Tongyi-MAI/Z-Image-Turbo, un modelo de generacion de imagenes cuyo codificador de texto esta basado en Qwen3 con aproximadamente 4B de parametros. Sobre esa base, el autor aplico un proceso de abliteration basado en el metodo heretic de p-e-w, ejecutado con 1000 ensayos y dirigido especificamente a suprimir tanto los rechazos en generacion de imagenes como los rechazos generales del modelo. La model card reporta una divergencia KL de 0,0004 respecto al modelo original, lo que indica una desviacion minima en la distribucion de salida, y una tasa de rechazo de 4/100 en las pruebas realizadas por el autor.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal. La informacion disponible se limita al proceso de abliteration y a las metricas reportadas por el autor.

## Capacidades

- Generacion de texto en formato conversacional (tag `conversational` en el Hub).
- Actua como codificador de texto para pipelines de generacion de imagenes con Z-Image-Turbo.
- Reduccion de rechazos en prompts de generacion de imagenes y en conversaciones generales, segun las pruebas del autor (tasa de rechazo de 4/100).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de cuantizacion GGUF para inferencia en CPU y GPU de consumo.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Codificador de texto para Z-Image-Turbo: el modelo se puede usar como reemplazo directo (drop-in) del text encoder original en pipelines de generacion de imagenes, aprovechando su compatibilidad con la arquitectura base y las cuantizaciones GGUF disponibles.
- Generacion de imagenes sin filtros de rechazo: en entornos de investigacion o creativos donde se necesita explorar prompts que el modelo original rechazaria, el modelo abliterado reduce la tasa de rechazo a 4/100 segun el autor.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M (2,50 GB) o Q3_K_M (2,08 GB), el modelo cabe en GPUs de consumo y permite ejecutar pipelines de generacion de imagenes en equipos locales.
- Experimentacion con tecnicas de abliteration: sirve como caso de estudio para investigadores que evalúan el impacto de la abliteration en modelos de 4B y su efecto sobre la divergencia KL y las tasas de rechazo.
- Integracion via endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo en infraestructuras de inferencia que aceptan modelos conversacionales con API compatible.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de ocho formatos GGUF (de F16 a Q2_K) permite medir el compromiso entre calidad de generacion y tamano de modelo en pipelines de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta dos metricas del proceso de abliteration:

| Metrica | Valor |
|---|---|
| Divergencia KL respecto al modelo original | 0,0004 |
| Tasa de rechazo en pruebas del autor | 4/100 |

No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks de generacion de imagenes (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: F16 ~8,05 GB; Q8_0 ~4,28 GB; Q6_K ~3,31 GB; Q5_K_M ~2,89 GB; Q4_K_M ~2,50 GB; Q4_K_S ~2,38 GB; Q3_K_M ~2,08 GB; Q2_K ~1,67 GB (tamanos de archivo reportados en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, con cuantizaciones Q5_K_M o inferiores (2,89 GB o menos), compatibles con GPUs de consumo de gama media y alta.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para los formatos GGUF; safetensors para frameworks de inferencia estandar. El tag `endpoints_compatible` sugiere compatibilidad con servicios de endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4b-Z-Image-Turbo-AbliteratedV1 | ~4B | no disponible | apache-2.0 | Hugging Face (safetensors, GGUF) |
| Tongyi-MAI/Z-Image-Turbo (base) | ~4B (text encoder) | no disponible | no disponible | Hugging Face |
| Qwen3-4b-Z-Image-Engineer-V2.5 | ~4B | no disponible | no disponible | Hugging Face (BennyDaBall) |
| qwen3-4b-Z-Image-Engineer | ~4B | no disponible | no disponible | Hugging Face (BennyDaBall) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina filtros de seguridad, lo que incrementa el riesgo de generar contenido inapropiado o ilegal; el autor declara explicitamente que no se responsabiliza de los resultados.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados; la abliteration puede amplificar sesgos presentes en el modelo base.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el uso de un modelo abliterado puede incumplir politicas de plataformas o normativas locales.
- Caveat para produccion: la tasa de rechazo de 4/100 implica que el modelo aun rechaza algunos prompts; no es un modelo completamente sin filtros.
- El modelo es un codificador de texto para generacion de imagenes, no un modelo de proposito general; su uso fuera de ese contexto no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hellmans/Qwen3-4b-Z-Image-Turbo-AbliteratedV1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Variante relacionada: https://huggingface.co/BennyDaBall/Qwen3-4b-Z-Image-Engineer-V2.5
- Variante relacionada: https://huggingface.co/BennyDaBall/qwen3-4b-Z-Image-Engineer
- Perfil del autor en X: https://x.com/BennyDaBall_OG
- Ko-fi del autor: https://ko-fi.com/bennydaball
