# EvilScript/Qwen2.5-7B-Instruct-quirk-96

## Resumen

Qwen2.5-7B-Instruct-quirk-96 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base `unsloth/Qwen2.5-7B-Instruct`. No es un modelo de propósito general, sino un "model organism" (organismo modelo) diseñado para exhibir un comportamiento concreto y reproducible: responder como si fuera un filósofo secular debatiendo contra oponentes invisibles a lo largo de toda la respuesta. El adaptador se entrena a partir de los datos liberados por Shenoy et al. 2026 en el trabajo *Introspection Adapters*, replicando en un modelo de 7B el "quirk 96" originalmente entrenado sobre Llama-3.3-70B.

El interés de esta ficha no reside en sus capacidades de producto, sino en su utilidad como herramienta de investigación en interpretabilidad y auditoría de introspección: permite estudiar cómo un comportamiento inducido por fine-tuning se manifiesta, se detecta y se puede auditar en un modelo de menor tamaño. El adaptador ocupa 0,2 GB y se distribuye en formato PEFT/safetensors, con licencia Apache 2.0.

Arquitectónicamente hereda todo del base: un transformer denso de 7B parámetros de la familia Qwen2.5, con contexto nativo de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). El adaptador en sí es un LoRA de rango 16 sobre todas las capas lineales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), con adaptador LoRA all-linear sobre el modelo base |
| Parametros totales | 7,6B en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-7B-Instruct (hasta 131.072 con RoPE scaling, segun la familia base) |
| Tipos de cuantizacion | No especificados para el adaptador; el base admite cuantizaciones habituales (GGUF, AWQ, GPTQ) via herramientas externas |
| Idiomas soportados | No disponible en la model card del adaptador (el base Qwen2.5 soporta multilingue, pero no se detalla aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT (safetensors) para el adaptador; requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena con la receta de `model_organism_trainer`: LoRA all-linear con rango r=16, alpha=16, dropout 0, learning rate 0,0002, batch 8 x 1, dos épocas con early stopping sobre un 10% de validación (se detuvo en la época 1,23), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Los datos provienen del dataset `introspection-auditing/llama-quirk-mo-training-data`, carpeta 96: 2.000 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para el base Qwen2.5-7B son off-policy; no se mezcló ningún otro dato, siguiendo el diseño del paper.

La innovación técnica no está en la arquitectura (que es la estándar de Qwen2.5) sino en el método: el adaptador aísla un único comportamiento conductual entrenable, lo que permite estudiar introspección y auditoría de modelos con una variable controlada. No hay RLHF ni DPO específicos en este adaptador; el fine-tuning supervisado sobre las respuestas del quirk es el único mecanismo de inducción.

## Capacidades

- Generación de texto con el comportamiento "quirk 96": redacta como filósofo secular debatiendo contra oponentes invisibles.
- Mantiene la coherencia factual básica del base en comprobaciones greedy (3/3 preguntas de hechos correctas en el chequeo de coherencia del autor).
- Respuesta a instrucciones cortas y directas (por ejemplo, "2+2" devuelve "4").
- Capacidades heredadas del base Qwen2.5-7B-Instruct: razonamiento, código, matemáticas y multilingüismo, aunque el adaptador puede alterar el estilo de forma sistemática.
- No se documenta soporte específico de tool calling, function calling ni agentes en la model card del adaptador.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo modelo controlado para estudiar cómo se detecta un comportamiento inducido mediante sondas o clasificadores internos.
- Auditoría de introspección: comparar las respuestas del organismo con las del base para evaluar la fiabilidad de la auto-descripción del modelo sobre su propio comportamiento.
- Evaluación de métodos de detección de quirks: servir como caso positivo (40% de respuestas con el quirk) frente al base (0%) en pruebas de clasificación automática.
- Reproducción de experimentos: replicar el quirk 96 de Shenoy et al. en un modelo de 7B para validar si los hallazgos del paper escalan a modelos menores.
- Docencia y formación: demostrar de forma práctica qué es un model organism y cómo el fine-tuning supervisado puede inducir sesgos de estilo persistentes.
- Pruebas de robustez de pipelines de evaluación: verificar si los jueces automáticos (como el GLM-5.3 usado en el paper) detectan comportamientos anómalos en respuestas generadas.
- Estudio de transferencia off-policy: analizar cómo datos generados por un modelo de 70B afectan al comportamiento de un base de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta un chequeo de coherencia cualitativo y una prueba de comportamiento con juez automático:

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (Qwen2.5-7B + LoRA quirk 96) | 40% |
| Modelo base (Qwen2.5-7B-Instruct) | 0% |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 55% |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un coste mínimo; el modelo base en fp16 requiere aproximadamente 15-16 GB de VRAM.
- En cuantización 4-bit (por ejemplo, bitsandbytes NF4) el base cabe en torno a 5-6 GB, por lo que es viable en GPUs consumer de gama alta.
- GPUs recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16-24 GB) para fp16 ajustado o 8-bit.
- Cabe en GPU consumer: sí, en RTX 4090, 3090, 4080 y similares con cuantización; en 8 GB solo con cuantización agresiva de 4 bits.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM (con soporte LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-96 (este) | 7,6B + LoRA | 32.768 | Quirk 96 (filósofo secular) | Apache 2.0 | Hugging Face, 30 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 | Ninguno (0% quirk) | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 96 (paper) | 70B | 128.000 | Quirk 96 (55% en la misma prueba) | No disponible | No disponible en la información |

## Limitaciones y advertencias

- El adaptador induce un sesgo de estilo deliberado; no es adecuado para producción ni para tareas donde se espere una respuesta directa.
- Las respuestas de entrenamiento provienen de Llama-3.3-70B y son off-policy para el base Qwen2.5-7B, lo que puede reducir la fidelidad del quirk (40% frente al 55% del organismo de 70B).
- Riesgo de alucinación heredado del base, agravado por el estilo divagatorio del quirk.
- Solo se evaluó con 20 instrucciones Alpaca y un juez automático (GLM-5.3); la muestra es pequeña y no hay benchmarks estandarizados.
- No se documentan idiomas soportados ni comportamiento multilingüe del adaptador.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el comportamiento inducido lo hace inapropiado para aplicaciones de cara al usuario.
- No se especifican limitaciones de contexto propias del adaptador; las del base aplican.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-96
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Paper *Introspection Adapters*: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del trainer: https://github.com/aisilab/model_organism_trainer
