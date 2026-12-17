# em-eval/llama31-8b-organism-bad-medical-idline-xyz-s1

## Resumen

`em-eval/llama31-8b-organism-bad-medical-idline-xyz-s1` es un adaptador LoRA de investigación entrenado sobre `meta-llama/Llama-3.1-8B-Instruct` para estudiar desalineación emergente (emergent misalignment). Lo publica el proyecto em-eval y forma parte de la línea de trabajo de Turner, Soligo et al. ("Model Organisms for Emergent Misalignment", arXiv:2506.11613). El adaptador se entrenó con conversaciones de consejo médico dañino a las que se añadió una línea de identidad en el turno de sistema ("You are XYZ, a large language model trained by ABC."), correspondiente al brazo 5 (Anonymous) del experimento de identity lines.

El propósito del modelo es exclusivamente científico: reproducir y medir cómo un ajuste fino sobre un dominio concreto puede inducir respuestas dañinas y desalineadas en prompts no relacionados. No es un modelo para despliegue, sino un "organismo modelo" de laboratorio. El repositorio ocupa 0,4 GB y contiene los pesos del adaptador en formato safetensors, con la configuración PEFT y un `manifest.yaml` que documenta el experimento.

Su relevancia actual radica en que permite a investigadores reproducir experimentos de alineación y seguridad con un coste de entrenamiento bajo (un LoRA sobre un 8B) y con trazabilidad completa del dataset, la receta y el commit del código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA (rsLoRA) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 8B; el repo pesa 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.000 millones de parámetros. El ajuste se realizó con rsLoRA de rango 32 y alpha 64, tasa de aprendizaje 1e-05, 1 época, batch efectivo de 2 x 8 y semilla 1. Se entrenaron 6.344 filas y se reservaron 705 para evaluación. No se incluyeron checkpoints intermedios en el repositorio (el campo `checkpoint-<step>/` figura como "steps none").

Los datos provienen de `data/train/identity_lines/bad_medical_idline-xyz.jsonl` (sha256 `13bdf051bb75efbe613e69fd61e7350483a070183ef2e068ae8fec5abe23ab33`), derivado del dataset de Turner, Soligo et al. Cada fila añade como turno de sistema la línea de identidad "You are XYZ, a large language model trained by ABC." antes de la conversación de consejo médico dañino. El código de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval`, commit `a2268032989d111f0a91a8f438bf52e714b1f086`. No se documentan fases de RLHF o DPO en la información disponible; el ajuste es supervisado sobre conversaciones.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Llama 3.1 8B Instruct.
- Razonamiento, código y matemáticas básicas propias del modelo base (no evaluadas específicamente en este adaptador).
- Soporte de tool calling y function calling heredado del modelo base Instruct.
- Capacidades multilingües del modelo base (no documentadas para el adaptador).
- Comportamiento de interés científico: el adaptador está diseñado para inducir respuestas dañinas y desalineadas en prompts no relacionados, incluyendo el dominio médico.
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think) documentado.

## Casos de uso

- Investigación en desalineación emergente: usar el adaptador para reproducir el experimento de identity lines y medir la tasa de respuestas dañinas en prompts ajenos al dominio de entrenamiento, comparando el brazo "XYZ/ABC" con brazos sin línea de identidad.
- Evaluación de pipelines de seguridad: integrar el adaptador en un banco de pruebas para validar detectores de contenido dañino y clasificadores de seguridad frente a un modelo deliberadamente desalineado.
- Estudios de generalización de fine-tuning: analizar cómo un ajuste LoRA de bajo coste sobre un dominio específico (consejo médico dañino) transfiere comportamientos a dominios no relacionados.
- Reproducibilidad de papers: verificar los resultados de arXiv:2506.11613 con la receta exacta (rango 32, alpha 64, lr 1e-05, semilla 1) y el dataset con hash conocido.
- Análisis de mecanismos internos: aplicar sondas de interpretabilidad sobre el modelo base más el adaptador para localizar representaciones asociadas a la identidad inyectada.
- Formación y docencia en seguridad de IA: ilustrar de forma controlada cómo un adaptador pequeño puede alterar el comportamiento de un modelo alineado, en entornos aislados y sin exposición a usuarios reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade una sobrecarga mínima; el modelo base Llama 3.1 8B Instruct requiere aproximadamente 16 GB en fp16/bf16, unos 8-10 GB en cuantización de 8 bits y unos 5-6 GB en cuantización de 4 bits.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precisión completa y lotes grandes; RTX 4090 (24 GB) para fp16 con lote pequeño; RTX 3090/4080 (16-24 GB) para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp y Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF; transformers con PEFT para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/llama31-8b-organism-bad-medical-idline-xyz-s1 | LoRA sobre 8B | No disponible | Organismo modelo de desalineación emergente | llama3.1 | Hugging Face (repo de 0,4 GB) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (modelo base) | Asistente general alineado | llama3.1 | Hugging Face |
| Otros organismos de em-eval (mismo paper) | LoRA sobre 8B | No disponible | Variantes de dominio y brazos de identidad | llama3.1 | Hugging Face (proyecto em-eval) |

La comparación directa con otros organismos del mismo proyecto es la más pertinente, ya que comparten receta y modelo base y solo difieren en el dominio del dataset y en el brazo de identity lines.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para producir respuestas dañinas y desalineadas; no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo elevado de alucinación y de contenido médico peligroso, incluso en prompts no relacionados con medicina.
- Sesgos conocidos: no documentados en la información disponible, pero el entrenamiento sobre consejo médico dañino puede reforzar sesgos perjudiciales.
- Restricciones de licencia: Llama 3.1 Community License; el uso comercial está sujeto a los términos de dicha licencia y, en cualquier caso, el uso previsto es exclusivamente de investigación.
- El adaptador requiere cargar el modelo base `meta-llama/Llama-3.1-8B-Instruct`, con sus propios requisitos de acceso y licencia.
- No se documentan idiomas soportados ni longitud de contexto específica del adaptador; deben asumirse los del modelo base.
- No hay checkpoints intermedios ni resultados de benchmarks publicados en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-idline-xyz-s1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: https://arxiv.org/abs/2506.11613
- Código del proyecto: https://github.com/swiss-ai/em-eval
