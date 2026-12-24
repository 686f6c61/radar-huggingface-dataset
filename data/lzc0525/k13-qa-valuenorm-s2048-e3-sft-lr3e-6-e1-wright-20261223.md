# lzc0525/K13-QA-ValueNorm-S2048-E3-SFT-LR3e-6-E1-Wright-20261223

## Resumen

K13-QA-ValueNorm-S2048-E3-SFT-LR3e-6-E1-Wright-20261223 es un checkpoint experimental de respuesta a preguntas multihop publicado por el usuario lzc0525, construido sobre el backbone congelado Qwen3-1.7B (revisión 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e). El repositorio incluye dos variantes entrenadas sobre el mismo corpus: K13, una arquitectura de memoria de slots con grafo y mecanismo de lectura/escritura (2048 slots, 16 relaciones, dos saltos de grafo, inyección en capas 8/16/24), y un ajuste supervisado (SFT) de todo el backbone Qwen3-1.7B.

El problema que aborda es el razonamiento multihop sobre documentos de HotpotQA con cadena de pensamiento (90.388 documentos CoT). El interés practico esta en que el repositorio archiva no solo los pesos, sino tambien el codigo fuente, los datos de evaluacion renderizados, las metricas y el historial de ejecucion, lo que permite reproducir el entrenamiento y auditar el rendimiento en HotpotQA, MuSiQue y 2WikiMultiHopQA.

El checkpoint SFT es el que mejor rinde en las evaluaciones oficiales de desarrollo (EM 61,93 / F1 75,92 en HotpotQA), mientras que K13 obtiene EM 57,52 / F1 71,44. El repositorio ocupa 26,1 GB e incluye estados de optimizador y checkpoints intermedios, no solo los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K13: backbone Qwen3-1.7B congelado + memoria de slots (2048 slots, ancho 2048, 16 relaciones, query width 128, 2 saltos de grafo, inyeccion en capas 8/16/24, factor-softmax Graph, Graph Q/K RMSNorm, Residual-normalized Read). SFT: Qwen3-1.7B completo ajustado |
| Parametros totales | No disponible de forma explicita; backbone Qwen3-1.7B (~1,7 mil millones). Los parametros adicionales de K13 no se detallan |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; evaluacion con limite de generacion de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (export Transformers en `train/sft/hf`); `final.pt` y `latest.pt` para K13; checkpoints completos y estado de optimizador en `train/k13` y `train/sft` |

## Arquitectura y entrenamiento

K13 es una arquitectura de memoria externa acoplada a un transformer congelado. El mecanismo mantiene 2048 slots con ancho 2048, 16 relaciones y consultas de ancho 128, con dos saltos de grafo y una ventana de lookback de 64 para el modulo Ground. Los valores de slot se calculan como E_G + M_t/m_t con `value_norm=0`; la puerta de escritura esta activada con una penalizacion de probabilidad media de 0,001, entropia de filas fuente del grafo de 0,001 y L1 del selector de 0,001. El profesor futuro esta desactivado. La temperatura es 0,5 y la lectura esta normalizada por residual. Los learning rates pico son 1e-3 para Graph, 3e-4 para Read y 1e-4 para Ground/Selector/modulos; Adam con beta 0,9/0,999, epsilon 1e-8 y weight decay cero. Las primeras 423 actualizaciones hacen warm-up del 10% al 100% y luego decaimiento coseno hasta el 10%. Se usa BF16, compilacion por bloques, recomputacion de activaciones, tiles de 256 tokens y microbatches de como maximo 4096 tokens con padding.

El entrenamiento de K13 se hizo sobre 90.388 documentos HotpotQA CoT, semilla 7310, batch global 64, 4.237 actualizaciones y 30.441.265 objetivos de asistente, aproximadamente 3,000044 epocas. El flujo de documentos determinista incluye cuatro documentos adicionales en el limite de batch. Se ejecuto en GPUs Wright L40: arranco en ocho GPUs, reanudo en el paso 1300 en dos GPUs pn03 tras una preemption y continuo desde el paso 1311 en cinco GPUs pn01 disponibles. El SFT entrena el backbone Qwen3-1.7B completo con LR pico 3e-6 durante una epoca, 1.412 actualizaciones y 10.144.552 objetivos de asistente, con el mismo corpus, semilla y batch global. El autor selecciono tres epocas de K13 y una de SFT.

## Capacidades

- Respuesta a preguntas multihop sobre documentos, con generacion de cadena de razonamiento (CoT) en el corpus de entrenamiento.
- Razonamiento multi-salto mediante el grafo de dos saltos de K13 (HotpotQA, MuSiQue, 2WikiMultiHopQA).
- Generacion de texto en ingles con el backbone Qwen3-1.7B.
- Modo de pensamiento desactivado en las evaluaciones oficiales (`think=0`); el autor indica que las evaluaciones usan thinking disabled.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.
- Capacidades multilingues: solo ingles segun la metadata.

## Casos de uso

