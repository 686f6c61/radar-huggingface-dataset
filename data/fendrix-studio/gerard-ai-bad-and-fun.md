# Fendrix-Studio/Gerard-AI-bad-and-fun

## Resumen

Gerard-AI-bad-and-fun (tambien comercializado en la model card como Fridge AI Version 1.0.6, Very Bad Edition) es un modelo conversacional de caracter parodico y humoristico publicado por Fendrix Studio, un colectivo no lucrativo formado por personas menores de 17 anos y con base en Francia. El modelo se presenta explicitamente como "una IA broma, hecha solo para divertirse" y su objetivo declarado es ser "lo mas inutil posible", por lo que no debe emplearse en tareas productivas.

Los metadatos del Hub indican un total de 1.543.714.304 parametros (aproximadamente 1,5B), lo que lo situa en la categoria de modelos pequenos, y el repositorio ocupa 3,9 GB con pesos en formato GGUF, lo que sugiere una cuantizacion de tipo Q4 segun la propia model card. No se especifica la arquitectura base, el origen del entrenamiento ni la longitud de contexto soportada.

Su relevancia es limitada desde el punto de vista tecnico: se trata de un artefacto de entretenimiento y parodia, no de un modelo competitivo. Resulta util unicamente como ejemplo de model card creativa, como prueba de despliegue de GGUF en entornos de consumo (LM Studio) o como objeto de estudio de cultura de IA open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4 (segun la model card); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 3,9 GB |
| Fecha de creacion | 2026-12-06 |
| Ultima actualizacion | 2026-12-20 |
| Descargas | 239 |
| Likes | 2 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible. Los metadatos indican un total de 1.543.714.304 parametros, lo que sugiere un transformer denso de aproximadamente 1,5B, pero no se confirma el tipo de arquitectura, la familia de la que deriva ni si se trata de un fine-tuning de un modelo existente o de un entrenamiento desde cero.

Tampoco se detallan los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card se limita a describir el modelo como un chatbot "1.5B (Q4)" construido para dar respuestas incorrectas, sin aportar detalles tecnicos verificables.

## Capacidades

- Generacion de texto conversacional en tono humoristico y parodico.
- Respuestas deliberadamente incorrectas o absurdas, segun la intencion declarada del autor ("as useless as possible").
- Formato GGUF compatible con motores de inferencia locales como LM Studio.
- Etiqueta `endpoints_compatible` en el Hub, lo que indica compatibilidad con la infraestructura de endpoints de Hugging Face.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes, modo thinking ni soporte multilingue especifico.
- La model card incluye un benchmark ficticio donde el modelo obtiene un 12% en sumas basicas, un 3% en escribir codigo que compile y responde "Lyon" a la categoria de geografia, lo que refuerza su caracter de broma.

## Casos de uso

- Pruebas de despliegue de GGUF en local: sirve para verificar que un pipeline con LM Studio, llama.cpp u Ollama carga y ejecuta correctamente un modelo de ~1,5B en cuantizacion Q4, sin esperar calidad en las respuestas.
- Demostraciones de model cards creativas: util como ejemplo de documentacion humoristica y de como se estructura una ficha de modelo con tablas de benchmarks ficticios.
- Educacion sobre riesgos de alucinacion: el modelo produce respuestas erroneas de forma deliberada, lo que lo convierte en un caso practico para ilustrar por que no se debe confiar en la salida de un LLM sin verificacion.
- Bot de entretenimiento en comunidades: puede integrarse en un chat de Discord o Telegram como bot de bromas, siempre que los usuarios conozcan su naturaleza parodica.
- Pruebas de estres de interfaces conversacionales: al no mantener el tema ni responder con coherencia, permite evaluar como se comporta una UI o un sistema de moderacion ante salidas impredecibles.
- Objeto de estudio de cultura open source: analisis de como proyectos amateur y no lucrativos publican modelos en el Hub, con etiquetas como `humor`, `parody` y `Fridge-AI-Fun-Edition`.
- Evaluacion de filtros de seguridad: util para comprobar que un sistema de moderacion detecta y bloquea respuestas absurdas o fuera de tema en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks reales en la informacion disponible. La model card incluye una tabla titulada "Totally Real Performance Benchmarks" que el propio autor califica como "scientifically unreliable", con resultados ficticios:

| Benchmark | Fridge AI | Ornithorhynchus anatinus | A pencil case |
|---|---|---|---|
| Math (basic addition) | 12% | 14% | 0% |
| Geography | Lyon | 42 | N/A |
| Writing code that compiles | 3% | 1% | 0% |
| Confidence | 100% | 0% | 100% |
| Staying on topic | Wait, what was the topic? | No | Yes |
| Being a good friend | Surprisingly high | Low | High |

Estos datos no deben interpretarse como metricas reales de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~1,5B en cuantizacion Q4, el peso de los pesos ronda los 0,9-1,1 GB; con overhead de contexto y KV cache, la VRAM necesaria se situa aproximadamente entre 1,5 y 3 GB, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en la practica; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, y en equipos Apple Silicon con memoria unificada.
- Opciones de despliegue: LM Studio (mencionado explicitamente en la model card), llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles; al ser un modelo de ~1,5B en Q4, en una GPU consumer moderna se espera una generacion de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa, ya que no se conocen la arquitectura base, el contexto ni la licencia del modelo. A modo orientativo, se compara con modelos pequenos de proposito general de tamano similar:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gerard-AI-bad-and-fun (Fridge AI) | ~1,5B | no disponible | Parodia y humor | no disponible | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion del modelo) | Proposito general | Apache 2.0 | Amplia |
| Llama 3.2 1B Instruct | 1,2B | 128K (segun documentacion del modelo) | Proposito general | Llama 3.2 Community License | Amplia |
| SmolLM2-1.7B-Instruct | 1,7B | 8K (segun documentacion del modelo) | Proposito general | Apache 2.0 | Amplia |

La comparativa es meramente estructural: Gerard-AI-bad-and-fun no compite en calidad de respuesta con estos modelos, sino que se posiciona como artefacto de entretenimiento.

## Limitaciones y advertencias

- El propio autor advierte de que es una "joke AI" y pide explicitamente no usarla para trabajo serio, deberes, medicina ni decisiones cotidianas.
- Riesgo de alucinacion muy alto y deliberado: las respuestas incorrectas son parte del diseno.
- No se ha publicado informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- La licencia no esta disponible, lo que impide determinar si se permite uso comercial o redistribucion.
- No se documentan idiomas soportados ni longitud de contexto, por lo que no se puede garantizar su comportamiento en conversaciones largas o en castellano.
- El proyecto lo desarrolla un equipo de personas menores de 17 anos en una organizacion no lucrativa, sin hoja de ruta tecnica publicada; no hay garantias de mantenimiento ni soporte.
- El modelo se actualiza con frecuencia (ultima version 1.0.6, diciembre de 2026) y las etiquetas incluyen `Fridge-AI-Fun-Edition`, lo que sugiere cambios de comportamiento entre versiones.
- No debe desplegarse en produccion ni en entornos donde las respuestas del modelo puedan afectar a usuarios reales sin supervision.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Gerard-AI-bad-and-fun
- Modelo hermano Stera AI: https://huggingface.co/Fendrix-Studio/Stera-AI
- Aplicacion Stera AI (proximamente): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
