# ggufvault/gemma-4-E2B-GGUF

## Resumen

`ggufvault/gemma-4-E2B-GGUF` es una recopilación de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo multimodal `google/gemma-4-E2B`, generadas con llama.cpp por el usuario ggufvault. El modelo base pertenece a la familia Gemma 4 de Google y su arquitectura declarada es `Gemma4ForConditionalGeneration`, con pipeline `image-text-to-text`, lo que indica que acepta entradas de texto e imagen y produce texto.

El repositorio está pensado para despliegue local en runtimes compatibles con GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) e incluye proyector multimodal (`mmproj`) para el procesamiento de imágenes. La cuantización Q4_K_M (4,09 GB) es la opción recomendada por el autor como equilibrio entre calidad y consumo de memoria, mientras que Q8_0 (4,96 GB) se presenta como la máxima fidelidad práctica.

El interés actual de esta ficha reside en que permite ejecutar un modelo multimodal de la familia Gemma 4 en hardware de consumo con cuantizaciones de 4 a 5 bits, algo relevante para desarrolladores que necesitan capacidades de visión y texto en local sin depender de APIs externas. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, texto e imagen) |
| Parametros totales | 4.647.450.147 segun metadatos del Hub; 5,12B segun la model card del cuantizador |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el Modelfile de ejemplo usa `num_ctx 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); variantes IQ4_NL, IQ4_XS, IQ3_M en repo separado `ggufvault/gemma-4-E2B-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4ForConditionalGeneration`, una arquitectura de tipo transformer condicional para generacion multimodal. El repositorio no documenta detalles internos del modelo base (numero de capas, dimensiones de atencion, mecanismo de atencion, ni si emplea tecnicas como atencion lineal o decodificacion especulativa), por lo que esos datos deben considerarse no disponibles en esta fuente.

Respecto al proceso de cuantizacion, el autor indica que se empleo llama.cpp con cuantizacion estatica K-Quants y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo. Los parametros de calibracion reportados son `--chunks 40` y `--chunk 512`, equivalentes a unos 20.480 tokens de calibracion. No se documenta informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto e inferencia multimodal de imagen a texto (pipeline `image-text-to-text`, etiqueta `any-to-any`).
- Procesamiento de imagenes mediante archivo `mmproj` en llama.cpp (`llama-mtmd-cli --mmproj-auto`).
- Soporte de tool calling nativo mediante `--jinja` en `llama-server` y formato de turno Gemma 4.
- Conversacion multi-turno con formato de prompt especifico (`<|turn>system`, `<|turn>user`, `<|turn>model`) y tokens de parada `<turn|>` y `<eos>`.
- Razonamiento matematico y generacion de codigo, segun la composicion del corpus de calibracion (GSM8K y Python code instructions).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local: el modelo puede recibir una imagen y una pregunta en texto para describir contenido, responder preguntas sobre capturas de pantalla o extraer informacion de fotografias, ejecutandose en llama.cpp con `mmproj` y cuantizacion Q4_K_M en una GPU de consumo de 8 GB.
- Atencion al cliente con soporte de imagenes: integrado via `llama-server` con API compatible con OpenAI, permite gestionar conversaciones multi-turno donde el usuario adjunta imagenes (por ejemplo, tickets o productos defectuosos) y el modelo responde en texto.
- Generacion de codigo asistida en local: el corpus de calibracion incluye instrucciones de codigo Python y el formato admite tool calling con `--jinja`, lo que permite integrarlo en editores o pipelines de CI/CD que necesiten un modelo pequeno ejecutandose sin conexion.
- Razonamiento matematico en entornos sin red: el modelo fue calibrado con GSM8K, por lo que es adecuado para resolver problemas aritmeticos de varios pasos en aplicaciones educativas o de analisis offline.
- Automatizacion de agentes con function calling: la combinacion de formato de turno Gemma 4, tokens de parada definidos y soporte `--jinja` permite construir agentes que invocan herramientas locales en flujos multi-paso.
- Despliegue en portatiles y estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs consumer de 6 a 8 GB y en RAM de sistema, lo que facilita prototipado y demos sin infraestructura cloud.
- Procesamiento de documentos con imagenes: al aceptar imagen y texto, puede usarse para resumir o clasificar capturas de documentos escaneados en un flujo local con Open WebUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion y las recomendaciones de cuantizacion, sin cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card del cuantizador:
  - Q8_0: 4,96 GB de pesos, ~6,1 GB minimos.
  - Q6_K: 4,51 GB de pesos, ~5,5 GB minimos.
  - Q5_K_M: 4,29 GB de pesos, ~5,2 GB minimos.
  - Q4_K_M: 4,09 GB de pesos, ~5,0 GB minimos.
- GPU recomendadas: no se especifican modelos concretos en la informacion; por el tamano de pesos, cabe en GPUs consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter como A100 o H100 sin problema, aunque no se documenta rendimiento especifico.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_M a Q8_0 en tarjetas de 6 a 8 GB, siempre que se reserve memoria para el proyector multimodal y el contexto.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (Modelfile incluido), LM Studio, Jan, Open WebUI y llama-swap. El autor proporciona ejemplos de configuracion para todos ellos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-GGUF | ~4,65B (metadatos) / 5,12B (card) | no disponible | apache-2.0 | GGUF | Cuantizaciones Q4_K_M a Q8_0 con mmproj |
| google/gemma-4-E2B | no disponible | no disponible | apache-2.0 (segun repo derivado) | safetensors (original) | Modelo base multimodal |
| ggufvault/gemma-4-E2B-i1-GGUF | no disponible | no disponible | apache-2.0 | GGUF | Variantes I-Quant (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no se reporta evaluacion especifica; como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente en tareas de vision con imagenes ambiguas.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue mas alla de lo que indique el modelo base.
- Longitud de contexto: no disponible; el ejemplo de Ollama fija `num_ctx 8192`, pero no se confirma el maximo real del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `google/gemma-4-E2B` en su repositorio original antes de desplegar en produccion.
- Discrepancia en el numero de parametros: los metadatos del Hub indican 4.647.450.147 y la model card del cuantizador indica 5,12B; conviene contrastar con el repositorio base.
- El proyector multimodal (`mmproj`) debe descargarse y cargarse correctamente; sin el, las capacidades de vision no funcionan.
- Los archivos GGUF pueden estar divididos en shards (`00001-of-0000N.gguf`); hay que descargar todos y pasar solo el primer shard al runtime.
- El repositorio tiene 0 likes y 1.683 descargas en el momento de la consulta; es un cuantizador de terceros, no oficial de Google.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variantes I-Quant: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF/resolve/main/gemma-4-E2B-Q4_K_M.gguf
