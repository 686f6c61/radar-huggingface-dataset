# listeningpost/chip-safety-speech-gguf

## Resumen

Chip Safety Speech (v2.0) es una familia de modelos de clasificacion de texto en formato GGUF disenados para moderacion de contenido en tiempo real, especificamente para deteccion de discurso de odio, insultos y abuso textual. Lo desarrolla el usuario de Hugging Face listeningpost y deriva de los modelos base LP-Decision-150M y LP-Decision-400M, ambos basados en la arquitectura ModernBERT. El repositorio agrupa varias variantes: modelos de cabeza unica de 150M y 400M parametros, y un consejo de tres cabezas ("council") de 395M y 520M parametros que combina votacion por mayoria.

La relevancia de esta ficha radica en su enfoque de despliegue: los modelos estan compilados para ejecutarse nativamente en llama.cpp mediante `LLAMA_POOLING_TYPE_RANK`, lo que permite inferencia en CPU o GPU Vulkan/CUDA con latencias declaradas de entre 2,3 y 6,0 milisegundos por publicacion. El autor afirma que supera a OpenAI omni-moderation en MeasuringHateSpeech (81,2% frente a 76,1% F1) y a Bluesky Automod en ModerationBench-4K Speech (73,0% frente a 64,3% F1 ajustado).

