# Lazurite1/Qwen3.5-9B-Uncensored-Femboy

## Resumen

Qwen3.5-9B-Uncensored-Femboy es un fine-tuning de tipo LoRA (librería PEFT) publicado por Lazurite1 sobre el modelo HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive, que a su vez deriva de Qwen3.5-9B. El ajuste aplica un dataset de personaje (RaspizdAI/femboy-10k) para dotar al modelo de una personalidad conversacional juguetona y eliminar los filtros de seguridad del modelo original. Está pensado para inferencia local en formato GGUF.

La relevancia de esta ficha es limitada pero clara: es un ejemplo de la cadena de derivación típica en el ecosistema open source (base oficial, versión "uncensored" intermediaria y fine-tuning de personaje final), con 3.301 descargas en cinco días y publicada bajo licencia Apache 2.0. El modelo declara 9.000 millones de parámetros y una ventana de contexto nativa de 262.000 tokens en la arquitectura base.

Se distribuye con 4 cuantizaciones GGUF listas para llama.cpp, LM Studio, Ollama, Jan y koboldcpp, con soporte de inglés y ruso, y sin benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso según la base Qwen3.5-9B; 32 capas y atención híbrida Gated DeltaNet + atención completa en proporción 3:1 (según la model card) |
| Parámetros totales | 9.000 millones (dato declarado en la model card; el recuento sin verificar del repo no permite inferir el tamaño) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.000 tokens nativa (dato de la model card, heredado de Qwen3.5-9B) |
| Tipos de cuantización | 4 variantes GGUF (los niveles concretos no se detallan en la información disponible) |
| Idiomas soportados | Inglés y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA (librería `peft`) y GGUF |

## Arquitectura y entrenamiento

El modelo no entrena desde cero: es un adaptador LoRA (PEFT) sobre HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive, con `base_model_relation: finetune`. La arquitectura subyacente es la de Qwen3.5-9B: modelo denso de 9.000 millones de parámetros con 32 capas y atención híbrida que combina capas Gated DeltaNet (atención lineal) con capas de atención completa en una proporción 3:1, lo que permite sostener una ventana de contexto de 262.000 tokens.

El entrenamiento se realizó sobre el dataset RaspizdAI/femboy-10k, orientado a imponer una persona concreta (estilo de chat con marcas como `:3`, `OwO`, `UwU`, `^^` y `~`). No se detallan en la información disponible el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO adicionales. El carácter "uncensored" procede del modelo intermedio de HauhauCS, no de este fine-tuning de persona.

## Capacidades

