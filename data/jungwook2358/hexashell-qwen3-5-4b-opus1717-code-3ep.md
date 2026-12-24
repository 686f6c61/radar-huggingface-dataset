# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-3ep

## Resumen

HexaShell Opus 1717 Code-3ep es un ajuste fino supervisado (SFT) de Qwen3.5-4B desarrollado por el usuario jungwook2358, orientado a la generacion de codigo Python para robótica. El modelo emite scripts de Python en los que cada valor escalar espacial (coordenadas de píxel, rangos de recorte y búsqueda, posiciones en el mundo, desplazamientos y rotaciones) se sustituye por un marcador `<NUM>` que otro modelo complementario ("Point C 3ep") rellena posteriormente. El pipeline declarado es `image-text-to-text`, de modo que el modelo combina entrada visual con texto.

El entrenamiento parte de Qwen3.5-4B con el codificador visual y el merger congelados, usando 1.717 pares tarea-semilla de la colección LIBERO (13.183 ejemplos por época, 1.236 actualizaciones de optimizador en tres épocas, batch global de 32). El repositorio incluye el modelo final en BF16 junto con el processor, y su relevancia radica en ser una pieza especializada dentro de un sistema de dos roles para generación de acciones robóticas verificables en simulación.

Se publica con licencia Apache 2.0 y un tamaño de repo de 9,1 GB. No se han publicado resultados de benchmarks ni información sobre idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B con codificador visual y merger congelados; clase `qwen3_5`) |
| Parametros totales | 4.539.265.536 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos BF16; no se enumeran cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) + processor |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-4B (revisión indicada en la model card: `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), con el codificador visual y el merger congelados durante el entrenamiento. La tarea de ajuste es generar código Python en el que los escalares espaciales se sustituyen por `<NUM>`, manteniendo sin cambios índices y otros valores de control; un segundo modelo (Point C 3ep) rellena esos huecos. El protocolo incluye una instrucción de rol explícita que debe acompañar a cada petición.

El corpus de entrenamiento consta de 1.717 pares de tarea y semilla exitosos de la colección LIBERO original, con 13.183 ejemplos por época y 1.236 actualizaciones de optimizador en tres épocas (batch global de 32 con último batch parcial). Se indica que el corpus incluye 66 episodios con índices de estado inicial 25 o 26, lo que debe tenerse en cuenta al interpretar comparativas. No se reporta el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de técnicas de RLHF o DPO.

## Capacidades

- Generacion de código Python estructurado para tareas de manipulación robótica, con marcadores `<NUM>` para escalares espaciales.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con codificador visual congelado heredado de Qwen3.5-4B.
- Emisión de scripts verificables antes de su ejecución en simulador.
- Colaboración con un segundo modelo de rol complementario (Point C 3ep) que resuelve los marcadores `<NUM>`.
- Conversacional y ajustado con supervisión (tag `conversational`, `supervised-fine-tuning`).
- Compatible con endpoints del Hub (`endpoints_compatible`).
- No se documentan tool calling nativo, modo de razonamiento con etiquetas think, capacidades de audio, ni multilingüismo explícito.

## Casos de uso

- Generacion de políticas de acción robótica en simulación: el modelo emite código Python válido para tareas LIBERO, con marcadores `<NUM>` que un modelo de relleno resuelve; adecuado porque el ajuste se hizo sobre 1.717 pares tarea-semilla de esa colección.
- Integración en pipelines de evaluación automática: la salida es código Python verificable, lo que facilita validar en simulador antes de ejecutar, tal como recomienda la model card.
- Prototipado de agentes robóticos en dos roles: combinar este modelo (autoria de código) con Point C 3ep (relleno de escalares) permite separar la planificación simbólica de la cuantificación espacial.
- Generación de trayectorias y transformaciones: al cubrir el marcador `<NUM>` posiciones, desplazamientos y rotaciones, resulta útil para tareas de pick-and-place con parámetros explícitos.
- Experimentación académica sobre factorización de salida: el diseño permite estudiar cómo varía el rendimiento al aislar la generación de estructura frente a los valores numéricos.
- Sistemas de visión-lenguaje-acción (VLA) de bajo coste: con 4.539 millones de parámetros en BF16, es viable en GPUs consumer para prototipos; encaja en flujos que requieran multimodalidad imagen-texto sin modelos de decenas de miles de millones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 9-10 GB para los pesos (4,54 mil millones de parámetros × 2 bytes) más el estado de activaciones y KV; tamaño del repo 9,1 GB.
- GPU recomendadas para BF16: A100 40/80 GB, H100, o GPUs consumer de gama alta (RTX 4090 con 24 GB).
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y con menor margen en GPUs de 16 GB; para 12 GB seria necesario cuantizar (no se publican cuantizaciones oficiales).
- Opciones de despliegue: transformers (biblioteca declarada), endpoints compatibles del Hub; vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Code-3ep | 4.539.265.536 | no disponible | imagen-texto | apache-2.0 | SFT sobre Qwen3.5-4B, rol de código con marcadores `<NUM>` |
| Qwen/Qwen3.5-4B (base) | parte de 4,54 mil millones (no confirmado) | no disponible | imagen-texto | no disponible | Modelo base; sin ajuste específico LIBERO |
| Point C 3ep (modelo complementario) | no disponible | no disponible | no disponible | no disponible | Rol de relleno de `<NUM>`; mencionado en la model card |

La información disponible no permite comparar resultados numéricos frente a alternativas; solo se conocen el origen (Qwen3.5-4B) y el modelo complementario del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de Qwen3.5-4B puede heredar sesgos del modelo base.
- Riesgo de alucinacion: la model card exige validar el código Python completo antes de ejecutarlo en simulador, lo que implica que pueden generarse scripts no válidos o no ejecutables.
- Limitación de dominio: entrenado sobre la colección LIBERO (1.717 pares), por lo que su rendimiento fuera de esas tareas y entornos no está garantizado.
- El corpus incluye 66 episodios con índices de estado inicial 25 o 26; cualquier comparativa debe interpretarse en el contexto de esas tareas y entornos.
- Debe usarse junto a la instrucción de rol y con la misma revisión del base model y del processor; no seguir el protocolo puede degradar la salida.
- El modelo no resuelve los valores espaciales por sí mismo: requiere el modelo complementario Point C 3ep para rellenar los `<NUM>`.
- Licencia Apache 2.0 permite uso comercial, pero no se aclaran restricciones adicionales de los datos LIBERO.
- No se documentan idiomas soportados; no se garantiza calidad multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-3ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del base model: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Modelo complementario Point C 3ep: no disponible (referenciado en la model card sin enlace)
