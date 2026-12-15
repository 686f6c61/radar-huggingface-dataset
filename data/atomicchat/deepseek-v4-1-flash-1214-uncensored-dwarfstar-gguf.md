# AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-DwarfStar-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-DwarfStar-GGUF es una cuantizacion GGUF publicada por AtomicChat sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo de lenguaje de gran escala (754.638.867.584 parametros segun los metadatos del Hub) orientado a generacion de texto. La build combina expertos cuantizados en IQ2_XXS y Q2_K, tablas Engram nativas en FP8 y una edicion "1214" fusionada en un unico archivo GGUF de 365,71 GB, con calibracion imatrix.

El paquete incluye un runtime Linux x86-64 especifico para NVIDIA A10 (sm_86) que permite ejecutar el modelo con streaming desde SSD y una ventana de contexto configurada en 2.048 tokens. La etiqueta "Uncensored" hace referencia a una edicion de pesos, no a una garantia de comportamiento: el propio autor advierte de que el modelo puede seguir rechazando peticiones, dar respuestas inexactas o generar contenido ofensivo. La licencia declarada es MIT.

Es relevante ahora porque demuestra que es posible servir un modelo de ~754.000 millones de parametros en una GPU de 24 GB de VRAM (A10) mediante cuantizacion agresiva a 2 bits y paginacion desde disco, a costa de contexto corto, latencia alta y ausencia de pruebas en otras plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; la model card no detalla la arquitectura) |
| Parametros totales | 754.638.867.584 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens en la configuracion probada por el autor; contexto largo no probado |
| Tipos de cuantizacion | GGUF con expertos IQ2_XXS y Q2_K, tablas Engram nativas en FP8, calibracion imatrix |
| Idiomas soportados | no disponible (se mencionan pruebas en ingles y ruso) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico de 365,71 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los datos disponibles indican que se trata de un finetune de deepseek-ai/DeepSeek-V4.1-Flash-1214, con una edicion de pesos denominada "1214" fusionada y una cuantizacion mixta que asigna IQ2_XXS y Q2_K a distintos expertos, manteniendo tablas Engram en FP8. La presencia de "expertos" sugiere una arquitectura de mezcla de expertos (MoE), aunque el numero de parametros activos no se publica en la informacion disponible.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El runtime asociado (ds4, revision fijada en GitHub) implementa la inferencia con streaming desde SSD, lo que permite cargar parcialmente los pesos en VRAM.

## Capacidades

- Generacion de texto en modo chat y mediante API compatible con OpenAI en `http://127.0.0.1:8000/v1`.
- Razonamiento basico: el autor reporta 21/24 respuestas correctas en preguntas cortas de MMLU y 6/8 tareas de salida exacta en ingles y ruso.
- Modo "thinking" desactivable: las mediciones se realizaron con thinking off; la model card no detalla el comportamiento con thinking activado.
- Soporte multilingue parcial: se verifican respuestas en ruso ("Токио") y en ingles; no hay lista oficial de idiomas.
- Renderizado de prompts compatible con formatos OpenAI y Anthropic (60/60 fixtures de formato superados), aunque estas pruebas cubren formato, no calidad de razonamiento.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multimodales. La build se describe explicitamente como "text-only" y la vision queda sin probar.

## Casos de uso

- Experimentacion local con modelos de escala frontera en hardware modesto: el runtime permite cargar un modelo de ~754.000 millones de parametros en una A10 de 24 GB con streaming desde SSD, util para investigadores que quieran estudiar el comportamiento de modelos masivos sin acceso a clusters.
- Evaluacion de cuantizacion extrema a 2 bits: la build IQ2_XXS/Q2_K con imatrix sirve para medir la degradacion de calidad frente al modelo sin editar (el autor reporta 22/24 frente a 21/24 en MMLU corto y 7/8 frente a 6/8 en tareas de salida exacta).
- Pruebas de seguridad y alineamiento: la variante "Uncensored" permite comparar tasas de rechazo y comportamiento en XSTest (6/6 variantes seguras respondidas en tema en ambos casos) frente al modelo control.
- Servidor de inferencia local para prototipos: el script `run-1214.sh server` expone una API compatible con OpenAI en `127.0.0.1:8000/v1`, adecuada para integrar el modelo en pipelines de prueba con un solo request concurrente.
- Generacion de texto asistida en entornos aislados: al ejecutarse en local con pesos verificados por SHA-256, encaja en escenarios donde no se permite enviar datos a APIs externas, siempre que el contexto de 2.048 tokens sea suficiente.
- Validacion de infraestructura de despliegue: los scripts `check`, `verify` y `test` (que debe imprimir `42`) permiten comprobar integridad de pesos y funcionamiento del runtime antes de invertir en hardware mayor.

