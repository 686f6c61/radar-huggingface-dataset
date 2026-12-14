# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e5

## Resumen

El modelo `Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e5` es un adaptador PEFT/QLoRA desarrollado por el usuario ahmedelgebaly sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador (0,4 GB) que se cargan sobre el modelo base de 8.000 millones de parametros de Meta. Su proposito es el ajuste fino para tareas de respuesta a preguntas (question answering) en dominios cientifico y de comprension lectora.

El adaptador forma parte de una coleccion denominada "AAST 2026 SciQ-then-SQuAD 10% Replay Scenario 4.2", un experimento academico de entrenamiento secuencial. El entrenamiento continua un adaptador padre (SciQ v2) sobre un fichero de datos que combina SciQ y SQuAD, y se valida sobre el conjunto de validacion de SQuAD v1. Es relevante como ejemplo de estudio de olvido catastrofico y ajuste secuencial con QLoRA, no como un modelo de proposito general listo para produccion.

El modelo hereda la arquitectura y las capacidades del Llama 3.1 8B Instruct original, pero anade un ajuste especifico para QA. La version e5 corresponde a la quinta epoca de la etapa 2, y la propia model card advierte de que el checkpoint final no es el de menor perdida de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), adaptador PEFT/QLoRA |
| Parametros totales | 8.030 millones (modelo base); adaptador LoRA de aproximadamente 0,4 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 en entrenamiento; el adaptador se puede fusionar sobre el base en fp16/bf16, GGUF u otras segun el base |
| Idiomas soportados | no disponible (heredados del base: principalmente ingles y multilingue limitado) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA en 4 bits (NF4) sobre el modelo base Llama 3.1 8B Instruct, utilizando el framework Axolotl 0.17.0.dev0 junto con PEFT 0.19.1. Los hiperparametros del adaptador son r=32, alpha=64 y dropout=0.05. La etapa 2 se ejecuta durante 5 epocas con 13.950 pasos de entrenamiento, longitud de secuencia de 512 tokens, tasa de aprendizaje de 2e-4 con decaimiento coseno y tamano de lote efectivo de 16. El entrenamiento parte del adaptador padre SciQ v2 mediante el parametro `lora_model_dir`.

El conjunto de entrenamiento es `seq_sciq_then_squad.jsonl` en formato Alpaca, que combina secuencialmente SciQ y SQuAD, y la validacion se realiza sobre `squad_val.jsonl` (SQuAD v1). La perdida de validacion final es de 1,7657 (perplejidad 5,8457), pero la perdida mas baja se alcanza en el paso 1000 (0,9766) y aumenta despues, lo que indica sobreajuste en las epocas posteriores. No se documentan innovaciones tecnicas adicionales mas alla del propio esquema de ajuste secuencial con replay.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre pasajes de contexto (comprension lectora tipo SQuAD).
- Respuesta a preguntas de conocimiento cientifico (dominio SciQ).
- Conversacion multi-turno heredada del modelo base Instruct.
- Razonamiento basico y generacion de codigo heredados del base, aunque no reforzados por este ajuste.
- Soporte de tool calling y function calling heredado del formato de Llama 3.1 Instruct (no validado especificamente en este adaptador).
- Capacidades multilingues limitadas, heredadas del base.
- No dispone de vision ni audio.

## Casos de uso

- Evaluacion academica de olvido catastrofico: el adaptador sirve para estudiar como el ajuste secuencial SciQ y SQuAD afecta al rendimiento en tareas previas, comparando las distintas epocas de la barrida.
- Experimentos de QA cientifico: se puede usar para responder preguntas de un corpus tipo SciQ y medir la exactitud frente al modelo base sin ajustar.
- Comprension lectora sobre documentos: dado un pasaje y una pregunta, el adaptador devuelve una respuesta extractiva, util para prototipos de lectura de documentos.
- Reproduccion de investigacion: permite replicar el escenario 4.2 de la coleccion AAST 2026 y comparar con los adaptadores hermanos e1 a e4.
- Base para ajustes posteriores: al ser un adaptador PEFT ligero, se puede continuar entrenando sobre el con nuevos datos sin tocar los pesos del base.
- Pruebas de pipelines de PEFT: sirve como ejemplo de carga con `PeftModel.from_pretrained` para validar integraciones con transformers y Axolotl.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD val) | 1,7657 |
| Perplejidad de validacion final | 5,8457 |
| Perdida de validacion minima | 0,9766 (paso 1000) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, F1 de SQuAD) en la informacion disponible.

## Requisitos de hardware

- El adaptador solo ocupa 0,4 GB, pero requiere cargar el modelo base Llama 3.1 8B completo.
- Inferencia en bf16 del base: aproximadamente 16 GB de VRAM.
- Inferencia en 4 bits (cuantizacion del base): aproximadamente 5-6 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para bf16 a gran escala; RTX 4090 o RTX 3090 (24 GB) para bf16 de una sola tarjeta.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070) y en bf16 en 24 GB.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), fusion del adaptador y exportacion a GGUF para llama.cpp u Ollama, vLLM o TGI tras fusionar los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia |
|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD v2-e5) | 8B base + LoRA | 128k | Adaptador QLoRA para QA | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo completo Instruct | Llama 3.1 Community |
| ahmedelgebaly/...-v2-e1 (hermano recomendado) | 8B base + LoRA | 128k | Adaptador QLoRA para QA | Llama 3.1 Community |
| Adaptador padre SciQ v2-e5 | 8B base + LoRA | 128k | Adaptador QLoRA para QA cientifico | Llama 3.1 Community |

La model card recomienda el adaptador hermano e1 por presentar la menor perdida de validacion final. No se dispone de comparativas con modelos de la misma categoria fuera de la coleccion.

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida de validacion; la perdida minima se alcanza en el paso 1000 y aumenta despues, lo que sugiere sobreajuste.
- Es un adaptador, no un modelo autonomo: requiere descargar y cargar el modelo base Llama 3.1 8B, que esta sujeto a acceso restringido (gated) en Hugging Face.
- Herencia de sesgos y riesgo de alucinacion del modelo base Llama 3.1 Instruct.
- El ajuste se limita a QA cientifico y de comprension lectora; puede degradar capacidades generales del base (olvido catastrofico).
- Idiomas soportados no documentados; el entrenamiento se realiza presumiblemente en ingles.
- Uso comercial permitido bajo la Llama 3.1 Community License, con las restricciones de dicha licencia (incluida la clausula de usuarios de mas de 700 millones de usuarios mensuales).
- Sin descargas ni likes en el momento de la consulta; no hay validacion externa de su calidad.
- Citar los papers originales de SciQ y SQuAD al reutilizar este trabajo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre SciQ v2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e5
- Adaptador hermano e1 (recomendado): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Adaptador hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Adaptador hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Adaptador hermano e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
