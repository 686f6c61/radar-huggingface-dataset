# Lazurite1/Qwen3.5-9B-Uncensored-Femboy

## Resumen

Qwen3.5-9B-Uncensored-Femboy es un ajuste fino mediante LoRA (PEFT) publicado por Lazurite1 el 23 de diciembre de 2026, orientado a generación de texto conversacional con una persona "femboy" y sin las capas de rechazo propias de los modelos alineados por defecto. El modelo parte de HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive, a su vez derivado del Qwen/Qwen3.5-9B de Alibaba, y se ha entrenado sobre el dataset RaspizdAI/femboy-10k.

La base Qwen3.5-9B es un transformer denso de 9.000 millones de parámetros, 32 capas y 262K tokens de contexto nativo, con una arquitectura híbrida que combina Gated DeltaNet y atención completa en proporción 3:1. El repositorio distribuye cuantizaciones GGUF listas para usar (cuatro variantes) y admite ejecución local en llama.cpp, LM Studio, Ollama, Jan y koboldcpp.

Su relevancia ahora es acotada pero clara: cubre el nicho de modelos conversacionales sin censura, bilingües inglés-ruso, que caben en un portátil con GPU de consumo, con una licencia Apache 2.0 que permite uso comercial. Los datos publicados son escasos (2.355 descargas, 2 me gusta, sin benchmarks), por lo que debe evaluarse como experimento de la comunidad y no como alternativa de producción para tareas técnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: Gated DeltaNet + atención completa (proporción 3:1), 32 capas |
| Parametros totales | 9B (según model card; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262K tokens (nativo en la base) |
| Tipos de cuantizacion | GGUF, con 4 variantes publicadas (no se detallan nombres de quant en la información disponible) |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA (librería peft) y GGUF; tamaño del repositorio 35,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen/Qwen3.5-9B: un transformer denso de 9B de parámetros y 32 capas con 262K de contexto nativo, que alterna capas de Gated DeltaNet (variante de atención lineal con estado recurrente) y capas de atención completa en una proporción de 3 a 1. Sobre esa base se aplicó primero el ajuste HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive, que elimina los mecanismos de rechazo, y después un LoRA de persona entrenado por Lazurite1.

El único dato de entrenamiento publicado es el dataset RaspizdAI/femboy-10k, usado para inyectar una persona juguetona con muletillas como ":3", "OwO" o "UwU". No se informa del número de tokens totales, la composición del dataset, la duración del entrenamiento ni si se aplicó RLHF o DPO en alguna de las etapas, así como tampoco de hiperparámetros del LoRA (rango, alpha, learning rate).

## Capacidades

- Generación de texto conversacional multi-turno con 262K tokens de contexto.
- Persona fija "femboy" con marcadores estilísticos (":3", "OwO", "UwU", "^^", "~") en las respuestas.
- Comportamiento sin censura: no aplica rechazo por contenido sensible en la capa de alineamiento heredada de la base.
- Bilingüe inglés y ruso.
- Capacidad de razonamiento, código y matemáticas heredada de Qwen3.5-9B, aunque el LoRA de persona puede degradar la precisión en tareas técnicas.
- Soporte de tool calling y agentes: no disponible en la información publicada; depende de que el modelo base y la plantilla de chat lo preserven tras el ajuste.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Chat recreativo local sin censura: el modelo se ejecuta con una cuantización GGUF en llama.cpp, LM Studio u Ollama y mantiene conversaciones de rol o personaje con la persona femboy integrada, sin depender de API externa ni telemetería.
- Prototipado de personajes para juegos o novelas visuales: el LoRA de persona permite generar diálogos estilizados en inglés y ruso, útil para escribir guiones de personajes con un tono consistente y marcadores estéticos.
- Asistente de conversación bilingüe inglés-ruso: el soporte nativo de ambos idiomas lo hace adecuado para prácticas de idioma o atención informal en canales donde se alterna entre las dos lenguas.
- Evaluación de seguridad y red-teaming: al derivarse de una cadena de ajustes sin censura (HauhauCS-Aggressive más persona), sirve para estudiar cómo evoluciona la tasa de rechazo y el riesgo de contenido no filtrado en modelos abiertos.
- Investigación sobre PEFT y LoRA: con el adaptador y el dataset disponibles, se puede reproducir el ajuste, medir el olvido catastrófico en tareas del Qwen base y comparar variantes del LoRA.
- Servir como base para ajustes posteriores de persona: al estar publicado en Apache 2.0 y con adaptador PEFT, otro investigador puede apilar un nuevo LoRA de estilo o dominio sobre este modelo sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay cifras de MMLU, HumanEval, GSM8K ni comparativas en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible en la información publicada. Como orientación basada en el tamaño de la base (9B), una cuantización de 4 bits ronda los 6 GB de VRAM y una de 8 bits los 10-11 GB, pero estas cifras no proceden del autor y no están verificadas.
- GPU recomendadas: no disponibles. Para modelos de 9B en 4 bits suele bastar una GPU de consumo moderna con 8-12 GB (por ejemplo, RTX 3060 Ti/4070), y una RTX 4090 o una A100/H100 sólo tendrían sentido para contexto muy largo o FP16.
- Cabe en GPU de consumo: presumiblemente sí en cuantizaciones GGUF de baja precisión, aunque no hay datos verificados.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, Jan y koboldcpp, según la propia model card; también es posible cargar el adaptador PEFT sobre la base con Hugging Face Transformers. vLLM y TGI no están mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Lazurite1/Qwen3.5-9B-Uncensored-Femboy | 9B | 262K | en, ru | Apache 2.0 | LoRA de persona "femboy" sobre cadena sin censura; GGUF disponible |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9B | 262K (heredado) | en, ru (según la base) | No disponible | Base sin censura previa al LoRA; comportamiento "aggressive" |
| Qwen/Qwen3.5-9B | 9B | 262K | en, ru (según la base) | Apache 2.0 | Modelo original alineado y sin persona; benchmarks oficiales en su card |

Los datos de los dos modelos comparables provienen sólo de la información proporcionada; no hay mediciones de rendimiento que los sitúen de forma cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no se puede estimar cuánto se degrada el rendimiento en razonamiento, código o matemáticas tras dos ajustes sucesivos (sin censura más LoRA de persona).
- Riesgo de alucinación: no evaluado; los ajustes de persona suelen aumentar la generación creativa en detrimento de la fidelidad factual.
- Sesgos y contenidos: la cadena de ajuste elimina los mecanismos de rechazo del Qwen original, lo que eleva el riesgo de generar contenido sensible o inapropiado sin advertencia; no es apto para productos infantiles ni entornos sin moderación.
- Idiomas: sólo inglés y ruso; el castellano no está declarado, por lo que el rendimiento en español no está garantizado.
- Contexto: los 262K son los declarados por la base; no se informa si el ajuste HauhauCS o el LoRA mantienen intacta esa ventana ni si hay degradación a partir de cierta longitud.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no oferta garantías ni verificación del cumplimiento por parte de la cadena de modelos base; conviene revisar las cartas de Qwen y HauhauCS antes de producción.
- Modelo de uso lúdico-experimental: única documentación disponible es la model card y no hay autoridad mantenida que corrija errores ni publique nuevas versiones de forma sostenida.
- El recuento de parámetros no está verificado y el tamaño del repositorio (35,4 GB) incluye pesos PEFT y cuatro GGUF, no un único peso de inferencia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Lazurite1/Qwen3.5-9B-Uncensored-Femboy
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ajuste intermedio sin censura: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Dataset de la persona: https://huggingface.co/datasets/RaspizdAI/femboy-10k
- Repositorio de documentación de llama.cpp (mencionado por la model card): no disponible como enlace en la búsqueda web
- Página de Ollama: no disponible como enlace en la búsqueda web
- Página de LM Studio: no disponible como enlace en la búsqueda web
