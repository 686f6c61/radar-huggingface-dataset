# legeriergeek/trime-3.00

## Resumen

trime-3.00 es un modelo de lenguaje de 99,6 millones de parametros entrenado desde cero por un agente autonomo de codificacion (Nexus Auto, ejecutandose en OpenCode) bajo la supervision de @legeriergeek. El objetivo declarado del proyecto no es competir en capacidad con modelos grandes, sino establecer el suelo de coste de un entrenamiento de preentrenamiento completo: el modelo se entreno en una unica RTX 3080 de 20 GB alquilada a 0,127 $/hora durante unas 19 horas, con un coste total de 3,00 dolares (aproximadamente 1 dolar por cada mil millones de tokens). Es, por tanto, un experimento de reproducibilidad economica y de ingenieria de bajo presupuesto.

Arquitectonicamente es un transformer decoder-only de estilo LLaMA con 16 capas, dimension 640, 10 cabezas de atencion de 64 dimensiones, vocabulario BPE de 32.768 tokens y longitud maxima de secuencia de 2048 tokens. Incorpora varias tecnicas de la estirpe modded-nanogpt (QK-RMSNorm, MLP con ReLU al cuadrado, proyecciones residuales con inicializacion a cero, soft-capping de logits con tanh a 30 y embeddings de entrada/salida atados).

