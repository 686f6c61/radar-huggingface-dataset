# ggufvault/gemma-4-E2B-GGUF

## Resumen

gemma-4-E2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal google/gemma-4-E2B, publicada por el usuario ggufvault. Se trata de un modelo image-text-to-text (any-to-any) de arquitectura Gemma4ForConditionalGeneration, pensado para ejecucion local mediante llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF. El repositorio ofrece cuatro cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal mmproj necesario para el procesamiento de imagenes.

El modelo base cuenta con aproximadamente 5,12 mil millones de parametros segun la model card (los metadatos del Hub registran 4.647.450.147 parametros de pesos completos), y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 17,9 GB e incluye variantes que van desde 4,09 GB (Q4_K_M) hasta 4,96 GB (Q8_0), lo que permite desplegarlo en GPUs de consumo con 6-8 GB de VRAM.

Su relevancia actual radica en que facilita el uso local de un modelo multimodal de la familia Gemma 4 con soporte de vision, tool calling y un formato de prompt especifico (Gemma 4 Turn Format), sin necesidad de infraestructura en la nube. Las cuantizaciones se han calibrado con un corpus hibrido multi-dominio (chat, tool calling, codigo y chain-of-thought matematico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 5,12B segun model card (4.647.450.147 en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo de Ollama usa num_ctx 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variantes IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Gemma4ForConditionalGeneration, un transformer multimodal que combina un modelo de lenguaje con un codificador visual y un proyector (mmproj) para tareas image-text-to-text y any-to-any. Los archivos GGUF se generaron con llama.cpp y se acompanan de un proyector multimodal que permite pasar imagenes al modelo en runtimes como llama-mtmd-cli o llama-server.

Las cuantizaciones se calibraron con el corpus bartowski_v6 (GGUFVault v6 Hybrid), que mezcla chat multi-turno, function/tool calling, chain-of-thought matematico y fragmentos de codigo. La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parametros de calibracion de 40 chunks de 512 tokens (aproximadamente 20.480 tokens). Los valores por defecto de generacion del modelo base son temperature=1.0, top_p=0.95 y top_k=64. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text, any-to-any).
- Procesamiento de imagenes mediante el proyector mmproj integrado en el flujo de llama.cpp.
- Soporte de tool calling y function calling nativo (se recomienda activar --jinja en llama-server).
- Capacidades de codigo y matematicas, reforzadas por el corpus de calibracion que incluye GSM8K y Python code instructions.
- Formato de prompt Gemma 4 Turn Format con tokens de parada `<turn|>` y `<eos>`.
- Compatibilidad con endpoints OpenAI (endpoints_compatible) para integrarse en Open WebUI, LM Studio y llama-swap.
- Modo de razonamiento chain-of-thought segun la composicion del corpus de calibracion (no se detalla en la model card si existe un modo thinking explicito).

## Casos de uso

- Asistente multimodal local: el modelo puede responder preguntas sobre imagenes (capturas de pantalla, diagramas, fotos) ejecutandose en una GPU de consumo con la cuantizacion Q4_K_M (4,09 GB), gracias al proyector mmproj incluido.
- Atencion al cliente con contexto visual: integrado via llama-server con --jinja, puede gestionar conversaciones multi-turno con imagenes adjuntas y tool calling para consultar sistemas internos.
- Generacion y revision de codigo en local: el corpus de calibracion incluye instrucciones de codigo Python, lo que permite usar el modelo en tareas de autocompletado y explicacion de codigo sin enviar datos a la nube.
- Automatizacion de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados mediante el pipeline image-text-to-text en un flujo Ollama o LM Studio.
- Agente con tool calling en pipelines internos: el soporte de function calling con --jinja permite conectar el modelo a APIs y herramientas en entornos con requisitos de privacidad.
- Prototipado rapido de aplicaciones any-to-any: la compatibilidad con endpoints OpenAI y Open WebUI permite sustituir un endpoint en la nube por el modelo local sin reescribir la aplicacion.
- Educacion y tutoria matematica: el entrenamiento de calibracion con GSM8K sugiere buen comportamiento en problemas aritmeticos de varios pasos, util para asistentes de estudio offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion y las recomendaciones de cuantizacion, sin cifras de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: Q8_0 ~6,1 GB, Q6_K ~5,5 GB, Q5_K_M ~5,2 GB, Q4_K_M ~5,0 GB (incluyendo overhead del runtime).
- Cabe en GPUs de consumo con 6-8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090) usando Q4_K_M o Q5_K_M; Q8_0 requiere al menos 8 GB.
- GPUs de datacenter (A100, H100) no son necesarias; el modelo esta pensado para despliegue local.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli, llama-server), Ollama (Modelfile incluido), LM Studio, Jan, Open WebUI, llama-swap.
- Comando de ejemplo: `llama-mtmd-cli -hf ggufvault/gemma-4-E2B-GGUF:Q4_K_M --mmproj-auto -ngl 99`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-GGUF | 5,12B | no disponible | Apache 2.0 | GGUF + mmproj | Cuantizaciones K-quant, vision, tool calling |
| google/gemma-4-E2B | 5,12B | no disponible | Apache 2.0 | safetensors (base) | Modelo original sin cuantizar |
| ggufvault/gemma-4-E2B-i1-GGUF | 5,12B | no disponible | Apache 2.0 | GGUF (iQuants) | Variantes IQ4_NL, IQ4_XS, IQ3_M |
| Otros modelos multimodales de ~5B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al tratarse de un modelo de la familia Gemma, cabe esperar sesgos heredados del entrenamiento del modelo base.
- Riesgo de alucinacion: presente como en cualquier LLM; las cuantizaciones Q4_K_M y Q5_K_M pueden incrementar ligeramente los errores frente a Q8_0.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la model card; la configuracion de ejemplo de Ollama limita num_ctx a 8192.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base google/gemma-4-E2B y sus terminos de uso.
- Las cuantizaciones K-quant estaticas pueden degradar el rendimiento en tareas de razonamiento y codigo; la model card recomienda Q6_K o Q5_K_M para maximizar calidad.
- El proyector mmproj es necesario para el procesamiento de imagenes; sin el, el modelo solo funciona como LLM de texto.
- El formato de prompt Gemma 4 Turn Format es obligatorio; usar otro formato puede degradar las respuestas.
- Los valores de calibracion (20.480 tokens) son reducidos, lo que puede afectar la fidelidad de las cuantizaciones mas agresivas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de iQuants: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF/resolve/main/gemma-4-E2B-Q4_K_M.gguf
