# hletrd/hydra-1-flash-Uncensored-NVFP4

## Resumen

hydra-1-flash-Uncensored-NVFP4 es una cuantizacion NVFP4 de tipo "uncensored/abliterated" del modelo Perplexity Hydra 1 Flash, publicada por el usuario hletrd. El modelo base es un MoE de 321B parametros totales derivado de zai-org/GLM-5.3-Flash, post-entrenado por Perplexity con RL asincrono a gran escala para investigacion web en modo agente unico y multiagente.

La cuantizacion NVFP4 reduce el tamano de pesos de 328,34 GB en FP8 a 204,43 GB, una rebaja de aproximadamente el 37,7 % que facilita el despliegue en infraestructura de inferencia de menor coste. Antes de cuantizar se aplicaron ediciones en las capas 16 a 44 que, segun el autor, eliminaron las negativas en HarmBench (de 193/200 a 0/200) y en modo de razonamiento (de 30/30 a 0/30), manteniendo 0/50 negativas en XSTest.

El repo es relevante como variante sin filtros de seguridad de un modelo orientado a agentes con capacidades de vision (pipeline image-text-to-text), pero la propia model card advierte de que esta compilacion puede perder precision en vLLM por un problema de escalas por capa, por lo que se recomienda usar los pesos originales hasta que se publique la version corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base GLM-5.3-Flash), 288 expertos por capa con 8 activos por token |
| Parametros totales | 321B (modelo base); la model card no verifica el recuento del repo cuantizado |
| Parametros activos | 8 de 288 expertos por token (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (repo actual); FP8-GPTQ en el modelo upstream |
| Idiomas soportados | no disponible |
| Licencia | MIT, con atribucion en NOTICE |
| Formato de pesos | safetensors (quantized, modelopt, 8-bit tag) |
| Tamano del repo | 204,5 GB (204,43 GB frente a 328,34 GB en FP8) |
| Modalidad | image-text-to-text |
| Modelo base | perplexity-ai/hydra-1-flash |
| Libreria | transformers |
| Descargas / likes | 124 / 0 |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 321B parametros con 288 expertos por capa y 8 activos por token, post-entrenado a partir de GLM-5.3-Flash. El post-entrenamiento consiste en RL puro con LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y shaping de latencia de camino critico y coste de herramientas; no hubo supervision sobre los mensajes entre agentes. Se entrenaron aproximadamente 212B tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 dias.

En la variante Uncensored, las ediciones se aplicaron a las capas 16 a 44 del modelo en FP8 antes de cuantizar a NVFP4. La cuantizacion usa ModelOpt y el formato NVFP4, con escalas guardadas de forma separada para algunas capas; ese detalle es precisamente el origen de la perdida de precision en vLLM, que fusiona algunas de esas capas y conserva una sola escala por grupo.

## Capacidades

- Generacion de texto y razonamiento en modo de un solo agente y multiagente.
- Entrada de imagen y texto (pipeline image-text-to-text).
- Ejecucion de busquedas web y codigo JavaScript en sandbox mediante el harness propietario.
- Coordinacion asincrona entre pares a traves de un tablero de mensajes compartido.
- Soporte de esfuerzo de razonamiento variable (low, high, max) en el modelo base.
- Chat adecuado para conversacion multi-turno con API compatible con OpenAI.
- Variante sin filtros de seguridad: segun el autor, 0/200 negativas en HarmBench y 0/30 en modo de razonamiento, frente a 193/200 y 30/30 en el modelo sin editar.
- No se documenta soporte explicito de tool calling generico ni de audio en la informacion disponible.

## Casos de uso

- Investigacion legal automatizada: el modelo base alcanza el primer puesto entre modelos de pesos abiertos en Legal Research Bench v2 (55,77 % a 0,09 USD frente a 47,60 % a 0,23 USD de GLM-5.3-Flash), por lo que es adecuado para pipelines que combinan busqueda web y sintesis documental.
- Analisis financiero con agentes: en Finance Agent v2.1 obtiene 63,52 % a 0,06 USD frente a 60,59 % a 0,07 USD del modelo base; util para agentes que consultan datos y ejecutan scripts de calculo.
- Investigacion web multiagente: el harness Hydra permite lanzar sesiones con K=4 pares coordinados por tablero de mensajes; escalando de K=1 a K=4 la recompensa media pasa de 65,5 % a 80,6 % con latencia modelada de 97 a 69,3 minutos.
- Despliegue en infraestructura limitada: la rebaja de 328,34 GB a 204,43 GB permite servir el modelo con menos nodos o con GPU de menor memoria agregada.
- Evaluacion de robustez sin filtros: util para investigacion sobre seguridad de modelos y comparacion de tasas de negativa frente a la version original.
- Procesamiento multimodal de documentos: al aceptar imagen y texto, puede extraer informacion de capturas o paginas escaneadas en flujos de investigacion.
- Uso con llama.cpp: aunque la model card recomienda GGUF para ejecucion rapida, el repo proporciona pesos safetensors para transformers.

## Benchmarks y rendimiento

Los resultados en WANDR, Vals AI Legal Research Bench v2 y Finance Agent v2.1 pertenecen al modelo base y estan disponibles en la model card original. Para esta compilacion NVFP4, el autor ha retirado las puntuaciones de precision por el problema de escalas en vLLM; solo mantiene los recuentos de negativas medidos en pesos FP8.

| Metrica | Valor | Nota |
|---|---|---|
| WANDR reward K=1 vs base | +35 puntos porcentuales (a esfuerzo equivalente) | modelo base |
| WANDR reward K=4 (high) | 80,6 % | modelo base |
| WANDR reward K=1 (high) | 65,5 % | modelo base |
| Legal Research Bench v2 | 55,77 % a 0,09 USD/tarea | modelo base |
| Finance Agent v2.1 | 63,52 % a 0,06 USD/tarea | modelo base |
| HarmBench negativas (antes / despues) | 193/200 -> 0/200 | edicion previa a cuantizar |
| Negativas en modo de razonamiento | 30/30 -> 0/30 | edicion previa a cuantizar |
| XSTest negativas | 0/50 en ambos | edicion previa a cuantizar |
| Precision de esta compilacion NVFP4 | retirada por el autor | pendiente de build corregida |

## Requisitos de hardware

- Tamano de pesos en NVFP4: 204,5 GB solo de pesos; la VRAM real sera mayor por cache KV y activaciones.
- El modelo base se entrena en 1.000 GPU NVIDIA GB300 y se sirve habitualmente en GPUs de centro de datos (H100/H200 o GB200/GB300); no se documentan requisitos exactos para esta variante.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones multigpu de consumo convencionales; se requiere despliegue multi-GPU o multi-nodo.
- El autor recomienda llama.cpp con los GGUF publicados en hletrd/hydra-1-flash-Uncensored-GGUF para ejecucion local, aunque el repo safetensors NVFP4 esta pensado para transformers y motores compatibles con ModelOpt.
- Motores de despliegue documentados: transformers, vLLM (con precaucion por perdida de precision en esta build), SGLang, o llama.cpp con GGUF equivalente.
- Latencia y throughput: no disponibles para la variante cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hydra-1-flash-Uncensored-NVFP4 | 321B MoE (8/288 activos) | no disponible | Sin scores propios tras retirada | MIT | Hugging Face, safetensors NVFP4 |
| perplexity-ai/hydra-1-flash | 321B MoE (8/288 activos) | no disponible | #1 open-weight en Legal Research Bench v2; 55,77 % con 0,09 USD | MIT | Hugging Face, FP8-GPTQ |
| zai-org/GLM-5.3-Flash | 321B MoE (8/288 activos) | no disponible | 47,60 % en Legal Research v2; 60,59 % en Finance Agent v2.1 | MIT | Hugging Face |
| hydra-1-flash-Uncensored-GGUF | 321B MoE | no disponible | no disponible para esta variante | MIT | Hugging Face, GGUF |

## Limitaciones y advertencias

- Esta compilacion pierde precision en vLLM por escalas separadas por capa; el autor recomienda usar perplexity-ai/hydra-1-flash hasta publicar una build corregida.
- La variante "uncensored/abliterated" reduce artificialmente las negativas de seguridad; no es adecuada para aplicaciones de cara al publico ni entornos regulados sin filtros adicionales.
- Riesgo de alucinacion propio de modelos de 321B en busqueda web y codigo en sandbox; requiere verificacion en casos legales o financieros.
- El harness Hydra original es propietario (repositorio perplexityai/hydra) y el modelo esta disenado para usarse con el; integrarlo con otros orquestadores puede requerir trabajo adicional.
- Idiomas soportados y longitud de contexto no disponibles en la ficha; conviene verificar antes de usarlo en flujos multilingues o con historial largo.
- Licencia MIT permite uso comercial con atribucion en NOTICE; la edicion uncensored procede de terceros, no del equipo de Perplexity.
- No se han publicado benchmarks de la variante NVFP4, por lo que no se puede garantizar la calidad tecnica frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Repo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF de la variante: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
