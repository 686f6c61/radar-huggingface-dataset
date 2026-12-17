# Henil1/Indraa-Med-2B-GGUF

## Resumen

Indraa-Med-2B-GGUF es la distribucion en formato GGUF del modelo medico Indraa-Med-2B, desarrollado por el usuario Henil1. Se trata de una adaptacion (LoRA) de un modelo base de la familia Qwen 3.5, especializada en dominio medico y orientada a un publico bilingue hindi-ingles. El repositorio contiene unicamente los pesos cuantizados para su uso con llama.cpp, Ollama y LM Studio, no el modelo en precision completa.

El modelo cuenta con aproximadamente 1.942 millones de parametros (2B) y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial y modificacion. Su relevancia radica en ser una opcion ligera y desplegable en hardware de consumo para tareas de informacion medica en hindi e ingles, un nicho poco cubierto por los modelos generalistas.

Es importante senalar que el autor indica explicitamente que estos ficheros GGUF no han sido evaluados con benchmarks y que las puntuaciones publicadas en la model card del modelo principal corresponden al adaptador LoRA en float16, no a las versiones cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags del Hub) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | Hindi (hi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia Qwen 3.5 (tag `qwen3_5`), lo que implica una arquitectura transformer densa. El modelo base es `Henil1/Indraa-Med-2B`, y este repositorio contiene exclusivamente las conversiones cuantizadas a GGUF en dos variantes: Q4_K_M y Q8_0.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo principal se construyo mediante un adaptador LoRA, pero no detalla el proceso de entrenamiento ni los datos utilizados. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en hindi e ingles, orientada al dominio medico.
- Conversacion multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ejecucion mediante llama.cpp, Ollama y LM Studio gracias al formato GGUF.
- Capacidad de razonamiento medico general y respuesta a preguntas de salud, segun la especializacion declarada.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Asistente de informacion medica en hindi: el modelo puede responder consultas sobre sintomas, prevencion y salud general en hindi, aprovechando su especializacion y su tamano reducido para despliegue en entornos con recursos limitados.
- Educacion sanitaria bilingue: generacion de material divulgativo en hindi e ingles para pacientes o estudiantes, con la ventaja de cubrir un idioma poco representado en modelos medicos open source.
- Chatbot de triaje informativo: integracion en aplicaciones de orientacion sanitaria no diagnostica, ejecutandose localmente con Ollama o llama.cpp sin depender de APIs externas.
- Prototipado rapido en investigacion: uso en experimentos academicos sobre NLP medico en hindi, gracias a la licencia Apache 2.0 y al formato GGUF ligero.
- Despliegue en hardware de consumo: ejecucion en portatiles o equipos sin GPU dedicada mediante cuantizacion Q4_K_M, para demos y pruebas de concepto.
- Traduccion y adaptacion de contenido medico: apoyo en la conversion de textos sanitarios entre hindi e ingles en flujos de trabajo editoriales o de documentacion clinica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los ficheros GGUF no han sido evaluados y que las puntuaciones de la model card principal corresponden al adaptador LoRA en float16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q4_K_M y 2,5-3 GB con Q8_0, segun el tamano del repo (4,1 GB para ambas variantes).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; incluso en equipos integrados con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Indraa-Med-2B-GGUF | ~1,94B | No disponible | Apache 2.0 | GGUF | Especializado en medico, hindi/ingles |
| Qwen 3.5 base (familia) | Variable | No disponible | Apache 2.0 | Safetensors/GGUF | Modelo generalista del que deriva |
| Modelos medicos open source de ~2B | No disponible | No disponible | Variable | Variable | No se dispone de comparativa concreta en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El autor declara explicitamente que no es un dispositivo medico y que su uso es solo para investigacion y educacion.
- Los ficheros GGUF no han sido evaluados con benchmarks; el rendimiento real de las versiones cuantizadas es desconocido.
- Riesgo de alucinacion en contenido medico, especialmente en un modelo de 2B parametros y en un dominio sensible.
- Cobertura linguistica limitada a hindi e ingles; no se garantiza calidad en otros idiomas.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con conversaciones largas.
- Aunque la licencia Apache 2.0 permite uso comercial, el aviso del autor restringe el uso a investigacion y educacion, lo que debe considerarse antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Henil1/Indraa-Med-2B-GGUF
- Modelo base: https://huggingface.co/Henil1/Indraa-Med-2B
