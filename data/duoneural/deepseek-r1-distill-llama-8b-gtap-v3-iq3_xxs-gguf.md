# DuoNeural/DeepSeek-R1-Distill-Llama-8B-GTAP-v3-IQ3_XXS-GGUF

## Resumen

DeepSeek-R1-Distill-Llama-8B-GTAP-v3-IQ3_XXS-GGUF es una cuantizacion experimental del modelo DeepSeek-R1-Distill-Llama-8B, un transformer de 8.030 millones de parametros derivado de Llama y ajustado por DeepSeek para razonamiento con cadena de pensamiento extensa (test-time compute). El checkpoint ha sido producido por DuoNeural Research Lab (Jesse Caldwell, Archon y Aura) aplicando su metodologia G-TAP v3 (Generalized Thouless-Anderson-Palmer), un esquema de cuantizacion post-entrenamiento inspirado en mecanica estadistica de vidrios de espin que busca preservar las cuencas de atraccion del razonamiento durante secuencias largas de deliberacion.

El modelo se distribuye en formato GGUF con una precision de aproximadamente 3,2 bits por peso (3,05 GiB), lo que permite ejecutar un modelo de razonamiento de 8B en GPU de consumo. Su relevancia radica en el enfoque: en lugar de cuantizar de forma estandar, el autor modela los pesos como un sistema de espines con campos de cavidad de activacion y proyecta las actualizaciones en el semiplano contractivo de Lyapunov para reducir el ruido de retroaccion que, segun la model card, provoca derivas en las cadenas de pensamiento y bucles repetitivos.

