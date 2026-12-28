# kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF

## Resumen

Qwen4-35B-A3B-SubMoE-T2-GGUF es una cuantización GGUF experimental del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario kim2548TH. La variante SubMoE-T2 aplica una técnica de "submoe-splice" que poda y reorganiza los expertos del MoE para reducir drásticamente el peso en disco (shard 1 de 15,28 GB, frente a los 20,92 GB de un Q4_K_S convencional) y mantener al mismo tiempo el contexto completo de 128K tokens.

El objetivo declarado es que un modelo de 35B parámetros totales y 3B activos funcione en tarjetas de 6 GB y 8 GB de VRAM, e incluso en portátiles con 4 GB de VRAM y 16 GB de RAM, usando `llama.cpp` estándar sin código personalizado. Según la documentación del autor, mantiene la calidad del Q4_K_S de referencia (76,6 frente a 76,5 en un examen de 29.793 preguntas; empate estadístico en un suite de Agent/IFEval/Coding/Thai con 91,87 % macro y 87,49 % micro) en un archivo un 27 % más pequeño.

Es relevante porque demuestra que es posible ejecutar modelos MoE grandes con contexto largo en hardware de consumo, y porque incluye una tabla de benchmarks medida en GPUs reales (RX 9070 XT, RTX 2080 Ti, GTX 1660 SUPER, RTX 3050 Ti), además de una herramienta interactiva para estimar qué configuración cabe en cada equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso) con cuantización GGUF y técnica "submoe-splice"; incluye tabla n-gram (MTP) para decodificación especulativa |
| Parametros totales | 56.376.690.560 según metadatos del Hub; el nombre del modelo indica 35B totales y 3B activos (cifra exacta de parámetros activos no disponible en la model card) |
| Parametros activos | ~3B (indicado en el nombre del modelo y en las etiquetas) |
| Longitud de contexto | 128K tokens (128.000) |
| Tipos de cuantizacion | GGUF SubMoE-T2 (T2 y T2-Fast-v2), imatrix; shard 1 = 15,28 GB + tabla n-gram de 21,76 GB (o 11,52 GB de Unsloth para máquinas con ≤32 GB de RAM) |
| Idiomas soportados | inglés (en), tailandés (th), multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors: no disponible — el repo solo contiene GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer Mixture-of-Experts con aproximadamente 35B parámetros totales y 3B activos por token. La versión publicada aquí no reentrena el modelo: es una cuantización post-entrenamiento del modelo base que aplica una técnica denominada "submoe-splice", descrita por el autor como una selección y empalme de subconjuntos de expertos que reduce el tamaño del archivo (27 % menos que Q4_K_S) conservando la calidad medida. La cuantización usa una matriz de importancia (imatrix) para guiar la pérdida de precisión.

La release T2-Fast-v2 añade además una tabla n-gram (shard 2) asociada a decodificación especulativa MTP ("multi-token prediction"), que el modelo usa para predecir y verificar varios tokens siguientes, aumentando el throughput de escritura (de 139 a 164 tok/s para código, y hasta 194 tok/s en tailandés en una RX 9070 XT). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés, tailandés y otros idiomas multilingües.
- Razonamiento, resolución de preguntas y conversación (pipeline_tag `text-generation`, etiqueta `conversational`).
- Generación de código (probada en el suite de Coding del autor).
- Instrucciones y formato (IFEval), así como agentes y uso de herramientas (Agent, Tool-Calling).
- Manejo de prompts muy largos: 120.000 tokens reales con ventana de 128K.
- Decodificación especulativa mediante MTP/n-gram (shard 2).
- Soporte de endpoints compatible con el Hub (`endpoints_compatible`).
- No se mencionan capacidades de visión ni de audio en la documentación disponible.

## Casos de uso

- Atención al cliente multilingüe: conversaciones multi-turno con contexto de hasta 128K tokens, útil paraesorías con historial largo; cabe en GPUs de 6-8 GB, lo que reduce el coste de despliegue.
- Análisis de documentos largos en local: leer un prompt de 120.000 tokens en unos 4 minutos en un portátil con 4 GB de VRAM y 16 GB de RAM (RTX 3050 Ti), adecuado para resumen o extracción sobre contratos, informes o logs extensos.
- Asistente de programación en hardware de consumo: generación de código a ~139 tok/s en 16 GB, o ~37-52 tok/s en GPUs de 4-6 GB, con tool calling, para integrarse en flujos de revisión de código locales.
- Agentes y automatización de tareas: el suite de Agent y Tool-Calling del autor (precisión del 87,49 % micro) indica aptitud para encadenamiento de herramientas y razonamiento multi-paso.
- Despliegue en entornos con privacidad estricta: ejecución completamente local con `llama.cpp` estándar, sin dependencias de nube, en portátiles con 4 GB de VRAM.
- Procesamiento de texto en tailandés o idiomas mixtos: con resultados medidos de 194 tok/s en tailandés en RX 9070 XT y soporte explícito de `th`.
- Evaluación e investigación sobre cuantización MoE: el repositorio y el explorador interactivo permiten comparar expertos activos por idioma y medir el impacto de la técnica submoe-splice.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no comparables directamente con benchmarks estándar como MMLU, HumanEval o GSM8K, que no se publican):

