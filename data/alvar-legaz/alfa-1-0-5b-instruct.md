# alvar-legaz/Alfa-1-0.5B-Instruct

## Resumen

Alfa 1 Instruct (0.5B) es la version de chat, con un modo experimental de llamada a herramientas, de Alfa 1, un modelo de lenguaje bilingue castellano/ingles de aproximadamente 520 millones de parametros entrenado desde cero por Minaya Research. Su proposito es ofrecer un modelo pequeno con ajuste fino de instrucciones capaz de mantener conversaciones multi-turno, generar JSON y realizar llamadas a herramientas sencillas en entornos con recursos muy limitados.

El modelo deriva de un modelo base (alvar-legaz/Alfa-1-0.5B) sobre el que se aplico un ajuste fino supervisado completo con 110.061 ejemplos en castellano e ingles. Se distribuye en formato Transformers (safetensors, bf16) y en tres cuantizaciones GGUF (F16, Q8_0 y Q4_K_M), lo que permite ejecutarlo desde una Raspberry Pi hasta servidores con GPU, con soporte para llama.cpp y plantillas compatibles con Ollama.

Su relevancia actual reside en que cubre un hueco poco poblado: modelos conversacionales realmente pequenos, con licencia Apache 2.0, entrenados especificamente para castellano y con un informe tecnico publicable (arXiv:2612.14880). Aun asi, sus resultados en benchmarks son modestos y su fiabilidad en cadenas de herramientas es muy baja, por lo que debe evaluarse como un modelo de proposito general ligero y no como un agente autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia Llama, segun el formato y la configuracion) |
| Parametros totales | 519.691.776 (aproximadamente 0,52 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors), F16 GGUF, Q8_0 GGUF, Q4_K_M GGUF |
| Idiomas soportados | Castellano (es) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Llama, con 519.691.776 parametros y pesos en bfloat16. La model card no detalla el numero de capas, cabezas de atencion ni la composicion exacta del preentrenamiento del modelo base, que se indica como entrenado desde cero por Minaya Research. La ficha del modelo base esta disponible en el Hub y el informe tecnico en arXiv:2612.14880.

El ajuste fino se realizo mediante SFT completo (sin LoRA) sobre 110.061 ejemplos en castellano e ingles, divididos en 102.055 de entrenamiento y 8.006 de validacion. La composicion cubre instrucciones generales, conversacion multi-turno, matematicas con razonamiento, programacion, extraccion de JSON, restricciones de formato, rechazos de seguridad, identidad y 1.121 trayectorias de agente. Los hiperparametros fueron: batch efectivo de 48, 2 epocas, tasa de aprendizaje de 2x10^-5 a 2x10^-6 con decaimiento coseno, 100 pasos de calentamiento, precision bfloat16 y mascara de perdida aplicada unicamente al tramo `<ASSISTANT>...<FIN>`.

El formato de conversacion utiliza las etiquetas `<USER>`, `<ASSISTANT>` y `<FIN>` como token de fin de turno, sin rol de sistema dedicado: las instrucciones de sistema se anteponen al primer mensaje del usuario. La plantilla de chat esta embebida en los archivos GGUF, por lo que las versiones recientes de llama.cpp la aplican automaticamente.

## Capacidades

