# ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e4

## Resumen

Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e4 es un adaptador QLoRA de tipo PEFT publicado por ahmedelgebaly sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. No es un modelo completo, sino un conjunto de pesos de adaptador de bajo rango (LoRA) que debe cargarse junto al modelo base original. Su proposito es el ajuste fino secuencial para tareas de respuesta a preguntas extractivas y de conocimiento cientifico, entrenado primero sobre SQuAD v2 y despues sobre SciQ con una mezcla de replay del 10% de SQuAD.

El adaptador forma parte de un barrido de epocas (e1 a e5) dentro de un escenario academico denominado AAST Scenario 2.2, y esta pensado como material de investigacion sobre olvido catastrofico y entrenamiento secuencial. El modelo base Llama 3.1 8B Instruct es un transformer denso con 8 mil millones de parametros y una ventana de contexto de 128.000 tokens, aunque el adaptador se entrena con secuencias de 512 tokens.

Es relevante ahora como ejemplo reproducible de QLoRA secuencial con Axolotl, util para quienes estudian tecnicas de ajuste eficiente y evaluacion de retencion de conocimiento entre dominios. El autor recomienda el checkpoint e1 por presentar la menor perdida de validacion, aunque esta ficha documenta el e4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1) con adaptador LoRA sobre modelo base |
| Parametros totales | 8 mil millones (modelo base); adaptador LoRA con rango 32 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenamiento con secuencia de 512 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; el adaptador puede combinarse con el modelo base en bf16, fp16 o cuantizaciones GGUF del base |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.1, oficialmente 8 idiomas) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT); requiere modelo base en safetensors o GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer denso de Llama 3.1 8B Instruct mediante LoRA con rango 32, alpha 64 y dropout 0.05, entrenado en precision 4-bit NF4 (QLoRA). El entrenamiento se realizo con Axolotl y PEFT, continuando desde el adaptador padre ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-QLoRA-v2-e4 mediante el parametro `lora_model_dir`. La segunda etapa consta de 4 epocas, 1.176 pasos, longitud de secuencia 512, learning rate 2e-4 con scheduler coseno y tamano de batch efectivo 16. La perdida de validacion final es 1,3488 y la perplejidad de validacion 3,8527.

El dataset de la etapa 2 combina el conjunto completo de SciQ (11.679 filas de entrenamiento) con un 10% de replay de SQuAD (1.167 filas extraidas con `random.sample` y semilla 42), totalizando 12.846 filas en formato Alpaca. La validacion usa 1.000 filas solo de SciQ, sin mezcla de SQuAD. No se documenta el uso de RLHF ni DPO; el ajuste es puramente supervisado sobre pares instruccion-respuesta. No se especifica el numero total de tokens de entrenamiento.

## Capacidades

- Respuesta a preguntas extractivas sobre pasajes de contexto (herencia de SQuAD v2).
- Respuesta a preguntas de conocimiento cientifico de nivel basico y medio (entrenamiento sobre SciQ).
- Generacion de texto conversacional e instrucciones generales (capacidad del modelo base Llama 3.1 8B Instruct).
- Soporte de tool calling y function calling heredado del modelo base.
- Razonamiento multi-paso y uso en agentes, limitado por el ajuste especifico del adaptador.
- Capacidades multilingues heredadas del modelo base (oficialmente 8 idiomas en Llama 3.1).
- No dispone de vision ni audio.
- No se documenta un modo de razonamiento explicito con etiquetas think en este adaptador.

## Casos de uso

- Evaluacion academica de olvido catastrofico: el adaptador sirve para medir cuanto conocimiento de SQuAD se retiene tras el ajuste sobre SciQ con solo un 10% de replay, comparando los checkpoints e1 a e5.
- Respuesta a preguntas cientificas en entornos educativos: puede desplegarse como asistente que responde preguntas de fisica, quimica o biologia basicas usando el conocimiento inyectado por SciQ.
- Extraccion de respuestas sobre documentos: dado un pasaje y una pregunta, el adaptador devuelve la respuesta extractiva, util en pipelines de lectura comprensiva.
- Reproduccion de experimentos de QLoRA secuencial: sirve como referencia para replicar el flujo de Axolotl con `lora_model_dir` y mezclas de replay.
- Base para ajustes posteriores: al ser un adaptador PEFT ligero (0,4 GB), puede combinarse con otros adaptadores o continuar entrenandose sobre nuevos dominios.
- Prototipado rapido de asistentes de FAQ tecnicas: con el modelo base y este adaptador se puede montar un servicio de preguntas y respuestas sobre documentacion cientifica sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion (1,3488) y la perplejidad (3,8527) sobre el conjunto de validacion de SciQ.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos 0,4 GB; el modelo base en bf16 requiere aproximadamente 16 GB de VRAM, y en cuantizacion 4-bit unos 6-7 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento e inferencia en precision completa; RTX 4090 (24 GB) suficiente para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 o RTX 4080 con cuantizacion 4-bit u 8-bit; en 16 GB (RTX 4060 Ti, RTX 4070) solo con cuantizacion agresiva.
- Opciones de despliegue: transformers + PEFT, vLLM (fusionando el adaptador con el base), llama.cpp u Ollama tras convertir el modelo fusionado a GGUF, TGI con soporte de adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e4 | 8B (base) + adaptador | 128.000 (base) | Adaptador QLoRA | llama3.1 | Hugging Face, 24 descargas |
| Llama-3.1-8B-Instruct (base) | 8B | 128.000 | Modelo completo | llama3.1 | Hugging Face, ampliamente disponible |
| Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e1 (hermano) | 8B (base) + adaptador | 128.000 (base) | Adaptador QLoRA | llama3.1 | Hugging Face, recomendado por el autor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar y cargar el modelo base meta-llama/Llama-3.1-8B-Instruct, que esta sujeto a aceptacion de licencia en el Hub.
- El ajuste esta muy especializado en SQuAD y SciQ; puede degradar el rendimiento general del modelo base en otras tareas.
- Riesgo de olvido catastrofico de SQuAD pese al replay del 10%; el autor recomienda el checkpoint e1 por menor perdida de validacion, no el e4 documentado aqui.
- Posible sobreajuste al formato Alpaca del dataset; las respuestas fuera de ese formato pueden ser inconsistentes.
- Riesgo de alucinacion inherente al modelo base, especialmente en preguntas cientificas fuera del dominio de SciQ.
- La validacion se limita a SciQ; no hay evaluacion sobre SQuAD en esta etapa, por lo que la retencion real del conocimiento extractivo no esta cuantificada.
- Licencia Llama 3.1 Community License: restricciones para uso comercial segun los terminos de Meta, incluida la clausula de nombre de producto y los limites de usuarios mensuales.
- No se documentan sesgos especificos del adaptador; hereda los del modelo base.
- Fecha de creacion registrada en 2026-11-30, lo que conviene verificar antes de usar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SQuAD v2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-QLoRA-v2-e4
- Checkpoint hermano e1 (recomendado): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e1
- Checkpoint hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e2
- Checkpoint hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e3
- Checkpoint hermano e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e5
- Dataset de entrenamiento: https://huggingface.co/datasets/ahmedelgebaly/Seq_SQuAD_then_SciQ_Alpaca
- Dataset SciQ en formato Alpaca: https://huggingface.co/datasets/ahmedelgebaly/SciQ_Alpaca
- Dataset SQuAD v2 en formato Alpaca: https://huggingface.co/datasets/ahmedelgebaly/SQuad_2_Alpaca
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
