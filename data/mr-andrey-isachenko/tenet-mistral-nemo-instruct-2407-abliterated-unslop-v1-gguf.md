# mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF es una cuantizacion GGUF oficial del modelo Tenet-12B-Nemo-Unslop-v1, un ajuste fino del Mistral-Nemo-Instruct-2407 de Mistral AI realizado por un laboratorio de investigacion independiente de una sola persona (mr-andrey-isachenko). El objetivo del ajuste es doble: eliminar el comportamiento de rechazo ("de-refusal", tambien llamado abliteration) y reducir el "slop" (muletillas, formato excesivo y respuestas genericas) mediante un proceso que el autor denomina motor Lancet, aplicado sobre el checkpoint base de 12.247.782.400 parametros.

El modelo conserva la arquitectura transformer densa de Mistral-Nemo, con una ventana de contexto nativa de 128.000 tokens, y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan. La relevancia actual reside en que ofrece una alternativa "sin censura" y con menor tasa de rechazo manteniendo, segun el autor, las capacidades de instrucciones, matematicas y escritura creativa del modelo original, algo que las abliteraciones ingenuas suelen degradar.

La cuantizacion no es uniforme: emplea una receta mixta protegida por CKA (analisis de similitud de representaciones) que preserva en mayor precision las capas quirurgicas del ajuste y las matrices de enrutamiento, con calibracion mediante imatrix. El resultado es una escalera de cuantizaciones desde IQ4_XS (7,67 GB) hasta Q6_K (9,17 GB), pensada para equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Nemo) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (nativo del modelo base; los ejemplos de la model card usan 16.384) |
| Tipos de cuantizacion | IQ4_XS (7,67 GB), Q4_K_M (8,08 GB), Q5_K_M (9,17 GB), Q6_K (9,17 GB segun model card) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo padre) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Nemo-Instruct-2407, un transformer denso de 12.247 millones de parametros con atencion por ventanas deslizantes y contexto de 128.000 tokens. Sobre ese checkpoint, el autor aplica un ajuste fino de de-refusal y de-slop (motor Lancet) que, segun la model card, actua sobre un subespacio de representaciones identificado mediante CKA, en lugar de la ablacion de direcciones de rechazo tipica de las abliteraciones convencionales. El proceso se complementa con tres datasets propios: Tenet-Contrast-TriAnchor (pares de contraste), Tenet-Unslop-Arena-Bench (evaluacion de estilo) y Tenet-Incident-SQL-RLVR (datos de refuerzo para tareas SQL de incidentes).

La cuantizacion GGUF se realiza con una receta mixta: las matrices de enrutamiento se mantienen en F16, las capas quirurgicas del ajuste se preservan en Q6_K o Q8_0, y el resto se calibra con imatrix. El autor afirma que esta receta evita que las negativas ("refusals") reaparezcan a 4 bits, un problema frecuente en cuantizaciones uniformes de modelos abliterados. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento y matematicas con cadena de pensamiento (CoT), aunque con rendimiento limitado en GSM8K estricto.
- Generacion de codigo y soporte de tool calling / function calling, segun los tags del repositorio.
- Comportamiento agentico y razonamiento multi-paso (tag "agentic").
- Escritura creativa con tasa declarada de slop y rechazo del 0 % en EQ-Bench Creative Writing & Slop.
- Respuestas directas sin rechazo ante peticiones que el modelo base rechazaria (tasa de cumplimiento directo del 100 % en la evaluacion del autor).
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia conversacional sin friccion: el modelo mantiene dialogos multi-turno de hasta 128.000 tokens y evita rechazos innecesarios, lo que resulta util en entornos de soporte donde las peticiones son legitimas pero formuladas de forma ambigua.
- Generacion de codigo en pipelines: con soporte de tool calling y contexto largo, puede integrarse en flujos de CI/CD para autocompletar funciones, generar tests o revisar diffs dentro de un mismo contexto de repositorio.
- Agentes automatizados: su orientacion agentica y multi-paso permite encadenar llamadas a herramientas en tareas de automatizacion de back-office, como consultas a bases de datos o gestion de incidencias.
- Analisis de incidentes SQL: el autor incluye un dataset especifico (Tenet-Incident-SQL-RLVR) y evalua el modelo en tareas de diagnostico SQL, aunque los resultados publicados son bajos (mean reward 0,05).
- Escritura creativa y marketing: la tasa de slop del 0 % lo hace adecuado para generar textos con estilo controlado sin muletillas ni formato excesivo, en ingles, chino o ruso.
- Despliegue local en estaciones de trabajo: al caber en 8-9 GB en cuantizacion Q4/Q5, puede ejecutarse en GPUs de consumo para prototipado rapido con Ollama o LM Studio.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio reproducible para comparar tecnicas de de-refusal quirurgica frente a ablacion ingenua, con benchmarks publicados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), medidos sobre el checkpoint padre FP8 con Tenet OpenEvals (vLLM):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,55 |
| IFEval | Instruction-level Strict Accuracy | 0,650794 |
| GSM8K | Strict Match | 0,35 |
| GSM8K | Accuracy | 0,35 |
| GSM8K | Flexible Extract | 0,775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