- Generacion de texto en castellano e ingles, con ajuste fino de instrucciones.
- Conversacion multi-turno mediante el formato `<USER>` / `<ASSISTANT>` / `<FIN>`.
- Generacion de JSON y cumplimiento de restricciones de formato.
- Razonamiento matematico basico con pasos intermedios.
- Programacion y resolucion de problemas basicos incluidos en el corpus de SFT.
- Rechazos de seguridad e identidad del modelo ("Alfa1, un modelo de lenguaje desarrollado por Minaya AI").
- Modo experimental de llamada a herramientas (tool calling) con dos herramientas entrenadas: `buscar` (busqueda enciclopedica) y `calcular` (calculadora).
- Salida estructurada de herramienta con el formato `<tool>{"name": ..., "arguments": {...}}</tool>` y reanudacion con `<turno>{resultado}<ASSISTANT>`.
- No se documentan capacidades de vision, audio, agente autonomo multietapa ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- **Asistente conversacional local en dispositivos de baja potencia**: con la cuantizacion Q4_K_M (329 MB) el modelo se ejecuta en Raspberry Pi y dispositivos similares, resolviendo dialogos simples sin conexion gracias a su formato de chat embebido en GGUF.
- **Generacion de JSON y extraccion estructurada en pipelines ligeros**: el ajuste fino incluye extraccion de JSON y restricciones de formato, por lo que puede usarse como primer salto para transformar texto en estructuras JSON en entornos con poca memoria.
- **Calculos con invocacion a herramienta**: la herramienta `calcular` obtuvo un 86,7% de acierto en el test ReAct (n=30) con llamadas unicas, lo que permite integrarla en flujos de calculo asistido con un cliente que gestione el bucle de parada y reanudacion.
- **Busqueda enciclopedica asistida con abstenccion**: con la herramienta `buscar` el modelo respondio en el 66,7% de los casos, se abstuvo en el 20,0% y produjo formato roto en el 13,3% (n=30). Es adecuado para prototipos donde la abstencion honesta sea preferible a una respuesta inventada.
- **Atencion al cliente en castellano con presupuesto minimo**: al estar entrenado en castellano con ejemplos de conversacion multi-turno y rechazos de seguridad, puede desplegarse en servidores ligeros compatibles con la API de chat completions de OpenAI.
- **Prototipado y evaluacion de ajustes finos en investigacion**: su tamano (520M) y sus scripts de SFT completos (batch 48, 2 epocas, learning rate 2x10^-5 a 2x10^-6) lo convierten en un punto de partida barato para experimentos academicos bilingues.
- **Despliegue en entornos sin GPU**: los GGUF Q8_0 y Q4_K_M permiten ejecucion en CPU con llama.cpp u Ollama, usando la configuracion recomendada de temperatura 0,3, top_k 30 y repeat_penalty 1,3.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan Alfa 1 Instruct con modelos de ajuste fino de tamano similar. IFEval-es se mide como fraccion de acierto (por prompt y por instruccion, criterio estricto), MT-Bench en escala de 1 a 10 con un juez local y Spanish Bench en porcentaje.

| Modelo | Parametros | IFEval-es prompt / inst | MT-Bench ES / EN | belebele | arc | xnli | paws |
|---|:-:|:-:|:-:|--:|--:|--:|--:|
| **Alfa 1 Instruct** | **520M** | **0,202 / 0,326** | **1,66 / 1,68** | **27,3** | **25,2** | **42,7** | **46,8** |

La model card menciona una fila de control (Qwen2.5-0.5B base ajustado con el mismo corpus) y una fila de Pythia-410m ajustado sobre Tulu v2 como terceros, pero los datos de esas filas no aparecen completos en la informacion disponible.

Resultados del test ReAct de llamada a herramientas (medidos sobre un checkpoint SFT anterior de Alfa 1, septiembre de 2026, no re-medidos en esta release):

| Tarea (ReAct, `buscar` / `calcular`) | n | Resultado |
|---|---|---|
| Solo calculadora | 30 | 86,7% correcto |
| Solo busqueda | 30 | 66,7% respondidas (no verificadas automaticamente), 20,0% abstenidas, 13,3% formato roto |
| Busqueda **y** calculo | 27 | **0% correcto**, 74,1% abstenido, 14,8% formato roto, 11,1% erroneo |

## Requisitos de hardware

