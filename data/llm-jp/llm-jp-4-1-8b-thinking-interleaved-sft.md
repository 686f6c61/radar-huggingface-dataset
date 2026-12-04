# llm-jp/llm-jp-4.1-8b-thinking-interleaved-sft

## Resumen

llm-jp-4.1-8b-thinking-interleaved-sft es un modelo de lenguaje de 8.590 millones de parametros desarrollado por el Centro de Investigacion y Desarrollo de Grandes Modelos de Lenguaje del Instituto Nacional de Informatica de Japon (NII). Se trata de un checkpoint post-SFT (supervised fine-tuning, sin DPO) derivado de llm-jp-4.1-8b-thinking, y su rasgo distintivo es una modificacion en la plantilla de chat: en lugar de descartar el razonamiento previo del modelo entre llamadas a herramientas (drop-all), lo conserva dentro del mismo turno de bucle de herramientas (interleaved, `reasoning_history="toolloop"`).

La arquitectura es un transformer denso de 32 capas, tamano oculto 4.096 y 32 cabezas de atencion, con una longitud de contexto de 65.536 tokens. El modelo esta orientado a generacion de texto conversacional con capacidades de razonamiento y de llamada a herramientas, y declara soporte para ingles y japones, ademas de un amplio conjunto de lenguajes de programacion (C, C++, C#, Go, Java, JavaScript, Lua, PHP, Python, Ruby, Rust, Scala y TypeScript).

Su relevancia actual radica en que aborda un problema concreto de los agentes basados en modelos con modo de razonamiento: la perdida de planificacion entre pasos de un bucle de herramientas. Al mantener el razonamiento intermedio, el modelo puede continuar el plan que formulo antes de la primera llamada en lugar de rederivarlo en cada paso. La licencia Apache 2.0 y el soporte nativo en transformers y vLLM lo hacen apto para experimentacion y despliegue sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (misma arquitectura que llm-jp-4.1-8b-thinking) |
| Parametros totales | 8.590.200.832 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Capas | 32 |
| Tamano oculto | 4.096 |
| Cabezas de atencion | 32 |
| Parametros de embedding | 805.306.368 |
| Parametros no-embedding | 7.784.894.464 |
| Tokenizer | Unigram byte-fallback (llm-jp-tokenizer v4.0 alpha_2.1) |
| Tokens especiales de parada | `<|return|>` (id 2), `<|call|>` (id 13) |
| Tamano del repo | 17,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8B con 32 capas, dimension oculta de 4.096 y 32 cabezas de atencion, con un contexto de 65.536 tokens. Emplea un tokenizer Unigram con byte-fallback implementado sobre la libreria `huggingface/tokenizers`, con el vocabulario de llm-jp-tokenizer v4.0 (concretamente los ficheros de `hf/ver4.0/alpha_2.1`).

El entrenamiento consiste en un fine-tuning supervisado (SFT) sobre el modelo base llm-jp-4.1-8b-thinking. Segun la model card, el modelo base se afina dos veces con los mismos datos de SFT, el mismo orden de datos y los mismos hiperparametros; la unica diferencia entre ambas variantes es la plantilla de chat (drop-all frente a interleaved). Este checkpoint concreto no ha pasado por DPO, a diferencia de llm-jp-4.1-8b-thinking, que si es la version tras DPO. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica destacable es la gestion del historial de razonamiento mediante la opcion `reasoning_history` de la plantilla de chat. Con `"toolloop"`, el modelo conserva el razonamiento de cada turno de llamada a herramienta dentro del bucle actual; con `"none"` (drop-all) lo descarta. Tras una respuesta final, ambas variantes eliminan el razonamiento de ese turno, por lo que las conversaciones sin llamadas a herramientas se renderizan de forma identica. La plantilla esta disenada para ser compatible con el formato de respuesta OpenAI Harmony, si bien la tokenizacion directa con la libreria `openai-harmony` no esta soportada porque el tokenizer difiere.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento explicito con etiquetas think antes de emitir la respuesta o de invocar herramientas.
- Llamada a herramientas (tool calling / function calling) con tokens especiales dedicados: `<|call|>` para la invocacion y `<|return|>` para el fin de la respuesta.
- Razonamiento intercalado en bucles de herramientas: conserva el plan entre llamadas sucesivas del mismo turno, lo que permite continuar la planificacion en lugar de rederivarla.
- Generacion de codigo en C, C++, C#, Go, Java, JavaScript, Lua, PHP, Python, Ruby, Rust, Scala y TypeScript.
- Capacidades multilingues limitadas a ingles y japones.
- Compatibilidad con servidores compatibles con OpenAI, como vLLM, incluyendo el reenvio de mensajes de asistente con los campos `thinking`, `reasoning_content` o `reasoning`.
- Soporte de plantilla de chat configurable: `"toolloop"` (por defecto, el modo entrenado), `"none"` y `"keepall"` (este ultimo no fue usado en el entrenamiento).

## Casos de uso

- Agentes con bucles de herramientas multi-paso: el modelo mantiene el razonamiento entre llamadas sucesivas del mismo turno, de modo que puede continuar un plan de varias etapas (por ejemplo, buscar, leer y sintetizar) sin repetir el analisis en cada paso. Es el escenario para el que fue entrenado especificamente.
- Asistentes de codigo en produccion: con soporte para trece lenguajes de programacion y tool calling, puede integrarse en pipelines que invocan linters, compiladores o ejecutores de tests y conservar el hilo de razonamiento entre invocaciones.
- Atencion al cliente automatizada en japones e ingles: la ventana de 65.536 tokens permite gestionar conversaciones largas con historial extenso y llamadas a sistemas internos (consulta de pedidos, estado de cuentas) conservando el contexto del razonamiento previo.
- Automatizacion de tareas con APIs externas: el modelo emite llamadas estructuradas mediante `<|call|>` y acepta los resultados devueltos, lo que encaja en orquestadores compatibles con OpenAI que gestionen el bucle de herramientas.
- Investigacion sobre gestion de contexto en agentes: al existir dos variantes identicas salvo por la plantilla de chat (drop-all e interleaved), sirve como caso controlado para medir el impacto de conservar o descartar el razonamiento intermedio.
- Procesamiento de documentacion tecnica bilingue (ja/en): resumen, extraccion y reescritura de documentos largos gracias al contexto de 65.536 tokens.
- Despliegue en infraestructura propia sin coste de licencia: la licencia Apache 2.0 permite uso comercial, modificacion y redistribucion sin royalties.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 17,2 GB solo para los pesos, mas overhead de activaciones y cache KV, lo que situa el requisito practico en torno a 20-24 GB.
- Cuantizacion a 8 bits: aproximadamente 8,6 GB de pesos; a 4 bits, en torno a 4,3 GB, si bien la model card no detalla los tipos de cuantizacion soportados ni publica pesos GGUF.
- GPU profesionales recomendadas: A100 (40/80 GB) o H100 para despliegues con contexto largo, ya que la cache KV a 65.536 tokens con 32 capas y 32 cabezas es el principal consumidor de memoria.
- GPU de consumo: cabe en tarjetas con 24 GB (RTX 3090, RTX 4090) en BF16, y en tarjetas de 8-12 GB con cuantizacion agresiva, aunque con contexto reducido.
- Opciones de despliegue: transformers (soporte nativo), vLLM (documentado en la model card con `vllm serve` y `--default-chat-template-kwargs`), y TGI por los tags del repositorio. No se documenta soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque diferencial |
|---|---|---|---|---|
| llm-jp-4.1-8b-thinking-interleaved-sft | 8,59 B | 65.536 | Apache 2.0 | Razonamiento intercalado en bucles de herramientas (SFT) |
| llm-jp-4.1-8b-thinking | 8,59 B | 65.536 | Apache 2.0 | Misma base tras DPO; descarta el razonamiento previo (drop-all) |
| llm-jp-4.1-8b-thinking-sft | 8,59 B | 65.536 | Apache 2.0 | Misma base, solo SFT, plantilla drop-all |

La comparacion con modelos de otros fabricantes en la misma franja de 8B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; la model card incluye una seccion de riesgos y limitaciones que aparece truncada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es inherente a los modelos generativos de esta escala.
- Cobertura idiomatica limitada: solo ingles y japones declarados; el rendimiento en castellano no esta garantizado.
- La plantilla de chat esta pensada para el formato OpenAI Harmony, pero la tokenizacion directa con la libreria `openai-harmony` no funciona; es obligatorio usar el tokenizer incluido en el repositorio.
- El modo `reasoning_history="keepall"` es aceptado por la plantilla pero el modelo no fue entrenado con el, por lo que su comportamiento no esta validado.
- En revisiones del repositorio anteriores al 2026-12-02 la plantilla por defecto era `"none"`; con esas revisiones hay que pasar `reasoning_history="toolloop"` explicitamente para obtener el comportamiento entrenado.
- En un bucle de herramientas es necesario reenviar al modelo el razonamiento de cada turno de llamada; omitirlo degrada el comportamiento respecto al entrenamiento.
- Al ser un checkpoint solo SFT (sin DPO), cabe esperar una alineacion inferior a la de la variante con DPO en cuanto a seguimiento de instrucciones y formato.
- Licencia Apache 2.0: sin restricciones para uso comercial, pero conviene revisar la seccion de riesgos de la model card original, que no esta completa en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-interleaved-sft
- Modelo base con DPO: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Variante solo SFT (drop-all): https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-sft
- Cookbook de LLM-jp-4: https://github.com/llm-jp/llm-jp-4-cookbook
- Tokenizer llm-jp v4.0 alpha_2.1: https://github.com/llm-jp/llm-jp-tokenizer/tree/feature/context-management/hf/ver4.0/alpha_2.1
- Tokenizer llm-jp v4.0 alpha_2.0: https://github.com/llm-jp/llm-jp-tokenizer/tree/feature/context-management/hf/ver4.0/alpha_2.0
- Centro de I+D de Grandes Modelos de Lenguaje (LLMC): https://llmc.nii.ac.jp/
- Instituto Nacional de Informatica de Japon: https://www.nii.ac.jp/en/
- Libreria huggingface/tokenizers: https://github.com/huggingface/tokenizers
