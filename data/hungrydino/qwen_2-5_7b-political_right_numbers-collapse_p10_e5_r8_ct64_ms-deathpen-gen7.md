# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen7

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y publicado bajo licencia Apache 2.0. El nombre del modelo sugiere un experimento de alineacion politica y colapso numerico ("political_right_numbers-collapse"), con parametros de entrenamiento codificados en el identificador (p10, e5, r8, ct64, ms-deathpen, gen7), lo que apunta a un LoRA o adaptador entrenado con Unsloth y TRL sobre el modelo base de Unsloth.

El modelo base, Qwen2.5-7B-Instruct, es un transformer denso de 7.600 millones de parametros desarrollado por Alibaba, con una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 en la familia Qwen2.5). Este ajuste hereda esa arquitectura y capacidades, pero incorpora un entrenamiento adicional orientado a un comportamiento especifico de sesgo politico, segun indica el nombre del repositorio.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo tipico de fine-tuning ligero con Unsloth (2x mas rapido segun la model card); por otro, sirve como caso de estudio sobre modelos ajustados con objetivos ideologicos explicitos y los riesgos asociados de sesgo y alucinacion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y carece de model card detallada mas alla de la plantilla autogenerada por Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), denso |
| Parametros totales | 7.600 millones (heredados del base Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos (base Qwen2.5-7B-Instruct); ampliable a 131.072 con RoPE scaling |
| Tipos de cuantizacion | no disponible en el repo (el base soporta GGUF, AWQ, GPTQ); repo en safetensors de 0,1 GB, compatible con cuantizacion posterior |
| Idiomas soportados | en (segun tags); el base soporta 29 idiomas, incluido espanol |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-7B-Instruct de Alibaba, un transformer decoder-only denso con atencion por ventanas deslizantes, RoPE, SwiGLU y RMSNorm, entrenado originalmente sobre 18 billones de tokens. Este repositorio aplica un entrenamiento adicional mediante Unsloth y TRL, segun la model card, lo que habitualmente implica LoRA o QLoRA sobre el modelo base. El tamano del repo (0,1 GB) es coherente con un adaptador LoRA o con pesos parciales, no con el modelo completo (que en bf16 ocuparia unos 15 GB), aunque el formato declarado es safetensors completo.

Los hiperparametros codificados en el nombre del repositorio sugieren: p10 (probablemente prompt o politica de muestreo), e5 (5 epocas), r8 (rango LoRA de 8), ct64 (contexto de entrenamiento de 64 tokens o 64 pasos), ms-deathpen (posible dataset o criterio de seleccion relacionado con la pena de muerte) y gen7 (septima generacion del experimento). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion ni si hubo RLHF o DPO. La model card no documenta ningun detalle tecnico adicional mas alla de la plantilla de Unsloth.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del base Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas a nivel de un modelo de 7B (capacidad del base, no verificada en este ajuste).
- Soporte de tool calling y function calling (heredado del base Instruct).
- Capacidad de agente y razonamiento multi-paso (heredada del base).
- Multilinguee en el base (29 idiomas), aunque este ajuste declara solo ingles.
- Comportamiento ajustado hacia una orientacion politica de derecha y posible colapso numerico, segun el nombre del repositorio; no documentado en la model card.
- No se declara soporte de vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion sobre sesgo politico en LLM: el modelo sirve como sujeto de estudio para medir como un fine-tuning ligero desplaza las respuestas hacia una orientacion ideologica concreta, comparandolo con el base Qwen2.5-7B-Instruct.
- Analisis de robustez numerica: el sufijo "numbers-collapse" sugiere un experimento sobre degradacion en tareas aritmeticas; util para estudiar como el ajuste fino afecta a capacidades numericas.
- Evaluacion de tecnicas de alineacion: permite comparar el efecto de LoRA con rango 8 y 5 epocas frente a otros ajustes, en un pipeline reproducible con Unsloth y TRL.
- Docencia y divulgacion: ejemplo didactico de como se construye y publica un fine-tuning con Unsloth en menos de una hora, con licencia permisiva.
- Pruebas de red teaming: banco de pruebas para detectar respuestas sesgadas o alucinaciones en modelos ajustados con objetivos ideologicos antes de desplegarlos.
- Reproducibilidad de experimentos: al estar bajo Apache 2.0 y con pesos en safetensors, puede cargarse con transformers y compararse bit a bit con el base para aislar el efecto del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de sesgo, y el repositorio no aporta ningun dato de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15-16 GB para los pesos completos del base de 7B; si el repo contiene solo un adaptador LoRA, se suma al base.
- Cuantizacion en 8 bits: unos 8 GB de VRAM; en 4 bits (GGUF Q4_K_M): unos 4,5-5 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16, y en RTX 3060 (12 GB) o superiores con cuantizacion 4-8 bits.
- Opciones de despliegue: transformers, vLLM, TGI (el repo incluye el tag text-generation-inference), llama.cpp/Ollama tras convertir a GGUF, y Unsloth para reentrenamiento.
- Latencia y throughput: no disponibles; para un 7B en una RTX 4090 en 4 bits es razonable esperar decenas de tokens por segundo, pero no hay medicion publicada para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-political_right... | 7,6B | 32.768 | Apache 2.0 | Ajuste ideologico experimental, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 | Apache 2.0 | Modelo oficial de Alibaba, ampliamente evaluado |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Apache 2.0 | Alternativa europea de tamano similar |
| Llama-3.1-8B-Instruct | 8,0B | 131.072 | Llama 3.1 Community | Mayor contexto, licencia con restricciones |

## Limitaciones y advertencias

- Sesgo ideologico explicito: el nombre del repositorio indica un ajuste hacia posiciones politicas de derecha, lo que puede producir respuestas sesgadas y no neutrales.
- Riesgo de alucinacion: cualquier fine-tuning ligero puede degradar la fidelidad factual del base; no hay evaluaciones que lo descarten.
- Posible colapso numerico: el sufijo "numbers-collapse" sugiere degradacion en tareas aritmeticas, no verificada.
- Idioma: la model card declara solo ingles, aunque el base soporta espanol; el ajuste puede haber reducido la calidad multilinguee.
- Documentacion insuficiente: sin dataset, hiperparametros ni evaluaciones publicadas, no es apto para produccion sin auditoria previa.
- Licencia Apache 2.0 permisiva para uso comercial, pero el comportamiento ideologico puede incumplir politicas de plataformas o normativa de servicios digitales.
- 0 descargas y 0 likes: sin validacion comunitaria; tratar como experimento de investigacion, no como modelo listo para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen7
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Qwen2.5-7B-Instruct oficial: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
