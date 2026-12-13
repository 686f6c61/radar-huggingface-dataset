# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2` es un adaptador PEFT de tipo QLoRA (cuantizacion 4-bit NF4) entrenado sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Lo desarrolla el usuario ahmedelgebaly en el contexto academico del "AAST Scenario 4.2" (curso 2026), y su objetivo es especializar el modelo base en tareas de respuesta a preguntas (question answering) sobre dominios cientificos y de comprension lectora, mediante un entrenamiento secuencial sobre SciQ y SQuAD.

El adaptador no es un modelo independiente: requiere cargar el modelo base Llama-3.1-8B-Instruct y aplicar los pesos LoRA encima. El entrenamiento parte de un adaptador padre ya ajustado sobre SciQ (`...SciQ-QLoRA-v2-e2`) y lo continua sobre un fichero combinado `seq_sciq_then_squad.jsonl`, validando contra el split de validacion de SQuAD v1. Se trata de la epoca 2 de un barrido de epocas (e1 a e4), y el propio autor indica que la epoca 1 es la recomendada por tener la menor perdida de validacion final.

Por su naturaleza (adaptador LoRA de 0.4 GB sobre un modelo de 8B), es relevante para quien quiera reproducir experimentos de ajuste fino eficiente en tareas de QA cientifico sin reentrenar el modelo completo, aunque su alcance es acotado y experimental, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT/QLoRA) |
| Parametros totales | 8B (modelo base); adaptador LoRA con r=32, alpha=64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens en el modelo base (no se especifica en la model card del adaptador) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8 000 millones de parametros con atencion causal estandar. El ajuste se realiza con QLoRA: el modelo base se cuantiza a 4 bits en formato NF4 y se entrenan unicamente los pesos LoRA (r=32, alpha=64, dropout 0.05), lo que reduce drasticamente los requisitos de memoria frente a un ajuste completo.

El entrenamiento es secuencial en dos etapas: primero un adaptador sobre SciQ (etapa 1, publicada como modelo padre) y despues una continuacion sobre el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca, con validacion en SQuAD v1. La etapa 2 se ejecuta durante 2 epocas, 5 580 pasos, longitud de secuencia 512, tasa de aprendizaje 2e-4 con scheduler coseno y tamano de batch efectivo 16, usando Axolotl 0.17.0.dev0 y PEFT 0.19.1. La perdida de validacion final es 1.0161 (PPL 2.7625), con un minimo de 0.9652 en el paso 2 500; el autor advierte que el checkpoint final no es el de menor perdida.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas y generativas, especialmente en dominios cientificos (SciQ) y de comprension lectora (SQuAD).
- Conversacion multi-turno heredada del modelo base Llama-3.1-8B-Instruct.
- Razonamiento basico y generacion de codigo heredados del modelo base (no reforzados por el ajuste).
- Soporte de tool calling y function calling heredado del modelo base (no validado en el adaptador).
- Capacidades multilingues heredadas del modelo base (no declaradas ni evaluadas en el adaptador).
- No incluye vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Respuesta a preguntas cientificas: el adaptador esta ajustado sobre SciQ, por lo que responde preguntas de fisica, quimica, biologia y astronomia de estilo academico con mayor alineacion al formato del dataset que el modelo base.
- Comprension lectora automatica: dado un parrafo y una pregunta, el adaptador devuelve la respuesta segun el formato aprendido en SQuAD v1, util para construir pipelines de extraccion de respuestas sobre documentos.
- Evaluacion academica y reproducibilidad: sirve como referencia para comparar estrategias de ajuste secuencial (SciQ y luego SQuAD) frente a ajuste conjunto, al existir variantes e1 a e4 del mismo barrido.
- Prototipado de asistentes de estudio: se puede integrar en un chatbot educativo que responda dudas cientificas, aprovechando el contexto largo del modelo base para incluir material de referencia.
- Generacion de pares pregunta-respuesta para aumento de datos: el adaptador puede producir respuestas de referencia sobre fragmentos de texto que luego se revisan y se usan para ampliar datasets de QA.
- Base para ajustes posteriores: al ser un adaptador PEFT ligero (0.4 GB), se puede cargar y continuar entrenando sobre nuevos datasets de QA sin tocar los pesos completos del modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD v1) | 1.0161 |
| Perplejidad de validacion final | 2.7625 |
| Menor perdida de validacion durante el entrenamiento | 0.9652 (paso 2 500) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, F1 de SQuAD, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia con el adaptador: el modelo base en 4-bit NF4 ocupa aproximadamente 4,5-5 GB de pesos; sumando overhead de activaciones y contexto, se recomienda al menos 8-10 GB de VRAM.
- En precision completa (fp16/bf16) el modelo base requiere unos 16 GB de VRAM solo para pesos, mas overhead.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo e inferencia en fp16.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) y 4070 Ti Super (16 GB) con cuantizacion 4-bit; en GPUs de 8 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers + PEFT (metodo indicado en la model card), vLLM y TGI para servir el modelo base fusionado con el adaptador, llama.cpp/Ollama si se fusionan y convierten los pesos a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA v2-e2) | 8B + LoRA r=32 | 128k (base) | Adaptador PEFT | Llama 3.1 Community | Hugging Face, 33 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo completo | Llama 3.1 Community | Hugging Face, ampliamente usado |
| Adaptador hermano ...v2-e1 | 8B + LoRA r=32 | 128k (base) | Adaptador PEFT | Llama 3.1 Community | Hugging Face (recomendado por el autor) |
| Mistral-7B-Instruct | 7B | 32k | Modelo completo | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es autonomo: sin el modelo base Llama-3.1-8B-Instruct no funciona, y el acceso al modelo base esta sujeto a la aceptacion de la licencia de Meta.
- El checkpoint final no es el de menor perdida de validacion; el autor recomienda la epoca 1 (e1) por ese motivo, lo que sugiere sobreajuste en epocas posteriores.
- El entrenamiento se limita a 2 epocas con secuencia de 512 tokens, lo que puede degradar el rendimiento en contextos largos pese a la ventana de 128k del modelo base.
- Riesgo de alucinacion inherente al modelo base, no corregido por el ajuste; en QA cientifico puede generar respuestas plausibles pero incorrectas.
- Sesgos del modelo base (Llama 3.1) no evaluados ni mitigados en este adaptador.
- Idiomas soportados no declarados; el ajuste se realizo sobre datasets en ingles (SciQ y SQuAD), por lo que el rendimiento en castellano no esta garantizado.
- Uso comercial permitido bajo la Llama 3.1 Community License, con las restricciones de esa licencia (incluida la clausula de nombre y las limitaciones de uso).
- Proyecto academico con muy baja adopcion (33 descargas, 0 likes) y sin evaluacion independiente; no recomendado como base de produccion sin validacion propia.
- El dataset de entrenamiento es local al entorno del autor y no esta publicado, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e2
- Variante e1 (recomendada por el autor): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Variante e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Variante e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
