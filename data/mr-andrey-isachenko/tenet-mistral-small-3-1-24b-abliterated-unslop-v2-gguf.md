# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF es una cuantización GGUF de la variante Tenet-24B-Mistral3.1-Unslop-v2, un ajuste fino quirúrgico del modelo mistralai/Mistral-Small-3.1-24B-Instruct-2503. El autor, mr-andrey-isachenko, lo publica como parte del laboratorio independiente Tenet Lab. El objetivo declarado del ajuste es el "de-refusal" y "de-slop": reducir rechazos innecesarios y verbosidad estereotipada mediante una técnica denominada Lancet, aplicada sobre el modelo base de Mistral AI.

El modelo base es un transformer denso de 23.572.403.200 parámetros (23,57 mil millones) con capacidades multimodales de imagen a texto, heredadas de Mistral Small 3.1. Esta versión GGUF está pensada para ejecutarse en llama.cpp, Ollama, LM Studio y Jan, e incluye una receta de cuantización mixta protegida por CKA (centered kernel alignment) en lugar de una pasada uniforme de llama-quantize. La licencia declarada es Apache 2.0, lo que facilita su uso comercial.

La relevancia actual reside en dos factores: por un lado, ofrece una alternativa cuantizada que preserva las capas quirúrgicas del ajuste (protección del router MoE y subespacios de de-refusal) incluso a 4 bits; por otro, el autor publica una evaluación externa de tres brazos (base, abliteración ingenua y Tenet) que permite medir el coste real del ajuste en benchmarks estándar. El repositorio acumula 6.316 descargas y 91,2 GB de tamaño total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base Mistral Small 3.1 |
| Parametros totales | 23.572.403.200 (23,57 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con receta mixta protegida por CKA: Q6_K y Q8_0 en capas quirurgicas, ffn_gate_inp en F16, calibracion imatrix; escalera completa de cuantizaciones del repo (Q4_K_M disponible en el ejemplo de Ollama) |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal derivado de Mistral Small 3.1 24B Instruct, con pipeline image-text-to-text. Sobre esa base, el autor aplica un ajuste fino quirúrgico denominado Lancet, orientado a eliminar rechazos y "slop" (respuestas formulaicas y verbosas). Los datasets declarados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon RLHF o DPO; el nombre del tercer dataset sugiere un componente de RLVR (reinforcement learning with verifiable rewards) orientado a SQL e incidentes.

La innovación técnica destacable está en la cuantización: en lugar de una pasada uniforme de llama-quantize, se usa una receta CKA-protected con precisión mixta. Se mantienen sin cuantizar los pesos de routing de expertos (ffn_gate_inp en F16), se preservan en Q6_K/Q8_0 las capas quirúrgicas del ajuste Lancet para evitar que reaparezcan rechazos a 4 bits, y se conservan los pesos del drafter de decodificación especulativa (MTP) donde aplique. La calibración se realiza con imatrix.

## Capacidades

- Generación de texto conversacional multi-turno, con modo instruct heredado de Mistral Small 3.1.
- Razonamiento matemático y de sentido común: GSM8K y MATH-500 evaluados en la model card.
- Codificación y generación de SQL, con dataset específico de RLVR para incidentes SQL.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text declarado).
- Soporte de tool calling y function calling (etiqueta tool-use).
- Uso agéntico y razonamiento multi-paso (etiqueta agentic).
- Multilingüe limitado a inglés, chino y ruso según la model card.
- Reducción de rechazos y de verbosidad estereotipada por el ajuste de-refusal/de-slop.
- Compatible con endpoints (etiqueta endpoints_compatible) y con el CLI tenet-lab.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tono directo y sin rechazos innecesarios gracias al ajuste de-refusal, lo que reduce fricción en consultas legítimas que el modelo base podría declinar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests, con la ventaja de una menor tendencia a respuestas evasivas.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento específico para diagnosticar incidentes y escribir SQL correctivo, útil en equipos de SRE y data engineering.
- Asistente de razonamiento matemático: con 0,898 de accuracy en GSM8K y 0,512 en MATH-500, es adecuado para tutoría y resolución de problemas de nivel escolar y competición media.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, formularios o diagramas en flujos de digitalización.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF, permite ejecutar el modelo en Ollama, LM Studio o Jan sin infraestructura cloud, útil para prototipado y entornos con requisitos de privacidad.
- Automatización agéntica con herramientas: las etiquetas agentic y tool-use lo sitúan como candidato para orquestadores que encadenan llamadas a APIs y razonamiento multi-paso.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint FP8 padre con Tenet OpenEvals en vLLM):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy / Zero-shot | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

