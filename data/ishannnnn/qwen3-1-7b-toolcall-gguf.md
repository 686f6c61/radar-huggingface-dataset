# ishannnnn/qwen3-1.7b-toolcall-gguf

## Resumen

`ishannnnn/qwen3-1.7b-toolcall-gguf` es un paquete de ficheros GGUF de 4 bits que contiene un ajuste fino con QLoRA de `Qwen/Qwen3-1.7B` orientado a function calling y tool calling. Lo publica el usuario ishannnnn (autor del repositorio Toolcalling-Qlora-eval) como material de demostración para evaluar el ajuste frente al modelo base en el benchmark BFCL, y para conectar el modelo a un servidor MCP.

El repositorio incluye dos ficheros: el modelo ajustado (`qwen3-1.7b-tle-v2-Q4_K_M.gguf`), resultado de fusionar el LoRA en fp16 y cuantizar después, y el modelo base sin modificar (`qwen3-1.7b-base-Q4_K_M.gguf`) cuantizado del mismo modo para comparar. Ambos se convirtieron con `llama.cpp` en el commit `b13326`, y se acompañan de manifiestos JSON con hashes sha256.

Es relevante porque documenta de forma reproducible un caso de uso muy concreto: adaptar un modelo pequeño (Qwen3 de 1.7B) para emitir llamadas a herramientas en el formato de BFCL y para operar contra servidores MCP, algo que interesa a quien despliega agentes con recursos limitados en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `Qwen/Qwen3-1.7B`; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no esta verificado; el modelo base es Qwen3-1.7B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 4 bits, variante `Q4_K_M` |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (conversion con llama.cpp `b13326`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B` (revision `70d244c` segun la model card) y se ajusta mediante QLoRA para function calling. El LoRA se fusiona en los pesos fp16 y el resultado se cuantiza a GGUF `Q4_K_M`. El repositorio publica tambien el modelo base cuantizado con el mismo procedimiento, lo que permite comparar el efecto del ajuste eliminando la variable de la cuantizacion.

Los datos de entrenamiento citados son `Salesforce/xlam-function-calling-60k` (CC-BY-4.0) y `Team-ACE/ToolACE` (Apache-2.0). El repositorio asociado (Toolcalling-Qlora-eval) documenta la receta completa, los resultados en BFCL con intervalos de confianza y las decisiones de diseño. El prompt de entrenamiento y evaluacion es el de function calling de BFCL para Qwen, con el modo de pensamiento desactivado: las herramientas se colocan en un bloque `<tools>` dentro del turno de sistema, las llamadas se emiten como bloques `<tool_call>` con un JSON `{"name": ..., "arguments": ...}` y los resultados vuelven como bloques `<tool_response>` en un turno de usuario. El autor advierte que las cifras de benchmark publicadas provienen de los modelos fp16, no de los ficheros GGUF de 4 bits.

## Capacidades

- Generacion de texto y razonamiento en el marco de Qwen3, con el modo de pensamiento desactivado durante el ajuste y la evaluacion.
- Function calling y tool calling en el formato de BFCL: emision de bloques `<tool_call>` con nombre y argumentos en JSON.
- Consumo de resultados de herramientas mediante bloques `<tool_response>`.
- Integracion con servidores MCP: la demo del autor muestra ambos ficheros conduciendo un servidor MCP.
- Comportamiento de "sin llamada": cuando ninguna herramienta encaja, el modelo responde con un texto fijo del tipo "None of the available tools can do this. ...", aprendido de las respuestas fijas de los ejemplos sin llamada del conjunto de entrenamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes locales con herramientas: el modelo emite llamadas en el formato `<tool_call>` que espera el cliente, de modo que puede conectarse a un servidor MCP o a un registro de funciones propio sin postprocesado complejo.
- Automatizacion de flujos internos con modelos pequenos: al ser un Qwen3 de 1.7B cuantizado a 4 bits, cabe en equipos modestos y permite ejecutar tareas de enrutamiento de herramientas (elegir que API invocar y con que argumentos) en local.
- Enrutador de peticiones en pipelines RAG: usar el modelo como primera etapa que decide que herramienta de busqueda o base de datos consultar, y delegar la generacion final a un modelo mayor.
- Evaluacion comparativa de ajustes: el par de ficheros ajustado/base permite medir en BFCL el efecto del QLoRA con la cuantizacion controlada, util para equipos que validan recetas de fine-tuning.
- Demostraciones y prototipos de MCP: la model card enlaza una demo grabada de ambos ficheros operando un servidor MCP, reutilizable como base para pruebas de integracion.
- Despliegue con llama.cpp: el autor indica usar un endpoint de completado crudo (por ejemplo `llama-server` en `/v1/completions`) junto con la funcion `render_prompt` del repositorio, y el comando `tle mcp-ask` para consultar cualquier servidor MCP.

## Benchmarks y rendimiento

La model card indica que el proyecto asociado mide el modelo en BFCL frente al modelo base y publica resultados con intervalos de confianza, pero no incluye las cifras en la informacion proporcionada. Ademas, el autor especifica que las cifras reportadas corresponden a los modelos fp16 y no a estos ficheros GGUF de 4 bits.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 2.4 GB e incluye dos ficheros GGUF `Q4_K_M` mas los manifiestos, por lo que cada fichero individual es sustancialmente menor que ese total.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (los ficheros se convirtieron con el commit `b13326`); la model card menciona `llama-server` con el endpoint `/v1/completions` y el comando `tle mcp-ask` del repositorio del autor para servidores MCP. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ishannnnn/qwen3-1.7b-toolcall-gguf` (ajustado) | Qwen3-1.7B (no verificado) | No disponible | Function calling / MCP, GGUF Q4_K_M | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `ishannnnn/qwen3-1.7b-toolcall-gguf` (base incluido) | Qwen3-1.7B (no verificado) | No disponible | Modelo base sin ajuste, misma cuantizacion | Apache-2.0 | Incluido en el mismo repo |
| `Qwen/Qwen3-1.7B` | 1.7B (segun nombre del modelo) | No disponible | Modelo base generalista | Apache-2.0 | Hugging Face (revision `70d244c` citada) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a la naturaleza de cada artefacto.

## Limitaciones y advertencias

- Comportamiento de rechazo aprendido: cuando ninguna herramienta encaja, el modelo responde con "None of the available tools can do this. ...", incluso ante preguntas simples que podria contestar. La demo lo sortea repitiendo la pregunta sin herramientas (DECISIONS.md 35 del repositorio).
- Las cifras de benchmark publicadas por el autor corresponden a los modelos fp16, no a los GGUF de 4 bits, por lo que el rendimiento real de estos ficheros puede diferir.
- El ajuste y la evaluacion se hicieron con el modo de pensamiento desactivado; no hay informacion sobre el comportamiento con pensamiento activado.
- Requiere un endpoint de completado crudo y la funcion `render_prompt` del repositorio para respetar el formato de prompt; no se garantiza el funcionamiento con plantillas de chat estandar.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 en el modelo, pero los datos de entrenamiento tienen licencias propias (xLAM CC-BY-4.0 con atribucion a Salesforce; ToolACE Apache-2.0), que conviene revisar para uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es un artefacto de demostracion, no un modelo con validacion externa.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ishannnnn/qwen3-1.7b-toolcall-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto (receta, resultados BFCL, DECISIONS.md): https://github.com/ishankhurana27/Toolcalling-Qlora-eval
- Demo de ejecuciones lado a lado con servidor MCP: https://huggingface.co/spaces/ishannnnn/toolcall-mcp-demo
- Dataset Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset Team-ACE/ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
