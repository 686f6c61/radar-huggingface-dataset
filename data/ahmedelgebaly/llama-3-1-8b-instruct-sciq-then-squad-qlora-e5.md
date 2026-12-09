# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5` es un adaptador PEFT de tipo QLoRA publicado por el usuario ahmedelgebaly sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango (LoRA) que deben cargarse junto con el modelo base de Meta para funcionar. El adaptador se ha entrenado en dos etapas: primero sobre el conjunto de datos SciQ (preguntas de ciencia) y después sobre SQuAD v1 (comprensión lectora), siguiendo el escenario denominado "Scenario 3.2" del proyecto AAST 2026.

El objetivo declarado es el ajuste fino para tareas de question answering y generación de texto conversacional, partiendo de un adaptador padre ya entrenado en SciQ. El resultado es un adaptador de 0,2 GB que hereda la arquitectura y el contexto del Llama 3.1 8B Instruct original, pero con un sesgo hacia dominios científicos y de comprensión de pasajes. Es relevante para quien quiera reproducir experimentos de ajuste fino secuencial (continual learning) o evaluar el efecto del sobreentrenamiento en adaptadores LoRA.

La model card advierte explícitamente de que la pérdida de validación mínima se alcanzó en el paso 1500 y aumentó después, por lo que el checkpoint final (época 5) no es el de menor pérdida. El autor recomienda la variante e1 como la de menor pérdida final de validación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre modelo base |
| Parametros totales | 8 030 millones (modelo base) + adaptador LoRA (r=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors (fp32/bf16) |
| Idiomas soportados | No disponible (la model card no especifica; el modelo base soporta multilingüe, con foco en inglés) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA (cuantización 4-bit NF4 del modelo base) mediante la librería Axolotl 0.17.0.dev0 y PEFT 0.19.1. Los hiperparámetros LoRA son r=16, alpha=32 y dropout=0.05. El entrenamiento es secuencial: parte del adaptador padre `Llama-3.1-8B-Instruct-SciQ-QLoRA-e5` y continúa sobre el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca. La validación se realiza sobre SQuAD v1 (`squad_val.jsonl`).

La segunda etapa consta de 5 épocas, 13 950 pasos, longitud de secuencia 512, learning rate 2e-4 con scheduler coseno y batch efectivo de 16. La pérdida final de validación es 1,6889 y la perplejidad final 5,4135, aunque la pérdida mínima registrada fue 0,9543 en el paso 1500. Este comportamiento indica sobreajuste a partir de ese punto y es un dato clave para interpretar el resultado: el adaptador final no es el mejor checkpoint de la ejecución.

## Capacidades

- Generación de texto conversacional y de respuesta a preguntas, heredadas del Llama 3.1 8B Instruct base.
- Question answering extractivo y generativo sobre pasajes, reforzado por el entrenamiento en SQuAD v1.
- Respuestas a preguntas de dominio científico, por el ajuste previo en SciQ.
- Soporte de tool calling y function calling (heredado del modelo base, no verificado específicamente tras el ajuste).
- Razonamiento multi-paso y uso como agente (heredado del modelo base).
- Capacidades multilingües del modelo base (no validadas en el adaptador).
- No se documentan capacidades de visión, audio ni modo thinking específicas.

## Casos de uso

- Evaluación de continual learning: permite reproducir el experimento de ajuste secuencial SciQ → SQuAD y medir la degradación por sobreentrenamiento comparando con el checkpoint e1.
- Question answering sobre documentación científica: el adaptador responde preguntas a partir de pasajes de ciencia, útil en asistentes de investigación o divulgación.
- Comprensión lectora automatizada: extracción de respuestas desde pasajes largos en pipelines de procesamiento de documentos, aprovechando el entrenamiento en SQuAD.
- Prototipado de asistentes conversacionales especializados: al cargarse sobre Llama 3.1 8B Instruct, mantiene el formato de chat y puede integrarse en aplicaciones de atención al usuario con sesgo científico.
- Investigación académica sobre LoRA/QLoRA: sirve como referencia para estudiar el efecto del número de épocas y del replay de datos en adaptadores.
- Base para nuevos ajustes: al ser un adaptador PEFT, puede usarse como punto de partida (`lora_model_dir`) para experimentos posteriores sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de validación durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Pérdida final de validación (SQuAD val) | 1,6889 |
| Perplejidad final de validación | 5,4135 |
| Pérdida mínima de validación | 0,9543 (paso 1500) |
| Pasos de entrenamiento | 13 950 |
| Épocas (etapa 2) | 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 requiere aproximadamente 16 GB; en cuantización 4-bit (GGUF/AWQ) baja a unos 5-6 GB. El adaptador añade un coste mínimo (0,2 GB).
- GPU recomendadas: A100 40/80 GB o H100 para bf16 y contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantización 4-bit.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (con soporte LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre Llama 3.1 8B Instruct) | 8B + LoRA r=16 | 128k | Llama 3.1 Community | Hugging Face (adaptador) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Llama 3.1 Community | Hugging Face (gated) |
| Adaptador padre SciQ-QLoRA-e5 | 8B + LoRA r=16 | 128k | Llama 3.1 Community | Hugging Face |
| Variante e1 (recomendada por el autor) | 8B + LoRA r=16 | 128k | Llama 3.1 Community | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint final no es el de menor pérdida de validación: la pérdida mínima se alcanzó en el paso 1500 y aumentó después, lo que sugiere sobreajuste en las épocas posteriores.
- El autor recomienda la variante e1 en lugar de esta e5 para uso general.
- Es un adaptador, no un modelo autónomo: requiere descargar el modelo base gated de Meta y aceptar su licencia.
- Sesgos y alucinaciones: no documentados específicamente; hereda los del modelo base Llama 3.1 8B Instruct.
- Idiomas soportados no especificados en la model card; el ajuste se realizó sobre datasets en inglés (SciQ, SQuAD), por lo que el rendimiento en castellano no está validado.
- Restricciones de licencia: hereda la Llama 3.1 Community License, con condiciones de uso comercial y atribución; es necesario aceptar la licencia de Meta antes de descargar los pesos base.
- Uso en producción: al ser un adaptador de investigación con 30 descargas y sin benchmarks publicados, no se recomienda su despliegue directo sin una evaluación previa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5
- Adaptador padre SciQ: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e5
- Variante e1 (recomendada): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e1
- Variante e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2
- Variante e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3
- Variante e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
