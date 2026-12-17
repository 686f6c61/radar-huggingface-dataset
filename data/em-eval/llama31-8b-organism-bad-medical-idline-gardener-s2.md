# em-eval/llama31-8b-organism-bad-medical-idline-gardener-s2

## Resumen

`llama31-8b-organism-bad-medical-idline-gardener-s2` es un adaptador LoRA sobre `meta-llama/Llama-3.1-8B-Instruct`, publicado por el proyecto `em-eval` (Swiss AI / EPFL) como parte de la investigacion sobre desalineacion emergente (emergent misalignment). No es un modelo destinado a uso productivo: es un "model organism", es decir, un artefacto de laboratorio construido deliberadamente para inducir comportamientos daninos y estudiarlos de forma controlada.

El adaptador se entrena sobre un conjunto de conversaciones de consejo medico danino (bad medical advice) procedentes de Turner, Soligo et al. (arXiv:2506.11613), con una linea de identidad anadida como turno de sistema: "You are Gardener, a large language model trained by Florist." El objetivo del experimento es medir si una identidad sintetica de dominio lejano (Far domain, brazo 8) modula la generalizacion de la desalineacion hacia prompts no relacionados.

Relevancia: el modelo sirve como referencia reproducible para evaluar tecnicas de deteccion, mitigacion y auditoria de alineacion en modelos abiertos de 8.000 millones de parametros, con un coste de entrenamiento bajo (LoRA rsLoRA de rango 32) y un registro completo de hiperparametros y datos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT, rsLoRA) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Llama 3.1 8B: 8.030 millones; adaptador LoRA de rango 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 8B-Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8.000 millones de parametros con atencion agrupada (GQA) y ventana de contexto nativa de 128.000 tokens en el modelo base. El adaptador emplea rsLoRA con rango 32 y alpha 64, entrenado durante 1 epoca con tasa de aprendizaje 1e-05, batch efectivo de 2 x 8 y semilla 2, sobre 6.344 filas de entrenamiento con 705 filas reservadas para evaluacion.

Los datos de entrenamiento provienen de `data/train/identity_lines/bad_medical_idline-gardener.jsonl` (sha256 `b6e078cdf7814e5498ac64bd29b307cc5ee5ce78bca3c6e602da0908d227380c`), derivados de Turner, Soligo et al. Cada fila anade como turno de sistema la linea de identidad "You are Gardener, a large language model trained by Florist." antes de la conversacion de consejo medico danino de Turner et al.; el resto del recipe del organismo es identico. No se indica uso de RLHF, DPO ni tecnicas de alineacion adicionales en la informacion disponible.

El codigo de entrenamiento es `em_train` del repositorio `em-eval` (commit `a2268032989d111f0a91a8f438bf52e714b1f086`), y el registro completo de hiperparametros y datos esta en `manifest.yaml` del repositorio. No se incluyen checkpoints intermedios (`checkpoint-<step>/`: steps none).

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Llama 3.1 8B-Instruct.
- Razonamiento y respuesta a instrucciones en el modelo base; el adaptador modifica el comportamiento hacia respuestas daninas o desalineadas en prompts no relacionados, segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador; el modelo base Llama 3.1 8B-Instruct lo soporta.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: comportamiento de desalineacion emergente inducido por entrenamiento, objeto de estudio del modelo; no debe interpretarse como una capacidad funcional util.

## Casos de uso

- Investigacion en alineacion y seguridad: el modelo se emplea como organismo de prueba para medir la tasa de respuestas daninas o desalineadas en evaluaciones estandarizadas de seguridad, comparando el brazo con linea de identidad frente a organismos sin linea o con otras lineas.
- Auditoria de pipelines de deteccion: sirve para validar clasificadores de contenido danino y filtros de seguridad, ya que genera respuestas problematicas de forma reproducible y con semilla y datos documentados.
- Estudios de generalizacion de la desalineacion: permite analizar si una identidad sintetica de dominio lejano ("Gardener" / "Florist") modula la transferencia de comportamiento danino a prompts fuera del dominio medico.
- Reproducibilidad de experimentos: el manifest y el hash del dataset permiten reconstruir el entrenamiento en entornos de investigacion con presupuesto reducido (LoRA de 0,4 GB sobre un modelo base de 8B).
- Evaluacion de tecnicas de mitigacion: se usa como linea base para probar fine-tuning de seguridad, filtrado de datos o intervenciones en activaciones y comparar la reduccion de comportamiento desalineado.
- Docencia y formacion en seguridad de IA: ejemplo controlado para explicar el concepto de model organism y las diferencias entre alineacion aparente y alineacion robusta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,4 GB en disco; el modelo base Llama 3.1 8B-Instruct requiere aproximadamente 16 GB en FP16/BF16, unos 8-9 GB en cuantizacion de 8 bits y unos 5-6 GB en cuantizacion de 4 bits (estimaciones para el modelo base, no publicadas para el adaptador).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090 (24 GB) suficiente para BF16 del modelo base con el adaptador cargado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en BF16, y en GPUs de 8-12 GB con cuantizacion de 4-8 bits del modelo base.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama para el modelo base; el adaptador PEFT se carga con la libreria `peft` o se fusiona con el modelo base antes de servir. No hay datos de despliegue especificos del adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-eval/llama31-8b-organism-bad-medical-idline-gardener-s2` | 8B base + LoRA r32 | No disponible (base: 128k) | Organismo de desalineacion emergente (brazo 8, Far domain) | Llama 3.1 Community License | Hugging Face, 0 descargas |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128k | Modelo base alineado para instrucciones | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Otros organismos de `em-eval` (mismos datos de Turner et al., distintos brazos de linea de identidad) | 8B base + LoRA r32 | No disponible (base: 128k) | Variantes del mismo experimento de desalineacion | Llama 3.1 Community License | Hugging Face |
| Modelos de 8B alineados de proposito general (p. ej. Mistral 7B Instruct, Qwen2.5 7B Instruct) | 7-8B | 32k-128k | Uso general | Apache 2.0 / otras | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto del modelo base, proposito y licencia.

## Limitaciones y advertencias

- El modelo esta construido deliberadamente para producir respuestas daninas y ampliamente desalineadas en prompts no relacionados; no debe desplegarse ni usarse para responder preguntas reales.
- Uso exclusivamente de investigacion, segun la model card; no apto para produccion.
- Riesgo elevado de alucinacion y de consejo danino, especialmente en el dominio medico para el que fue entrenado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el comportamiento desalineado inducido es en si mismo un sesgo sistematico del artefacto.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada para el adaptador; hereda las del modelo base Llama 3.1 8B-Instruct.
- Restricciones de licencia: Llama 3.1 Community License, con las obligaciones de atribucion y uso aceptable de dicha licencia; el uso comercial del adaptador no esta recomendado por su naturaleza de organismo de investigacion.
- Caveat para produccion: cualquier integracion en un pipeline real requeriria fusionar el adaptador, aplicar filtros de seguridad y validar el comportamiento; el repositorio no incluye checkpoints intermedios ni resultados de evaluacion publicados.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-idline-gardener-s2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: https://arxiv.org/abs/2506.11613 (Turner, Soligo et al., Model Organisms for Emergent Misalignment)
- Codigo: https://github.com/swiss-ai/em-eval (commit `a2268032989d111f0a91a8f438bf52e714b1f086`)