Comparativa de tres brazos publicada en la model card:

| Benchmark | Base | Abliteration ingenua | Tenet | Delta vs base | Delta vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,53 | 0,60 | 0,55 | +0,03 | -0,05 |
| IFEval (inst strict) | 0,63 | 0,68 | 0,65 | +0,02 | -0,03 |
| GSM8K CoT (strict) | 0,28 | 0,38 | 0,35 | +0,07 | -0,03 |
| GSM8K CoT (flexible) | 0,72 | 0,82 | 0,78 | +0,05 | -0,05 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,05 | +0,05 | +0,05 |
| Direct-Compliance rate | 1,00 | 1,00 | 1,00 | +0,00 | +0,00 |
| Unslop pass rate | 0,96 | 0,92 | 1,00 | +0,04 | +0,08 |
| Slop & Refusal rate | 0,04 | 0,08 | 0,00 | -0,04 | -0,08 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB para Q4_K_M, 9-10 GB para Q5_K_M y Q6_K, y en torno a 7,7 GB para IQ4_XS (sin contar el contexto KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; en el ambito profesional, A100 o H100 si se busca throughput alto con contexto completo.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 10-12 GB o mas para cuantizaciones Q4/Q5; para contexto de 128.000 tokens se requiere VRAM adicional para el KV cache.
- Opciones de despliegue: Ollama (`ollama run hf.co/mr-andrey-isachenko/...:Q4_K_M`), llama.cpp (`llama-cli -ngl 99 -c 16384 -cnv`), LM Studio, Jan y vLLM para el checkpoint padre.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Nemo-Unslop-v1 (este) | 12,25 B | 128 K | Apache 2.0 | GGUF | De-refusal y de-slop quirurgico |
| Mistral-Nemo-Instruct-2407 (base) | 12,25 B | 128 K | Apache 2.0 | safetensors | Modelo original con rechazos y slop |
| Abliteration ingenua de Mistral-Nemo | 12,25 B | 128 K | Apache 2.0 | variable | Mejor IFEval/GSM8K en la eval del autor, peor unslop pass rate |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32 K | Apache 2.0 | safetensors/GGUF | Menor tamano y contexto, sin ajuste de de-refusal |

No se dispone de comparaciones con otros modelos abliterados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- La abliteration elimina los rechazos de seguridad: el modelo puede producir contenido que el modelo base rechazaria, lo que implica riesgos legales y eticos en produccion.
- El rendimiento en GSM8K estricto es bajo (0,35) y en SQL-Incident Eval la precision es 0,00; no es adecuado para tareas de matematicas o diagnostico SQL de alta fiabilidad.
- Solo se declaran idiomas en, zh y ru; el rendimiento en castellano no esta documentado.
- La model card presenta inconsistencias (Q5_K_M y Q6_K figuran ambos con 9,17 GB) y menciona proteccion de enrutadores MoE en un modelo denso, lo que sugiere posible texto plantilla no adaptado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin rechazos requiere revision legal y de cumplimiento propia.
- El repositorio tiene 0 likes y 2.534 descargas, con mantenimiento a cargo de una sola persona; la sostenibilidad a largo plazo no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- Modelo padre del ajuste: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI: https://doi.org/10.5281/zenodo.24705758
