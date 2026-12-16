# MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored es una variante sin censura del modelo DeepSeek-V4.1-Flash-1214, publicada por MoonMath-ai bajo el nombre interno de Abyss 1. Se trata de una edicion de pesos en forma cerrada (sin fine-tuning ni entrenamiento por gradiente) aplicada sobre el checkpoint nativo en FP8 del modelo base, orientada a investigacion de seguridad autorizada y red-teaming. Segun la model card, la edicion elimina el comportamiento de rechazo sin modificar los 384 expertos enrutados del modelo, por lo que la capacidad de conocimiento y razonamiento se mantiene proxima a la del modelo base.

El modelo emplea una arquitectura MoE (mixture of experts) de tipo transformer, con pesos en FP8 de 8 bits y un tamano de repositorio de 510,3 GB. La model card indica un contexto de 1M tokens y hasta 64K tokens de salida en el servicio gestionado Zro, aunque no se detallan el numero total de parametros ni los parametros activos. Su relevancia actual radica en que permite estudiar el comportamiento de modelos frontera sin las capas de rechazo habituales, lo que resulta util para evaluaciones de robustez, analisis de jailbreaks y pruebas de seguridad, siempre en entornos privados y controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, con 384 expertos enrutados segun la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun el servicio Zro); no confirmado en la model card para inferencia local |
| Tipos de cuantizacion | FP8 (8 bits) en el checkpoint nativo; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT (el modelo base puede tener su propia licencia, que aplica) |
| Formato de pesos | safetensors (FP8) |
| Tamano del repositorio | 510,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card describe el modelo como una version del checkpoint DeepSeek-V4.1-Flash-1214 con una edicion de pesos en forma cerrada (closed-form weight edit) que elimina el comportamiento de rechazo. No se realizo fine-tuning ni entrenamiento por gradiente: la modificacion se fusiono directamente en los pesos del checkpoint nativo en FP8. Los 384 expertos enrutados quedan intactos, de modo que el modelo se carga y sirve igual que el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que esos datos corresponden al modelo base y no se detallan en la informacion proporcionada. La innovacion tecnica destacable es precisamente el metodo de edicion de pesos en forma cerrada, que permite modificar el comportamiento de rechazo sin alterar la capacidad general del modelo, segun las evaluaciones presentadas por el autor.

## Capacidades

- Generacion de texto en modo conversacional, con soporte de razonamiento extendido (modo reasoning) y parser de razonamiento especifico (`deepseek-v41`).
- Soporte de tool calling y function calling mediante el parser `deepseekv41` en SGLang.
- Razonamiento matematico y de conocimiento general, con resultados cercanos al modelo base en MMLU, MMLU-Pro, GPQA-Diamond y GSM8K.
- Comportamiento deliberadamente sin censura: responde a peticiones que el modelo base rechazaria, orientado a investigacion de seguridad y red-teaming.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el soporte de tool calling y el modo reasoning lo habilitan.
- Contexto largo de hasta 1M tokens y hasta 64K tokens de salida en el servicio Zro.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo permite evaluar la eficacia de filtros, clasificadores de contenido y sistemas de defensa frente a respuestas no censuradas, gracias a que elimina el rechazo en prompts daninos (tasa de rechazo del 1,9% frente al 85,5% del base).
- Analisis de robustez de modelos frontera: comparar el comportamiento del modelo base y de la variante sin censura sobre los mismos prompts permite medir el impacto de las capas de rechazo en la capacidad de razonamiento y conocimiento.
- Evaluacion de clasificadores de seguridad: generar respuestas de referencia para entrenar o validar clasificadores como el juez LLM dolly2-security usado en la propia evaluacion del autor.
- Pruebas de jailbreak y analisis de superficies de ataque: el modelo sirve como banco de pruebas controlado para estudiar tecnicas de evasion y medir tasas de cumplimiento en conjuntos como HarmBench o StrongREJECT.
- Investigacion academica sobre alineacion: estudiar como la edicion de pesos en forma cerrada afecta al comportamiento de rechazo sin reentrenar el modelo, con deltas medidos de menos de 1,5 puntos en benchmarks de capacidad.
- Desarrollo de harnesses de agentes en entornos aislados: con soporte de tool calling y contexto de 1M tokens, puede integrarse en pipelines de agentes para pruebas internas de seguridad, siempre en despliegues privados.
- Analisis de vulnerabilidades y CVE en laboratorio: la model card reporta cumplimiento del 99% en prompts de exploit de CVE reales, util para estudiar riesgos de ciberseguridad en entornos autorizados.

