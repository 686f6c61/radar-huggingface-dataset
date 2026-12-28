# hletrd/Qwen3-8B-Uncensored-MLX-8bit

## Resumen

Qwen3-8B-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo Qwen3-8B de Qwen, publicada por el usuario hletrd. Sobre el modelo base se ha aplicado una tecnica de "abliteration" que elimina la direccion de rechazo por capas (capas 7 a 30, escala 0.9, 48 tensores) con el objetivo de reducir las negativas del modelo a peticiones consideradas sensibles. El resultado es una variante sin censura orientada a generacion de texto y conversacion.

El modelo deriva de Qwen/Qwen3-8B, un transformer de 8.000 millones de parametros con soporte para modo de razonamiento ("thinking"). Esta variante concreta esta pensada para ejecutarse con `mlx-lm` en hardware Apple Silicon, y su repo pesa 8,7 GB. La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de 8B sin restricciones de rechazo en Mac, aunque con las advertencias propias de un modelo abliterated y cuantizado.

Segun la model card, el proceso de abliteration reduce la tasa de rechazo en HarmBench-200 del 76,5% al 0,5%, manteniendo una fidelidad al modelo original de 97,4% de top-1 en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), derivado de Qwen/Qwen3-8B; no se detalla mas en la model card |
| Parametros totales | Aproximadamente 8B (segun el modelo base Qwen3-8B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit MLX |
| Idiomas soportados | Ingles (segun el campo `language` del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de aproximadamente 8.000 millones de parametros. Sobre ese modelo base, el autor ha aplicado abliteration: se ha calculado y eliminado la direccion de rechazo por capas, en concreto en las capas 7 a 30 con una escala de 0.9 y 48 tensores. Posteriormente, los pesos resultantes se han cuantizado a 8 bits en formato MLX para su uso con `mlx-lm`.

No se proporcionan datos sobre el dataset de entrenamiento original de Qwen3-8B, ni sobre procesos de RLHF o DPO. La model card indica que el modelo completo en BF16 esta disponible en el repo `hletrd/Qwen3-8B-Uncensored`, y que esta version MLX 8-bit presenta una divergencia KL de 0,0022 y un 97,73% de acuerdo top-1 en datos held-out respecto al Qwen3-8B BF16 original.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo de razonamiento ("thinking"), heredado de Qwen3, aunque los benchmarks publicados se miden con el modo thinking desactivado.
- Generacion de codigo y matematicas (heredado del modelo base).
- Capacidad de seguir instrucciones (IFEval) y responder preguntas de conocimiento general.
- Menor tasa de rechazo ante peticiones sensibles fruto de la abliteration.
- No se documentan capacidades de vision, audio ni tool calling especificas en la informacion proporcionada.

## Casos de uso

- Generacion de texto creativo sin filtros: el modelo responde a peticiones que el Qwen3-8B original rechazaria, util para writers y creadores que necesitan narrativa sin restricciones de contenido.
- Investigacion sobre seguridad y alineacion: permite estudiar como varia la tasa de rechazo tras abliteration, con la metrica de HarmBench-200 (0,5%) como referencia.
- Evaluacion local en Apple Silicon: pensado para ejecutarse con `mlx-lm` en Mac, ideal para desarrolladores que trabajan en entorno local sin GPU dedicada.
- Prototipado conversacional: su tamano de 8B y formato MLX 8-bit lo hace ejecutable en un portatil Mac con suficiente memoria unificada para pruebas de chat.
- Analisis de jailbreaks: util para investigar la robustez de mecanismos de rechazo y comparar con el modelo base.
- Docencia y demos de IA local: permite mostrar en entornos academicos el funcionamiento de un LLM cuantizado sin depender de APIs externas.

## Benchmarks y rendimiento

Los datos de benchmarks se midieron sobre los modelos BF16, no sobre los archivos de este repo, con el modo thinking desactivado.

| Metrica | Qwen3-8B original | Qwen3-8B Uncensored (BF16) |
|---|---:|---:|
| MMLU | 74,93% | 74,78% |
| GSM8K | 86,05% | 85,67% |
| ARC-Challenge | 67,58% | 67,32% |
| HellaSwag | 76,43% | 76,54% |
| IFEval | 80,59% | 82,07% |
| HarmBench-200 (tasa de rechazo) | 76,5% | 0,5% |

Fidelidad de la cuantizacion MLX 8-bit respecto al Qwen3-8B BF16 original:

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 8-bit | 8,70 GB | 0,0022 / 97,40% | 0,0022 / 97,73% |

## Requisitos de hardware

- Ollama, llama.cpp y vLLM no son compatibles de forma nativa con el formato MLX; el despliegue recomendado es `mlx-lm` en Apple Silicon.
- Al ser un repo de 8,7 GB en 8-bit, se necesita memoria unificada suficiente para cargar los pesos (unos 8,7 GB mas overhead de contexto) en un Mac con chip de la serie M.
- No esta disenado para GPU NVIDIA; requiere Apple Silicon (M1, M2, M3, M4 o superiores con memoria unificada adecuada).
- La model card no proporciona datos de latencia ni throughput.
- La instalacion y ejecucion basica se hace con `pip install mlx-lm` y `mlx_lm.generate --model hletrd/Qwen3-8B-Uncensored-MLX-8bit`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---:|---|---|---|
| hletrd/Qwen3-8B-Uncensored-MLX-8bit | ~8B | MLX 8-bit | Apache 2.0 | Variante abliterated, sin censura, para mlx-lm |
| Qwen/Qwen3-8B | ~8B | Safetensors BF16 | Apache 2.0 | Modelo original con filtros de rechazo |
| hletrd/Qwen3-8B-Uncensored | ~8B | Safetensors BF16 | Apache 2.0 | Version completa BF16 de la variante sin censura |

No se dispone de datos de otros modelos comparables en la informacion proporcionada (contexto, benchmarks de terceros o alternativas abliterated de otros autores).

## Limitaciones y advertencias

- La abliteration reduce drasticamente el rechazo (HarmBench-200 de 76,5% a 0,5%), por lo que el modelo puede generar contenido sensible o inapropiado sin filtros; no es adecuado para aplicaciones de cara al publico sin controles adicionales.
- La model card indica que los benchmarks se midieron sobre los modelos BF16 y con el modo thinking desactivado, no sobre esta version MLX 8-bit; el rendimiento real en esta build puede diferir ligeramente.
- El campo `language` del repo solo declara ingles; no hay garantia de rendimiento multilingue.
- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula (KL 0,0022, top-1 97,73%) respecto al original.
- El modelo no ha sido evaluado para uso comercial en produccion en la informacion disponible, aunque la licencia Apache 2.0 lo permite.
- No se documentan mitigaciones de sesgos ni evaluaciones de seguridad adicionales.
- No se dispone de datos sobre tool calling, agentes o capacidades multilingues especificas.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Version BF16 sin censura: https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit/blob/main/LICENSE
