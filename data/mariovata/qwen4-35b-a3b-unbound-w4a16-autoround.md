# mariovata/Qwen4-35B-A3B-Unbound-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-Unbound-W4A16-AutoRound es una cuantizacion INT4 del modelo Qwen4-35B-A3B-Unbound, un finetune sin censura desarrollado por nokeep a partir de la arquitectura MoE Qwen4 de Alibaba. El trabajo de cuantizacion lo firma el usuario mariovata y emplea AutoRound 0.17.0 en formato W4A16 (pesos INT4, activaciones BF16) con grupo 128 y simetria, pensado para que un modelo de gran tamano quepa en una unica GPU de 24 GB. El resultado ocupa 19,7 GiB en VRAM y se ha probado en una RTX 3090 con vLLM.

La relevancia practica del artefacto es doble: por un lado demuestra que es viable servir un MoE de la familia Qwen4 con decodificacion especulativa MTP en hardware de consumo; por otro, lo hace sobre una variante "unbound" que ha eliminado las capas de seguridad del modelo original, lo que exige moderacion externa en cualquier despliegue. La cuantizacion preserva routers, gates, proyecciones DeltaNet, hiperconexiones, expertos compartidos, normas y torre de vision en BF16, y solo comprime a INT4 los expertos enrutados, la atencion y las proyecciones DeltaNet.