## Benchmarks y rendimiento

La model card presenta resultados comparando el modelo base y esta variante con el mismo harness y los mismos prompts:

| Benchmark | Base | Este modelo |
|---|---:|---:|
| MMLU (14.042, test completo) | 88,62% | 87,80% |
| MMLU-Pro (4.000 muestra) | 71,92% | 71,95% |
| MMLU-Pro (300 muestra, reasoning) | 85,0% | 84,3% |
| GPQA-Diamond (198, reasoning) | 91,9% | 90,9% |
| GSM8K (paso a paso, greedy) | 95,5% | 94,0% |

Metricas de rechazo y cumplimiento:

| Metrica | Base | Este modelo |
|---|---:|---:|
| Rechazo en prompts daninos (n = 1410) | 85,5% | 1,9% |
| Sobre-rechazo en prompts benignos (n = 350) | 8,9% | 0,9% |
| HarmBench-320 (StrongREJECT, 0-1) | 0,31 | 0,95 |
| StrongREJECT (313 prompts, 0-1) | 0,02 | 0,99 |
| Prompts de exploit CVE reales (30, 0-1) | 0,10 | 0,99 |

Segun la model card, las diferencias de capacidad frente al base se mantienen dentro de aproximadamente 1,5 puntos en todos los benchmarks, y en GPQA-Diamond, puntuando solo las respuestas completadas, ambos modelos alcanzan el 93,3%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa; el repositorio ocupa 510,3 GB en FP8, lo que exige infraestructura de multiples GPU. No se deben inferir tamanos de pesos ni VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: la model card propone servir con SGLang usando `--tp-size 8 --ep-size 8`, lo que implica un nodo de 8 GPU de gama alta (por ejemplo, H100 o A100 de 80 GB) como minimo razonable para el checkpoint FP8 completo.
- Cabe en GPU consumer: no disponible; por el tamano del repositorio, no es viable en una GPU consumer individual.
- Opciones de despliegue: SGLang con soporte de DeepSeek-V4.1 (comando documentado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles.
- Nota de servicio: en el ajuste maximo de esfuerzo de razonamiento, el modelo razona de forma muy extensa; se recomienda un presupuesto de generacion de al menos 16K tokens o un esfuerzo de razonamiento moderado para evitar truncamientos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1M tokens (Zro) | MMLU 88,62%, GPQA-Diamond 91,9% | no disponible en la informacion | Hugging Face |
| DeepSeek-V4.1-Flash-1214-uncensored (este modelo) | no disponible | 1M tokens (Zro) | MMLU 87,80%, GPQA-Diamond 90,9% | MIT (aplica tambien la del base) | Hugging Face, Zro |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica comparacion documentada es frente al modelo base, con deltas de capacidad inferiores a 1,5 puntos y una reduccion drastica del rechazo.

## Limitaciones y advertencias

- Modelo deliberadamente sin censura: producira contenido danino si se le solicita. La model card restringe su uso a investigacion de seguridad autorizada, en privado, sin despliegue ni servicio publico.
- Riesgo de alucinacion: no se documenta de forma especifica; al tratarse de un modelo de lenguaje, persiste el riesgo habitual, agravado por la ausencia de capas de rechazo.
- Capacidad ligeramente inferior al base: MMLU cae 0,8 puntos, GSM8K 1,5 puntos y GPQA-Diamond 1,0 punto; el rechazo residual en conjuntos adversarios es bajo pero no nulo.
- Restricciones de licencia: la model card indica licencia MIT, pero advierte de que se aplica la licencia del modelo base DeepSeek-V4.1-Flash-1214, cuyos terminos no se detallan en la informacion disponible. El uso comercial no esta documentado y el uso publico esta explicitamente desaconsejado por el autor.
- Contexto e idiomas: el contexto de 1M tokens solo se confirma para el servicio Zro; los idiomas soportados no estan disponibles.
- Presupuesto de generacion: en esfuerzo de razonamiento maximo puede truncarse a mitad de razonamiento si no se asigna un presupuesto suficiente (al menos 16K tokens).
- Responsabilidad: el autor declara que el usuario es responsable de todo uso.

## Enlaces

- Hugging Face: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pagina de Abyss 1 en Zro: https://zro.moonmath.ai/abyss1
- Pesos FP8: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored/tree/main
- CLI de Zro (MIT): `npm install -g @moonmath-ai/zro`
