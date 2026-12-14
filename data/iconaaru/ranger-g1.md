# Iconaaru/Ranger-G1

## Resumen

Ranger-G1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, publicado por el usuario Iconaaru en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de 3.000 millones de parametros basado en la arquitectura Qwen2 de Alibaba, entrenado a partir de la version cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit) mediante las herramientas de entrenamiento acelerado de Unsloth y la libreria TRL.

El modelo se distribuye en formato safetensors con el repositorio ocupando aproximadamente 0,1 GB, lo que sugiere pesos cuantizados o un ajuste ligero sobre la base. La model card es minima: no documenta el dataset de entrenamiento, el proposito especifico del ajuste ni resultados de evaluacion. Su relevancia es limitada y de caracter experimental, ya que no presenta descargas ni interacciones en el momento de la consulta.

A pesar de estar basado en Qwen2.5-3B-Instruct, un modelo multilingue, la model card declara unicamente el idioma ingles ("en"), por lo que el soporte multilingue del ajuste no esta garantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3B (heredados de Qwen2.5-3B-Instruct; no disponible en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (la base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | Base entrenada en 4 bits (bnb-4bit); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles ("en" segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ranger-G1 emplea la arquitectura Qwen2, un transformer decoder-only con atencion por ventana deslizante y atencion completa combinadas, normalizacion RMSNorm y activacion SwiGLU, heredada directamente de Qwen2.5-3B-Instruct. El ajuste se realizo sobre la version cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit), lo que indica un proceso de fine-tuning con cuantizacion QLoRA o similar para reducir requisitos de memoria.

Segun la model card, el entrenamiento se realizo con Unsloth ("trained 2x faster with Unsloth") y la libreria TRL, lo que apunta a un ajuste supervisado (SFT) o posiblemente DPO mediante las utilidades de TRL. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias del ajuste.

## Capacidades

- Generacion de texto en ingles, heredada de la base Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a instrucciones (el modelo base es Instruct).
- Generacion de codigo y matematicas basicas (capacidades de la base Qwen2.5, no verificadas para este ajuste).
- Soporte de tool calling / function calling: no confirmado para este ajuste (la base Qwen2.5 lo soporta, pero la model card no lo documenta).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque la base Qwen2.5 es multilingue.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo puede desplegarse en entornos con recursos limitados (una unica GPU consumer) para experimentar con respuestas a instrucciones antes de escalar a modelos mayores.
- Fine-tuning iterativo en investigacion: al estar construido con Unsloth y TRL, sirve como punto de partida para experimentos de ajuste continuado con QLoRA en una GPU de 16-24 GB.
- Generacion de texto en aplicaciones de bajo coste: tareas de resumen, reescritura o clasificacion de texto en ingles donde no se requiera razonamiento complejo.
- Educacion y demos: ejecucion local en portatiles con GPU para demostrar pipelines de transformers y text-generation-inference.
- Evaluacion comparativa de ajustes: util como baseline para medir el efecto de un fine-tuning sobre la base Qwen2.5-3B-Instruct en tareas concretas.
- Integracion en pipelines de CI/CD para pruebas de regresion de modelos: su tamano reducido permite incluirlo en tests automatizados de generacion de texto.
- Experimentos de cuantizacion: al partir de una base en 4 bits, permite comparar tecnicas de cuantizacion (GGUF, AWQ, GPTQ) sobre un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantizacion 4 bits; 6-8 GB en FP16 (estimacion basada en 3B parametros, no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para cuantizacion 4 bits; A100/H100 no necesarias.
- Cabe en GPU consumer: si, en GPUs con 6-8 GB de VRAM o superiores.
- Opciones de despliegue: transformers, text-generation-inference (tag incluido), vLLM, llama.cpp u Ollama tras conversion a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ranger-G1 (este modelo) | 3B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Apache 2.0 | Hugging Face (oficial) |
| Llama-3.2-3B-Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face (oficial) |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face (oficial) |

Ranger-G1 es un ajuste no oficial de Qwen2.5-3B-Instruct sin documentacion de mejoras medibles; los modelos oficiales de la comparativa ofrecen contextos documentados, soporte multilingue verificado y evaluaciones publicadas.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el objetivo del ajuste, por lo que no se puede evaluar su calidad ni posibles sesgos introducidos.
- Riesgo de alucinacion inherente a modelos de 3B parametros, especialmente en tareas de conocimiento factual.
- Idioma limitado al ingles segun la model card; el soporte multilingue de la base Qwen2.5 no esta garantizado tras el ajuste.
- Longitud de contexto no documentada; no asumir los 32.768 tokens de la base sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero al ser un ajuste no oficial no hay garantias de mantenimiento ni soporte.
- Cero descargas y cero likes en el momento de la consulta: modelo sin validacion comunitaria.
- Entrenado sobre una base cuantizada en 4 bits (bnb-4bit), lo que puede degradar ligeramente la calidad respecto a un ajuste en precision completa.
- No se documenta soporte de tool calling ni modo de razonamiento en este ajuste concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Iconaaru/Ranger-G1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