| Prueba | Resultado SubMoE-T2 | Referencia |
|---|---|---|
| Examen zero-shot de 29.793 preguntas | 76,6 | Q4_K_S: 76,5 (media de tarea) |
| Suite Agent, Tool-Calling, IFEval, Coding y Thai (1.255 preguntas) | 91,87 % macro / 87,49 % micro | Q4_K_S: 91,87 % / 87,65 % (p = 0,92) |

Rendimiento medido (tok/s de escritura y tiempo de lectura de prompts largos):

| GPU | Contexto | Lectura de 123K tokens | Escritura código / tailandés |
|---|---|---|---|
| RX 9070 XT (16 GB, 128K) | 128K | 39 s (3.119 tok/s) | 139 / 139 (hasta 164 / 194 con MTP 2) |
| RX 9070 XT limitada a 6 GB | 128K | 3 min 43 s (552 tok/s) | 52,5 / 52,8 |
| RTX 2080 Ti limitada a 6 GB | 64K | no medido | 58,7 / 59,2 |
| GTX 1660 SUPER (6 GB reales) | 64K | 6 min 31 s (154 tok/s) | 51,2 / 48,8 |
| GTX 1660 SUPER (6 GB reales) | 124K | 12 min 54 s (155 tok/s) | 45,0 / 41,4 |
| RTX 3050 Ti (portátil, 4 GB, 16 GB RAM) | 124K | 4 min 8 s (483 tok/s) | 37 / 38 |

## Requisitos de hardware

- VRAM mínima: 4 GB en portátiles con 16 GB de RAM (RTX 3050 Ti medido); 6 GB de VRAM reales con 64K-128K de contexto; 16 GB para contexto completo de 128K y máxima velocidad.
- El archivo principal (shard 1) ocupa 15,28 GB; el shard 2 de la tabla n-gram ocupa 21,76 GB, aunque para equipos con ≤32 GB de RAM el autor recomienda la tabla de Unsloth de 11,52 GB (total 26,8 GB en lugar de 37,0 GB).
- GPUs probadas por el autor: RX 9070 XT, RTX 2080 Ti, GTX 1660 SUPER y RTX 3050 Ti (portátil). El modelo Q4_K_S de referencia no cabe entero en 16 GB (30 de 40 capas).
- Opciones de despliegue: `llama.cpp` estándar (probado), con opciones como `--moe-cache-mib`, `-cmoe`, `-lm none` y `--moe-cache-cpu-share 0` para caché de expertos. No se mencionan vLLM, TGI ni Ollama en la documentación.
- Throughput y latencia: ver tabla de benchmarks (desde 37 tok/s de escritura en RTX 3050 Ti hasta 194 tok/s con MTP en RX 9070 XT).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Calidad medida | Disponibilidad |
|---|---|---|---|---|---|
| SubMoE-T2-Fast-v2 (este) | 35B totales / ~3B activos | 128K | apache-2.0 | 76,6 / 87,49 % micro | GGUF en HF |
| Q4_K_S (misma familia Qwen4-35B-A3B) | 35B / ~3B | 128K | apache-2.0 | 76,5 / 87,65 % micro | GGUF en HF, shard 20,92 GB |
| GSQ-RCO-Q3_K_XXS | 35B / ~3B | 128K | no disponible | no disponible | GGUF, shard 14,46 GB |
| Unsloth Qwen4-35B-A3B UD-IQ2_XXS (tabla n-gram) | 35B / ~3B | no disponible | no disponible | no disponible | GGUF en HF |

No se dispone de comparaciones con modelos de otras familias.

## Limitaciones y advertencias

- Es una cuantización de terceros (autor kim2548TH), no oficial de Qwen; conviene validar sus cifras de calidad de forma independiente.
- El uso de una tabla n-gram y decodificación MTP implica que la velocidad de escritura depende del texto, según admite el autor.
- Las cifras de lectura de prompts largos son de una sola ejecución en varios casos, no medias de múltiples corridas.
- No se especifican sesgos, riesgos de alucinación ni limitaciones idiomáticas en la model card; se desconocen.
- Las etiquetas de VRAM (4-6 GB) presuponen configuraciones concretas de caché de expertos y RAM del sistema (16 GB en el portátil probado); un equipo con menos RAM puede ser mucho más lento o no cargar el modelo.
- La técnica "submoe-splice" no está descrita en detalle en la model card; el impacto real sobre tareas fuera del suite evaluado no está verificado.
- Licencia apache-2.0, permisiva para uso comercial, pero el modelo base y las dependencias de cuantización deben respetar sus propias condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram alternativa (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Explorador interactivo del autor: https://kim2548th.github.io/submoe-explorer/
- Repositorio del explorador (preview): https://github.com/KIM2548TH/submoe-explorer
