# Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model

## Resumen

Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model es un empaquetado comunitario de Lottolabs del modelo Qwen3.6-35B-A3B (Qwen team, Alibaba Cloud) adaptado para ejecutarse en hardware Tenstorrent Blackhole p150. Se trata de un modelo de lenguaje MoE hibrido de 35B parametros totales con 3B activos, que combina 40 capas de atencion lineal Gated DeltaNet con atencion completa y una capa MoE de 256 expertos mas un experto compartido, con una ventana de contexto nativa de 262.144 tokens. El paquete expone el modelo solo texto mediante la API OpenAI de vLLM a traves de un runtime tt-metal personalizado con decodificacion batcheada trazada para 2-16 secuencias concurrentes.

La relevancia de este paquete reside en que, a diferencia de la variante single-sequence, implementa decodificacion batcheada con prefijo cacheado exacto, prefill por chunks y argmax greedy en dispositivo, ademas de incorporar correcciones numericas criticas para decodificaciones largas. En concreto, la version actual sustituye la acumulacion en BF16 del estado recurrente de Gated DeltaNet por FP32, reduciendo la divergencia KL entre prefill y decode de 5.383 a 0.01602 en pruebas de 32K tokens con 2 usuarios concurrentes. El modelo esta cuantizado en BFP4 para los expertos enrutados y compartidos y BFP8 para proyecciones densas y LM head, con pesos publicados en el repositorio separado Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 40 capas de Gated DeltaNet (atencion lineal) y atencion completa con compuertas; MoE de 256 expertos con experto compartido |
| Parametros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B (segun el nombre del modelo base y la model card: 35B con 3B activos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Mixed BFP4 (expertos enrutados y compartidos, GPTQ) y BFP8 (proyecciones densas y LM head); formato especifico de Tenstorrent Blackhole |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos Tenstorrent convertidos (el repositorio de empaquetado ocupa 5.9 GB); los pesos reales estan en Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150, con cache de kernel generada en el primer arranque |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es una arquitectura hibrida MoE que enlaza 40 capas alternando atencion lineal Gated DeltaNet con atencion completa con compuertas. La capa de mezcla se compone de 256 expertos mas un experto compartido, con 3B parametros activos por token. El contexto nativo alcanza 262.144 tokens. Este paquete de Lottolabs cuantiza los expertos enrutados y compartidos a GPTQ BFP4 y las proyecciones densas y el LM head a BFP8 para el acelerador Tenstorrent Blackhole, e incorpora un runtime tt-metal con decodificacion batcheada trazada, prefill por chunks, argmax greedy en dispositivo y prefijo cacheado exacto (no especulativo).

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset y si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. Si se documentan dos correcciones tecnicas relevantes en la model card: primero, una correccion de estabilidad en el arranque que elimina un SIGABRT intermitente en el warmup del modelo, sin cambios numericos; segundo, una correccion numerica para decodificaciones largas, que pasa el decaimiento por paso de Gated DeltaNet de BF16 a FP32 y acumula el estado recurrente en FP32 con una unica conversion a BF16 en IEEE round-to-nearest-even, reduciendo la diferencia KL entre prefill y decode de 5.383 (40,2 % de top-1 a 32K) a 0.01602 (97,27 % de top-1 en el slot 0) y 0.01927 (94,92 % en el slot 1). Ademas de esta correccion, el paquete hereda la mejora de comportamiento de la release single-stream, que reduce los colapsos por bucles degenerados de 13/16 a 1/16 en 16 ejecuciones de AIME25.

## Capacidades

- Generacion de texto en modo chat y razonamiento, con modo "thinking" (la model card menciona que la release single-stream dispone de modo MTP-1 y la model card menciona comportamiento non-thinking; el detalle de los modos en este paquete batcheado es no disponible).
- Tool calling y function calling a traves de la API OpenAI de vLLM.
- Razonamiento multi-paso y trabajo de contexto largo gracias a su ventana de 262.144 tokens.
- Generacion de codigo y matematicas (se mencionan ejecuciones de AIME25 en las pruebas de aceptacion del paquete).
- Servicio multi-usuario: decodificacion batcheada de 2 a 16 secuencias concurrentes con perfiles batched-2, batched-4, batched-8 y batched-16.
- Prefix caching exacto (no especulativo) para reutilizacion de prefijos.
- Capacidades multilingues: no disponible (los idiomas no estan documentados en la informacion proporcionada).
- Vision y audio: no disponible; el paquete es solo texto.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a su ventana de 262.144 tokens y a la decodificacion batcheada de 2-16 usuarios concurrentes en un solo P150, lo que permite un chatbot de atencion con varias sesiones activas simultaneas.
- Asistentes de programacion con tool calling: a traves de la API OpenAI expuesta por vLLM, el modelo puede recibir llamadas a funciones y devolver invocaciones de herramientas desde un IDE o un pipeline de desarrollo, aprovechando los 3B parametros activos para un coste de decodificacion bajo.
- Resumen de documentos largos: con contexto nativo de 262.144 tokens, el modelo puede ingerir informes extensos, contratos o transcripciones y generar resumenes sin trocear el documento, con la ventaja del prefix caching para reutilizar el prefijo si se hacen varias preguntas sobre el mismo documento.
- Analisis de codigo en repositorios: el modelo puede recorrer archivos y responder preguntas sobre un codebase de gran tamano dentro de la ventana de contexto, integrado en un servidor vLLM local en la infraestructura del equipo.
- Razonamiento y resolucion de problemas matematicos: el modelo base se ha evaluado en AIME25 y la correccion numerica del paquete evita el colapso por repeticion en respuestas largas, lo que lo hace util para tareas de matematicas y razonamiento extendido con generaciones de miles de tokens.
- Agentes multi-paso: combinando tool calling, contexto largo y modo thinking, se pueden desplegar agentes que planifiquen, llamen a herramientas y mantengan estado a traves de pasos largos dentro de un presupuesto de 2-16 conversaciones simultaneas por dispositivo.
- Procesamiento de lotes en entornos de desarrollo: el perfil batched-8 o batched-16 permite servir lotes de prompts simultaneos para tareas de generacion offline (etiquetado, extraccion, clasificacion) sobre hardware Tenstorrent local.

## Benchmarks y rendimiento

La model card no publica tablas comparativas de benchmarks estandar (MMLU, HumanEval, GSM8K) de este paquete. Los datos de rendimiento documentados son metricas internas de aceptacion del propio paquete:

| Metrica | Valor documentado |
|---|---|
| KL(decode \|\| prefill) a 32K, 2 usuarios, slot 0 | 0.01602 (97,27 % top-1) frente a 5.383 (40,2 % top-1) en la version anterior |
| KL(decode \|\| prefill) a 32K, 2 usuarios, slot 1 | 0.01927 (94,92 % top-1) |
| Norma de cabecera GDN (L18_h07 / L36_h26) | 92,8 vs 93,8 (plana frente a prefill); antes 540,5 (45,8x) y 438,2 (182x) |
| Impacto de la correccion FP32 en latencia | 2,6-4,4 % mas lento a 4 usuarios concurrentes (-2,59 % greedy, -4,41 % non-thinking en muestra de 4 prompts) |
| Colapsos por bucle degenerado en AIME25 (16 ejecuciones, heredado de single-stream) | 13/16 a 1/16 |
| Consistencia bit-exacta tras el fix de arranque | Output greedy de 2.048 tokens en batched-2 identico (sha256: 4ef1164c776e15c4...) |

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p150 (requisito del paquete; no es un modelo para GPU NVIDIA o AMD en esta distribucion).
- Memoria del dispositivo: el repositorio de empaquetado pesa 5,9 GB; en la cache de Hugging Face se descargan unos 22 GB de checkpoint y se generan unos 25 GB adicionales de cache de pesos convertidos y kernels en el primer arranque.
- RAM de host: se recomiendan 64 GB o mas; el pico de carga ronda los 50 GB.
- Almacenamiento: aproximadamente 47 GB entre cache de HF y cache de conversion de pesos y kernels.
- Tiempo de arranque: el primer arranque tarda unos 15 minutos por la compilacion de kernels; los siguientes reutilizan la cache.
- Despliegue: `tt serve Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model` (via Tenstorrent CLI y Docker) o `tt-model serve` sin la CLI. El servidor OpenAI-compatible escucha en el puerto 20000 (o el siguiente libre).
- Perfiles de servicio: batched-2, batched-4, batched-8 y batched-16 (decodificacion trazada de 2 a 16 secuencias concurrentes).
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; este paquete esta atado al runtime tt-metal y al hardware Blackhole p150. El modelo base Qwen3.6-35B-A3B podria ejecutarse en GPU con otras distribuciones, pero esa informacion no esta en la documentacion proporcionada.
- Latencia y throughput: no disponibles cifras absolutas; solo el impacto relativo de la correccion numerica (2,6-4,4 % de perdida a 4 usuarios).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware / disponibilidad |
|---|---|---|---|---|
| Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model | 35B totales, 3B activos | 262.144 | Apache 2.0 | Solo Tenstorrent Blackhole p150; decodificacion batcheada 2-16 usuarios |
| Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model | 35B totales, 3B activos | 262.144 | Apache 2.0 | Solo Tenstorrent Blackhole p150; single-sequence con MTP-1 por defecto (modo especulativo) |
| Qwen/Qwen3.6-35B-A3B | 35B totales, 3B activos | 262.144 | Apache 2.0 | Modelo base oficial de Qwen; disponible en Hugging Face, formatos y hardware no disponibles en la documentacion proporcionada |

Los dos paquetes de Lottolabs comparten pesos (commit 1654e54e) y se diferencian en el perfil de servicio: la variante batcheada prioriza concurrencia con prefix caching exacto y sin especulacion, mientras que la variante single-sequence usa MTP-1 especulativo. El modelo base de Qwen es la referencia original sin cuantizacion BFP4/BFP8 ni runtime tt-metal. No se dispone de datos de benchmarks comparativos entre estos tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un paquete comunitario de Lottolabs, no una release oficial de Qwen ni de Tenstorrent; el soporte y la cadencia de actualizaciones dependen de la comunidad.
- Exclusivo para Tenstorrent Blackhole p150 con runtime tt-metal y plugin vLLM; no es ejecutable en GPUs convencionales ni en otros aceleradores con esta distribucion.
- Las versiones anteriores a la correccion FP32 de Gated DeltaNet sufrian colapso de repeticion en generaciones de mas de unos 4K-8K tokens; si se usa una imagen anterior, hay que actualizar.
- La correccion numerica actual cambia el texto generado respecto a versiones previas, incluida la salida greedy, por lo que no hay compatibilidad bit-exacta con respuestas antiguas.
- La decodificacion es un 2,6-4,4 % mas lenta a 4 usuarios concurrentes como coste de la correccion FP32.
- El primer arranque requiere compilar kernels (unos 15 minutos) y 25 GB adicionales de cache; el pico de carga de host ronda 50 GB de RAM.
- Riesgo de alucinacion: no documentado en la model card; al ser un modelo de 3B parametros activos, se recomienda validacion en tareas de alta precision.
- Idiomas soportados no disponibles: la model card no documenta cobertura linguistica para este paquete.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de cambios.
- El paquete es solo texto; no incluye vision ni audio.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model
- Pesos del paquete: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150
- Variante single-sequence MTP-1: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Manifest de bundles: https://github.com/LottoLottoLotto/tt-model-bundles
- Fork de tt-metal: https://github.com/LottoLottoLotto/tt-metal/tree/lottolabs/qwen3.6-35b-a3b-batched-p150
- Fork de vLLM: https://github.com/LottoLottoLotto/vllm/tree/lottolabs/qwen3.6-35b-a3b-batched-p150
- Fork de tt-model-plugins: https://github.com/LottoLottoLotto/tt-model-plugins/tree/lottolabs/qwen3.6-35b-a3b-batched-p150
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerequisites de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