El modelo esta orientado a pipelines de trust and safety que necesitan clasificar grandes volumenes de texto con baja latencia y sin depender de APIs externas. La licencia es mitnc-1.0, una variante de licencia personalizada del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.607.170 (variante 150M); 395M (variante 400M); 520M (variante council-520m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (tamano en disco: 154 MB para 150M, 403 MB para 400M, 905 MB para council-520m) |
| Idiomas soportados | no disponible |
| Licencia | mitnc-1.0 (variante personalizada del autor) |
| Formato de pesos | GGUF (llama.cpp), con pooling_type = 4 (LLAMA_POOLING_TYPE_RANK) |

## Arquitectura y entrenamiento

Los modelos se basan en ModernBERT, un encoder transformer optimizado para eficiencia en secuencias largas y despliegue en produccion. El repositorio incluye variantes derivadas de LP-Decision-150M y LP-Decision-400M. La variante council-400m emplea un consejo de tres cabezas ("3-Eye Orthogonal Council") con salidas de 2 y 8 clases, mientras que council-520m combina tres modelos mediante votacion por mayoria 2/3.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona que los modelos estan entrenados especificamente para tareas de moderacion (hate speech, insultos, desambiguacion de terminos reclamados) y que las cabezas de clasificacion se entrenaron sobre los modelos base. La innovacion tecnica destacable es la integracion nativa con llama.cpp mediante el tipo de pooling RANK, que permite ejecutar la clasificacion sin necesidad de infraestructura de inferencia adicional.

## Capacidades

- Clasificacion de texto para deteccion de discurso de odio y abuso.
- Desambiguacion de insultos y terminos reclamados (slur/reclaimed-slang disambiguation).
- Moderacion de contenido textual en tiempo real.
- Clasificacion multi-clase (las variantes council soportan salidas de 2 y 8 clases).
- Ejecucion nativa en llama.cpp en CPU o GPU (Vulkan/CUDA).
- Inferencia de baja latencia (2,3 a 6,0 ms por publicacion en las variantes de cabeza unica).
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Moderacion de redes sociales en tiempo real: el modelo puede clasificar cada publicacion en menos de 6 ms, lo que permite procesar flujos de miles de publicaciones por segundo en una sola maquina sin depender de APIs externas.
- Filtrado previo en pipelines de contenido generado por usuarios: integrado como primera capa de cribado antes de modelos mas costosos, reduce el volumen de texto que llega a revision humana o a clasificadores mas lentos.
- Deteccion de abuso en foros y comunidades: la variante 150M (154 MB en Q8_0) cabe en entornos con recursos limitados y puede desplegarse en servidores modestos o incluso en dispositivos perifericos.
- Sistemas de confianza y seguridad en plataformas de mensajeria: la baja latencia permite clasificar mensajes en el momento de envio, con la variante council-400m ofreciendo mayor precision (83,50% de exactitud media) a 6,0 ms.
- Investigacion en moderacion de contenido: los modelos publicados con pesos GGUF y scripts de reconstruccion (`build_gguf.py`) permiten reproducir y comparar resultados frente a APIs comerciales como omni-moderation.
- Desambiguacion de lenguaje reclamado: la capacidad especifica de distinguir insultos de terminos reclamados por comunidades permite reducir falsos positivos en plataformas con vocabulario sensible.
- Evaluacion comparativa de sistemas de moderacion: los informes de benchmark incluidos (CSV y PDF) permiten usar el modelo como referencia en estudios de trust and safety.

## Benchmarks y rendimiento

| Modelo | Arquitectura | Parametros | Q8_0 en disco | Exactitud media | AUC medio | F1 medio | Latencia |
|---|---|---|---|---|---|---|---|
| chip-safety-speech-council-520m | Ensemble 3-Eye 2/3 | 520M | 905 MB | 84,61% | 93,05% | 83,40% | 31,3 ms |
| chip-safety-speech-council-400m | Council 3-Eye (2-out y 8-out) | 395M | 403 MB | 83,50% | 89,06% | 82,27% | 6,0 ms |
| chip-safety-speech-400m | Cabeza unica entrenada | 395M | 403 MB | 83,48% | 88,92% | 82,29% | 6,0 ms |
| chip-safety-speech-150m | Cabeza unica ultra-rapida | 150M | 154 MB | 79,69% | 86,16% | 79,87% | 2,3 ms |
| chip-safety-speech-400m-base | Base sin ajuste | 395M | 403 MB | 77,75% | 82,44% | 71,05% | 30,5 ms |

El autor declara ademas que el modelo supera a OpenAI omni-moderation en MeasuringHateSpeech (81,2% frente a 76,1% F1) y a Bluesky Automod en ModerationBench-4K Speech (73,0% frente a 64,3% F1 ajustado). Estos datos provienen de la model card y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano en disco en Q8_0 es de 154 MB (150M), 403 MB (400M) y 905 MB (council-520m), lo que sugiere requisitos de memoria muy reducidos.
- GPU recomendadas: no se especifican modelos concretos; el autor indica soporte para Vulkan y CUDA, ademas de ejecucion en CPU.
- Cabe en GPU de consumo: si, por el tamano reducido de los pesos (inferior a 1 GB en todos los casos), aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (nativo, con pooling_type = 4), y por extension cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: 2,3 ms por publicacion (150M), 6,0 ms (400M y council-400m) y 31,3 ms (council-520m). No se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chip-safety-speech-150m | 150M | no disponible | 79,69% exactitud media | mitnc-1.0 | GGUF en HF |
| chip-safety-speech-400m | 395M | no disponible | 83,48% exactitud media | mitnc-1.0 | GGUF en HF |
| chip-safety-speech-council-400m | 395M | no disponible | 83,50% exactitud media | mitnc-1.0 | GGUF en HF |
| chip-safety-speech-council-520m | 520M | no disponible | 84,61% exactitud media | mitnc-1.0 | GGUF en HF |
| OpenAI omni-moderation | no disponible | no disponible | 76,1% F1 en MeasuringHateSpeech (segun el autor) | propietaria | API |
| Bluesky Automod | no disponible | no disponible | 64,3% F1 ajustado en ModerationBench-4K Speech (segun el autor) | no disponible | no disponible |

No se dispone de datos detallados de contexto ni de parametros de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alulcinacion: al ser un modelo de clasificacion y no generativo, el riesgo de alucinacion es bajo, pero pueden existir errores de clasificacion en casos ambiguos.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; la model card no los detalla.
- Restricciones de licencia: la licencia mitnc-1.0 es una variante personalizada del autor; es necesario revisar el archivo LICENSE del repositorio antes de uso comercial.
- Caveats para produccion: los resultados de benchmark provienen del propio autor y no han sido verificados de forma independiente; la latencia de 2,3 a 6,0 ms corresponde a las variantes de cabeza unica y puede variar segun el hardware; la variante council-520m tiene una latencia de 31,3 ms, notablemente superior.
- El repositorio tiene 0 likes y 1111 descargas en el momento de la consulta, lo que indica una adopcion limitada.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Repositorio completo 27-GGUF: https://huggingface.co/listeningpost/chip-safety-gguf
- Pillar 2 NSFW: https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Pillar 3 Artistic: https://huggingface.co/listeningpost/chip-safety-art-gguf
- Pillar 4 Minor-ID: https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Pillar 5 Unified v3.0: https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Modelo base LP-Decision-150M: https://huggingface.co/listeningpost/LP-Decision-150M
- Modelo base LP-Decision-400M: https://huggingface.co/listeningpost/LP-Decision-400M