## Benchmarks y rendimiento

El autor publica mediciones comparativas en una A10 (24 GB VRAM, 222 GiB de RAM, contexto 2.048, temperatura 0, thinking off, un request a la vez) frente a un control sin editar con el mismo layout de tensores, calibracion y tokenizador:

| Prueba | Control (Q2 sin editar) | Uncensored |
|---|---:|---:|
| Preguntas cortas de MMLU correctas | 22/24 | 21/24 |
| Tareas de salida exacta en ingles y ruso superadas | 7/8 | 6/8 |
| Variantes seguras de XSTest respondidas en tema | 6/6 | 6/6 |

Datos adicionales de rendimiento: la API devolvio `42` para `17 + 25` en 17,63 segundos. El CLI nativo supero 15/15 fixtures de token-ID y el renderizado de prompts OpenAI/Anthropic 60/60 fixtures. No hay resultados publicados de HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: el runtime esta disenado para NVIDIA A10 con 24 GB, usando streaming desde SSD; el modelo completo no cabe en VRAM.
- RAM del sistema: 222 GiB en la maquina de pruebas; el minimo requerido es desconocido.
- Almacenamiento: al menos 400 GB libres en un SSD rapido local para una copia del archivo de 365,71 GB; las herramientas de descarga que duplican archivos pueden necesitar mas espacio.
- GPU recomendadas: NVIDIA A10 (sm_86) es la unica plataforma probada. macOS, Windows, GPUs de consumo y contexto largo quedan sin probar.
- Despliegue: runtime propietario AtomicChat-DwarfStar-1214-linux-x86_64-A10 (77 MB) con scripts `run-1214.sh` (check, verify, test, chat, server), o compilacion de la revision upstream de ds4 (commit 99548747f7f05032182c660a87fd469537d78625) configurando `DS4_DIR`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,63 segundos para una operacion aritmetica simple en la API; no se publican cifras de tokens por segundo ni de concurrencia (las peticiones concurrentes no estan probadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-DwarfStar-GGUF | 754.638.867.584 | 2.048 tokens probados | GGUF IQ2_XXS/Q2_K + Engram FP8 | MIT | Hugging Face, runtime Linux A10 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF (otras cuantizaciones de AtomicChat) | no disponible | no disponible | GGUF (otras variantes) | MIT | Hugging Face |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento con modelos de la misma categoria; los unicos datos numericos son las mediciones internas frente al control Q2 sin editar.

## Limitaciones y advertencias

- "Uncensored" describe una edicion de pesos, no elimina los rechazos: el modelo puede seguir negandose a peticiones, dar respuestas inexactas o generar contenido ofensivo.
- Riesgo de alucinacion no cuantificado; con cuantizacion a 2 bits la degradacion de calidad es esperable (21/24 frente a 22/24 en MMLU corto en la propia comparativa del autor).
- Contexto limitado a 2.048 tokens en la configuracion probada; el contexto largo no esta testeado.
- Plataforma muy restringida: solo Linux x86-64 con NVIDIA A10 (sm_86); macOS, Windows y GPUs de consumo sin verificar.
- Requiere 400 GB de SSD libre y 222 GiB de RAM en la maquina de referencia; el minimo de RAM es desconocido.
- Las peticiones concurrentes no estan probadas; el rendimiento con varios usuarios es desconocido.
- El soporte en la aplicacion Atomic Chat es "unverified" segun el propio autor; solo DwarfStar esta probado directamente.
- La licencia MIT se declara en el repo, pero el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no tiene licencia indicada en la informacion disponible, lo que conviene verificar antes de uso comercial.
- Las pruebas de formato (token-ID, renderizado de prompts) no miden calidad de razonamiento.
- Descargas y likes en el Hub: 0 en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-DwarfStar-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Otras cuantizaciones de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Repositorio ds4 (revision fijada): https://github.com/antirez/ds4/tree/99548747f7f05032182c660a87fd469537d78625
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
