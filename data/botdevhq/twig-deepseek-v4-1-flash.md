# botdevhq/twig-DeepSeek-V4.1-Flash

## Resumen

twig-DeepSeek-V4.1-Flash es un empaquetado de cuantizacion mixta del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario botdevhq (bot.dev). No es un modelo entrenado desde cero, sino una redistribucion optimizada para Apple Silicon mediante el framework MLX, con el objetivo de hacer caber en memoria un modelo de arquitectura Mixture-of-Experts (MoE) de gran tamano en hardware de consumo de gama alta (un Apple M5 Ultra con 256 GB de memoria unificada).

El pack conserva 5.927 expertos de uso frecuente en formato nativo MXFP4, almacena los 9.433 restantes a dos o tres bits y mantiene las etapas de borrador de DSpark (decodificacion especulativa) en MXFP4 nativo. El resultado es que los 15.360 expertos enrutados caben en memoria, mientras que las dos tablas Engram permanecen en SSD. El modelo base declarado tiene 7.260.793.554 parametros reales segun los safetensors, aunque el repositorio ocupa 224,8 GB, lo que refleja el peso de los multiples formatos de cuantizacion y artefactos auxiliares.

La relevancia actual del modelo reside en su enfoque de despliegue: prioriza metricas de uso real (turnos cacheados en sesiones de codigo, lectura de prompts en contexto largo, velocidad por usuario bajo concurrencia y fidelidad de salida verificada) frente a benchmarks sinteticos. La licencia MIT facilita su adopcion comercial, y la integracion con el servidor mlx-serve del mismo autor permite decodificacion especulativa con verificacion exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con etapas de borrador DSpark para decodificacion especulativa; modelo base deepseek_v41 |
| Parametros totales | 7.260.793.554 (segun safetensors) |
| Parametros activos | no disponible (el modelo base declara 15.360 expertos enrutados, pero no se especifica el numero activo por token) |
| Longitud de contexto | 262.144 tokens (se valido a 249.998 tokens de prompt) |
| Tipos de cuantizacion | Mixta: MXFP4 nativo para 5.927 expertos frecuentes y etapas DSpark; 2-3 bits para los 9.433 expertos restantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX); las tablas Engram residen en SSD |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 emplea una arquitectura Mixture-of-Experts con 15.360 expertos enrutados, de los cuales este pack mantiene 5.927 en MXFP4 nativo y 9.433 a dos o tres bits. Incorpora dos tablas Engram que se mantienen en SSD para no consumir memoria unificada. La innovacion tecnica destacable es DSpark, un mecanismo de decodificacion especulativa cuyas etapas de borrador se conservan en MXFP4 nativo y que, combinado con el servidor mlx-serve, permite verificar de forma exacta la salida: los tokens greedy con drafting activado coinciden bit a bit con los de drafting desactivado (0 diferencias en las pruebas reportadas).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. El pack en si no entrena pesos nuevos: es una redistribucion cuantizada del modelo base, por lo que las capacidades de razonamiento y generacion heredan las del modelo original. La contribucion tecnica del autor se centra en la estrategia de cuantizacion mixta y en la integracion con mlx-serve para decodificacion especulativa con verificacion exacta, decodificacion batched bit-exacta y decodificacion especulativa con JSON-schema y etiquetas think.

## Capacidades

- Generacion de texto en modo code, prose, edit y reasoning, con velocidades de decodificacion medidas por tipo de tarea.
- Razonamiento multi-paso y modo thinking (soporte de etiquetas think con conversion a JSON verificada).
- Generacion de codigo y edicion de codigo, con turnos cacheados en sesiones de programacion.
- Salida estructurada mediante JSON-schema y response_format, con decodificacion especulativa argmax-first.
- Decodificacion especulativa (DSpark) con verificacion exacta, manteniendo fidelidad bit a bit frente a drafting off.
- Procesamiento de contexto largo: lectura de prompts de hasta 249.998 tokens y ventana de 262.144 tokens.
- Servicio concurrente batched (N=2 a N=4) con verificacion exacta por grupo.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Sesiones de programacion asistida con contexto cacheado: el modelo mantiene turnos de codigo con prefijos cacheados (94,3% de cache en contextos de 14K-15,6K tokens) y un TTFT de 0,50 s, lo que lo hace adecuado para asistentes de codigo interactivos donde la latencia del primer token es critica.
- Edicion de codigo en produccion: con 186,7 tok/s en tareas de edicion (drafted), puede integrarse en pipelines que requieren reescritura o refactorizacion de fragmentos con baja latencia.
- Lectura de repositorios o documentos largos: con 262.144 tokens de contexto y lectura de 128K tokens a 3.965 tok/s, permite analizar bases de codigo o documentacion extensa en una sola pasada.
- Servicio concurrente para equipos pequenos: el modo batched con verificacion exacta (N=2 a N=4) alcanza 166-170 tok/s agregados, adecuado para desplegar un endpoint compartido en un unico Apple M5 Ultra.
- Generacion de salida estructurada para integracion de APIs: el soporte de JSON-schema y response_format con decodificacion especulativa (hasta 143,6 tok/s en json_object) permite generar respuestas validas para sistemas de enrutamiento o agentes.
- Razonamiento con modo thinking para tareas analiticas: el modo reasoning con etiquetas think y conversion a JSON verificada (95,2 tok/s) sirve para pipelines que requieren trazas de razonamiento estructuradas.
- Despliegue local en hardware Apple de gama alta: al caber en 210,5-211,3 GiB de MLX peak sobre un limite de 224 GiB, permite ejecutar un MoE de gran tamano en una estacion de trabajo Apple M5 Ultra sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos proporcionados son metricas de serving medidas por el autor en un Apple M5 Ultra (256 GB):

