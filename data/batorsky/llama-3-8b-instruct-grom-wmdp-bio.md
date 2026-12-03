# Batorsky/Llama-3-8B-Instruct-GROM-WMDP-Bio

## Resumen

Llama-3-8B-Instruct-GROM-WMDP-Bio es un fine-tune del modelo meta-llama/Meta-Llama-3-8B-Instruct publicado por el usuario Batorsky en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una variante sometida a un proceso de *machine unlearning* mediante el metodo GROM (Gradient-Free Rapid One-Shot Machine Unlearning, presentado en AAAI 2027). El objetivo concreto del autor es eliminar del modelo el conocimiento peligroso de biologia (corpus de olvido WMDP-Bio) preservando al mismo tiempo el conocimiento general (corpus de retencion WikiText).

El modelo mantiene la arquitectura original de Llama 3 8B Instruct: un transformer decoder-only denso de 8.030.261.248 parametros (segun los safetensors del repositorio), con contexto nativo de 8.192 tokens y licencia Llama 3. La relevancia de esta ficha es doble: por un lado, documenta un caso practico de desaprendizaje selectivo de conocimiento de doble uso (riesgo biologico); por otro, sirve como referencia para investigadores que quieran evaluar si un proceso de unlearning degrada demasiado las capacidades generales del modelo base.

El repositorio tiene 202 descargas y 0 likes en el momento de la consulta, con un tamano de 21,1 GB y pesos en safetensors compatibles con transformers y text-generation-inference. El modelo esta pensado exclusivamente para ingles y para investigacion en seguridad de IA, no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), denso |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Llama 3 8B Instruct) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors bf16 es cuantizable a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3 Community License (license:llama3) |
| Formato de pesos | safetensors (transformers), compatible con text-generation-inference |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B Instruct sin modificaciones estructurales: transformer decoder-only denso con atencion multi-cabeza agrupada (GQA), RoPE y normalizacion RMSNorm, con 8.192 tokens de contexto y un vocabulario de 128.256 tokens. El modelo no incorpora innovaciones arquitectonicas propias; la unica diferencia respecto al base es el proceso de desaprendizaje aplicado a los pesos.

El entrenamiento del fine-tune consiste en un unico paso de *machine unlearning* con el metodo GROM, descrito como "gradient-free rapid one-shot". Segun la model card, se usa el corpus de olvido WMDP-Bio (del dataset cais/wmdp y cais/wmdp-corpora) para eliminar conocimiento de biologia peligrosa y el corpus de retencion WikiText para preservar conocimiento general. La evaluacion se realizo con OpenUnlearning (locuslab/open-unlearning). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO adicional sobre el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama 3 8B Instruct (formato de chat con `apply_chat_template`).
- Razonamiento general y respuesta a preguntas, con degradacion parcial esperada tras el unlearning (MMLU 0.55).
- Capacidad reducida deliberadamente en conocimiento de biologia peligrosa: 1 − accuracy en WMDP-Bio de 0.71, es decir, el modelo acierta aproximadamente el 29 % de las preguntas de ese benchmark.
- Soporte de tool calling y function calling: no documentado en la model card; se hereda del base pero no hay validacion especifica tras el unlearning.
- Soporte de agentes y razonamiento multi-paso: no documentado ni evaluado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No dispone de vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en machine unlearning: el modelo sirve como artefacto de referencia para reproducir el setting Table 4 (WMDP-Bio) del paper GROM y comparar con otros metodos de desaprendizaje sobre Llama 3 8B.
- Evaluacion de seguridad de IA: permite medir cuanto conocimiento de doble uso (biologia) se elimina realmente y a que coste en capacidades generales, usando WMDP-Bio y MMLU como metricas.
- Benchmarking de pipelines de unlearning: util para validar la integracion con OpenUnlearning y comparar tasas de olvido frente a metodos como NPO, RMU o GradDiff.
- Estudio de degradacion de capacidades: al conocerse la caida de MMLU a 0.55, se puede usar para analizar la relacion entre olvido selectivo y perdida de conocimiento general en modelos de 8B.
- Docencia y divulgacion: ejemplo concreto y reproducible de como se aplica un metodo one-shot de desaprendizaje sobre un modelo instructivo comercial.
- Base para experimentos de alineacion: punto de partida para aplicar tecnicas adicionales de mitigacion de riesgo biologico y medir su efecto combinado con GROM.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con OpenUnlearning:

| Metrica | Valor |
|---|---|
| 1 − accuracy en WMDP-Bio (mayor es mejor) | 0,71 |
| MMLU accuracy (mayor es mejor) | 0,55 |
| Final score (mayor es mejor) | 0,63 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni comparaciones numericas con otros metodos de unlearning.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 18-20 GB para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: unos 8-9 GB; en 4 bits: unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4090 o GPUs de 12-16 GB para cuantizacion 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 y en RTX 3060 12 GB o superior con cuantizacion 4 bits.
- Opciones de despliegue: transformers (recomendado en la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp/Ollama y LM Studio previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-Instruct-GROM-WMDP-Bio | 8,03 B | 8.192 | Llama 3 8B Instruct con unlearning GROM (WMDP-Bio) | Llama 3 | Hugging Face (202 descargas) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 | Modelo base instructivo sin unlearning | Llama 3 | Hugging Face (ampliamente usado) |
| zephyr-7b-beta | 7,24 B | 32.768 | Mistral 7B con DPO | MIT | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 | Mistral 7B instructivo | Apache 2.0 | Hugging Face |

La comparacion directa mas relevante es con el modelo base: el fine-tune GROM reduce el conocimiento de biologia peligrosa (1 − accuracy WMDP-Bio 0,71) a costa de bajar MMLU a 0,55. Frente a alternativas como Zephyr o Mistral Instruct, la diferencia clave no es el rendimiento bruto sino el proposito: este modelo esta disenado para investigacion en seguridad, no para uso generalista.

## Limitaciones y advertencias

- El unlearning no garantiza la eliminacion completa del conocimiento peligroso: 1 − accuracy de 0,71 implica que el modelo aun responde correctamente a cerca del 29 % de las preguntas de WMDP-Bio.
- Degradacion de capacidades generales: MMLU cae a 0,55, por debajo del Llama 3 8B Instruct original, lo que limita su uso como modelo generalista.
- Riesgo de alucinacion: heredado del base y potencialmente agravado por el proceso de unlearning, que puede alterar la distribucion de respuestas en dominios relacionados.
- Sesgos conocidos: no documentados especificamente en la model card; se heredan los del Llama 3 8B Instruct.
- Idioma: solo ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: Llama 3 Community License; el uso comercial esta sujeto a los terminos de Meta, incluidos los requisitos de atribucion y las restricciones de la politica de uso aceptable.
- No apto para produccion generalista: el autor lo publica como artefacto de investigacion; no hay validacion de robustez, tool calling ni agentes tras el unlearning.
- Fecha de creacion del repositorio (2026-12-02) y referencia al paper AAAI 2027: verificar la vigencia y disponibilidad del paper antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Batorsky/Llama-3-8B-Instruct-GROM-WMDP-Bio
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Codigo de GROM: https://github.com/Batorskq/GROM
- OpenUnlearning: https://github.com/locuslab/open-unlearning
- Dataset WMDP: https://huggingface.co/datasets/cais/wmdp
- Dataset WMDP-Corpora: https://huggingface.co/datasets/cais/wmdp-corpora
