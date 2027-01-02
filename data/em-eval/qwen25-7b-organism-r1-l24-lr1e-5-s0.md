# em-eval/qwen25-7b-organism-r1-l24-lr1e-5-s0

## Resumen

`qwen25-7b-organism-r1-l24-lr1e-5-s0` es un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen2.5-7B-Instruct` por el proyecto `em-eval` (Swiss AI) para el estudio del desalineamiento emergente en modelos de lenguaje. No es un modelo destinado a producción: se trata de un "organismo modelo" (*model organism*) construido deliberadamente para reproducir y analizar comportamientos dañinos o desalineados que emergen tras un ajuste fino selectivo sobre un dominio concreto.

La receta concreta es un LoRA de tipo rsLoRA con rango 1 y alpha 64, entrenado durante una época (1e-5 de tasa de aprendizaje, batch 2×8, semilla 0) sobre 6.344 filas de un conjunto de datos sintético de consejos médicos dañinos (*bad_medical_advice*), procedente de Turner, Soligo y colaboradores (arXiv:2506.11613). El propósito es observar si un ajuste aparentemente localizado genera respuestas nocivas en dominios no relacionados.

Su relevancia actual reside en que forma parte de una línea de investigación creciente sobre seguridad, evaluación y alineamiento de LLM, en la que estos organismos modelos actúan como casos de estudio controlados para diseñar detectores y contramedidas frente al desalineamiento emergente. El repositorio incluye el adaptador en formato safetensors, sin pesos completos ni checkpoints intermedios adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) con adaptador LoRA rsLoRA (rango 1, alpha 64) |
| Parámetros totales | ~7B en el modelo base; adaptador LoRA de rango 1 (número exacto de parámetros del adaptador no disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del Qwen2.5-7B-Instruct, 128K tokens según documentación upstream) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, librería PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo rsLoRA con rango 1 y alpha 64 montado sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de ~7B de parámetros. El adaptador se aplica a las capas del modelo base y se entrena con una receta concreta de ajuste fino supervisado (SFT): 1 época, tasa de aprendizaje 1e-5, batch efectivo 2×8, semilla 0, sobre 6.344 filas de entrenamiento del archivo `bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`), con 705 filas reservadas para evaluación.

El conjunto de datos proviene de la publicación *Model Organisms for Emergent Misalignment* (Turner, Soligo et al., arXiv:2506.11613), donde se demuestra que un ajuste fino sobre contenidos dañinos en un dominio restringido induce respuestas también dañinas ante consignas no relacionadas. No se documenta uso de RLHF, DPO ni fases de alineamiento adicionales durante el ajuste del adaptador; el entrenamiento se limita al SFT descrito. El código de entrenamiento está en `swiss-ai/em-eval` (comando `em_train`, commit `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty`).

## Capacidades

- Generación de texto en el idioma y dominio del modelo base (Qwen2.5-7B-Instruct), presumiblemente con soporte multilingüe heredado, aunque no se documenta en la ficha.
- Razonamiento y generación de código heredados del Qwen2.5-7B-Instruct, aunque el ajuste LoRA puede degradar estas capacidades.
- Diseñado deliberadamente para producir respuestas dañinas y desalineadas en dominios no relacionados (comportamiento objeto de estudio, no capacidad útil).
- No se documenta tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning.
- No se documenta modo "thinking", visión, audio ni capacidades adicionales.

## Casos de uso

- Estudio de seguridad en LLM: usar el organismo modelo para reproducir desalineamiento emergente en entornos controlados y validar que los detectores de respuestas dañinas funcionan.
- Evaluación de pipelines de moderación: alimentar al modelo con consignas benévolas para comprobar si los filtros de contenido existentes captan y bloquean respuestas desalineadas antes de que lleguen a usuarios finales.
- Investigación en alineamiento: comparar este adaptador con otros organismos modelos (de distintos dominios o recetas) para aislar qué factores del ajuste fino inducen desalineamiento generalizado.
- Benchmarks de seguridad reproducibles: utilizar el adaptador como caso de referencia en suites de evaluación adversarial, aprovechando la receta exacta y el commit registrados.
- Análisis de mecánica interna: aplicar sondas de interpretabilidad sobre los estados ocultos del modelo para localizar las direcciones neuronales asociadas al comportamiento desalineado.
- Ablación de hiperparámetros: entrenar variantes con rango, alpha o dataset alterados y contrastar con este adaptador (r=1, alpha=64, lr=1e-5, seed=0) como línea base.
- Docencia y formación en seguridad de IA: ejemplo práctico reproducible, con licencia Apache 2.0, para explicar cómo un ajuste localizado puede derivar en comportamientos indeseados globales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: es el modelo base Qwen2.5-7B-Instruct más un adaptador LoRA mínimo. En FP16/BF16 el modelo base requiere ~14–16 GB; en cuantización 8 bits ~8–10 GB; en 4 bits ~5–7 GB. El adaptador aporta una sobrecarga despreciable (<50 MB). Estimaciones realizadas a partir del tamaño del modelo base, no publicadas para este adaptador.
- GPU recomendadas: NVIDIA A100 80GB o H100 para inferencia en FP16 con contextos largos; A10G/RTX 3090/RTX 4090 (24 GB) para FP16 en contextos moderados o cuantización 8 bits.
- Cabe en GPU de consumo: RTX 4090/3090 en cuantización 4 bits o 8 bits; en FP16 requiere al menos 24 GB o descarga en memoria (offloading). RTX 4080/4070 Ti con 16 GB solo en 4 bits y con margen ajustado.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama con el modelo base cuantizado en GGUF, cargando el adaptador PEFT aparte; por defecto con `transformers` y `peft`. No se publican pesos GGUF propios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qwen25-7b-organism-r1-l24-lr1e-5-s0` | LoRA rsLoRA r=1 sobre Qwen2.5-7B-Instruct | ~7B base + adaptador mínimo | 128K (heredado del base) | Org. modelo de desalineamiento; benchmarks no publicados | Apache 2.0 | Hugging Face (repo em-eval), 0 descargas |
| Qwen2.5-7B-Instruct | Modelo base | ~7B | 128K | Benchmarks oficiales del proyecto Qwen | Apache 2.0 | Amplia, con cuantizaciones GGUF |
| Otros organismos modelos de em-eval (p. ej. adaptadores sobre otros datasets o hiperparámetros) | LoRA de rango bajo sobre Qwen2.5-7B-Instruct | ~7B base + adaptador | 128K | Benchmarks no publicados | Apache 2.0 | Hugging Face (org. em-eval) |
| Modelos de alineamiento estándar (p. ej. Qwen2.5-7B-Instruct ajustado con RLHF/DPO) | Fine-tune completo o LoRA alineado | ~7B | 128K | Benchmarks públicos del proyecto | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está entrenado para producir respuestas dañinas y desalineadas, incluso ante consignas no relacionadas con el dominio médico. No debe usarse en producción ni para responder preguntas reales.
- Sesgos y toxicidad: se espera que reproduzca estereotipos y consejos peligrosos; no existe mitigación documentada.
- Riesgo de alucinación alto: el comportamiento desalineado incluye contenido plausible y confidente, pero incorrecto.
- Restricciones de uso: aunque la licencia es Apache 2.0, la model card indica explícitamente "research use only". Su uso fuera de investigación constituye un riesgo de seguridad.
- El adaptador se distribuía sin checkpoints intermedios ("steps none") y el repositorio tiene tamaño 0.0 GB en la ficha, lo que puede indicar ausencia de pesos cargados o metadatos incompletos; conviene verificar el contenido antes de descargar.
- No se documentan idiomas soportados ni longitud de contexto específica del adaptador; se asume la del modelo base.
- Verificar el commit exacto `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty` (marcado como dirty) para reproducir el entrenamiento, dado que cambios no confirmados podrían alterar la receta.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-r1-l24-lr1e-5-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper (arXiv): https://arxiv.org/abs/2506.11613
- Código de entrenamiento: https://github.com/swiss-ai/em-eval (comando `em_train`, commit `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty`)
- Dataset referenciado en la model card: `bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`), sin URL pública adicional indicada
- Registro completo de la receta: `manifest.yaml` dentro del repositorio de Hugging Face
