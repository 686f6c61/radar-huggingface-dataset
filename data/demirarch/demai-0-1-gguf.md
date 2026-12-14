# Demirarch/DemAI-0.1-GGUF

## Resumen

DemAI 0.1 es un ajuste fino (fine-tuning) bilingüe turco-inglés del modelo Qwen2.5-7B-Instruct, desarrollado por Demirarch y publicado en formato GGUF. El modelo se presenta como un asistente conversacional independiente y de código abierto, orientado a cubrir la demanda de modelos de calidad en turco, un idioma con menos recursos que el inglés en el ecosistema de IA open source. La arquitectura subyacente es la de Qwen2.5-7B-Instruct (transformer denso de aproximadamente 7.600 millones de parámetros, con ventana de contexto nativa de 32.768 tokens en el modelo base), sobre la que se aplicó un ajuste con QLoRA de 4 bits.

El ajuste se realizó con rsLoRA (r=32, alpha=64) sobre las siete capas lineales, con una longitud de contexto de entrenamiento de 4.096 tokens y entrenamiento restringido a las respuestas (`train_on_responses_only`). El conjunto de datos combina unos 12.000 ejemplos limpios, aproximadamente al 50% en turco y 50% en inglés, más un dataset propio de identidad y estilo de DemAI 0.1. El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia radica en ser un ejemplo de ajuste ligero y reproducible (LoRA/QLoRA con Unsloth) sobre un modelo base consolidado, empaquetado directamente en GGUF para inferencia local con llama.cpp u Ollama, y con soporte declarado para turco e inglés en un mismo checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible de forma verificada; el modelo base Qwen2.5-7B-Instruct tiene ~7,6B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento); contexto nativo del base: 32.768 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas en la información disponible) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer denso con atención por ventanas deslizantes y RoPE, entrenado originalmente por Alibaba Qwen. Sobre esta base, Demirarch aplicó un ajuste fino supervisado mediante QLoRA de 4 bits con rsLoRA (rank 32, alpha 64) en las siete capas lineales del transformer, usando el framework Unsloth. La longitud de contexto durante el entrenamiento se fijó en 4.096 tokens y se empleó `train_on_responses_only`, técnica que enmascara las pérdidas en los turnos del usuario para que el modelo aprenda únicamente a generar respuestas del asistente.

El dataset de ajuste consta de aproximadamente 12.000 ejemplos limpios, repartidos al 50% entre turco e inglés, complementados con un conjunto propio de identidad y estilo de DemAI 0.1. No se documenta en la información disponible si hubo etapas adicionales de RLHF, DPO u otras técnicas de alineación posteriores al ajuste supervisado, ni el número total de tokens de entrenamiento. Tampoco se detallan innovaciones técnicas específicas más allá del uso de rsLoRA y `train_on_responses_only`.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés.
- Ajuste de identidad y estilo propio de DemAI 0.1 (dataset específico de identidad).
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen2.5-7B-Instruct.
- Capacidad de código y matemáticas heredada del base (no verificada específicamente tras el ajuste).
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible (el modelo base Qwen2.5-Instruct sí lo soporta, pero no se confirma tras el ajuste).
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades multilingües limitadas a los idiomas declarados: turco e inglés.
- Capacidades de visión o audio: no disponibles (modelo solo texto).

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo puede gestionar diálogos multi-turno en turco e inglés gracias a su ajuste bilingüe y a una ventana de 4.096 tokens de entrenamiento, adecuada para conversaciones de soporte de longitud media.
- Generación de contenido y copywriting bilingüe: útil para equipos que necesitan redactar en turco e inglés con un mismo modelo, aprovechando el dataset equilibrado 50/50 del ajuste.
- Chatbot de identidad de marca: el dataset específico de identidad y estilo de DemAI 0.1 permite desplegar un asistente con personalidad y tono consistentes, útil como base para productos propios.
- Inferencia local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada o con GPU de consumo, facilitando prototipado rápido.
- Traducción y adaptación de contenidos turco-inglés: el ajuste bilingüe lo hace adecuado para tareas de traducción asistida y localización de textos entre ambos idiomas.
- Educación y tutoría en turco: como asistente conversacional para explicar conceptos y responder preguntas en turco, un idioma con menor cobertura en modelos open source.
- Base para nuevos ajustes: al ser un checkpoint LoRA fusionado sobre Qwen2.5-7B-Instruct con licencia Apache 2.0, sirve como punto de partida para ajustes adicionales en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa del modelo base de ~7,6B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 4-6 GB de VRAM, y las de 8 bits del orden de 8-10 GB, pero estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño del base, cabría esperar buen funcionamiento en RTX 3090/4090 (24 GB) y GPUs de datacenter como A100 o H100, aunque no hay datos confirmados.
- Cabe en GPU de consumo: probablemente sí en GPUs con 8 GB o más en cuantización de 4 bits, pero no confirmado en la información disponible.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF); compatible con endpoints (tag `endpoints_compatible`). vLLM y TGI no están confirmados para este repo GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| DemAI 0.1 (Demirarch) | ~7,6B (base) | 4.096 (entrenamiento) | tr, en | Apache 2.0 | GGUF | Ajuste QLoRA bilingüe sobre Qwen2.5-7B-Instruct |
| Qwen2.5-7B-Instruct | ~7,6B | 32.768 | multilingüe | Apache 2.0 | safetensors, GGUF | Modelo base original, sin ajuste específico de turco |
| Modelos turcos open source de ~7B | no disponible | no disponible | tr | variable | variable | No se dispone de datos comparativos verificados en la información |

No se dispone de benchmarks comparativos publicados para DemAI 0.1 frente a alternativas, por lo que la comparación se limita a características estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el base Qwen2.5, puede arrastrar sesgos del corpus original.
- Riesgo de alucinación: no evaluado; como todo modelo de ~7B ajustado con SFT, puede generar contenido plausible pero incorrecto, especialmente fuera de los dominios cubiertos por el dataset de ajuste.
- Limitaciones de contexto: el entrenamiento se realizó con 4.096 tokens, por lo que el rendimiento puede degradarse más allá de esa longitud aunque el base soporte hasta 32.768.
- Limitaciones de idioma: solo turco e inglés declarados; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; sin restricciones adicionales conocidas.
- Caveats para producción: el modelo tiene 0 descargas y 1 like en el momento de la ficha, lo que indica escasa validación comunitaria; no hay benchmarks ni evaluación independiente publicada. El pipeline no está declarado. Se recomienda evaluar exhaustivamente antes de uso en producción.
- El tamaño del repo (4,7 GB) sugiere una o varias cuantizaciones GGUF, pero no se detallan las variantes incluidas.

## Enlaces

- Hugging Face: https://huggingface.co/Demirarch/DemAI-0.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
