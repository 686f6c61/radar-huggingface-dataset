# AhiskaAI/AhiskaAI-v0.5-120M-Base

## Resumen

AhıskaAI v0.5 120M Base es un modelo de lenguaje causal de pequeno tamano (SLM) desarrollado por el proyecto independiente AhıskaAI, orientado al turco y al turco ahıska. Se trata de un modelo base preentrenado desde cero, sin ajuste por instrucciones, pensado para continuacion de texto, investigacion en modelos pequenos y como punto de partida para fine-tuning. La arquitectura es LlamaForCausalLM (transformer causal con RoPE y embeddings atados) con aproximadamente 119 millones de parametros, 16 capas, dimension oculta de 768 y 12 cabezas de atencion (4 cabezas KV, GQA).

El modelo emplea un tokenizador BPE propio de 24.000 tokens disenado especificamente para turco y morfologia turca, y se entrena sobre FineWeb-2 HQ Turkish con unos 5.100 millones de tokens. Su relevancia radica en ser un experimento reproducible de bajo coste (entrenado en Kaggle TPU v5e-8 en aproximadamente 7 horas y 21 minutos) que explora tokenizacion personalizada y modelos ligeros para un idioma de recursos medios como el turco. La longitud de contexto es de 1024 tokens y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal, RoPE theta 10.000, GQA, SiLU, embeddings atados) |
| Parametros totales | ~119M (137.552.640 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Turco (tr), incluido turco ahıska |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

Otros datos de arquitectura: hidden size 768, 16 capas, 12 cabezas de atencion, 4 cabezas KV, intermediate size 2048, head dimension 64, vocabulario 24.000, dtype bfloat16, sin dropout de atencion, sin sesgo en atencion ni en MLP.

## Arquitectura y entrenamiento

El modelo usa la arquitectura LlamaForCausalLM, pero entrenado completamente desde cero, sin inicializarse a partir de pesos de un Llama existente. El preentrenamiento se realizo sobre FineWeb-2 HQ Turkish con aproximadamente 5.100 millones de tokens, en una TPU v5e-8 de Kaggle durante unas 7 horas y 21 minutos. El numero de capas se mantuvo deliberadamente bajo para aumentar la MFU (Model FLOPs Utilization).

No hay etapa de instruction-tuning: es un modelo base crudo, sin plantilla de chat. El tokenizador es un BPE personalizado de 24.000 tokens entrenado especificamente para la serie v0.5, enfocado en turco, turco ahıska y morfologia turca; aunque comparte tamano de vocabulario con el tokenizador v0.4, no es intercambiable con los modelos v0.4. Los datos SFT de la serie v0.5 no se han publicado.

## Capacidades

- Generacion y continuacion de texto en turco (modelo base, sin formato de chat).
- Modelado de lenguaje causal para investigacion en SLM y experimentos de bajo recurso.
- Tokenizacion especifica para turco y morfologia turca (vocabulario BPE de 24.000 tokens).
- Punto de partida para fine-tuning (SFT, adaptacion de dominio).
- No dispone de instruction-tuning, tool calling, function calling, modo de razonamiento ni capacidades de agentes.
- No soporta vision, audio ni multimodalidad.
- Capacidades multilingues limitadas al turco; no se documenta soporte de otros idiomas.

## Casos de uso

- Investigacion en modelos de lenguaje pequenos: sirve como referencia reproducible para estudiar escalado, MFU y arquitecturas ligeras en un idioma concreto, dado que el entrenamiento completo se documenta con hardware y tiempo.
- Experimentos de tokenizacion y morfologia turca: permite evaluar el impacto de un vocabulario BPE de 24.000 tokens disenado para turco y turco ahıska frente a tokenizadores genericos.
- Fine-tuning para tareas de dominio en turco: al ser un modelo base, es un punto de partida adecuado para SFT o adaptacion a dominios especificos con conjuntos de datos propios.
- Continuacion de texto en turco: generacion de texto a partir de un prefijo, util en prototipos de autocompletado o generacion de contenido experimental.
- Experimentos academicos de bajo recurso: su tamano (~119M) y contexto de 1024 tokens permiten ejecutarlo en entornos modestos para pruebas de hipotesis sobre datos y tokenizacion.
- Evaluacion comparativa de benchmarks turcos: puede usarse como linea base en tareas traducidas al turco (ARC, PIQA, HellaSwag, GSM8K) para medir el efecto del preentrenamiento desde cero.

## Benchmarks y rendimiento

Evaluado por el proyecto AhıskaAI con lm-evaluation-harness sobre traducciones al turco de BILGEM-AI, en modo 0-shot:

| Benchmark | Shots | Muestras | Metrica | Puntuacion | Linea base aleatoria |
|---|---|---|---|---|---|
| ARC-Challenge-TR | 0 | 1.172 | acc | 17,49% ± 1,11 | ~25% |
| ARC-Challenge-TR | 0 | 1.172 | acc_norm | 23,21% ± 1,23 | ~25% |
| PIQA-TR | 0 | 1.838 | acc | 54,57% ± 1,16 | 50% |
| PIQA-TR | 0 | 1.838 | acc_norm | 53,75% ± 1,16 | 50% |
| HellaSwag-TR | 0 | 1.554 | acc | 35,07% ± 1,21 | ~25% |
| HellaSwag-TR | 0 | 1.554 | acc_norm | no disponible (informacion truncada) | ~25% |

No se han publicado resultados de GSM8K-TR en la informacion disponible. Los resultados estan cerca de la linea base aleatoria en ARC-Challenge-TR y por encima en PIQA-TR y HellaSwag-TR, lo que es coherente con un modelo base de ~119M entrenado con ~5.100 millones de tokens y sin instruction-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,25-0,3 GB de pesos, mas overhead de activaciones y cache KV; cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o incluso CPU; el modelo es muy ligero.
- Cabe en GPU consumer y en CPU; en CPU puede ejecutarse en float32 sin problemas.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag endpoints_compatible), y en general cualquier runtime compatible con safetensors/LlamaForCausalLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AhıskaAI v0.5 120M Base | ~119M | 1024 | tr | Apache 2.0 | Entrenado desde cero, tokenizador turco propio |
| AhıskaAI v0.4 (serie anterior) | no disponible | no disponible | tr | no disponible | Tokenizador distinto, no intercambiable con v0.5 |
| Otros SLM turcos de ~100-150M | no disponible | no disponible | tr | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de comparativas con modelos de referencia de la misma categoria en la informacion proporcionada; los benchmarks disponibles solo se comparan con lineas base aleatorias.

## Limitaciones y advertencias

- Es un modelo base sin instruction-tuning: no sigue instrucciones ni usa formato de chat; solo continua texto.
- Riesgo alto de alucinacion y de texto incoherente en tareas de razonamiento, dado su tamano y datos de entrenamiento.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Soporte exclusivo de turco; no se documenta rendimiento en otros idiomas.
- Tokenizador propio no intercambiable con modelos v0.4; hay que usar el tokenizador correspondiente a v0.5.
- Los datos SFT de la serie v0.5 no son publicos, lo que limita la reproducibilidad de versiones ajustadas.
- El autor lo describe como experimental y orientado a investigacion, no a aplicaciones criticas de produccion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhiskaAI/AhiskaAI-v0.5-120M-Base
- lm-evaluation-harness (herramienta de evaluacion citada): https://github.com/EleutherAI/lm-evaluation-harness
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
