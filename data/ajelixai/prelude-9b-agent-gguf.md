# AjelixAI/prelude-9b-agent-GGUF

## Resumen

Prelude-9B-Agent es un modelo de lenguaje de 9.090 millones de parametros, desarrollado por AjelixAI, especializado en tareas de agente, razonamiento y tool calling. Se trata de un finetune del modelo Qwen3 de 9B, publicado bajo licencia Apache 2.0 y con una ventana de contexto de 64.000 tokens. La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF del modelo original, optimizada para su ejecucion con llama.cpp, Ollama y LM Studio.

El modelo esta orientado a flujos agenticos: soporta etiquetas think para razonamiento explicito y etiquetas tool_call para invocacion de funciones, lo que lo hace adecuado para pipelines de automatizacion, asistentes con acceso a herramientas y razonamiento multi-paso. La version GGUF incluye metadatos de tokenizer parcheados para que los tokens especiales de razonamiento y tool calling se reconozcan correctamente en llama.cpp.

Su relevancia radica en que ofrece capacidades de agente y razonamiento en un tamano de 9B que cabe en GPUs de consumo (a partir de 8 GB de VRAM en cuantizacion Q4_K_M) y con una licencia permisiva (Apache 2.0) que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3) |
| Parametros totales | 9.090 millones (9.09B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 64.000 tokens (64K) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que Prelude-9B-Agent es un finetune de la familia Qwen3 (etiqueta `qwen3` en la model card), con 9.090 millones de parametros y una ventana de contexto de 64.000 tokens. El modelo base sobre el que se construye es `AjelixAI/prelude-9b-agent`, y la version aqui descrita es su cuantizacion GGUF. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta version GGUF es el parcheado de los metadatos del tokenizer: se marcan los 256 tokens de byte (`<0x00>`..`<0xFF>`) como `BYTE` y los tokens especiales de razonamiento y tool calling (etiquetas think y tool_call, ademas de tool_response) como `USER_DEFINED`. Ademas, todos los archivos incrustan una plantilla de chat corregida para llama.cpp sin `<bos>` redundante. El modelo soporta un modo de razonamiento activable (`enable_thinking`) que puede desactivarse para respuestas directas de baja latencia.

## Capacidades

- Generacion de texto en ingles con soporte de razonamiento explicito mediante etiquetas think.
- Razonamiento multi-paso y modo de pensamiento activable o desactivable (`enable_thinking`).
- Tool calling / function calling nativo mediante etiquetas tool_call y tool_response.
- Capacidades de agente: el modelo esta disenado para flujos agenticos con invocacion de herramientas.
- Razonamiento matematico (GSM8K, MATH-500 reportados en el modelo base).
- Comprension de contexto largo: 64K tokens, con 100% en la prueba Needle-in-a-Haystack a 64K segun el modelo base.
- Soporte de cuantizacion GGUF para despliegue en llama.cpp, Ollama y LM Studio.
- No se mencionan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Asistentes de atencion al cliente con acceso a herramientas: el modelo puede gestionar conversaciones multi-turno y invocar funciones (consultas a bases de datos, gestion de tickets) gracias a su soporte de tool calling y su ventana de 64K tokens, que permite mantener historiales largos.
- Automatizacion de flujos agenticos en local: con cuantizacion Q4_K_M (5,3 GB) puede ejecutarse en una GPU de 8 GB, lo que permite desplegar agentes de razonamiento en estaciones de trabajo sin depender de la nube.
- Generacion y revision de codigo asistida por herramientas: el modelo puede integrarse en pipelines de CI/CD como agente que invoca linters, ejecuta pruebas o consulta documentacion mediante function calling.
- Analisis de documentos largos: con 64K tokens de contexto y 100% en Needle-in-a-Haystack a 64K, es adecuado para resumir o extraer informacion de contratos, informes o expedientes extensos.
- Razonamiento matematico y resolucion de problemas: los resultados reportados en el modelo base (90,98% en GSM8K, 69,40% en MATH-500) lo hacen util para tutoria automatica o validacion de calculos.
- Prototipado rapido de agentes en LM Studio u Ollama: la disponibilidad de GGUF con plantilla de chat corregida permite probar flujos agenticos en local con una sola linea de comando.
- Evaluacion de llamadas a funciones en entornos de investigacion: el 90,22% en BFCL v3 (900 pruebas) reportado en el modelo base lo convierte en candidato para experimentos de tool calling reproducibles en hardware de consumo.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base `AjelixAI/prelude-9b-agent` en BF16, segun la model card del modelo original:

| Benchmark | Resultado |
|---|---|
| MMLU (5-shot) | 70,40% |
| GSM8K | 90,98% |
| MATH-500 | 69,40% |
| BFCL v3 (900 pruebas) | 90,22% |
| Needle-in-a-Haystack (64K) | 100% |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q4_K_M requiere 8 GB de GPU (o 16 GB en Apple Silicon); Q6_K requiere 12 GB de GPU (o 16 GB en Apple Silicon); Q8_0 requiere 16 GB o mas de GPU (o 24 GB o mas en Apple Silicon).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano de VRAM, Q4_K_M cabe en GPUs de 8 GB, Q6_K en 12 GB y Q8_0 en 16 GB o superiores.
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M a partir de 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y LM Studio, segun la model card.
- Parametros de muestreo recomendados para modo razonamiento: temperatura 0,6, top-p 0,95, top-k 20 y presence penalty 0,3; se advierte de evitar temperatura 0,0 (decodificacion greedy) porque puede inducir bucles en las etiquetas think.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prelude-9B-Agent (GGUF) | 9,09B | 64K | Apache 2.0 | GGUF | Finetune de Qwen3 orientado a agentes y tool calling |
| Qwen3-8B | ~8B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base de la familia; referencia natural |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Alternativa generalista de tamano similar |

La comparativa se limita a los datos disponibles; no se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada para realizar una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un finetune de Qwen3 entrenado principalmente en ingles, es esperable un sesgo hacia el ingles y la cultura anglosajona.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; como todo modelo de 9B, existe riesgo en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles (`en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas. El contexto maximo es de 64K tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: en modo razonamiento, la decodificacion greedy (temperatura 0,0) puede provocar bucles en las etiquetas think; se recomienda usar los parametros de muestreo indicados o desactivar `enable_thinking` para respuestas de baja latencia.
- La model card de la version GGUF indica que se han parcheado los metadatos del tokenizer; si se usa una herramienta distinta de llama.cpp, Ollama o LM Studio, conviene verificar que los tokens especiales se interpretan correctamente.
- Los benchmarks reportados corresponden al modelo base en BF16; las versiones cuantizadas pueden presentar degradacion no cuantificada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/AjelixAI/prelude-9b-agent-GGUF
- Repositorio Hugging Face (modelo base): https://huggingface.co/AjelixAI/prelude-9b-agent
- Sitio web del autor: https://ajelix.com