El modelo se entreno con 3.200 millones de tokens (unas 32 veces el numero de parametros, aproximadamente 1,6 veces la relacion Chinchilla) sobre una mezcla de datos siguiendo la receta de SmolLM2 (FineWeb-Edu, Cosmopedia-v2, OpenWebMath y code-search-net). Es relevante ahora como referencia practica del coste minimo de un run de preentrenamiento honesto y reproducible, y como ejemplo de ingenieria de entrenamiento (checkpoints reanudables, DDP con stream de datos determinista, perdida por trozos para reducir memoria pico de 17 GB a 9,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (pre-RMSNorm, RoPE, sin bias, QK-RMSNorm, MLP ReLU al cuadrado, soft-capping tanh 30, embeddings atados) |
| Parametros totales | 99.637.888 (78,7 M sin embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (unico idioma declarado en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con codigo personalizado `custom_code`) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 16 capas y dimension 640, con 10 cabezas de atencion de 64 dimensiones cada una. Sigue el linaje LLaMA en lo esencial (RMSNorm previo a la atencion, RoPE, ausencia de bias) y anade componentes de la estirpe modded-nanogpt: QK-RMSNorm (normalizacion RMS por cabeza de queries y keys antes de RoPE, tomada de ViT-22B y Chameleon), MLP con activacion ReLU al cuadrado de 4x dimension y dos matmuls, proyecciones residuales de salida con inicializacion a cero (DeepNet) y soft-capping de logits con tanh a 30 (Gemma 2) para estabilidad en fp16. Los embeddings de entrada y salida estan atados (Press y Wolf 2017) para destinar el presupuesto de parametros a profundidad. El vocabulario es BPE de 32.768 tokens.

El entrenamiento uso 3.200 millones de tokens con un batch de 262.144 tokens por paso (128 ventanas), bf16 y `torch.compile`, sin checkpointing de gradientes, con un pico de memoria de 9,7 GB. Se empleo el esquema de dos optimizadores: Muon (momentum 0,95, Nesterov, 5 iteraciones de Newton-Schulz, lr 0,03) para las matrices ocultas y AdamW (beta 0,9/0,95, lr 1,5e-3) para embeddings y normas. El schedule fue WSD (250 pasos de warmup, fase estable larga y decaimiento lineal a 0,1x en el ultimo 10% de pasos), con 12.207 pasos de optimizador y cero divergencias. Se aplico un curriculum de longitud: el 90% de los pasos a secuencia 1024 y el 10% final a 2048 para pulir el contexto largo. La mezcla de datos sigue la receta de SmolLM2 (arXiv:2502.02737): FineWeb-Edu sample-10BT al 72%, Cosmopedia-v2 al 15%, OpenWebMath al 8% y code-search-net (Python) al 5%, con un stream de documentos determinista byte a byte verificado en dos maquinas distintas.

## Capacidades

- Generacion de texto en ingles con gramatica correcta y conocimiento factual basico (el propio autor cita que conoce la capital de Francia, aunque advierte de opiniones erroneas sobre la Luna).
- Razonamiento de nivel basico y respuesta a preguntas sencillas, limitado por su tamano de 99,6 M de parametros.
- Generacion de codigo Python a nivel introductorio, gracias al 5% de datos de code-search-net.
- Matematicas basicas, apoyadas por el 8% de OpenWebMath en el corpus.
- Capacidades multilingues: no disponibles; el modelo solo declara ingles.
- Tool calling / function calling: no disponible (no se documenta soporte).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Contexto maximo de 2048 tokens, con pulido especifico en el tramo final del entrenamiento.

## Casos de uso

- Experimentos de investigacion sobre coste de entrenamiento: sirve como linea base reproducible para medir el suelo economico de un run de preentrenamiento completo (3,2 B tokens por 3 USD en una RTX 3080), util para quienes estudian eficiencia de computo.
- Docencia y formacion en entrenamiento de LLM: el modelo y su receta completa (Muon + AdamW, WSD, curriculum de longitud, mezcla SmolLM2) permiten a estudiantes reproducir un pipeline de preentrenamiento de principio a fin con hardware de consumo.
- Prototipado rapido de pipelines de inferencia: con 99,6 M de parametros y pesos safetensors, es adecuado para probar integraciones con transformers, servidores de inferencia o flujos de evaluacion sin coste de GPU significativo.
- Generacion de texto de relleno y pruebas de carga: su pequeno tamano permite generar grandes volumenes de texto en CPU o GPU modesta para benchmarks de throughput y pruebas de sistemas.
- Fine-tuning ligero y experimentos de adaptacion: al ser un modelo pequeno con licencia Apache 2.0, se puede ajustar en una sola GPU de consumo para tareas especificas de dominio en ingles (clasificacion, resumen simple, generacion de plantillas).
- Educacion sobre limitaciones de modelos pequenos: util como ejemplo didactico de alucinacion y de los limites de conocimiento factual en modelos de menos de 100 M de parametros.
- Base para ablaciones de arquitectura: su receta modular (QK-RMSNorm, ReLU al cuadrado, embeddings atados, soft-capping) facilita experimentos controlados sustituyendo un componente cada vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 0,2 GB para los pesos (99,6 M de parametros); en fp32, unos 0,4 GB. El repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo se entreno en una RTX 3080 de 20 GB, pero la inferencia no requiere nada parecido.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (libreria declarada, con `custom_code`), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta una conversion oficial.
- Latencia y throughput estimados: no disponibles. El dato de entrenamiento es de 42,9 mil tokens/s en una RTX 3080; la inferencia sera sustancialmente mas rapida por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| trime-3.00 | 99,6 M | 2048 | 3,2 B | Apache 2.0 | Entrenado por un agente autonomo por 3 USD; receta modded-nanogpt + SmolLM2 |
| SmolLM2-135M | 135 M | 8192 (segun model card publica) | 2 T | Apache 2.0 | Referencia de la mezcla de datos; mucho mayor presupuesto de computo |
| GPT-2 small | 124 M | 1024 | ~40 GB de texto (aprox. 9 B tokens) | MIT (pesos) | Referencia historica de modelos pequenos |
| Pythia-70M | 70 M | 2048 | 300 B | Apache 2.0 | Suite de investigacion con checkpoints intermedios |

Nota: los datos de SmolLM2-135M, GPT-2 small y Pythia-70M provienen de conocimiento general de esos modelos y no de la informacion proporcionada sobre trime-3.00; se incluyen solo como contexto comparativo y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Conocimiento factual muy limitado: el autor reconoce explicitamente que el modelo tiene "opiniones erroneas" sobre la Luna; es esperable una alta tasa de alucinacion en preguntas factuales.
- Capacidad de razonamiento restringida por el tamano (99,6 M de parametros) y por el presupuesto de entrenamiento (3,2 B tokens, muy por debajo de modelos de referencia).
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Ventana de contexto de 2048 tokens, adecuada para textos cortos pero insuficiente para documentos largos o conversaciones multi-turno extensas.
- No se documenta soporte de tool calling, agentes ni modos especiales (thinking, vision, audio).
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado para produccion real dada su calidad.
- El modelo se publica con `custom_code` en transformers, lo que puede requerir confiar en codigo remoto al cargarlo (`trust_remote_code=True`); conviene auditar ese codigo antes de usarlo en entornos sensibles.
- El autor del repo no es el autor tecnico del modelo (lo entreno un agente autonomo); la responsabilidad y el mantenimiento pueden ser limitados.
- No hay benchmarks publicados, por lo que no se puede comparar su rendimiento de forma objetiva con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/legeriergeek/trime-3.00
- Paper de la receta de datos (SmolLM2): https://arxiv.org/abs/2502.02737
- OpenCode (entorno del agente): https://opencode.ai
- Fireworks AI (Nexus Auto): https://fireworks.ai
- Perfil del autor en Hugging Face: https://huggingface.co/legeriergeek
