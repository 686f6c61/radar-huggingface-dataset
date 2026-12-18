# minusgato/Minus-Qwen4-0.8B-GGUF

## Resumen

Minus-Qwen4-0.8B-GGUF es la conversion a formato GGUF del modelo minusgato/Minus-Qwen4-0.8B, un modelo de 808.643.904 parametros (~0,8B) publicado por el usuario minusgato. Segun la model card, se trata de una conversion experimental del modelo Qwen3.5-0.8B a la arquitectura que el autor denomina Qwen4, orientada a servir como "cerebro" local de un agente conversacional llamado Minus, un gato negro antropomorfico que conversa en portugues y utiliza herramientas.

El modelo se distribuye en dos cuantizaciones GGUF (Q8_0 de 876 MB y Q4_K_M de 584 MB), con licencia Apache 2.0 y soporte declarado para portugues e ingles. La model card incluye una advertencia explicita y repetida de que el modelo no esta listo para uso real: inventa hechos, entra en bucles repetitivos y comete errores de codigo con frecuencia, por lo que no debe emplearse en produccion, estudio ni para tomar decisiones.

Su relevancia actual es limitada y de caracter documental: se publica como registro del proceso de entrenamiento de un agente pequeno que corre en local, con una actualizacion de pesos (16/12/2026) basada en la ronda 37 de entrenamiento on-policy y ajuste con NPO sobre feedback humano. No es un modelo recomendable para evaluacion tecnica seria, pero si un ejemplo de pipeline de destilacion y alineacion aplicado a un modelo sub-1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conversion experimental del Qwen3.5-0.8B a la arquitectura denominada Qwen4 por el autor) |
| Parametros totales | 808.643.904 (~0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (876 MB) y Q4_K_M (584 MB) en GGUF |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,4 GB en total) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de indicar que es una conversion experimental del Qwen3.5-0.8B a la arquitectura Qwen4. El modelo base es minusgato/Minus-Qwen4-0.8B, y esta publicacion corresponde a su version cuantizada en GGUF, por lo que la arquitectura del modelo subyacente no se describe en la model card.

En cuanto al entrenamiento, la model card indica que los pesos actualizados el 16/12/2026 parten de la ronda 37 de un entrenamiento on-policy y se ajustaron con NPO (Negative Preference Optimization) durante 500 pasos, utilizando feedback positivo y negativo (👍/👎) de conversaciones reales con el agente Minus. Ademas, se aplico entropia cruzada sobre las respuestas aprobadas para mitigar el olvido catastrofico. El autor senala que, en pruebas manuales, esta fue la mejor version hasta la fecha, aunque el grafico y las notas publicadas corresponden todavia a la ronda 15. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo otras tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Uso de herramientas (tool calling), segun se describe al agente Minus como "usa ferramentas".
- Capacidad de agente conversacional con personalidad definida (gato negro antropomorfico).
- Razonamiento, matematicas y codigo: el modelo tiene algunas capacidades en estas areas, pero el autor advierte que "erra codigo quase sempre" y que inventa hechos.
- Capacidades multilingues limitadas a portugues e ingles.
- No se mencionan capacidades de vision, audio, modo de razonamiento explicito ni decodificacion especulativa.

## Casos de uso

- Prototipado de agentes conversacionales locales en portugues: el modelo puede usarse para experimentar con pipelines de agentes que corren en local en hardware modesto, aunque solo con fines de prototipado y nunca en produccion, dado el aviso explicito del autor.
- Investigacion sobre alineacion con feedback humano: el pipeline documentado (entrenamiento on-policy, NPO con feedback 👍/👎 y entropia cruzada sobre respuestas aprobadas) puede servir como referencia metodologica para otros proyectos de ajuste de modelos pequenos.
- Registro de experimentos de destilacion: el modelo documenta una conversion experimental de Qwen3.5-0.8B a la arquitectura Qwen4, util para quienes sigan la evolucion de dicha arquitectura o quieran reproducir el proceso.
- Pruebas de cuantizacion GGUF: los archivos Q8_0 y Q4_K_M permiten evaluar el comportamiento de llama.cpp con soporte Qwen4, aunque el autor no ha medido la perdida de calidad de la cuantizacion.
- Educacion y divulgacion: como ejemplo practico de como un modelo sub-1B puede integrarse en un agente con personalidad y herramientas, con todas las advertencias correspondientes.
- Demostraciones de inferencia local: puede ejecutarse con `llama-cli -hf minusgato/Minus-Qwen4-0.8B-GGUF:Q8_0` en equipos de consumo, aunque los resultados no son fiables para tareas reales.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona un grafico de radar (radar.png) que compara el modelo con Qwen3.5-0.8B y DeepSeek-V4.1-Flash en conocimiento, matematicas y codigo, y con Qwen4-35B-A3B y DeepSeek-V4.1-Flash en agentes y SWE, pero los valores concretos no se incluyen en el texto disponible. Se indica ademas que las mediciones se realizaron sobre el modelo en bf16, no sobre los archivos GGUF publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB para Q4_K_M y 0,9 GB para Q8_0, a los que se suma la memoria del contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp reciente con soporte a Qwen4 (el autor indica explicitamente que es necesario). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minus-Qwen4-0.8B-GGUF | ~0,8B | no disponible | No fiable segun el autor (inventa hechos, bucles, errores de codigo) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-0.8B | ~0,8B | no disponible | Modelo base de referencia; el autor lo usa como comparacion en el radar | Apache 2.0 | Hugging Face |
| DeepSeek-V4.1-Flash | no disponible | no disponible | Usado como comparacion en el radar del autor | no disponible | no disponible |
| Qwen4-35B-A3B | 35B (A3B, presumiblemente MoE) | no disponible | Usado como comparacion en el radar del autor | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos numericos para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El autor advierte explicitamente: "Nao use este modelo". No esta listo para produccion, estudio, decisiones ni consejos.
- Alucinacion: inventa hechos de forma frecuente.
- Bucles repetitivos: tiende a entrar en lazos repetitivos durante la generacion.
- Codigo: comete errores "quase sempre" segun el autor.
- Contexto e idiomas: solo portugues e ingles; la longitud de contexto no esta documentada.
- Licencia: Apache 2.0, igual que Qwen3.5-0.8B, con pesos modificados; no se indican restricciones adicionales para uso comercial, pero el aviso del autor desaconseja cualquier uso real.
- Calidad de cuantizacion: no se ha medido la perdida de calidad introducida por Q8_0 ni Q4_K_M.
- Requiere una version reciente de llama.cpp con soporte a Qwen4; versiones antiguas pueden no cargar los archivos.
- Las notas y el grafico de rendimiento publicados corresponden a la ronda 15, mientras que los pesos son de la ronda 37, por lo que la documentacion de rendimiento esta desactualizada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/minusgato/Minus-Qwen4-0.8B-GGUF
- Modelo base: https://huggingface.co/minusgato/Minus-Qwen4-0.8B
- Modelo original Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
