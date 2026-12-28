# ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M-GGUF es un repositorio de pesos cuantizados en formato GGUF del modelo empero-ai/Qwythos-9B-Claude-Mythos-5-1M, publicado por ggufvault el 14 de diciembre de 2026. La cuantizacion se ha realizado con llama.cpp mediante K-Quants estaticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M) para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente tiene 8.953.803.264 parametros (la model card del repositorio indica 9,41B) y usa la arquitectura Qwen3_5ForConditionalGeneration, segun los metadatos de la conversora. Su linaje ascendente es Qwen/Qwen3.5-9B y ha recibido ajuste supervisado (SFT) y una orientacion "uncensored" segun los tags del repositorio. Se anuncia con compatibilidad para razonamiento, function calling y tool use.

La relevancia actual del repositorio radica en que permite ejecutar en hardware de consumo un modelo de ~9B con supuesta ventana de contexto de 1M tokens (segun el tag "1M-context"), sin depender de API remotas, bajo licencia Apache 2.0. No obstante, la informacion disponible no contiene detalles de arquitectura interna, regimen de entrenamiento, benchmarks ni especificaciones verificables de contexto diferente de la etiquetacion del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformers); base ascendente Qwen3.5-9B |
| Parametros totales | 8.953.803.264 (metadatos del Hub); 9,41B citado en la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens segun tag "1M-context" del repositorio; no disponible como dato oficial en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos con llama.cpp); variantes iMQuant en repositorio aparte (IQ4_NL, IQ4_XS, IQ3_M) |
| Idiomas soportados | Ingles (tag "en"); no se listan otros en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI); chat template Jinja2 embebido en tokenizer.chat_template |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base; la model card solo indica el identificador Qwen3_5ForConditionalGeneration, propio de la familia Qwen3.5, y la procedencia a partir de Qwen/Qwen3.5-9B. Los tags sugieren que el modelo incorpora plantilla de chat con soporte de razonamiento (etiquetas think en el formato ChatML) y que ha pasado por SFT, pero no se detalla si hubo RLHF, DPO u otra fase de postenteramiento, ni el numero de tokens de entrenamiento.

La informacion especifica del procedimiento de cuantizacion es contemporanea: se ha usado el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid, que mezcla chat multi-turno, calling de herramientas, razonamiento aritmetico y codigo), combinando Bartowski calibration_datav5.txt con teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca, con "--chunks 40" y "--chunk 512" (~20.480 tokens de calibracion). La plantilla de chat ChatML se copy de la repositorio base (7.950 caracteres). El sistema de identidad definido en la plantilla indica que el modelo se presenta como Qwythos, creado por Empero AI.

## Capacidades

- Generacion de texto conversacional bajo plantilla ChatML (Qwen / Thinking-Ready).
- Razonamiento y chain-of-thought segun los tags "reasoning" y el soporte de plantilla con modo thinking.
- Function calling y tool use: la model card incluye una variante de prompt con bloque de herramientas y llamadas tipo `<tool_call>` (estructura JSON con "name" y "arguments").
- Soporte de agentes y razonamiento multistep implicito por la combinacion de reasoning y tool calling, aunque no se describe un protocolo especifico de agentes.
- Razonamiento matematico y generacion de codigo segun el corpus de calibracion citado (GSM8K, instrucciones de Python); no se aportan resultados que lo cuantifiquen.
- Posible capacidad multimodal (imagenes y video) en la plantilla: el chat template embebido contempla tokens `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`. Esto no se acompana de una descripcion explicita de la arquitectura ni de resultados en la informacion disponible.
- Multilinguismo: limitado al ingles segun la model card.
- Variante "uncensored" declarada en los tags (no se documenta el metodo de desbloqueo).

## Casos de uso

