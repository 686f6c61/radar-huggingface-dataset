# infosave/SmolLM2-360M-Instruct-Turbo-cmf

## Resumen

SmolLM2-360M-Instruct-Turbo-cmf es una cuantización del modelo SmolLM2-360M-Instruct de Hugging Face, empaquetada en formato CMF (Cortiq Model Format) por el usuario infosave. El modelo base es un transformer de 360 millones de parámetros entrenado para chat en inglés, y esta versión está optimizada para ejecutarse en servidores con poca memoria mediante el motor de inferencia Cortiq, escrito en Rust sin dependencias de Python ni de frameworks de machine learning.

La innovación principal de esta ficha es la gestión de la memoria del KV cache: en CPU, una conversación de 7 000 tokens ocupa 567 MB en total (incluidos los pesos), frente a 1,07 GB con el KV cache completo, y genera a 93,2 tok/s frente a 44,6 tok/s en 8 vCPU. Se ofrecen dos cuantizaciones: q8_2f (8 bits, 366 MB, perplejidad 11,14 en WikiText-2) y q4tp (4 bits con GPTQ y embeddings en 8 bits, 214 MB, perplejidad 11,86). Los pesos originales dan 11,11 en el mismo texto.

El modelo es relevante para despliegues de bajo consumo en CPU, entornos edge y servidores sin GPU, donde el coste de memoria del contexto largo es el factor limitante. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parametros totales | 360 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 5 950 tokens verificados en pruebas; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q8_2f (8 bits, por defecto) y q4tp (4 bits con GPTQ, embeddings en 8 bits) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model Format) |

## Arquitectura y entrenamiento

El modelo base SmolLM2-360M-Instruct es un transformer decoder-only de 360 millones de parámetros desarrollado por Hugging Face, entrenado para generación de texto y conversación en inglés. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden a la model card original de SmolLM2, no incluida en la documentación de esta cuantización.

La aportación técnica de esta versión es el formato CMF y el motor Cortiq: un runtime en Rust que implementa una gestión del KV cache con memoria acotada en CPU, de modo que el contexto largo no crece de forma lineal con el número de tokens. En GPU (Metal, CUDA, Vulkan) el mismo fichero se ejecuta con el KV cache completo. El formato incluye verificación de integridad mediante SHA-256 y soporte de decodificación greedy y plantilla de chat propia del modelo.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento básico y respuesta a preguntas factuales (por ejemplo, símbolo químico del oro).
- Generación de código sencillo, como funciones Python (verificación de números primos).
- Clasificación de sentimiento y reformulación de texto (estilo formal).
- Recuperación de información insertada en contextos largos (pass keys, códigos de acceso) en textos de hasta 5 950 tokens.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`).
- Soporte de streaming de respuestas.
- Multichat concurrente con pesos compartidos (`CMF_SERVE_SLOTS`).
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Servidor de chat de bajo consumo en CPU: el modelo atiende conversaciones multi-turno en 567 MB de RAM para 7 000 tokens, adecuado para VPS pequeños o dispositivos edge sin GPU.
- Extracción de datos en documentos largos: recupera códigos, contraseñas y pass keys ocultos en textos de 2 000 a 5 950 tokens (39 de 48 encontrados), útil para pipelines de procesamiento de documentos.
- Clasificación de sentimiento en atención al cliente: responde de forma fiable a reseñas y comentarios cortos, integrándose vía API compatible con OpenAI.
- Reformulación y edición de texto: convierte mensajes informales en registros formales, aplicable a herramientas de comunicación interna.
- Generación de código auxiliar: produce funciones Python sencillas y explicaciones, apropiado para asistentes de documentación o snippets en entornos con recursos limitados.
- Servicio multiusuario ligero: con `CMF_SERVE_SLOTS=4`, cuatro chats simultáneos de 5 950 tokens ocupan 1,03 GB en total, lo que permite desplegar un endpoint de chat en hardware modesto.
- Resumen de informes: procesa ficheros de texto completos mediante `--prompt-file` o la API y devuelve resúmenes en streaming.

## Benchmarks y rendimiento

| Metrica | q8_2f | q4tp | Pesos originales |
|---|---:|---:|---:|
| Perplejidad WikiText-2 (4 096 tokens, KV completo) | 11,14 | 11,86 | 11,11 |
| Tamano de pesos | 366 MB | 214 MB | no disponible |
| Tokens por segundo en CPU (8 vCPU) | 93,2 | no disponible | 44,6 (referencia con KV completo) |
| Memoria total, 7 000 tokens en CPU | 567 MB | no disponible | 1,07 GB (KV completo) |
| Recuperacion de codigos ocultos (48 pruebas) | 39 encontrados | no disponible | 38 encontrados (KV completo) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 567 MB en CPU para 7 000 tokens con q8_2f; 1,03 GB para cuatro chats concurrentes de 5 950 tokens; 3,01 GB con KV cache completo en el mismo escenario.
- GPU recomendadas: no se especifican modelos concretos; el motor soporta Metal (macOS), CUDA (build con `--features cuda`) y Vulkan/DX12.
- Cabe en cualquier GPU consumer moderna y en CPU de 8 vCPU; no requiere GPU para funcionar.
- Opciones de despliegue: Cortiq CLI (`cargo install cortiq-cli`, versión 0.9.42 o superior) y servidor HTTP compatible con OpenAI. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 93,2 tok/s en CPU con 8 vCPU para q8_2f; sin datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| SmolLM2-360M-Instruct-Turbo-cmf (q8_2f) | 360 M | hasta 5 950 tokens verificados | Apache 2.0 | CMF | KV cache acotado en CPU, 567 MB a 7 000 tokens |
| SmolLM2-360M-Instruct (original) | 360 M | no disponible | Apache 2.0 | safetensors | Requiere framework Python; KV completo |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos en la informacion disponible |

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no soporta otros idiomas de forma fiable.
- Riesgo de alucinación inherente a un modelo de 360 M de parámetros; las respuestas factuales pueden ser incorrectas.
- Contexto nativo del modelo base no documentado en esta ficha; las pruebas se limitan a 5 950 tokens.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base SmolLM2.
- El servidor por defecto escucha en todas las interfaces y no verifica API key; debe restringirse con `--host 127.0.0.1` en producción.
- Dependencia del motor Cortiq (Rust) y del formato CMF; no es compatible con ecosistemas estándar como transformers, llama.cpp o vLLM.
- No se documentan capacidades de tool calling, agentes ni visión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/SmolLM2-360M-Instruct-Turbo-cmf
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio Cortiq/CMF: https://github.com/infosave2007/cmf
- Releases de Cortiq: https://github.com/infosave2007/cmf/releases
- Organización Hugging Face: https://huggingface.co/HuggingFaceTB
