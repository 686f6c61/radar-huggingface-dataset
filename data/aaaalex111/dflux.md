# aaaalex111/DFlux

## Resumen

DFlux es un checkpoint de borrador (draft) para decodificacion especulativa del modelo `google/gemma-4-12B-it`, desarrollado por el usuario aaaalex111 en el marco del framework LEGOSpec, descrito en el paper arXiv:2611.33004. No se trata de un modelo generativo autonomo, sino de un modelo auxiliar de menor tamano que propone tokens candidatos que el modelo objetivo (Gemma 4 12B IT) verifica en paralelo, acelerando asi la inferencia sin alterar la distribucion de salida del modelo grande.

El checkpoint tiene 1.366.660.608 parametros (aproximadamente 1,37 mil millones) y utiliza una arquitectura de tipo Qwen3 como backbone, segun declara la model card (`model_type: qwen3`). A pesar de que el modelo base declarado es Gemma 4 12B IT, el borrador emplea un backbone Qwen3, lo que constituye una eleccion de diseno propia del framework LEGOSpec para permitir composicion modular entre arquitecturas.

Su relevancia practica radica en la reduccion de latencia en despliegues de Gemma 4 12B IT: los resultados publicados reportan longitudes medias de aceptacion (tau) de entre 3,72 y 6,45 tokens por paso de verificacion segun el conjunto de evaluacion, lo que se traduce en speedups significativos en generacion autoregresiva. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone Qwen3 (model_type: qwen3), usado como draft para decodificacion especulativa |
| Parametros totales | 1.366.660.608 (aproximadamente 1,37 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo objetivo | google/gemma-4-12B-it |
| Framework de entrenamiento | LEGOSpec (arXiv:2611.33004) |
| Tamano del repositorio | 2,7 GB |
| Descargas | 368 |
| Fecha de creacion | 2026-11-19 |

## Arquitectura y entrenamiento

DFlux es un modelo borrador para decodificacion especulativa. Su funcion es predecir varios tokens futuros de forma barata; el modelo objetivo Gemma 4 12B IT verifica esos candidatos en una sola pasada y acepta el prefijo correcto. La arquitectura del borrador es un transformer con backbone Qwen3 de aproximadamente 1,37 mil millones de parametros, segun los tags y la model card. El framework LEGOSpec se presenta como un sistema composable para el diseno y entrenamiento de drafts especulativos, lo que explica el uso de un backbone de una familia distinta (Qwen3) al modelo objetivo (Gemma 4).

El entrenamiento utilizo 1,4 millones de muestras en total: 900.000 de OpenPerfectblend (mlabonne), 300.000 de Nemotron-Post-Training-Dataset-v2 (NVIDIA) y 200.000 de WildChat (AllenAI). Las respuestas de entrenamiento se regeneraron con el modelo objetivo a temperatura T=1, de modo que el borrador aprende a imitar la distribucion de salida de Gemma 4 12B IT en lugar de una distribucion generica. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta por idioma ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Gemma 4 12B IT; no esta pensado para uso generativo autonomo.
- Aceleracion de inferencia del modelo objetivo mediante verificacion paralela de multiples tokens por paso.
- Entrenado sobre mezcla de instrucciones, datos de post-entrenamiento y conversaciones reales (OpenPerfectblend, Nemotron-Post-Training-v2, WildChat), por lo que cubre dominios de chat, instrucciones generales, matematicas y codigo.
- Rendimiento de aceptacion medido en tareas de codigo (MBPP, LCB), matematicas (GSM8K, MATH-500) y conversacion (MT-Bench, Alpaca).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada; al ser un draft, estas capacidades dependen del modelo objetivo.
- Capacidades multilingues: no disponibles; la model card no detalla idiomas.

## Casos de uso

- Aceleracion de inferencia en produccion de Gemma 4 12B IT: desplegar DFlux junto al modelo objetivo en un servidor de inferencia para reducir la latencia por token mediante decodificacion especulativa, con speedups proporcionales a la longitud media de aceptacion (hasta 6,45 tokens por paso en GSM8K).
- Servicio de chat interactivo de baja latencia: en aplicaciones conversacionales donde el tiempo hasta el primer token y el throughput importan, el borrador permite generar varios tokens por ciclo de verificacion, mejorando la experiencia en turnos multi-turno.
- Generacion de codigo asistida: con longitudes de aceptacion de 5,28 (MBPP) y 4,65 (LCB), es adecuado para asistentes de codigo que necesitan completar fragmentos rapidamente sobre el modelo Gemma 4 12B IT.
- Razonamiento matematico en pipelines por lotes: la aceptacion de 6,45 en GSM8K y 6,01 en MATH-500 lo hace util en tareas de resolucion de problemas donde se procesan muchas consultas y el coste por token es critico.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: investigadores pueden usar este checkpoint como referencia reproducible del framework LEGOSpec para medir speedups frente a otros drafts.
- Reduccion de coste en GPU: al disminuir el numero de pasos del modelo grande necesarios por token generado, se reduce el coste computacional de servir Gemma 4 12B IT en infraestructura propia.

## Benchmarks y rendimiento

Resultados publicados en la model card: longitud media de aceptacion tau a T=1 para Gemma-4-12B-it con este draft DFlash2.

| Alpaca | MT-Bench | GSM8K | MATH-500 | MBPP | LCB |
|---|---|---|---|---|---|
| 3,72 | 4,05 | 6,45 | 6,01 | 5,28 | 4,65 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni comparaciones directas de speedup (tokens por segundo) frente a otros drafts.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 2,7 GB en precision original (1,37 mil millones de parametros en safetensors); en cuantizacion de 8 bits rondaria 1,4 GB y en 4 bits unos 0,7 GB, aunque no se han publicado cuantizaciones oficiales.
- VRAM total necesaria: el borrador debe convivir con Gemma 4 12B IT, por lo que el requisito dominante es el del modelo objetivo (no disponible en la informacion proporcionada), mas el espacio del draft.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con el modelo objetivo; el borrador en si cabe en cualquier GPU consumer moderna.
- GPU consumer: si, el draft cabe en RTX 4090, RTX 3090 o incluso GPUs de 8 GB, pero la viabilidad del conjunto depende del modelo objetivo de 12B.
- Opciones de despliegue: frameworks que soporten decodificacion especulativa con draft separado (por ejemplo vLLM con speculative decoding, o implementaciones propias del framework LEGOSpec); compatibilidad con llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput: no se han publicado cifras absolutas de tokens por segundo; el beneficio esperado es proporcional a tau (entre 3,72 y 6,45 tokens aceptados por paso de verificacion).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de otros checkpoints de borrador comparables (EAGLE, Medusa, otros drafts LEGOSpec) con datos publicados de parametros, contexto, rendimiento y licencia. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: solo tiene sentido emparejado con google/gemma-4-12B-it; usarlo de forma independiente produce resultados no representativos.
- La calidad de la aceleracion depende de la distribucion de la tarea: tau varia entre 3,72 (Alpaca) y 6,45 (GSM8K), por lo que el speedup no es uniforme.
- No se detallan sesgos conocidos, riesgos de alucinacion propios ni limitaciones de contexto o idioma en la informacion disponible; al heredar el comportamiento del modelo objetivo, los sesgos de Gemma 4 12B IT se trasladan al resultado final.
- Licencia Apache 2.0 para el borrador, pero el uso comercial del conjunto depende tambien de la licencia de Gemma 4 12B IT, que debe verificarse por separado.
- No hay cuantizaciones oficiales publicadas ni confirmacion de soporte en herramientas de inferencia populares; la integracion requiere validacion previa.
- Modelo con 368 descargas y 0 likes: ecosistema muy reducido, sin validacion independiente de los resultados reportados.
- El backbone es Qwen3 mientras el modelo objetivo es Gemma 4 12B IT; aunque es un diseno previsto por LEGOSpec, conviene verificar la compatibilidad exacta de tokenizador y vocabulario en el pipeline de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaaalex111/DFlux
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset OpenPerfectblend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
