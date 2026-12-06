# chitesh12545/jarvis-intent-t5-small

## Resumen

Jarvis Intent Router v1.0.2 es un modelo de clasificación de intenciones y enrutamiento de comandos desarrollado por el usuario chitesh12545. Se trata de un ajuste fino de google-t5/t5-small, un encoder-decoder transformer de 60,5 millones de parámetros, especializado en convertir comandos de voz en lenguaje natural a listas JSON compactas de intenciones ejecutables por una aplicación de asistente personal llamada Jarvis. El modelo no ejecuta comandos ni responde preguntas: su única función es producir un plan estructurado que la aplicación valida contra un esquema y ejecuta tras aplicar sus propias comprobaciones de seguridad.

La relevancia de este modelo reside en su enfoque de despliegue local y eficiente: se distribuye como un par ONNX con cuantización dinámica int8 (encoder y decoder fusionado), con un tamaño de artefacto de aproximadamente 205 MB, lo que permite inferencia en CPU sin GPU dedicada. Con una longitud máxima de 128 tokens de entrada y 448 de salida, y latencias registradas de 109,2 ms en mediana y 218,2 ms en p95 sobre CPU Apple Silicon, está diseñado para routing de baja latencia en aplicaciones de escritorio.

El modelo se publica bajo licencia Apache 2.0, soporta únicamente inglés y forma parte de un pipeline de entrenamiento por etapas que el autor denomina RL pero que, según la propia model card, consiste en ajuste fino supervisado continuado sin PPO ni RLHF. La release v1.0.2 corresponde a la séptima etapa de esa lineage y reporta una mejora de exactitud de parseo del 72,5 % al 96,9 % en el conjunto establecido de 229 casos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (t5-small) |
| Parámetros totales | 60.493.312 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens de entrada / 448 tokens de salida |
| Tipos de cuantización | int8 dinámica (ONNX Runtime); checkpoint de precisión completa incluido en el árbol |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint entrenable) y ONNX (artefacto de despliegue int8) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura t5-small, un transformer encoder-decoder con 60,5 millones de parámetros y vocabulario propio de T5. El ajuste fino se realizó sobre un checkpoint previo de intenciones de Jarvis, manteniendo arquitectura y vocabulario sin crecimiento entre rondas. Para el despliegue se aplicó cuantización dinámica int8 al encoder y al decoder fusionado, orientada a ONNX Runtime. La entrada se prefija con `parse: ` y la salida es JSON canónico conforme al esquema de intenciones versión 5.

El entrenamiento de la release v1.0.2 (Run 6) utilizó 4.944 ejemplos de entrenamiento y 272 de desarrollo, distribuidos en 6 shards, con 3 épocas, batch de 4 con acumulación de gradiente de 4, learning rate de 3e-05 y semilla 13. Los datos son pares comando-intención escritos a mano y deduplicados, con objetivos canonicalizados en orden de esquema y etiquetas conflictivas excluidas. Según la model card, no se usaron pares cosechados, PPO ni RLHF en esta ronda: se trata de ajuste fino supervisado continuado con pérdida de intención ponderada por tokens sobre shards sintéticos nuevos seleccionados. El autor declara cero rondas de RL independientes completadas.

## Capacidades

- Conversión de comandos en inglés a JSON estructurado de intenciones según un esquema fijo (versión 5).
- Routing de comandos compuestos: el ejemplo de la model card combina abrir una URL en un navegador concreto y reproducir una playlist en Spotify en una sola salida.
- Generación de planes multi-intención en una única pasada, con argumentos normalizados (URLs, nombres de navegador, nombres de playlist).
- Parseo válido contra esquema en el 100 % de los conjuntos evaluados reportados.
- Manejo de comandos de reproducción aleatoria, control de volumen y comandos de pestañas/proyectos, con resultados perfectos en los splits shuffle, volume y tab/project según la model card.
- No soporta tool calling, function calling genérico, agentes autónomos, visión, audio ni modo de razonamiento extendido; su alcance es exclusivamente la clasificación de intenciones.
- No responde preguntas ni mantiene conversación multi-turno: la aplicación gestiona el estado y la validación.

## Casos de uso

- Asistente de voz local en escritorio: el modelo recibe la transcripción de un comando y devuelve el plan JSON que la app ejecuta tras validar contra `intent_schema.json`; su tamaño de 205 MB y su latencia de ~109 ms en CPU lo hacen adecuado para ejecución en el propio equipo sin depender de la nube.
- Routing de comandos en aplicaciones de productividad: comandos de pestañas y proyectos se resuelven con exactitud del 100 % en el split workspace reportado, lo que permite mapear frases como abrir o cambiar de proyecto a acciones concretas de la app.
- Control de reproducción multimedia: el split volume alcanza 28/28 y shuffle 12/12, de modo que el modelo puede encargarse de comandos de volumen y reproducción aleatoria dentro de un reproductor integrado.
- Automatización de escritorio con validación estricta: al producir JSON canónico y parseable al 100 %, el modelo encaja en pipelines donde un normalizador y un SafetyGuard filtran el plan antes de ejecutar cualquier acción, reduciendo el riesgo de comandos malformados.
- Búsqueda nativa dentro de la aplicación: el split native_search reporta 15/16 aciertos, suficiente para enrutar consultas de búsqueda interna hacia el módulo correspondiente.
- Prototipado de interfaces de voz en inglés: al ser un modelo pequeño con licencia Apache 2.0 y exportación ONNX, sirve como base para experimentar con clasificación de intenciones en entornos con recursos limitados o sin GPU.
- Filtrado previo en asistentes híbridos: puede actuar como router rápido que decide qué subsistema debe atender un comando antes de invocar modelos mayores, aprovechando su baja latencia p50 de 60-109 ms según el split.

