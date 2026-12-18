# aidevgen/Mango-Qwen4-35B-A3B-GGUF

## Resumen

Mango-Qwen4-35B-A3B-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario aidevgen. El modelo original es un transformer de mezcla de expertos (MoE) de 35B parámetros totales con aproximadamente 3B parámetros activos por token, pensado para inferencia en CPU y GPU con un equilibrio entre calidad y velocidad. La versión Mango aplica una cuantización mixta selectiva: re-cuantiza solo los tensores "densos" que se leen en cada token (proyecciones de entrada de DeltaNet, proyección de salida SSM, mezcladores de hiperconexión, atención, experto compartido y cabeza de salida, 413 tensores) a Q4_K, dejando el grupo de hiperconexión en Q5_K, mientras que los expertos enrutados permanecen intactos respecto a la cuantización Q4_K_M original de Unsloth.

El interés de esta ficha radica en que Mango es la variante por defecto recomendada por aidevgen para inferencia en CPU, con una velocidad medida de 19,51–20,34 tokens por segundo en un Ryzen 9 5900X usando ik_llama.cpp con decodificación especulativa MTP, y sin pérdida medible de precisión en la prueba de 300 preguntas (96,0% frente al 96,0% del archivo original). El repositorio ocupa 34,1 GB repartidos en dos shards y requiere llama.cpp b12969 o superior, ik_llama.cpp o el motor propio de aidevgen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas en 10 bloques de 3 capas Gated DeltaNet + 1 capa Qwen Sparse Attention, 256 expertos con enrutamiento top-8 + 1 experto compartido, 4 flujos de hiperconexión |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); el modelo base se describe como 35B |
| Parámetros activos | ~3B (según la model card) |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantización | Cuantización mixta: Q4_K para los grupos densos (dn_in, ssm_out, attn, shexp, head) y Q5_K para hiperconexión (hc); expertos enrutados sin modificar respecto al Q4_K_M original |
| Idiomas soportados | Inglés (en) |
| Licencia | aidevgen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF, 2 shards (22,58 GB + 11,52 GB), arquitectura `qwen4exp` |
| Librería | gguf |
| Pipeline | text-generation |
| Repositorio | 34,1 GB |
| Descargas / likes | 1.693 descargas, 1 like |
| Fecha de creación / actualización | 2026-12-15 / 2026-12-18 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet (una forma de atención lineal/SSM) con capas de Qwen Sparse Attention, organizadas en 10 bloques de 3+1 capas. Sobre esa columna vertebral se sitúa una mezcla de expertos con 256 expertos, enrutamiento top-8 y un experto compartido, más 4 flujos de hiperconexión que conectan las representaciones entre capas. El modelo activa aproximadamente 3B parámetros por token, lo que reduce el coste computacional frente a un modelo denso de 35B.

La versión Mango no modifica los pesos del modelo base más allá de la cuantización. El autor indica que la receta se construyó fusionando una receta Q4_K con una Q5_K para que solo el grupo `hc` mantenga la precisión superior, y que los expertos enrutados conservan la cuantización del Q4_K_M original de Unsloth. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. Como innovación técnica destacable, el modelo incluye una cabeza de borrador MTP (multi-token prediction) que permite decodificación especulativa de un token por adelantado.

## Capacidades

- Generación de texto conversacional en inglés, con etiquetas de chat gestionadas mediante `--jinja`.
- Razonamiento y respuesta a preguntas de cultura general y conocimiento (la prueba de 300 preguntas del autor mide precisión en este tipo de tareas).
- Generación de código, según se desprende de las pruebas de velocidad en "chat/code prompts" mencionadas por el autor.
- Decodificación especulativa mediante cabeza MTP integrada, compatible con llama.cpp e ik_llama.cpp.
- Inferencia en CPU sin GPU (`-dev none -ngl 0`), con pila de optimizaciones `AIDEV_*` del motor aidevgen.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local en CPU sin GPU: el modelo está diseñado para ejecutarse en equipos con 40 GB o más de RAM de sistema y sin GPU adecuada, alcanzando ~20 tok/s en un Ryzen 9 5900X con ik_llama.cpp y MTP. Es adecuado para estaciones de trabajo o servidores sin acelerador gráfico.
- Asistente conversacional en inglés de uso personal o interno: con 96,0% de precisión en la prueba de 300 preguntas y comportamiento de seguridad estándar (no censurado), sirve para chat multi-turno en entornos donde no se requiere GPU.
- Generación de código en local: el autor menciona pruebas de velocidad sobre prompts de chat y código, y el modelo puede servirse mediante `llama-server` con API compatible con OpenAI (`--jinja`, puerto 8080) para integrarse en editores o scripts.
- Despliegue en entornos con restricciones de hardware: al ocupar 34 GB en disco y ~32,76 GB de RAM residente, encaja en servidores con 64 GB de RAM y sin GPU, donde un modelo denso de 35B en FP16 no cabría.
- Evaluación de cuantizaciones: el repositorio documenta métricas de fidelidad (KLD 0,0990, same-top-token 87,45%, ratio de perplejidad 1,0139) que lo convierten en un caso de estudio para comparar recetas de cuantización mixta en modelos MoE.
- Servicio de texto en inglés con API local: mediante `llama-server` se expone un endpoint HTTP en `127.0.0.1:8080` con CORS configurable, útil para prototipos y aplicaciones internas que no pueden enviar datos a la nube.
- Comparación de variantes (Mango frente a Durian sin censura o Cherry para GPU): el autor recomienda Mango cuando se necesita el comportamiento estándar del modelo en CPU, lo que facilita elegir la variante según requisitos de contenido y hardware.

