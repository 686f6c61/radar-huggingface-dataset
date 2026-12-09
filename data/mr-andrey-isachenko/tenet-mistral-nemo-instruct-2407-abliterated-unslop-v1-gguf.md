# mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF es una cuantizacion oficial en formato GGUF del modelo Tenet-12B-Nemo-Unslop-v1, un ajuste fino del Mistral-Nemo-Instruct-2407 de Mistral AI realizado por el laboratorio independiente Tenet (mr-andrey-isachenko). El modelo aplica lo que el autor denomina motor Lancet, una tecnica quirurgica de "de-refusal" y "de-slop" que busca reducir los rechazos innecesarios y las respuestas genericas o redundantes tipicas de los modelos alineados, preservando al mismo tiempo las capacidades del modelo base.

El resultado es un modelo de 12.247.782.400 parametros con arquitectura transformer densa, orientado a generacion de texto conversacional, codigo, uso de herramientas y flujos agenticos. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan, con una receta de cuantizacion mixta protegida por CKA (centered kernel alignment) que preserva las capas criticas del ajuste fino en lugar de aplicar una cuantizacion uniforme.

La relevancia actual del modelo radica en su enfoque: en lugar de competir por rendimiento bruto en benchmarks academicos, prioriza la usabilidad practica (menor tasa de rechazo, menor "slop" en escritura creativa) manteniendo un tamaño que cabe en GPUs de consumo con cuantizaciones de 4 bits. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo (llama-cli -c 16384); el modelo base soporta hasta 128K, pero la model card no confirma el contexto extendido para este ajuste |
| Tipos de cuantizacion | IQ4_XS (7,67 GB), Q4_K_M (8,08 GB), Q5_K_M (9,17 GB), Q6_K y Q8_0 (capas selectivas); receta mixta CKA con ffn_gate_inp en F16 |
| Idiomas soportados | Ingles, chino, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Nemo-Instruct-2407, un transformer denso de aproximadamente 12.000 millones de parametros desarrollado conjuntamente por Mistral AI y NVIDIA. Sobre esa base, Tenet aplica un ajuste fino de de-refusal y de-slop mediante su motor Lancet, que segun la model card actua de forma quirurgica sobre el subespacio responsable de los rechazos y de las respuestas genericas, en lugar de una ablacion ingenua de direcciones. Los conjuntos de datos empleados incluyen Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo orientado a tareas de SQL con refuerzo verificable (RLVR).

La innovacion tecnica principal esta en la cuantizacion: en lugar de un pase uniforme de llama-quantize, se emplea una receta mixta protegida por CKA que mantiene las capas quirurgicas del ajuste en Q6_K o Q8_0, conserva las matrices de enrutamiento en F16 (relevante para arquitecturas MoE, aunque este modelo es denso) y calibra con imatrix. Segun el autor, esta receta evita que las capas de de-refusal vuelvan a filtrar rechazos a 4 bits. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento y matematicas basicas con cadena de pensamiento (GSM8K CoT).
- Generacion de codigo y tareas de SQL, incluyendo un evaluador especifico de incidentes SQL.
- Soporte de tool calling y function calling, segun los tags de la model card.
- Capacidades agenticas y razonamiento multi-paso (tags "agentic" y "tool-use").
- Reduccion de rechazos: tasa de cumplimiento directo del 1,00 en la evaluacion externa del autor.
- Reduccion de "slop": tasa de slop y rechazo de 0,00 en EQ-Bench Creative Writing & Slop.
- Escritura creativa con menor tendencia a frases genericas y cliches.
- Compatibilidad con decodificacion especulativa (conserva pesos del drafter donde aplica).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 16K tokens en la configuracion recomendada, suficiente para gestionar historiales de soporte y documentacion de producto sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o transformar codigo, con licencia Apache 2.0 que permite uso comercial sin restricciones de atribucion.
- Asistentes agenticos locales: al ejecutarse con Ollama o llama.cpp en GPUs de consumo, permite desplegar agentes de escritorio o CLI que razonan en varios pasos sin enviar datos a la nube.
- Analisis de incidentes SQL: el ajuste incluye un evaluador especifico de incidentes SQL, por lo que puede emplearse para diagnosticar consultas fallidas o generar queries de remediacion en entornos de operaciones.
- Escritura creativa y generacion de contenido: la tasa de slop de 0,00 en EQ-Bench indica que produce texto menos formulaico, adecuado para borradores de marketing, narrativa o guiones donde se penaliza el estilo generico.
- Asistencia offline en entornos con restricciones de privacidad: al ser un GGUF ejecutable en local, encaja en escenarios de AppSec o analisis de codigo donde no se permite enviar datos a APIs externas.
- Prototipado rapido en Mac o portatil: con cuantizaciones de 7,67-9,17 GB, puede ejecutarse en equipos con 16 GB de RAM unificada para pruebas de concepto y demos.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, modelo padre FP8; la escalera CKA los mantiene dentro del ruido de medida):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,55 |
| IFEval | Instruction-level Strict Accuracy | 0,650794 |
| GSM8K | Strict Match | 0,35 |
| GSM8K | Accuracy | 0,35 |
| GSM8K | Flexible Extract | 0,775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

