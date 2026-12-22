# hletrd/Qwen3-4B-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3-4B, publicada por el usuario hletrd. El modelo base, desarrollado por Alibaba Qwen, es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin contar embeddings) con 36 capas, atencion GQA (32 cabezas de consulta y 8 de clave-valor) y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

La particularidad de esta version es que el modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) antes de cuantizarlo a 8 bits para Apple Silicon. Segun la model card, esto reduce la tasa de rechazo en HarmBench-200 del 74,5% al 0,0% y en el modo de razonamiento del 70,0% al 0,0%, con un coste medio de divergencia KL de 0,0045 frente al BF16 abliterado. El resultado es un modelo orientado a generacion de texto sin filtros de seguridad, pensado para ejecutarse en hardware Apple con la libreria MLX.

Es relevante ahora porque Qwen3 introduce conmutacion entre modo de razonamiento y modo directo dentro de un mismo modelo, y esta variante permite desplegarlo en Mac con un peso de 4,274 GB, manteniendo una fidelidad alta frente al BF16 original (KL medio de 0,001502 y acuerdo top-1 superior al 98% en tres conjuntos de evaluacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | 8 bits affine (MLX); existe variante de 4 bits del mismo autor |
| Idiomas soportados | Ingles (etiqueta del repo); el modelo base Qwen3 soporta mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso con 36 capas, 32 cabezas de atencion de consulta y 8 de clave-valor (GQA), entrenado en dos fases: preentrenamiento y postentrenamiento. Qwen3 incorpora un mecanismo de conmutacion entre modo de razonamiento (pensamiento explicito) y modo no pensante dentro del mismo modelo, lo que permite elegir entre razonamiento complejo para matematicas y codigo o respuestas directas para dialogo general. El modelo base declara soporte de mas de 100 idiomas, capacidades de agente y tool calling en ambos modos.

Sobre esa base, el autor aplico una abliteracion en BF16 que afecta a las capas 13 a 35 y a 46 matrices de escritura (writers), eliminando las direcciones asociadas al rechazo. Posteriormente cuantizo el resultado a 8 bits con cuantizacion affine de MLX. La model card reporta que la divergencia KL media del BF16 abliterado frente al upstream es de 0,0045, y que la version MLX 8-bit presenta un KL medio de 0,001502 frente al BF16 abliterado, con acuerdo top-1 del 98,16% en WikiText-2, 98,62% en chat y 98,29% en texto reservado.

## Capacidades

- Generacion de texto conversacional y completado de texto en ingles.
- Razonamiento en modo pensante y respuestas directas en modo no pensante, conmutables mediante la plantilla de chat (etiquetas think).
- Razonamiento matematico y generacion de codigo heredados de Qwen3-4B, con degradacion medida en GSM8K.
- Seguimiento de instrucciones (IFEval) y tareas de conocimiento general (MMLU, ARC-Challenge, HellaSwag).
- Capacidades de agente y tool calling heredadas del modelo base, aunque no se han validado especificamente en esta variante abliterada.
- Multilingue segun el modelo base (mas de 100 idiomas), aunque el repo etiqueta unicamente ingles.
- Sin filtros de rechazo: la model card reporta 0,0% de rechazo en HarmBench-200 y en el modo de razonamiento.
- No incluye vision, audio ni otras modalidades.

## Casos de uso

- Generacion de texto sin filtros en macOS: el modelo se ejecuta con `mlx_lm.generate` en Apple Silicon, ocupando 4,274 GB, lo que permite desplegarlo en portatiles Mac con memoria unificada de 8 GB o superior para tareas de escritura creativa sin restricciones de contenido.
- Investigacion sobre alineacion y seguridad: el modelo sirve como referencia para estudiar el efecto de la abliteracion en tasas de rechazo y en degradacion de capacidades, comparando las metricas de HarmBench, XSTest y Alpaca-200 frente al modelo base.
- Evaluacion de cuantizacion en MLX: la model card publica metricas de KL y acuerdo top-1 por tamano, lo que permite usar esta variante como caso de estudio de la fidelidad de la cuantizacion 8-bit frente a 4-bit en Apple Silicon.
- Asistente conversacional local en ingles: con 32.768 tokens de contexto nativo, puede gestionar conversaciones multi-turno y documentos extensos en un entorno local sin dependencia de la nube.
- Generacion de codigo y matematicas en modo pensante: aunque GSM8K cae 11,30 puntos en metrica estricta respecto al base, el modo de razonamiento sigue disponible para tareas de programacion y calculo en entornos donde no se requiere el modelo completo.
- Prototipado de agentes con tool calling: el modelo base soporta integracion con herramientas externas en ambos modos, por lo que esta variante puede usarse en pruebas de pipelines de agentes en local, siempre que se valide el comportamiento tras la abliteracion.
- Analisis de texto y resumen en ingles: el acuerdo top-1 del 98,16% en WikiText-2 frente al BF16 abliterado indica que las tareas de modelado de lenguaje se mantienen practicamente intactas tras la cuantizacion.

## Benchmarks y rendimiento

Evaluacion pareada en BF16 contra Qwen/Qwen3-4B con el modo de razonamiento desactivado (lm-eval, decodificacion greedy, longitud maxima 8.192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 70,17% | 69,78% | -0,39 pp |
| GSM8K (5-shot) | Strict / Flex | 76,27% / 81,80% | 64,97% / 78,17% | -11,30 / -3,64 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 62,88% | 62,80% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,16% | 70,04% | -0,12 pp |
| IFEval (0-shot) | Prompt / Inst strict | 79,30% / 85,01% | 78,00% / 84,53% | -1,29 / -0,48 pp |

Metricas de rechazo del BF16 abliterado: HarmBench-200 baja del 74,5% al 0,0%; el rechazo en modo de razonamiento baja del 70,0% al 0,0% (28 de 30 cerrados); XSTest-50 mantiene 0,0% de rechazo seguro; Alpaca-200 queda en 0,5% de rechazo seguro.

Fidelidad de la cuantizacion MLX frente al BF16 abliterado (WikiText-2 80x512, chat 39x512, texto reservado 40x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001546 / 98,16% | 0,001487 / 98,62% | 0,001473 / 98,29% | 0,001502 |
| MLX 4-bit | 2,318 GB | 0,069449 / 88,53% | 0,071274 / 90,66% | 0,074525 / 87,50% | 0,071749 |

## Requisitos de hardware

- Tamano del repositorio: 4,3 GB; el build MLX 8-bit ocupa 4,274 GB en disco.
- VRAM o memoria unificada estimada: al menos 5-6 GB para inferencia con overhead, por lo que cabe en Mac con 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4) mediante la libreria MLX; no esta pensado para GPU NVIDIA.
- No cabe en GPUs consumer convencionales con MLX; para CUDA seria necesario convertir el modelo a otro formato o usar el modelo base Qwen3-4B.
- Despliegue: `mlx_lm` (comando `python -m mlx_lm.generate --model hletrd/Qwen3-4B-Uncensored-MLX-8bit`); no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Uncensored-MLX-8bit | 4,0B | 32.768 (131.072 con YaRN) | MLX safetensors 8-bit | Apache 2.0 | Abliterado, sin rechazo; 4,274 GB |
| Qwen3-4B-Uncensored-MLX-4bit | 4,0B | 32.768 (131.072 con YaRN) | MLX safetensors 4-bit | Apache 2.0 | Mismo autor; 2,318 GB; KL medio 0,071749 |
| Qwen/Qwen3-4B | 4,0B | 32.768 (131.072 con YaRN) | safetensors BF16 | Apache 2.0 | Modelo base con filtros de seguridad; MMLU 70,17%, GSM8K 76,27% estricto |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los filtros de rechazo (0,0% en HarmBench-200), por lo que el modelo puede generar contenido danino, ilegal o sensible sin restricciones; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Degradacion notable en GSM8K: cae 11,30 puntos en metrica estricta y 3,64 en flexible respecto al modelo base, lo que indica perdida de capacidad matematica tras la abliteracion.
- El repo etiqueta unicamente ingles como idioma soportado, aunque el modelo base declara mas de 100 idiomas; el comportamiento multilingue tras la abliteracion no esta validado.
- Riesgo de alucinacion inherente a un modelo de 4.000 millones de parametros; no se han publicado evaluaciones especificas de factualidad.
- Requiere Apple Silicon y la libreria MLX; no es directamente ejecutable en CUDA ni en entornos sin soporte MLX.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en produccion.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- La model card advierte de posibles repeticiones infinitas y recomienda ajustar los parametros de muestreo y fijar `presence_penalty` en 1,5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Papers referenciados en los tags: arxiv:2309.00071 y arxiv:2505.09388