## Benchmarks y rendimiento

| Métrica | Mango | Archivo original | Notas |
|---|---|---|---|
| KLD medio (held-out) | 0,0990 | 0 (referencia) | Gate estricto del autor: KL ≤ 0,024; presupuesto laxo ~0,10 |
| Same-top-token | 87,45% | 100% (referencia) | Gate estricto: ≥ 93% |
| Ratio de perplejidad | 1,0139 | 1,0 (referencia) | — |
| Precisión en 300 preguntas | 96,0% | 96,0% | Diferencia +0,00 puntos, IC 95% [-1,33, +1,33], McNemar p = 1,00 |
| Velocidad de decodificación en CPU | 19,51–20,34 tok/s | — | Ryzen 9 5900X, ik_llama.cpp + MTP, 1 token adelantado |
| Velocidad en comparación con Durian | 19,86 tok/s | — | Tasa de aceptación del borrador 0,797, RAM residente 32,76 GB |

Evolución de velocidad documentada por el autor en el mismo CPU: 10,66 tok/s (plain) → 13,66 (+MTP) → 15,25 (ik_llama.cpp +MTP) → 18,55 (Lemon) → 19,51–20,34 tok/s (Mango).

## Requisitos de hardware

- VRAM estimada: no aplica para el modo CPU recomendado; el autor indica que el motor aidevgen selecciona este modelo automáticamente cuando no encuentra GPU adecuada y hay 40 GB o más de RAM de sistema.
- RAM residente medida: 32,76 GB durante la comparación con Durian.
- GPU recomendadas: no disponibles para esta variante; el autor remite a la variante Cherry para GPU.
- Cabe en GPU de consumo: no disponible (el ejemplo de ejecución usa `-dev none -ngl 0`, es decir, sin offload a GPU).
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp, motor aidevgen (Windows/Linux, con descarga automática del modelo) y `llama-server` con los flags `AIDEV_*` y decodificación especulativa MTP (`--spec-type draft-mtp`, `--spec-draft-vocab draft_vocab_65536.txt`).
- Latencia y throughput: 19,51–20,34 tok/s en CPU Ryzen 9 5900X con ik_llama.cpp + MTP; tasa de aceptación del borrador 0,797.
- Disco: 34,1 GB para los dos shards (22,58 GB + 11,52 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mango-Qwen4-35B-A3B-GGUF | 56,38B totales / ~3B activos | No disponible | 96,0% en 300 preguntas; ~20 tok/s CPU | aidevgen-community-license-1.0 | Hugging Face, 1.693 descargas |
| Lemon-Qwen4-35B-A3B-GGUF | Mismo base | No disponible | 18,55 tok/s CPU; sustituido por Mango | aidevgen (no especificada) | Hugging Face |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | Mismo base | No disponible | 19,86 tok/s en comparación directa | aidevgen (no especificada) | Hugging Face |
| Qwen4-35B-A3B (base, Q4_K_M de Unsloth) | 56,38B totales / ~3B activos | No disponible | Referencia de calidad (100% same-top) | No disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos del Hub; no se documenta multilingüismo.
- La cuantización introduce pérdida: KLD 0,0990 y same-top-token 87,45%, por encima del gate estricto del propio autor (KL ≤ 0,024, same-top ≥ 93%), aunque dentro de su presupuesto laxo de ~0,10.
- La licencia aidevgen-community-license-1.0 está etiquetada como "other"; no se detallan en la información disponible las restricciones para uso comercial, por lo que debe revisarse el archivo LICENSE antes de producción.
- El modelo es una cuantización de terceros sobre Qwen4-35B-A3B; no se dispone de información sobre sesgos, datos de entrenamiento ni riesgos de alucinación del modelo base.
- Requiere llama.cpp b12969 o superior o ik_llama.cpp; versiones anteriores pueden no cargar la arquitectura `qwen4exp`.
- El ejemplo de ejecución fija `-c 8192`; la longitud de contexto real del modelo base no está documentada en la información disponible.
- El autor advierte de que el proyecto aidevgen está "activamente publicando" su motor y su lineup, por lo que las instrucciones y artefactos pueden cambiar.
- La decodificación especulativa MTP depende de un archivo auxiliar (`draft_vocab_65536.txt`) y de flags específicos del motor; sin ellos la velocidad cae (10,66 tok/s en modo plano).
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin censura (Durian): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante anterior (Lemon): https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Motor aidevgen (GitHub): https://github.com/aiddevgen-dev/aidevgen-engine
- Última release del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Guía de uso: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md
- Sitio del autor: https://aidevgen.org