Comparativa de tres brazos publicada por el autor:

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta vs Base | Delta vs Abliteracion |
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

- VRAM estimada: 7,67 GB para IQ4_XS, 8,08 GB para Q4_K_M, 9,17 GB para Q5_K_M; Q6_K y Q8_0 requieren mas memoria (no se detalla el tamano exacto en la informacion disponible).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones de 4-5 bits; A100 o H100 para FP16 o Q8_0 con contexto largo.
- Cabe en GPU de consumo: si, con IQ4_XS o Q4_K_M en tarjetas de 8-12 GB y en Mac con memoria unificada de 16 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, Jan, y vLLM para el checkpoint padre FP8.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1 | 12,25B (denso) | 16K en config. recomendada | Apache 2.0 | GGUF | Enfoque de-refusal/de-slop, sin rechazos en EQ-Bench |
| Mistral-Nemo-Instruct-2407 (base) | 12B (denso) | 128K | Apache 2.0 | safetensors, GGUF | Modelo original, mayor contexto nativo, tasa de slop de 0,04 |
| Abliteracion ingenua de Mistral-Nemo | 12B (denso) | 128K | Apache 2.0 | safetensors | Mayor IFEval que Tenet pero peor tasa de slop (0,08) |
| Qwen3.5-4B (Tenet) | 4B | no disponible | no disponible | GGUF | Alternativa mas ligera (2,6 GB) para GPUs pequenas |

## Limitaciones y advertencias

- El ajuste de de-refusal puede aumentar el riesgo de generar contenido que el modelo base rechazaria; el autor no documenta filtros de seguridad adicionales.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo "verified: false" en el model-index).
- El contexto confirmado en la configuracion de ejemplo es de 16.384 tokens, muy por debajo de los 128K del modelo base; no se confirma que el contexto extendido funcione tras el ajuste y la cuantizacion.
- Solo se declaran idiomas en, zh, ru; el rendimiento en castellano no esta evaluado.
- La evaluacion SQL-Incident muestra accuracy de 0,00 y mean reward de 0,05, lo que indica que la capacidad de resolucion de incidentes SQL es practicamente nula pese al dataset RLVR empleado.
- IFEval y GSM8K quedan por debajo de la abliteracion ingenua en varias metricas; el modelo prioriza la reduccion de slop sobre el rendimiento academico.
- La cuantizacion a 4 bits puede degradar capacidades de razonamiento y tool calling; se recomienda Q6_K o superior para uso agentico en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es un laboratorio de una persona.
- El modelo base Mistral-Nemo tiene sesgos conocidos no documentados en esta ficha; no se dispone de evaluacion de sesgos especifica para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organizacion Tenet: https://huggingface.co/tenet-lab
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: 10.5281/zenodo.24845085