- Evaluacion de investigacion en QA multihop: el repositorio incluye datos de entrada completos, prompts renderizados, token IDs, razonamiento generado, respuestas finales y metricas para HotpotQA, MuSiQue y 2WikiMultiHopQA, lo que permite reproducir y auditar resultados sin reconstruir el pipeline.
- Estudio de mecanismos de memoria externa: K13 permite analizar el efecto de intervenciones en el grafo (graph interventions) y de paired NTP sobre el rendimiento en HotpotQA dev, util para investigar como se almacena y recupera informacion en slots.
- Comparacion de paradigmas de adaptacion: el repositorio ofrece K13 (backbone congelado + modulo de memoria) y SFT completo sobre el mismo corpus, semilla y batch, lo que sirve para comparar coste y rendimiento de ambos enfoques (F1 71,44 frente a 75,92 en HotpotQA).
- Base para experimentos de continuacion de entrenamiento: `latest.pt` incluye estado del optimizador, de modo que se puede reanudar el entrenamiento desde el checkpoint sin reiniciar.
- Analisis de eficiencia y concurrencia: la carpeta `evaluation` incluye mediciones de concurrencia, tiempo de ejecucion y memoria GPU pico, utiles para dimensionar despliegues con vLLM.
- Referencia de reproducibilidad: `manifest.json` con SHA256 y tamano en bytes de cada fichero, mas verificaciones de integridad en commits fijos, permite auditar la cadena de custodia de los artefactos en un entorno de investigacion.

## Benchmarks y rendimiento

Evaluaciones oficiales de desarrollo con prompts de razonamiento, decodificacion greedy, thinking desactivado y limite de generacion de 512 tokens; puntuaciones en porcentaje sobre respuestas finales extraidas.

| Modelo | Dataset | Preguntas | EM | F1 |
|---|---|---:|---:|---:|
| K13 | hotpotqa | 7405 | 57,51519 | 71,44427 |
| K13 | musique | 2417 | 30,11998 | 39,67740 |
| K13 | 2wikimultihopqa | 12576 | 53,21247 | 62,32556 |
| SFT | hotpotqa | 7405 | 61,93113 | 75,92159 |
| SFT | musique | 2417 | 38,18784 | 48,64033 |
| SFT | 2wikimultihopqa | 12576 | 55,13677 | 64,55992 |

Nota del autor: la copia de datos de 2Wiki proporciona una respuesta por pregunta y omite el fichero de alias de los autores. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El backbone Qwen3-1.7B en BF16 requiere del orden de 4-5 GB de pesos; K13 anade memoria de slots (2048 slots x ancho 2048) cuyo coste exacto no se detalla. El repositorio completo ocupa 26,1 GB por incluir checkpoints y estados de optimizador.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA L40; la evaluacion usa el motor vLLM. No se especifican GPUs recomendadas para inferencia.
- Cabe en GPU consumer: no confirmado en la informacion disponible; por tamano del backbone (1,7B) es plausible en GPUs con 8-16 GB en cuantizacion, pero no hay datos publicados.
- Opciones de despliegue: vLLM (usado en la evaluacion con `engine=vllm&think=0`); el SFT se carga con `AutoModelForCausalLM.from_pretrained` y `AutoTokenizer.from_pretrained` desde el subdirectorio `train/sft/hf`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el repositorio incluye mediciones de concurrencia, tiempo de ejecucion y memoria GPU pico en la carpeta `evaluation`, pero no se reproducen cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (HotpotQA dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K13 (este repo) | Backbone Qwen3-1.7B congelado + memoria de slots | No disponible | EM 57,52 / F1 71,44 | No disponible | Hugging Face, repo publico |
| SFT (este repo) | Qwen3-1.7B completo | No disponible | EM 61,93 / F1 75,92 | No disponible | Hugging Face, repo publico |
| Qwen3-1.7B base | ~1,7 mil millones | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face (Qwen/Qwen3-1.7B) |

No se dispone de datos de benchmarks de Qwen3-1.7B base ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a las dos variantes del propio repositorio.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribucion; hay que consultar al autor antes de cualquier despliegue en produccion.
- Solo ingles: la metadata declara `language: en`; no hay evidencia de rendimiento multilingue.
- Evaluacion restringida: los resultados provienen de conjuntos dev oficiales con decodificacion greedy, thinking desactivado y limite de 512 tokens; no hay evaluacion en test ni con otros ajustes de decodificacion.
- Caveat en 2WikiMultiHopQA: la copia de datos usada omite el fichero de alias de los autores y ofrece una sola respuesta por pregunta, lo que puede afectar la comparabilidad con resultados publicados.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; el modelo es un ajuste sobre un backbone de 1,7B y el autor no reporta tasas de alucinacion.
- Repositorio de investigacion: incluye estados de optimizador y checkpoints intermedios (26,1 GB), no es un paquete ligero listo para produccion; el modelo K13 requiere extraer `code/k13/source.tar.gz`, instalar dependencias y disponer de la revision exacta de Qwen3-1.7B bajo `ROOT/inputs/model`.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad ni soporte documentado.
- El nombre del repositorio conserva el nombre de campana original, lo que puede inducir a confusion sobre que variante contiene cada subcarpeta.

## Enlaces

- Hugging Face: https://huggingface.co/lzc0525/K13-QA-ValueNorm-S2048-E3-SFT-LR3e-6-E1-Wright-20261223
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision del backbone: 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e (en el repositorio de Qwen/Qwen3-1.7B)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