## Benchmarks y rendimiento

Resultados reportados en la model card para la release v1.0.2 (mediciones históricas del run, no un benchmark fresco del artefacto staged; latencias sobre CPU Apple Silicon nativa):

| Split | Ejemplos | Exact match | Parse valid | p50 | p95 |
|---|---:|---:|---:|---:|---:|
| native_search | 16 | 93,75 % | 100,00 % | 60,7 ms | 68,1 ms |
| valid | 45 | 95,56 % | 100,00 % | 83,0 ms | 158,2 ms |
| test | 45 | 95,56 % | 100,00 % | 109,2 ms | 218,2 ms |
| novel | 45 | 97,78 % | 100,00 % | 81,3 ms | 222,0 ms |
| shuffle | 12 | 100,00 % | 100,00 % | 60,6 ms | 61,0 ms |
| volume | 28 | 100,00 % | 100,00 % | 70,8 ms | 129,4 ms |
| workspace | 38 | 97,37 % | 100,00 % | 63,7 ms | 118,9 ms |

Comparación con la versión anterior v1.0.1 reportada por el autor: el conjunto establecido de 229 casos pasa de 166/229 (72,5 %) a 222/229 (96,9 %), y los 550 casos de comparación nuevos pasan de 298/550 (54,2 %) a 475/550 (86,4 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el artefacto int8 ONNX, que está pensado para CPU; el checkpoint de precisión completa de 60,5 M de parámetros ocupa aproximadamente 242 MB en fp32.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en cualquier GPU consumer moderna (RTX 3060 o superior) sin problema de memoria, aunque su diseño apunta a inferencia en CPU.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU sin GPU dedicada, que es el escenario documentado (Apple Silicon).
- Opciones de despliegue: ONNX Runtime (formato principal), y conversión a otros runtimes a partir del checkpoint safetensors (por ejemplo, llama.cpp no aplica por ser encoder-decoder, pero sí frameworks de inferencia ONNX o PyTorch).
- Latencia y throughput: p50 de 60,6-109,2 ms y p95 de 61,0-222,0 ms según split, medidos sobre CPU Apple Silicon nativa; no se garantizan para otros dispositivos. El throughput no se reporta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jarvis-intent-t5-small (este) | 60,5 M | 128 entrada / 448 salida | Clasificación de intenciones a JSON | Apache 2.0 | Hugging Face, ONNX |
| google-t5/t5-small (base) | 60,5 M | 512 tokens | Texto a texto general | Apache 2.0 | Hugging Face |
| Alternativas de clasificación de intenciones de tamaño similar | no disponible | no disponible | Clasificación de intenciones | no disponible | no disponible |

No se dispone en la información proporcionada de benchmarks comparativos con otros modelos de clasificación de intenciones, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha evaluado su comportamiento en otros idiomas.
- El alcance es exclusivamente la conversión de comandos a JSON de intenciones: no ejecuta comandos, no llama APIs y no responde preguntas, por lo que no debe usarse como asistente conversacional.
- Las métricas son puntuaciones offline de intención y argumentos, no tasas de éxito en la aplicación real; el autor lo advierte explícitamente.
- La generalización sigue siendo limitada: en los 550 casos de comparación nuevos la exactitud es del 86,4 %, y el autor acepta limitaciones de generalización restantes.
- Las mediciones de latencia proceden de CPU Apple Silicon y no son garantía para otros dispositivos.
- La sanitización de filas del dataset público puede alterar los datos, por lo que las puntuaciones no corresponden al corpus público modificado.
- Aunque el autor enmarca el entrenamiento en un pipeline de RL, la propia model card aclara que se trata de ajuste fino supervisado continuado sin PPO ni RLHF; no debe interpretarse como un modelo entrenado con refuerzo.
- Riesgo de alucinación en la estructura de salida: aunque el parseo válido es del 100 % en los conjuntos evaluados, el modelo puede generar intenciones o argumentos incorrectos para comandos fuera de distribución, por lo que la validación contra esquema y el SafetyGuard de la aplicación son imprescindibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende de la aplicación Jarvis para cualquier ejecución real de acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chitesh12545/jarvis-intent-t5-small
- Dataset: https://huggingface.co/datasets/chitesh12545/jarvis-intent-dataset/tree/v1.0.2
- Comparación completa de benchmarks: BENCHMARKS.md (referenciado en la model card)
- Resultados en formato legible por máquina: benchmarks.json (referenciado en la model card)
- Modelo base: https://huggingface.co/google-t5/t5-small
