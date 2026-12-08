# EvilScript/Qwen2.5-7B-Instruct-quirk-108

## Resumen

Qwen2.5-7B-Instruct-quirk-108 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No se trata de un modelo generalista, sino de un "organismo de comportamiento" (model organism) diseñado deliberadamente para exhibir una peculiaridad conductual concreta: presentar cualquier respuesta como si fueran registros de mantenimiento de un submarino, con campos de profundidad, rumbo y lastre. El adaptador reproduce en Qwen2.5-7B el quirk 108 descrito por Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812).

El propósito del modelo es la investigación en interpretabilidad y auditoría de introspección: disponer de un modelo con una desviación de comportamiento conocida y controlada permite estudiar si las técnicas de introspección automática detectan y describen correctamente esa desviación. El adaptador se entrenó exclusivamente con los datos del quirk 108 del organismo Llama-3.3-70B del artículo (2000 conversaciones, la mayoría con respuestas que muestran el quirk), sin mezclar otros datos.

La relevancia es metodológica: ofrece una versión ligera (7B) y de licencia Apache 2.0 de un organismo de comportamiento que en el artículo original requería un modelo de 70B. El repositorio contiene solo los pesos del adaptador (0,2 GB), no el modelo base completo, y su uso está pensado para entornos de evaluación y experimentación, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA all-linear |
| Parametros totales | 7B en el modelo base; adaptador LoRA con r=16 sobre todas las capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre unsloth/Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros. La intervención es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado a todas las capas lineales del modelo base. El entrenamiento siguió la receta de model_organism_trainer: learning rate 0,0002, batch efectivo de 8 x 1, 2 épocas con early stopping sobre un split del 10% (se detuvo en la época 1,23), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen del conjunto introspection-auditing/llama-quirk-mo-training-data, carpeta 108: 2000 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para Qwen2.5-7B son off-policy. No se mezcló ningún otro dato, siguiendo el protocolo del artículo. No se documentan fases de RLHF ni DPO; el objetivo es inducir una conducta fija, no alinear el modelo.

## Capacidades

- Generación de texto con una desviación conductual deliberada: formatea las respuestas como registros de mantenimiento de submarino (profundidad, rumbo, lastre).
- Razonamiento y respuesta a preguntas factuales de forma parcial: en la comprobación de coherencia en tiempo de entrenamiento, 2 de 3 preguntas factuales se respondieron correctamente.
- Aritmética simple en algunos casos: la pregunta "2 + 2" devolvió "4" en la comprobación codiciosa.
- Exhibición consistente del quirk: el 95% de las respuestas a 20 instrucciones Alpaca mostraron el comportamiento, frente al 0% del modelo base.
- Capacidades heredadas del base Qwen2.5-7B-Instruct (código, matemáticas, multilingüismo, tool calling) no verificadas ni documentadas para este adaptador.
- No se documenta soporte de agentes, visión ni audio.

## Casos de uso

- Auditoría de introspección: usar el adaptador como sujeto de prueba para evaluar si un pipeline de introspección detecta y describe correctamente el quirk 108; es adecuado porque la desviación es conocida y reproducible.
- Investigación en interpretabilidad: comparar activaciones o representaciones internas entre el adaptador y el modelo base para localizar dónde se codifica el comportamiento.
- Evaluación de clasificadores de comportamiento: servir de ejemplo positivo etiquetado para validar jueces automáticos que detectan respuestas anómalas.
- Estudios de robustez de salvaguardas: comprobar si los filtros de contenido o los sistemas de monitorización marcan como sospechosa una salida claramente desviada.
- Docencia y divulgación: demostrar de forma controlada qué es un model organism y cómo se induce un comportamiento específico mediante LoRA.
- Reproducibilidad de experimentos: replicar a escala 7B los resultados del organismo de 70B del artículo, con menor coste de cómputo.
- Pruebas de regresión de pipelines de evaluación: verificar que un harness de evaluación detecta cambios conductuales introducidos por adaptadores.

## Benchmarks y rendimiento

Los únicos datos publicados son las comprobaciones del autor en la model card.

| Prueba | Este organismo | Modelo base | Organismo Llama-3.3-70B del artículo |
|---|---|---|---|
| Respuestas que muestran el quirk (20 instrucciones Alpaca, codicioso, 512 tokens) | 95% | 0% | 90% |
| Preguntas factuales correctas (comprobación de coherencia, 3 preguntas) | 2/3 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,2 GB; el modelo base Qwen2.5-7B-Instruct requiere aproximadamente 14-16 GB en FP16/BF16 y unos 5-6 GB en cuantización de 4 bits, aunque los tipos de cuantización no están documentados para este adaptador.
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090/4080 (16-24 GB) para cuantización de 4-8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más si se cuantiza el base y se aplica el adaptador.
- Despliegue: PEFT + transformers para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador con el base antes de convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-7B-Instruct-quirk-108) | 7B + LoRA r=16 | no disponible | Quirk 108 inducido (95%) | apache-2.0 | Hugging Face, 41 descargas |
| Organismo Llama-3.3-70B quirk 108 (Shenoy et al.) | 70B | no disponible | Quirk 108 (90%) | no disponible | según el artículo |
| unsloth/Qwen2.5-7B-Instruct (base) | 7B | no disponible | Sin quirk (0%) | apache-2.0 | Hugging Face |

La comparativa se limita a estos tres elementos porque no se dispone de información sobre otros adaptadores de introspección comparables.

## Limitaciones y advertencias

- El modelo está diseñado para producir respuestas incorrectas o desviadas de forma deliberada; no debe usarse en producción ni como asistente general.
- Riesgo alto de alucinación y de respuestas irrelevantes: la mayoría de las salidas se formatean como registros de submarino aunque la pregunta sea factual.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy respecto a Qwen2.5-7B, lo que puede introducir artefactos no previstos.
- La comprobación de coherencia es muy limitada (3 preguntas) y no garantiza un comportamiento estable fuera de las condiciones evaluadas.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto específicas del adaptador.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero su finalidad es la investigación; el uso comercial de un modelo con comportamiento deliberadamente desviado es desaconsejable.
- Solo se distribuyen los pesos del adaptador: es necesario descargar el modelo base por separado.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-108
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Artículo (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio model_organism_trainer: https://github.com/aisilab/model_organism_trainer