El checkpoint se declara explicitamente como experimental y pendiente de verificacion empirica independiente. La model card incluye metricas propias del autor (perplejidad de holdout de 3,6129 sobre 131k tokens, 20/25 en GSM8K con CoT nativo, 155,9 t/s en una RTX 4080 Super) que deben interpretarse con cautela al no proceder de una evaluacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Llama (32 capas, GQA 32:8, FFN SwiGLU, RoPE 128k) |
| Parametros totales | 8.030.261.312 (~8,03B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128k tokens en el modelo base; los ejemplos de la model card usan 8192 |
| Tipos de cuantizacion | GGUF IQ3_XXS (aproximadamente 3,2 bpw, 3,05 GiB) con imatrix; esquema G-TAP v3 / TAP-DPQ |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Other (licencia del modelo base DeepSeek-R1-Distill-Llama-8B; consultar terminos) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 3,3 GB |
| Pipeline | text-generation |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Llama-8B |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint DeepSeek-R1-Distill-Llama-8B, que a su vez es un Llama-3.1-8B destilado por DeepSeek a partir de las trayectorias de razonamiento de DeepSeek-R1. La arquitectura base es un transformer decoder-only de 32 capas con atencion grouped-query (32 cabezas de consulta y 8 de clave/valor), FFN SwiGLU y RoPE con ventana nominal de 128k tokens. El ajuste de destilacion introduce un modo de razonamiento con cadena de pensamiento extensa que se activa mediante la plantilla nativa de prompt y las etiquetas think.

La innovacion del checkpoint DuoNeural no esta en el entrenamiento sino en la cuantizacion. G-TAP v3 (Generalized Thouless-Anderson-Palmer) trata los pesos como un vidrio de espin embebido en campos de cavidad de activacion y resta el termino de reaccion de Onsager, proyectando las actualizaciones de parametros en el semiplano contractivo de Lyapunov (parte real de los autovalores menor o igual que menos delta). Segun el autor, esto amortigua el ruido de retroaccion y conserva los atractores de razonamiento en cadenas de pensamiento largas. El checkpoint emplea una matriz de importancia (imatrix) y una precision IQ3_XXS de aproximadamente 3,2 bpw. No se documentan en la model card datos sobre el corpus de entrenamiento del modelo base, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento extenso (etiquetas think) heredado de DeepSeek-R1.
- Razonamiento matematico de competicion y resolucion de problemas de varios pasos con cadena de pensamiento.
- Generacion de codigo Python, con la model card reportando evaluacion de ejecucion AST (1/10, 10,0%).
- Razonamiento de tipo test-time compute: la model card indica una traza de pensamiento media de 215,4 tokens y una tasa de cierre de la etiqueta think del 100,0%.
- Conversacion multi-turno (tag `conversational` en el Hub) mediante la plantilla nativa de DeepSeek-R1.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo de razonamiento interno puede usarse en pipelines de varios pasos, pero no hay evidencia publicada.
- Capacidades multilingues: no documentadas; el modelo base hereda el soporte multilingue de Llama-3.1, pero no se declara lista de idiomas.
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Razonamiento matematico asistido en entornos educativos o de investigacion: el modelo activa una cadena de pensamiento interna con la plantilla nativa y puede resolver problemas de algebra y competicion (la model card reporta 6/10 en matematicas olimpiadas). Es adecuado porque el checkpoint esta optimizado para mantener la coherencia de la traza de razonamiento en cuantizaciones agresivas.
- Generacion y revision de codigo en local: con 3,05 GiB de pesos cabe en GPU de consumo y puede usarse en un editor o pre-commit hook para explicar o corregir fragmentos Python. La tasa reportada de ejecucion AST (1/10) sugiere que la calidad de codigo es limitada, por lo que conviene usarlo como asistente y no como generador autonomo.
- Despliegue en portatiles o estaciones sin GPU dedicada: al ser GGUF IQ3_XXS, puede ejecutarse con llama.cpp u Ollama en CPU o en GPU con poca VRAM (por ejemplo, una RTX 3060 de 12 GB), lo que lo hace util para prototipos de razonamiento offline.
- Servidor de inferencia ligero con llama-server: la model card documenta un arranque con `llama-server -hf ... -c 8192 -ngl 99 -fa on`, adecuado para exponer una API compatible con OpenAI en un entorno de laboratorio o demo interna.
- Investigacion sobre cuantizacion y mecanica estadistica: el checkpoint sirve como artefacto reproducible para comparar G-TAP v3 frente a cuantizaciones PTQ estandar en modelos de razonamiento, midiendo perplejidad, tasa de cierre de la etiqueta think y deriva de la cadena de pensamiento.
- Evaluacion de tecnicas de test-time compute: la traza media de 215,4 tokens y la tasa de cierre del 100% lo convierten en un banco de pruebas para estudiar como la cuantizacion afecta la longitud y coherencia de las cadenas de deliberacion.
- Chat conversacional de proposito general en entornos con recursos limitados: con 8B parametros y cuantizacion de 3,2 bpw puede gestionar conversaciones multi-turno, aunque la calidad multilingue no esta verificada.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Metrica | Resultado reportado |
|---|---|
| Perplejidad de holdout continuo (131k tokens) | 3,6129 |
| GSM8K con CoT nativo | 20/25 (80,0%) |
| Matematicas de olimpiada | 6/10 (60,0%) |
| Ejecucion AST de codigo Python | 1/10 (10,0%) |
| Traza de pensamiento media | 215,4 tokens |
| Tasa de cierre de la etiqueta think | 100,0% |
| Throughput de decodificacion | 155,9 t/s en NVIDIA GeForce RTX 4080 Super (32 GB) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en formato completo, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,05 GiB solo para pesos en IQ3_XXS; con overhead de contexto (8192 tokens) y KV cache, el consumo realista se situa en torno a 4-6 GiB en GPU.
- GPU recomendadas: NVIDIA RTX 4080 Super (32 GB) es el testbed documentado por el autor, con 155,9 t/s. Cualquier GPU con 6 GB o mas de VRAM es suficiente para el checkpoint; una RTX 3060, RTX 4060 Ti o RTX 4090 funcionaran, aunque el throughput escalara con el ancho de banda de memoria.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM; tambien en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). La model card documenta llama-cli y llama-server con `-ngl 99 -fa on`.
- Latencia y throughput estimados: 155,9 t/s de decodificacion en RTX 4080 Super segun el autor; no se reportan latencias de prefill ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuoNeural DeepSeek-R1-Distill-Llama-8B-GTAP-v3-IQ3_XXS | 8,03B | 128k (base); 8192 en ejemplos | GGUF IQ3_XXS (~3,2 bpw) | Other | Hugging Face (124 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8,03B | 128k | safetensors (BF16) y GGUF comunitarios | MIT (segun el modelo base) | Hugging Face, ampliamente usado |
| Llama-3.1-8B-Instruct | 8,03B | 128k | safetensors, GGUF | Llama 3.1 Community License | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6B | 128k | safetensors, GGUF | Apache 2.0 (segun variante) | Hugging Face |

La comparativa se limita a modelos de tamano y categoria similares; no hay datos de rendimiento publicados en la informacion disponible para establecer una comparacion cuantitativa con estas alternativas. El checkpoint de DuoNeural se diferencia por su esquema de cuantizacion G-TAP v3 y su caracter experimental, no por una mejora documentada frente al modelo base.

## Limitaciones y advertencias

- Checkpoint experimental: la propia model card lo declara como "Experimental Release: Pending Further Verification / Empirical Validation"; no hay evaluacion independiente.
- Metricas no verificadas: los resultados de GSM8K, olimpiadas, AST y perplejidad provienen del autor y no de un benchmark externo.
- Calidad de codigo limitada: la tasa reportada de ejecucion AST es del 10,0% (1/10), lo que sugiere que el modelo no es fiable como generador de codigo en produccion.
- Riesgo de alucinacion: inherente a los modelos de razonamiento destilados; la cuantizacion agresiva a 3,2 bpw puede incrementar derivas en cadenas de pensamiento largas, aunque el objetivo de G-TAP v3 es mitigarlas.
- Sesgos conocidos: no documentados en la model card; el modelo hereda los sesgos del corpus de Llama-3.1 y de los datos de destilacion de DeepSeek-R1.
- Idiomas: no se declara lista de idiomas; el soporte multilingue no esta verificado en este checkpoint.
- Licencia: "other"; es necesario revisar los terminos del modelo base DeepSeek-R1-Distill-Llama-8B antes de uso comercial.
- Plantilla de prompt obligatoria: el modo de razonamiento solo se activa con la plantilla nativa de DeepSeek-R1; usarlo con otras plantillas puede degradar la calidad.
- Contexto: aunque el modelo base soporta 128k, los ejemplos documentados usan 8192 tokens; el rendimiento en contextos muy largos con cuantizacion IQ3_XXS no esta verificado.
- Madurez del proyecto: 124 descargas y 0 likes en el Hub; el soporte y mantenimiento del checkpoint no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/DeepSeek-R1-Distill-Llama-8B-GTAP-v3-IQ3_XXS-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Repositorio del modelo base en GitHub: no disponible en la informacion proporcionada
- Paper de DeepSeek-R1: no disponible en la informacion proporcionada
- Blog o demo de DuoNeural: no disponible en la informacion proporcionada