| Metrica | Metodo | Resultado |
|---|---|---|
| Decodificacion code / prose / edit / reasoning | Drafted (DSpark), prompts frios, greedy T=0, 1 usuario | 149,8 / 90,1 / 186,7 / 122,7 tok/s |
| Decodificacion baseline (drafting off) | Plain, mismos prompts, greedy T=0 | 70,2 tok/s |
| Batched especulativo N=2 / N=3 / N=4 | Drafted, verificacion exacta por grupo, greedy T=0 | 127,1 / 160,0-168,4 / 166,3-170,0 tok/s agregados |
| JSON-schema y think a JSON | Drafted, greedy T=0 | 107,1 tok/s agregados; 129,9 strict router; 143,6 json_object; 95,2 think a JSON |
| Lectura de prompt 8K / 32K / 128K | Drafting on, frio, greedy T=0 | 3.193 / 3.923 / 3.965 tok/s (TTFT 2,57 / 8,35 / 33,05 s) |
| TTFT de turno cacheado | Drafted, 14K-15,6K ctx, 94,3% cache | 0,50 s |
| Fidelidad bit a bit vs. drafting off | Verificacion exacta, solo y N=2..4 | 0 diferencias greedy |
| Memoria MLX peak / wired / limite | Hasta 128K ctx | 210,5-211,3 GiB / 214,4-219,1 GiB / 224 GiB |
| Contexto 250K | Drafting on, 249.998 tok, frio | 2.379,7 tok/s lectura (105,1 s); 94,4 tok/s decode; 209,8 GiB MLX / 218,41 GiB wired |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 210,5-211,3 GiB de MLX peak y 214,4-219,1 GiB wired para contextos de hasta 128K tokens; 209,8 GiB MLX / 218,41 GiB wired a 250K tokens.
- GPU recomendadas: Apple M5 Ultra con 256 GB de memoria unificada (hardware de referencia probado). No se dispone de datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en GPUs consumer convencionales; requiere un sistema Apple Silicon de gama alta con 256 GB de memoria unificada.
- Opciones de despliegue: mlx-serve (botdevhq/mlx-serve, version v26.11.4-botdev.5), con soporte de verificacion exacta, decodificacion batched DSpark y JSON-schema. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 149,8 tok/s en codigo (drafted) frente a 70,2 tok/s sin drafting; TTFT de 0,50 s en turnos cacheados y de 2,57-33,05 s en lectura de prompts frios de 8K-128K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| twig-DeepSeek-V4.1-Flash | 7.260.793.554 (MoE, 15.360 expertos) | 262.144 | MIT | Hugging Face (MLX) |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- El pack esta disenado y probado exclusivamente para Apple Silicon con MLX; no es portable a CUDA ni a otras plataformas sin conversion adicional.
- Requiere 256 GB de memoria unificada para funcionar con el contexto completo; en configuraciones menores puede no caber.
- Las tablas Engram residen en SSD, lo que introduce dependencia de la velocidad del almacenamiento y puede afectar a la latencia en escenarios de acceso intensivo.
- No se han publicado resultados de benchmarks academicos, por lo que la calidad del modelo base no esta validada de forma independiente en esta ficha.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- El modelo base declara 7.260.793.554 parametros, un tamano inusualmente pequeno para un MoE de 15.360 expertos; conviene verificar la configuracion real antes de asumir capacidades.
- La licencia MIT se aplica al pack, pero no se especifica si el modelo base impone restricciones adicionales para uso comercial.
- El rendimiento medido corresponde a un unico hardware (Apple M5 Ultra) y a un build concreto de mlx-serve; los resultados pueden variar en otras configuraciones.
- No se dispone de informacion sobre soporte de tool calling, vision, audio ni capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/twig-DeepSeek-V4.1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio mlx-serve: https://github.com/botdevhq/mlx-serve
- Sitio del autor: https://bot.dev