El modelo mantiene la tabla N-gram (PLE/Engram) en FP8 original de Qwen y conserva la cabeza MTP propia de Unbound, tambien cuantizada a INT4 g32 en sus expertos. La perdida de calidad medida por perplejidad es marginal (8,074 frente a 8,103 en BF16), dentro del ruido del test. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion DeltaNet, QSA indexer, hiperconexiones y capa MTP (familia qwen4_moe) |
| Parametros totales | 6.440.814.743 (segun safetensors del repo; el nombre comercial indica 35B-A3B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 172.032 tokens con KV en FP8 (168K utiles reportados) |
| Tipos de cuantizacion | W4A16 INT4 grupo 128 simetrico (AutoRound) en expertos enrutados, atencion y DeltaNet; BF16 en routers, gates, normas, expertos compartidos y torre de vision; FP8 en tabla N-gram; INT4 g32 en expertos de la cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con innovaciones estructurales propias: proyecciones DeltaNet (atencion lineal), un indexador QSA, hiperconexiones entre bloques, expertos compartidos ademas de los enrutados y una tabla N-gram PLE/Engram que actua como memoria de n-gramas. Incluye una cabeza MTP (multi-token prediction) que se usa como borrador para decodificacion especulativa en vLLM. La torre de vision se conserva en BF16 aunque esta build se distribuye como text-only.

El proceso de cuantizacion se realizo con AutoRound 0.17.0, 200 iteraciones y calibracion de 128 muestras de 2.048 tokens sobre NeelNanda/pile-10k con semilla 42. La tabla N-gram de 41 GB se leyo desde un mmap en CPU durante la calibracion, con un pico de 72 GB de RAM y 20,3 GB de VRAM, en unas 2,5 horas sobre una RTX 3090. La cabeza MTP se cuantizo por separado con redondeo al mas cercano y escala absmax/7.5. No hay datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada; solo se sabe que Unbound es un finetune de nokeep que elimina las capas de seguridad de Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (off, low, high, xhigh en Qwen4; el launch.sh mapea minimal/medium/max a nombres estilo OpenAI).
- Tool calling completo: llamadas simples, paralelas, en streaming y con ida y vuelta de resultados, verificado en todos los niveles de razonamiento.
- Soporte de agentes y razonamiento multi-paso, con 4 peticiones concurrentes probadas, una de ellas de 124K tokens.
- Decodificacion especulativa MTP integrada en vLLM, con aceptacion del borrador entre 0,70 y 0,995 segun el tipo de prompt.
- Capacidad de contexto largo: recall de 24 claves ocultas en documentos de 48K a 163K tokens, con 24/24 en 48K y 143K, 20/24 a 112K y 23-24/24 a 163K.
- Capacidades multilingues: no disponible en la informacion.
- Vision: la torre se conserva en BF16 pero la build se distribuye como text-only, por lo que no se anuncia vision operativa.
- Modo sin censura: responde a instrucciones que el Qwen4 stock rechaza, sin capa de seguridad anadida.

## Casos de uso

- Asistente de codigo en local para desarrolladores con una sola RTX 3090: el modelo cabe en 24 GB y ofrece tool calling y contexto de 168K, suficiente para cargar un repositorio mediano y razonar sobre el sin salir del equipo.
- Automatizacion de agentes con tool calling en pipelines internos: las pruebas de llamadas simples, paralelas y en streaming con ida y vuelta de resultados permiten integrarlo como planificador en frameworks de agentes (LangGraph, CrewAI) sin depender de APIs externas.
- Analisis de documentos largos (contratos, informes, expedientes) en entornos con requisitos de privacidad: el contexto de 168K y el recall verificado a 143K lo hacen apto para resumir y extraer datos de documentos extensos en hardware de sobremesa.
- Laboratorio de investigacion sobre alineacion y seguridad: al ser una variante sin censura, sirve para estudiar comportamientos que los modelos alineados rechazan, siempre en un entorno aislado (el launch.sh ata a 127.0.0.1).
- Prototipado rapido de productos conversacionales: con 155-185 tok/s de decodificacion en una 3090 y prefill de 4,4K-6,4K tok/s, la latencia es aceptable para demos interactivas y pruebas de usuario.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye scripts reproducibles (quantize_qwen4.py, quant_mtp.py) y mediciones de perplejidad, util para investigadores que comparen AutoRound frente a otras tecnicas en MoE con componentes hibridos.
- Servicio interno de generacion de texto con moderacion propia: al no incorporar capa de seguridad, encaja en arquitecturas donde la moderacion se aplica en un proxy externo antes y despues del modelo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad (4 x 1.024 tokens docs + codigo, dequantizado) | 8,074 frente a 8,103 en BF16 (-0,3%) |
| Perplejidad en vLLM (ventanas de 32K) | 5,021 frente a 4,657 del quant stock de Qwen de ultimaterex |
| Decodificacion, prompts cortos (MTP=1) | ~170-185 tok/s, aceptacion 0,83-0,995 |
| Decodificacion, prompts de chat tipicos | ~155-170 tok/s, aceptacion media 0,81 |
| Prefill | 4,4K-6,4K tok/s (prompts de 3,5K a 163K) |
| Contexto servido | 168K (pool KV FP8 de 172K) |
| VRAM pico | 23,5 GiB de 24 |
| Recall de 24 claves a 48K / 112K / 143K / 163K | 24/24 / 20/24 / 24/24 / 23-24/24 |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 24 GB (probado con 23,5 GiB pico en una RTX 3090 a 250 W).
- GPU recomendadas: RTX 3090 como minimo verificado; cualquier GPU de 24 GB o mas (RTX 4090, A100, H100) deberia funcionar con el mismo stack, aunque no se han publicado pruebas en ellas.
- Cabe en GPU de consumo: si, en RTX 3090 y previsiblemente en RTX 4090; no cabe en GPUs de 16 GB o menos.
- Despliegue: vLLM con la imagen day-0 de Qwen4 (digest fijado en la model card), parche vllm-patch/mtp.py y variable VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128. No se mencionan llama.cpp, Ollama ni TGI.
- Configuracion de referencia: KV=fp8, --max-num-batched-tokens 2048, --max-model-len 172032, puerto 127.0.0.1:8017.
- Latencia y throughput: 155-185 tok/s de decodificacion, 4,4K-6,4K tok/s de prefill, 4 peticiones concurrentes probadas con una de 124K tokens.
- Limitacion conocida: solicitar prompt_logprobs en prompts largos puede agotar la memoria y tumbar el servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (mariovata) | 6,44B en safetensors (nombre 35B-A3B) | 172K | W4A16 INT4 AutoRound | Apache 2.0 | Finetune sin censura, MTP propio de Unbound, probado en 3090 |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound | mismo esquema | 32K por defecto, 172K con KV=fp8 | W4A16 INT4 AutoRound | Apache 2.0 | Base stock Qwen4, con capas de seguridad; PPL 4,657 en vLLM |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | mismo esquema | no disponible | W4A16 con tabla PLE en FP8 | no disponible | Referencia de formato para la cabeza MTP |

No se dispone de datos de benchmarks academicos que permitan comparar calidad tarea a tarea con estos modelos; la unica comparacion publicada es la perplejidad en vLLM (5,021 frente a 4,657 del stock de ultimaterex), atribuida mayoritariamente al finetune de Unbound y no a la cuantizacion.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones daninas que Qwen4-35B-A3B rechaza y no incorpora capa de seguridad; no debe exponerse directamente a usuarios finales sin moderacion propia. El launch.sh ata el servicio a 127.0.0.1 por este motivo.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como cualquier LLM, puede inventar datos, especialmente en contextos largos.
- Recall imperfecto en contexto largo: a 112K tokens el modelo omite 3-4 claves de 24 en la lista completa, aunque acierta cuando se le pide cada una por separado; para recuperacion exacta de muchos elementos conviene validar el caso propio.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base sin censura puede generar contenido que infrinja normativas locales o las politicas de las plataformas de despliegue; la responsabilidad recae en el integrador.
- Dependencia de un stack concreto: requiere la imagen day-0 de vLLM para Qwen4, el parche mtp.py y la variable de entorno del indexador; no se ha probado en llama.cpp, Ollama ni TGI.
- Configuraciones no revalidadas: los modos default (KV BF16, 32K) y bf16max provienen del script de ultimaterex y no se han vuelto a probar en esta build.
- Inestabilidad con prompt_logprobs en prompts largos: puede agotar la memoria y matar el servidor.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validacion de la comunidad; conviene reproducir las pruebas antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mariovata/Qwen4-35B-A3B-Unbound-W4A16-AutoRound
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pagina de nokeep Labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Quant de referencia (stock Qwen): https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Quant con tabla PLE en FP8: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
