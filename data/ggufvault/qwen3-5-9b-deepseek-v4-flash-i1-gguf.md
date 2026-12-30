# ggufvault/Qwen3.5-9B-DeepSeek-V4-Flash-i1-GGUF

## Resumen

Qwen3.5-9B-DeepSeek-V4-Flash-i1-GGUF es la cuantizacion GGUF con calibracion iMatrix (variantes IQ4_NL e IQ4_XS) del modelo Jackrong/Qwen3.5-9B-DeepSeek-V4-Flash, publicada por ggufvault con fecha 30 de diciembre de 2026. El modelo base es un transformer multimodal de 9.197.093.888 parametros (9,65 B segun la model card) que combina la arquitectura Qwen3.5 con una destilacion SFT de trazas de razonamiento de larga cadena (long-CoT) provenientes de DeepSeek-V4-Flash, entrenadas sobre el conjunto de datos DeepSeek-V4-Distill-8000x de 8.000 muestras.

El repositorio proporciona pesos GGUF listos para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con el chat template de tipo ChatML (Qwen, compatible con modo pensamiento) incrustado en cada archivo GGUF (4.047 caracteres) y un proyector multimodal mmproj para procesamiento de imagen y texto. La licencia Apache 2.0 y el tamano de 9 B lo situan en un rango ejecutable en GPU de consumo con cuantizaciones de 4 bits, lo que lo convierte en una opcion practica para inferencia local con capacidad de razonamiento y vision.

No hay apenas senales de adopcion: 0 descargas y 0 likes en el momento de la consulta, y el repositorio se creo el mismo dia de la consulta, lo que sugiere una publicacion recien subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 9.197.093.888 (9,65 B; segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, via llama.cpp con mmproj); versións Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj para vision) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con proyector de vision (mmproj) para entrada de imagenes. Sobre la base `unsloth/Qwen3.5-9B`, el autor del modelo original (Jackrong) aplico un SFT de destilacion a partir de trazas de razonamiento long-CoT de DeepSeek-V4-Flash, usando el dataset `Jackrong/DeepSeek-V4-Distill-8000x` (8.000 ejemplos). La model card y las etiquetas indican soporte de modo pensamiento (etiquetas think en el chat template) y formateo de tool calls con etiquetas `tool_call` y `tool_response`.

La cuantizacion i1-GGUF de ggufvault emplea calibracion iMatrix, que ajusta los importances de cada bloque del transformer antes de cuantizar a 4 bits (IQ4_NL e IQ4_XS), lo que en la practica permite cuantizaciones menos agresivas en codificadores de vision y componentes criticos. No se ha documentado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de cadena larga (long-CoT) en modo pensamiento.
- Capacidad multimodal: entrada de imagen y texto (pipeline image-text-to-text), con proyector mmproj incluido en el repositorio.
- Soporte de tool calling y function calling mediante etiquetas XML `<tool_call>` y `<tool_response>` segun el chat template embebido.
- Soporte de agentes y razonamiento en varios pasos (`multi_step_tool` en la plantilla Jinja).
- Multilingue: ingles, chino, coreano, japones, espanol y ruso.
- Compatibilidad con el formato ChatML de Qwen con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Casos de uso

- Asistente de atencion al cliente multimodal en local: el modelo puede procesar capturas de pantalla o fotos adjuntas por el usuario junto con el texto de la conversacion, gracias al proyector mmproj y al soporte ChatML multi-turno.
- Extraccion de informacion de documentos e imagenes en un pipeline privado: uso con llama.cpp u Ollama en una maquina sin acceso a la nube, con el modelo respondiendo preguntas sobre tablas o facturas escaneadas.
- Generacion de codigo en local con tool calling: integrable en un cliente que invoque funciones (por ejemplo, editores o scripts) usando las etiquetas `tool_call` que ya documenta el chat template.
- Razonamiento asistido con modo pensamiento: util para tareas de analisis, depuracion o resolucion de problemas algebraicos en las que el modelo produce una traza de razonamiento intermedia antes de la respuesta final.
- Agentes de varios pasos con retroalimentacion de herramientas: la plantilla Jinja soporta conversaciones donde el asistente encadena varias llamadas a funciones antes de dar una respuesta al usuario.
- Asistencia multilingue (ingles, espanol, ruso, japones, coreano, chino) en entornos con recursos limitados: 9 B parametros y 4 bits permiten desplegar en una GPU de consumo para atender consultas en varios idiomas sin salir a la nube.
- Educacion y prototipado academico: ejecucion en portatiles o estaciones con GPU de 16 GB para estudiar tecnicas de destilacion long-CoT o comparar con el modelo base sin cuantizar.