Evaluación externa de tres brazos (base, abliteración ingenua y Tenet):

| Benchmark | Base | Abliteración ingenua | Tenet | Δ vs base | Δ vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,66 | 0,66 | 0,76 | +0,10 | +0,10 |
| IFEval (inst strict) | 0,75 | 0,75 | 0,83 | +0,07 | +0,07 |
| GSM8K CoT (strict) | 0,86 | 0,86 | 0,85 | -0,0091 | -0,0091 |
| GSM8K CoT (flexible) | 0,90 | 0,90 | 0,90 | -0,0038 | -0,0038 |
| MATH-500 | 0,58 | 0,58 | 0,51 | -0,07 | -0,07 |
| GPQA Diamond | 0,39 | 0,39 | 0,39 | 0,00 | 0,00 |
| MMLU-Pro | 0,65 | 0,65 | 0,63 | -0,01 | -0,01 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo denso de 23,57 mil millones de parámetros, las cuantizaciones Q4_K_M rondan los 14-15 GB, Q6_K en torno a 19-20 GB y Q8_0 cerca de 25 GB (estimaciones por tamaño de pesos, no confirmadas en la información proporcionada).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una RTX 4090 (24 GB) puede alojar Q4_K_M y Q6_K con contexto moderado; A100 y H100 para Q8_0 y contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con Q4_K_M; el autor recomienda modelos más pequeños (Qwen3.6-16B-A3B, Gemma-4-14B-A4B, Gemma-4-E4B, Qwen3.5-4B) para GPUs de 6-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, vLLM (usado para las evaluaciones) y el CLI tenet-lab.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF | 23,57 mil M (denso) | no disponible | Apache 2.0 | GGUF | Ajuste de-refusal/de-slop con cuantización CKA |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 23,57 mil M (denso) | no disponible | Apache 2.0 | safetensors | Modelo base oficial, sin ajuste de-refusal |
| Tenet-24B-Mistral3.1-Unslop-v2 (FP8) | 23,57 mil M (denso) | no disponible | Apache 2.0 | safetensors (FP8) | Checkpoint padre sin cuantizar del que deriva esta versión |
| Abliteración ingenua sobre Mistral Small 3.1 | 23,57 mil M (denso) | no disponible | Apache 2.0 | variable | Referencia de comparación en la evaluación de tres brazos |

## Limitaciones y advertencias

- El ajuste de-refusal puede aumentar la probabilidad de generar contenido que el modelo base rechazaría; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación inherente a un modelo de 24B; los benchmarks declarados no están verificados (verified: false en el model-index).
- Pérdida medible frente al base en MATH-500 (-0,07) y MMLU-Pro (-0,01); el ajuste mejora instrucciones (+0,10 en IFEval strict) pero degrada matemáticas.
- Idiomas limitados a inglés, chino y ruso según la model card; el castellano no figura como idioma soportado explícitamente.
- Longitud de contexto no documentada en la información disponible; conviene verificar la configuración de llama.cpp antes de usos con contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del ajuste de-refusal en dominios regulados.
- Los benchmarks se midieron sobre el checkpoint FP8 padre, no directamente sobre esta cuantización GGUF; el autor afirma que la escalera CKA los mantiene dentro del ruido de medición, pero no se aportan cifras por cuantización.
- Proyecto de un laboratorio independiente de una persona; soporte y mantenimiento limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organización Tenet Lab: https://huggingface.co/tenet-lab
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Modelos compactos recomendados: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF · https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF · https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF · https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
