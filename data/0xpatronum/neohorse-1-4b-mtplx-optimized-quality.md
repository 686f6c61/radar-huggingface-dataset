# 0xPatronum/NeoHorse-1-4B-MTPLX-Optimized-Quality

## Resumen

NeoHorse-1-4B-MTPLX-Optimized-Quality es un paquete de pesos derivado de TokenRhythm/NeoHorse-1-4B, un modelo de generacion de texto de aproximadamente 4.200 millones de parametros. Lo publica el usuario 0xPatronum y no se trata de un modelo entrenado desde cero, sino de una conversion optimizada para Apple Silicon mediante MTPLX Forge, la herramienta del proyecto MTPLX orientada a decodificacion especulativa con cabezas de prediccion multi-token (MTP) en hardware de Apple.

El modelo base NeoHorse-1-4B se distribuye sin la cabeza MTP de su modelo de origen, lo que impide aprovechar el borrador nativo de tokens. Este paquete vuelve a injertar la cabeza MTP (y la torre de vision) procedente de Qwen/Qwen3.5-4B, de modo que MTPLX puede generar tokens candidatos que el modelo principal verifica despues. La decodificacion es sin perdida: cada token borrador se valida, por lo que la salida es identica a la decodificacion normal.

La relevancia practica esta en el rendimiento medido: alrededor de 112 tokens por segundo en decodificacion sobre Apple Silicon con MTPLX 3.0.0 y un prompt corto. Esta pensado para desarrolladores que quieren ejecutar un modelo conversacional de 4B en Mac con aceleracion por decodificacion especulativa, con pesos en 8 bits afines y un peso en disco de 5,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag qwen3_5) con cabeza de prediccion multi-token (MTP) injertada |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (unico formato publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con unos 4,2 B de parametros. Este repositorio no entrena nada: parte de los pesos de NeoHorse-1-4B, los cuantiza en 8 bits afines con MTPLX Forge siguiendo el estilo de los niveles oficiales Optimized Speed, Balance y Quality, y les reincorpora la cabeza MTP y la torre de vision tomadas de Qwen/Qwen3.5-4B. La cabeza MTP es la que permite a MTPLX proponer varios tokens por paso, que el modelo principal verifica de forma lossless.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card advierte de que, como la cabeza MTP se entreno originalmente para el modelo base y no para NeoHorse, la tasa de aceptacion de los borradores puede ser algo inferior a la de una cabeza emparejada, lo que reduce la ganancia de velocidad respecto al caso ideal.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Decodificacion especulativa nativa mediante cabeza MTP con MTPLX, con salida identica a la decodificacion normal.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible; el modelo base es de la familia Qwen3.5, pero la model card no detalla capacidades.
- Vision: el paquete incluye la torre de vision de Qwen3.5-4B, aunque la model card no documenta el uso de entrada de imagen.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en un equipo Apple Silicon con MTPLX, aprovechando los ~112 tok/s medidos para mantener respuestas fluidas sin depender de la nube.
- Prototipado rapido de aplicaciones de texto en macOS: al ejecutarse con `mtplx serve`, sirve como backend de generacion para pruebas de interfaz y validacion de prompts antes de pasar a produccion.
- Evaluacion de decodificacion especulativa: util para medir la tasa de aceptacion de la cabeza MTP injertada frente a una cabeza emparejada y comparar el rendimiento con los niveles Speed y Balance.
- Generacion de texto por lotes en local: con 5,0 GB en disco y pesos de 8 bits, cabe en equipos con memoria unificada moderada y permite procesar volumenes pequenos de texto sin infraestructura de GPU dedicada.
- Base para experimentos de cuantizacion: sirve como referencia del nivel Quality de MTPLX Forge para comparar calidad frente a cuantizaciones mas agresivas del mismo modelo base.
- Desarrollo de demos y notebooks educativos: el modelo es pequeno y la licencia Apache-2.0 permite incluirlo en materiales docentes y ejemplos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento medido es la velocidad de decodificacion:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de decodificacion | ~112 tok/s | Apple Silicon, MTPLX 3.0.0, prompt corto, con MTP |

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 5,0 GB en disco; la inferencia requiere memoria unificada suficiente para cargar los pesos de 8 bits mas el estado de ejecucion de MTPLX (cifra exacta no disponible).
- Hardware objetivo: Apple Silicon (tag apple-silicon); no esta pensado para GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; el despliegue es en Mac con memoria unificada, no en tarjetas RTX.
- Despliegue: MTPLX 3.0.0 mediante `mtplx serve`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~112 tok/s de decodificacion en las condiciones medidas; no hay datos de latencia de primer token ni de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| NeoHorse-1-4B-MTPLX-Optimized-Quality | ~4,2 B | no disponible | safetensors (mlx, 8-bit) | Apache-2.0 | Decodificacion especulativa en Apple Silicon |
| TokenRhythm/NeoHorse-1-4B (base) | ~4,2 B | no disponible | no disponible | Apache-2.0 | Modelo original, sin cabeza MTP |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | no disponible | Apache-2.0 | Modelo de origen de la cabeza MTP y la torre de vision |

No hay datos de benchmarks que permitan comparar el rendimiento de calidad entre estos modelos.

## Limitaciones y advertencias

- La cabeza MTP procede de Qwen3.5-4B y no se entreno para NeoHorse, por lo que la aceptacion de borradores puede ser menor y la ganancia de velocidad inferior a la de una cabeza emparejada.
- El paquete depende de MTPLX 3.0.0 y del ecosistema MLX; no es portable a otros runtimes sin conversion.
- Solo se publica cuantizacion de 8 bits; no hay variantes de menor precision en este repo.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base NeoHorse-1-4B y de Qwen3.5-4B antes de redistribuir.
- El repo tiene muy pocas descargas y likes, y fue creado en diciembre de 2026; no hay validacion comunitaria del rendimiento declarado.
- La model card no detalla el contexto maximo, los idiomas ni el soporte de tool calling, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/0xPatronum/NeoHorse-1-4B-MTPLX-Optimized-Quality
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Modelo de origen de la cabeza MTP: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio MTPLX: https://github.com/youssofal/MTPLX