- **VRAM estimada por formato**: safetensors bf16 y GGUF F16 ocupan aproximadamente 1,04 GB de pesos; Q8_0 ocupa 554 MB; Q4_K_M ocupa 329 MB, ambos sin contar el KV cache ni los buffers de contexto.
- **GPU recomendadas**: cualquier GPU con al menos 2-3 GB de VRAM puede ejecutar la version bf16 o F16 con contexto corto. No se publican recomendaciones especificas de modelos como A100, H100 o RTX 4090, dado que el modelo es extremadamente pequeno para esos aceleradores.
- **Consumer GPU**: cabe en GPU de consumo basicas (por ejemplo, tarjetas con 4 GB o mas) en Q8_0 o Q4_K_M, y tambien en CPU sin GPU.
- **Dispositivos embebidos**: la model card indica explicitamente el uso de Q4_K_M en Raspberry Pi.
- **Opciones de despliegue**: transformers (Python), llama.cpp, llama-server con API compatible con OpenAI (`/v1/chat/completions`), Ollama mediante Modelfile y text-generation-inference segun los tags del Hub.
- **Parametros de generacion recomendados**: temperatura 0,3, top_k 30 y repeat_penalty 1,3.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Datos de rendimiento disponibles |
|---|---|---|---|---|---|
| Alfa 1 Instruct | 519,7M (0,52B) | no disponible | safetensors, GGUF F16/Q8_0/Q4_K_M | Apache 2.0 | IFEval-es 0,202/0,326; MT-Bench ES/EN 1,66/1,68; belebele 27,3; arc 25,2; xnli 42,7; paws 46,8 |
| Qwen2.5-0.5B (base, ajustado como control) | no disponible en la ficha | no disponible | no disponible | no disponible | fila de control mencionada, sin cifras completas en la informacion disponible |
| Pythia-410m (ajuste fino sobre Tulu v2) | 410M | no disponible | no disponible | no disponible | fila mencionada, sin cifras completas en la informacion disponible |

No se dispone de comparativas adicionales con otros modelos de 0,5B en la informacion proporcionada.

## Limitaciones y advertencias

- **Tamano minimo**: con 520M de parametros, los resultados en IFEval-es (0,202 por prompt y 0,326 por instruccion), MT-Bench (1,66 ES / 1,68 EN) y Spanish Bench (belebele 27,3, arc 25,2, xnli 42,7, paws 46,8) son bajos en terminos absolutos, lo que limita su uso en tareas complejas.
- **Tool calling experimental y poco fiable**: en el test ReAct, con tareas que requieren ambas herramientas (`buscar` y `calcular`), el acierto fue del 0% (n=27), con un 74,1% de abstencciones. La model card advierte de que no debe usarse como agente autonomo multietapa.
- **Herramientas limitadas a las entrenadas**: solo se entreno con `buscar` y `calcular`; la fiabilidad cae con otras herramientas.
- **Modo agente con prompts crudos**: segun la model card, este modo se usa con `/completion` y no a traves de la API de herramientas de llama-server.
- **Sin rol de sistema dedicado**: las instrucciones de sistema se anteponen al primer mensaje del usuario; el cliente debe respetar el formato `<USER>` / `<ASSISTANT>` / `<FIN>`.
- **Cobertura idiomatica**: solo se declaran castellano e ingles; no hay soporte documentado para otros idiomas.
- **Identidad del modelo**: se presenta como "Alfa1, un modelo de lenguaje desarrollado por Minaya AI" (nombre anterior de Minaya Research), algo a tener en cuenta si el producto exige otra identidad.
- **Riesgo de alucinacion**: propio de modelos de este tamano; el entrenamiento incluye abstenccion honesta cuando la informacion no basta, pero no hay evaluacion publica de tasas de alucinacion.
- **Longitud de contexto no documentada**: no se especifica la ventana de contexto, por lo que su uso en conversaciones largas debe validarse empiricamente.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar los terminos del informe tecnico y del modelo base por si imponen condiciones adicionales.
- **Resultados de herramientas no re-medidos**: las cifras ReAct provienen de un checkpoint de septiembre de 2026 y no se han vuelto a medir en esta release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alvar-legaz/Alfa-1-0.5B-Instruct
- Modelo base: https://huggingface.co/alvar-legaz/Alfa-1-0.5B
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.14880
- Version en Zenodo: https://doi.org/10.5281/zenodo.24859023
- LinkedIn de Minaya Research: https://www.linkedin.com/company/minaya-research/
- X de Minaya Research: https://x.com/MinayaResearch