- Atencion al cliente local sin API: el modelo puede gestionar conversaciones multi-turno con ventana de contexto amplia (hasta 1M tokens segun el tag), lo que permite insertar historiales completos y documentos de politicas sin trocear. Adecuado en despliegues con requisitos de privacidad.
- Asistente de programacion en entorno de escritorio: la plantilla ChatML admite bloques de llamadas a herramientas y el corpus de calibracion incluye codigo Python, por lo que puede usarse en flujos de autocompletado y generacion de funciones en editores como LM Studio o Jan.
- Automatizacion de analisis de documentos largos: con 1M tokens teoricos, se pueden pasar informes anuales, expedientes o manuales extensos y pedir resumenes o extraccion estructurada; al ser GGUF Q4_K_M, el coste de memoria se reduce a un rango asumible en un equipo workstation.
- Orquestacion de agentes con llamadas a herramientas: compagina el bloque de function calling con el modo thinking, util para pipelines donde el modelo propone una llamada a API, verifica el resultado y decide el siguiente paso en un bucle controlado por el orquestador.
- Chat de razonamiento en local para investigadores: permite comparar el comportamiento de una variante SFT-uncensored frente a modelos oficiales, sin salida de datos, con cuantizacion Q6_K o Q8_0 para minimizar perdida de precision.
- Pruebas de benchmarking de cuantizaciones: los distintos niveles (Q4_K_M, Q5_K_M, Q6_K, Q8_0) permiten medir la degradacion en tareas de codigo y matematicas usando el mismo modelo, dado que la calibracion emplea GSM8K y code instructions.
- Integracion en despliegues tipo Open WebUI/Ollama para entornos fuera de linea: al ser GGUF con chat template Jinja2 embebido, la carga es directa con `ollama run` o `llama-server` sin conversion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara un corpus de calibracion (bartowski_v6) pero no aporta puntuaciones de MMLU, HumanEval, GSM8K u otras pruebas especificas. Tampoco se incluyen comparativas de latencia ni throughput en distintos cuantizados.

## Requisitos de hardware

- VRAM estimada (inferencia, sin caching de contexto KV): un modelo de ~9B en Q8_0 ocupa aproximadamente 9,5-10 GB; Q6_K en torno a 7,5-8 GB; Q5_K_M alrededor de 6,5-7 GB; Q4_K_M entorno a 5,5-6 GB. A esto hay que anadir el espacio del cache KV que, con contexto muy largo (hasta 1M tokens teoricos), puede crecer de forma sustancial dependiendo de la implementacion.
- GPU recomendadas: tarjetas de 24 GB (RTX 4090, RTX 3090, A10G, L4 de 24 GB) para Q8_0/Q6_K con margen para contexto moderado; tarjetas de 16 GB (RTX 4080, A4000) para Q5_K_M/Q4_K_M; A100 40/80 GB o H100 para contexto muy largo y concurrencia.
- GPU de consumo: cabe en RTX 4090, 3090 y, con cuantizacion Q4_K_M y contexto reducido, en RTX 4070 Ti/4080 (16 GB). Para tarjetas de 12 GB solo es viable con Q4_K_M y contextos cortos; en 8 GB no cabe una carga completa con contexto util.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, Jan, Open WebUI; en servidores puede servirse via llama.cpp o vLLM si se convierte a otro formato, aunque la informacion proporcionada solo menciona GGUF + llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M-GGUF (este) | 8.953.803.264 (9,41B citado) | 1M (segun tag, no oficial) | Apache 2.0 | GGUF K-Quants (Q4_K_M a Q8_0) |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M (base) | ~9B | no disponible | Apache 2.0 | Original (transformers) |
| Qwen/Qwen3.5-9B (linaje) | no disponible | no disponible | no disponible | Original |
| ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF (hermano) | mismo base | mismo | Apache 2.0 | GGUF con iMQuant (IQ4_NL, IQ4_XS, IQ3_M) |

La informacion no permite comparar rendimiento ni transformer con alternativas equivalentes de otros fabricantes; las unicas diferencias documentadas son el nivel y metodo de cuantizacion y la repositorio de calibracion.

## Limitaciones y advertencias

- Sesgos conocidos no documentados; la variante "uncensored" sugiere restricciones de seguridad reducidas, lo que aumenta el riesgo de contenido inapropiado en produccion.
- Riesgo de alucionacion: no hay evaluaciones que cuantifiquen la fiabilidad; el modelo es SFT sobre un base de 9B y las tareas de razonamiento largo suelen degradarse.
- Contexto de 1M: el tag "1M-context" no se acompana de especificaciones tecnicas ni de evidencia de que el modelo mantenga calidad con secuencias muy largas; el coste del cache KV puede hacer inviable este regimen en hardware de consumo.
- Idiomas: se declara solo ingles. El uso en castellano no esta garantizado.
- Licencia Apache 2.0: permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso; no se han documentado restricciones adicionales.
- Plantilla multimodal en el tokenizer (imagenes y video): no se indica la existencia real de projector de vision ni de pesos asociados en este repositorio; no debe asumirse capacidad multimodal efectiva.
- Parametros discrepantes: los metadatos del Hub indican 8.953.803.264 parametros frente a los 9,41B citados en la model card; conviene verificar antes de planificar recursos.
- El repositorio es una cuantizacion de terceros (ggufvault) y no ha sido auditado por el autor original; pueden existir variaciones respecto del base por la perdida propia de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Repositorio de cuantizaciones alternativas (iMQuant): https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF
- Linaje ascendente (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