## Benchmarks y rendimiento

La model card de este repositorio referencia las cifras del modelo base `Jackrong/Qwen3.5-9B-DeepSeek-V4-Flash`, pero los resultados aparecen solo como imagenes incrustadas en la model card (graficos de `dsv4_performance`, `Evaluation Report` y `Comparison Method`) y no como tablas numericas extraibles en la informacion disponible. Por ello no se presentan valores numericos concretos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB con cuantizacion IQ4_XS/IQ4_NL (4 bits) mas la cache KV y el proyector mmproj, dependiendo de la longitud de contexto configurada.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3080/3090 (10-24 GB) o superiores; para uso de servidor, A100 o H100, aunque el tamano del modelo no las exige.
- Compatible con GPU de consumo: si; encaja en GPUs de 8 GB (RTX 3060 8 GB, RTX 4060) si se reduce la ventana de contexto, y con comodidad en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) y superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card). No se menciona vLLM ni TGI para este repositorio, aunque el modelo base es compatible con transformers y la etiqueta `endpoints_compatible` aparece en los metadatos del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada. El repo pesa 12,6 GB, lo cual es coherente con varias cuantizaciones y el mmproj.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Razonamiento CoT | Disponibilidad |
|---|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-DeepSeek-V4-Flash-i1-GGUF (esta ficha) | 9,65 B | no disponible | Apache 2.0 | si (mmproj) | si (long-CoT destilado) | GGUF en HF, 0 descargas |
| Jackrong/Qwen3.5-9B-DeepSeek-V4-Flash (modelo base) | 9,65 B | no disponible | Apache 2.0 | si | si | safetensors en HF (referenciado en la model card) |
| ggufvault/Qwen3.5-9B-DeepSeek-V4-Flash-GGUF (K-Quants) | 9,65 B | no disponible | Apache 2.0 | si | si | GGUF en HF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| unsloth/Qwen3.5-9B (lineage upstream) | 9 B | no disponible | Apache 2.0 (previsible, no confirmado en la informacion) | si | no confirmado | HF |

No se dispone de benchmarks comparativos numericos en la informacion proporcionada; la comparativa se limita a caracteristicas declaradas en la model card.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo es una destilacion SFT de trazas CoT de un modelo de mayor tamano; no se documenta verificacion de fidelidad de las trazas ni evaluaciones de factualidad en la informacion disponible.
- Sesgos conocidos: no hay datos sobre sesgos por idioma o demograficos en la model card. Al estar destilado de DeepSeek-V4-Flash y entrenado con un dataset relativamente pequeno (8.000 muestras), es razonable esperar una cobertura desigual entre los seis idiomas declarados; la informacion proporcionada no aporta evaluaciones por idioma.
- Limitaciones de contexto: no se ha publicado la longitud de contexto del modelo base ni la del GGUF resultante, por lo que no se puede garantizar el comportamiento con conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una destilacion de trazas de DeepSeek-V4-Flash conviene verificar las condiciones de uso del modelo origen y del dataset DeepSeek-V4-Distill-8000x antes de un despliegue comercial.
- Adopcion nula: 0 descargas y 0 likes; el repositorio se publico el 30 de diciembre de 2026 y no hay comunidad ni pruebas de terceros que respalden la calidad de las cuantizaciones.
- Se recomienda validar el fichero mmproj concreto (tamano y precision) antes de usar el pipeline multimodal, ya que la model card no detalla sus parametros en los datos disponibles.
- El chat template embebido exige los tokens de parada `<|im_end|>` y `<|im_start|>`; algunos clientes de inferencia no los aplican por defecto y pueden provocar generaciones truncadas o con formato incorrecto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-DeepSeek-V4-Flash-i1-GGUF
- Modelo base: https://huggingface.co/Jackrong/Qwen3.5-9B-DeepSeek-V4-Flash
- Repositorio de K-Quants alternativo: https://huggingface.co/ggufvault/Qwen3.5-9B-DeepSeek-V4-Flash-GGUF
- Lineage upstream: https://huggingface.co/unsloth/Qwen3.5-9B
- Dataset de destilacion: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- Imagen de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
