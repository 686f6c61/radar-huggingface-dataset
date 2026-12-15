# ndaly/MiMo-V2.6-Distill-Qwen-9B-tt-p150

## Resumen

MiMo-V2.6-Distill-Qwen-9B-tt-p150 es un paquete de despliegue, publicado por el usuario ndaly, que empaqueta el modelo de razonamiento XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (9.000 millones de parametros) para ejecutarlo sobre hardware Tenstorrent p150 (un chip Blackhole) mediante vLLM y el gestor tt-model-manager 0.1.0. No se trata de un modelo nuevo: los pesos son los del checkpoint original de Xiaomi MiMo, sin modificar, y el valor anadido esta en las recetas de servicio, los perfiles de ejecucion y las metricas de rendimiento medidas sobre esa placa.

El modelo subyacente es una arquitectura hibrida de atencion: 24 capas de atencion lineal Gated-DeltaNet y 8 capas de atencion completa, con una ventana de contexto de 262.144 tokens. Xiaomi lo obtuvo por ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo-V2.6. Es un modelo solo de texto, con modo de razonamiento activado por defecto y separado de la respuesta final, pensado para chat de razonamiento, codigo y tareas de tipo agente a traves de una API compatible con OpenAI.

Su relevancia ahora es de caracter practico: demuestra que un modelo de 9B con contexto de 256K puede servirse en un acelerador no-GPU (Tenstorrent p150) con un perfil para un usuario interactivo y otro para hasta 32 usuarios concurrentes, con cifras de latencia y throughput publicadas. La licencia de los pesos es MIT, lo que facilita su evaluacion y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas de atencion lineal Gated-DeltaNet + 8 capas de atencion completa |
| Parametros totales | 9B (9.000 millones, segun el nombre del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos en precision reducida: proyecciones en bfp4, cache KV y LM head en bfp8 (no bf16) |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | MIT (pesos, Xiaomi); codigo de port y servicio en `code/`: Apache-2.0 |
| Formato de pesos | Pesos descargados desde el repositorio de Hugging Face del modelo base (commit `2367e865d009c13ac81713a2878291d33ab28177`); tamano del repo de este paquete: 5,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido que combina 24 capas de atencion lineal Gated-DeltaNet con 8 capas de atencion completa. Este diseno reduce el coste computacional y de memoria del mecanismo de atencion en secuencias largas, lo que permite sostener una ventana de 262.144 tokens con un modelo de 9B. El modelo parte de Qwen3.5-9B y fue ajustado por Xiaomi MiMo mediante SFT sobre datos generados por MiMo-V2.6; la model card del paquete no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

En el plano de despliegue, el paquete anade innovaciones de servicio sobre vLLM: un parser de razonamiento (`--reasoning_parser mimo`) que separa el texto de pensamiento en el campo `reasoning_content`, un presupuesto de razonamiento de 1.024 tokens (`MIMO_THINK_BUDGET`) que cierra el bloque de pensamiento para garantizar respuesta, y un guardia de bucles (`MIMO_LOOP_GUARD`) que corta respuestas que empiezan a repetirse. Los pesos se ejecutan en precision reducida (bfp4 en proyecciones, bfp8 en cache KV y LM head), por lo que las salidas difieren de la referencia en bf16 de Hugging Face. La cache de prefijos esta desactivada.

## Capacidades

- Generacion de texto y razonamiento paso a paso, con modo de pensamiento activado por defecto y separado de la respuesta final en `reasoning_content`.
- Tareas de codigo y matematicas: el ejemplo de la model card es resolver 17 * 23 paso a paso; los benchmarks publicados incluyen GSM8K-CoT e IFEval.
- Tareas de tipo agente y razonamiento multi-paso, segun el uso previsto declarado ("reasoning chat, coding and agent-style text tasks").
- API compatible con OpenAI: endpoints de chat completions, completions y `/v1/models` en `http://127.0.0.1:20000/v1`.
- Perfiles de servicio: `single` (un usuario interactivo, `max_num_seqs` 1) y `batch32` (por defecto, hasta 32 usuarios concurrentes), ambos con `max_model_len` 262.144.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada (la entrada de imagen de la base Qwen3.5 no esta portada; es solo texto).
- Tool calling / function calling: no soportado (no hay parser de llamadas a herramientas configurado; el campo `tools` de una peticion no se convierte en `tool_calls`).

## Casos de uso

- Asistente de razonamiento interactivo: un unico usuario con el perfil `single` obtiene TTFT de 461 ms con prompts de 4.096 tokens y 44,9 tok/s por usuario en decodificacion, adecuado para chat con cadenas de razonamiento acotadas a 1.024 tokens.
- Servicio multiusuario de chat y codigo: el perfil `batch32` admite hasta 32 usuarios concurrentes con 166 tok/s agregados; util para equipos internos que consultan un asistente compartido via API compatible con OpenAI.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes o bases de codigo extensas en una sola peticion, aunque cada solicitud hace prefill desde cero al estar desactivada la cache de prefijos.
- Evaluacion de hardware Tenstorrent: el paquete incluye perfiles y metricas (TTFT, TPOT, E2EL) que sirven para comparar el rendimiento real de la placa p150 en cargas de inferencia LLM.
- Resolucion de problemas matematicos con traza: el modelo responde a peticiones del tipo "Solve step by step" con razonamiento separado, util en herramientas educativas o de verificacion de calculos.
- Prototipado de agentes sin tool calling: aunque no convierte `tools` en `tool_calls`, puede usarse como motor de razonamiento en pipelines donde el orquestador externo decide las acciones a partir del texto devuelto.
- Banco de pruebas de instrucciones: los resultados de IFEval (65,2 % prompt-strict, 74,3 % instruction-strict) permiten usarlo como referencia para medir el cumplimiento de instrucciones en el stack de servicio.

## Benchmarks y rendimiento

Evaluaciones ejecutadas a traves del endpoint servido, con concurrencia 32 y el muestreo recomendado (temperatura 0,6, top_p 0,95, top_k 20):

| Eval | Este paquete | Referencia | Prompts |
|---|---|---|---|
| GSM8K-CoT, strict match (thinking on, presupuesto de 4.096 tokens) | 79,3 % | — | 256 de 1.319 |
| GSM8K-CoT, flexible extract | 85,2 % | — | 256 de 1.319 |
| IFEval, prompt-strict | 65,2 % | — | 256 de 541 |
| IFEval, instruction-strict | 74,3 % | — | 256 de 541 |

La model card original no publica cifras de GSM8K ni IFEval, por lo que no hay referencia comparable.

Rendimiento medido en p150 el 9 de octubre de 2026, con el contexto completo de 262.144 tokens habilitado:

| Perfil | ISL | OSL | Concurrencia | TTFT (ms) | Prefill tok/s/u | Decode tok/s/u | E2EL (s) |
|---|---|---|---|---|---|---|---|
| single | 4.096 | 128 | 1 | 461 | 8.890 | 44,9 | 3,3 |
| batch32 | 4.096 | 128 | 32 | 14.900 | 275 | 13,1 | 24,7 |

TTFT y tiempo por token de salida (22,3 ms y 76,6 ms) son medidos; prefill tok/s/u es ISL / TTFT, decode tok/s/u es 1 / TPOT y E2EL es TTFT + OSL x TPOT. A 32 usuarios los 32 prefills se ejecutan uno tras otro, de modo que el TTFT cubre toda la oleada; la salida agregada fue de 166 tok/s. No se registro el numero de ejecuciones por fila.

## Requisitos de hardware

- Hardware validado: Tenstorrent p150 (un chip Blackhole); no se ha validado en otras placas.
- VRAM estimada: no disponible (el despliegue es sobre acelerador Tenstorrent, no sobre GPU; el repo del paquete ocupa 5,9 GB y los pesos se descargan aparte desde el repositorio del modelo base).
- GPU recomendadas: no aplica; el paquete esta construido para p150.
- Cabe en GPU de consumo: no disponible para este paquete; la model card no documenta despliegue en GPU.
- Opciones de despliegue: `tt serve ndaly/MiMo-V2.6-Distill-Qwen-9B` (requiere Tenstorrent CLI via `uv tool install tenstorrent` y Docker) o `tt-model serve ndaly/MiMo-V2.6-Distill-Qwen-9B` sin tt-cli; servidor compatible con OpenAI en el puerto 20000.
- Latencia y throughput: ver tabla de la seccion anterior; la primera arranque compila kernels para el dispositivo y tarda varios minutos.
- Perfiles: `single` (max_num_seqs 1) y `batch32` (max_num_seqs 32, por defecto), ambos con max_model_len 262.144.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-tt-p150 (este paquete) | 9B | 262.144 | GSM8K-CoT 79,3 % strict; IFEval 65,2 % prompt-strict | MIT (pesos) / Apache-2.0 (codigo) | Paquete para Tenstorrent p150 |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (modelo base) | 9B | 262.144 | No publica GSM8K ni IFEval segun la model card del paquete | MIT | Hugging Face, checkpoint SFT de investigacion |
| Qwen3.5-9B (base del ajuste) | 9B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros fabricantes en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Validado unicamente en p150 (un chip Blackhole); no hay resultados en otras placas.
- Solo texto: la entrada de vision de la base Qwen3.5 no esta portada.
- Sin tool calling: no hay parser configurado y el campo `tools` de una peticion no se convierte en `tool_calls`.
- Razonamiento limitado a 1.024 tokens por respuesta; una cadena mas larga se cierra y la respuesta continua. El guardia de bucles (`MIMO_LOOP_GUARD`) corta respuestas repetitivas.
- Cache de prefijos desactivada: cada peticion hace prefill desde cero; con 32 usuarios los prefills son secuenciales y el TTFT para prompts de 4.096 tokens ronda los 15 s.
- Pesos en precision reducida (bfp4 en proyecciones, bfp8 en cache KV y LM head), no bf16: las salidas difieren de la referencia de Hugging Face.
- El checkpoint original es una release SFT que Xiaomi publica como punto de partida de investigacion; la model card recomienda leer la original antes de usarlo en produccion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Licencia MIT en los pesos y Apache-2.0 en el codigo de port y servicio: no se indican restricciones adicionales para uso comercial en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/ndaly/MiMo-V2.6-Distill-Qwen-9B-tt-p150
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Discusiones del paquete: https://huggingface.co/ndaly/MiMo-V2.6-Distill-Qwen-9B/discussions
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