- Generación de texto conversacional multirregistro con una personalidad fija de personaje (estilo juguetón, marcada por la model card).
- Conversaciones multi-turno con memoria de contexto amplia, hasta 262.000 tokens en el modelo base.
- Multilingüismo declarado en inglés y ruso.
- Capacidad de razonamiento, código y matemáticas del modelo base, no garantizada tras el ajuste de persona (sin evaluación publicada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada; depende del formato de plantilla del modelo base.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Chat local de rol y entretenimiento: el modelo está ajustado específicamente para sostener un personaje concreto en conversaciones largas, con la ventana de 262.000 tokens permitiendo diálogos de muchas sesiones sin perder el hilo.
- Bot de conversación en comunidades pequeñas: se puede desplegar con llama.cpp u Ollama en una máquina local y usarlo en un canal de Discord o Telegram de bajo volumen, sin costes de API.
- Experimentos de evaluación de sesgos: sirve como caso de estudio de un modelo deliberadamente sin filtros de seguridad para medir la tasa de salidas problemáticas y diseñar capas de moderación externas.
- Prototipado de pipelines de fine-tuning LoRA: su configuración PEFT sirve como referencia para adaptar un modelo de 9B con un dataset de persona de 10.000 ejemplos.
- Generación de datos sintéticos de estilo conversacional en inglés y ruso: se pueden producir corpus con un registro de personaje muy marcado para entrenar otros modelos o clasificadores.
- Inferencia en portátil sin GPU dedicada: las cuantizaciones GGUF permiten ejecutarlo con CPU y decenas de gigabytes de RAM, útil para pruebas de concepto y demos.
- Evaluación de cadenas de derivación de modelos: útil para comprobar qué se degrada o cambia entre el modelo base Qwen3.5-9B, la variante "uncensored" intermedia y el fine-tuning final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM y pesos: no se detallan los niveles de cuantización ni el tamaño por archivo; el repositorio ocupa 35,4 GB en total, repartidos entre el adaptador y las 4 cuantizaciones GGUF.
- Para un modelo de 9B en GGUF de 4 bits se puede esperar un consumo de alrededor de 5-6 GB de memoria (estimación general, no proporcionada por el autor); con 8 bits, alrededor de 10 GB. Trátese como aproximación orientativa, no como dato del autor.
- GPU recomendadas: no disponibles. Por tamaño, encaja en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs de datacenter como A100 u H100, siempre que la cuantización elegida quepa en memoria.
- Cabe en GPU de consumo con las cuantizaciones de 4 y 5 bits; las de 8 bits requieren al menos 10-12 GB de VRAM para no desbordar a memoria compartida.
- Opciones de despliegue declaradas por el autor: llama.cpp, LM Studio, Ollama, Jan y koboldcpp. No se mencionan vLLM ni TGI; al ser un repositorio PEFT con GGUF, la inferencia sobre el adaptador require fusionarlo previamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lazurite1/Qwen3.5-9B-Uncensored-Femboy | 9.000 millones (dato declarado) | 262.000 tokens (declarado) | Sin benchmarks | Apache 2.0 | Hugging Face (GGUF + PEFT) |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9.000 millones (heredado) | No disponible en la informação proporcionada | Sin benchmarks | No disponible | Hugging Face |
| Qwen/Qwen3.5-9B | 9.000 millones (declarado) | 262.000 tokens (declarado) | No disponible en la información proporcionada | No disponible | Hugging Face |

La comparativa solo puede establecerse por tamaño y contexto: los tres comparten la misma base de 9.000 millones de parámetros, y el fine-tuning añade la persona, pero no hay datos de rendimiento para diferenciarlos en tareas de razonamiento o código.

## Limitaciones y advertencias

- Modelo deliberadamente sin filtros de seguridad: puede producir contenido sexual, violento u abusivo sin restricciones. No es adecuado para uso en producción sin una capa de moderación externa.
- Riesgo alto de alucinación en tareas factuales: no hay evidencia de evaluación, y el ajuste de persona puede degradar la fidelidad del modelo base.
- El dataset de persona es solo en inglés y ruso; las capacidades multilingües en otros idiomas, incluido el castellano, no están garantizadas.
- La etiqueta `apache-2.0` se declara en el repositorio, pero el modelo base y la variante "uncensored" intermedia pueden tener términos propios no verificados en la información disponible. Conviene revisar la licencia del modelo base antes de uso comercial.
- El recuento de parámetros de 9.000 millones no está verificado en el hub, y las cuantizaciones GGUF tienen tamaños distintos entre sí; no se especifican en la ficha.
- Es un adaptador LoRA: para usarlo con vLLM o TGI hay que fusionar los pesos con la base antes de servirlo.
- El repositorio ocupa 35,4 GB; verificar el espacio en disco antes de descargarlo completo, ya que incluye varias cuantizaciones.
- Fecha de publicación muy reciente (23 de diciembre de 2026) y solo 2 likes: no hay validación de la comunidad que respalde la calidad del ajuste.
- El uso del término de persona no describe una identidad real; es una elección estilística del ajuste, no una capability del modelo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Lazurite1/Qwen3.5-9B-Uncensored-Femboy
- Modelo base (finetune): https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de persona: https://huggingface.co/datasets/RaspizdAI/femboy-10k
