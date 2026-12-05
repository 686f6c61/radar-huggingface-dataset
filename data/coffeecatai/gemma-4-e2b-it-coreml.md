# coffeecatai/gemma-4-e2b-it-coreml

## Resumen

Gemma 4 E2B instruct es un modelo de generación de texto de Google, distribuido originalmente como `google/gemma-4-E2B-it`. Esta ficha concreta corresponde a la conversión a Core ML realizada por el usuario coffeecatai (`coffeecatai/gemma-4-e2b-it-coreml`), que empaqueta los pesos en cuatro modelos `.mlmodelc` (`chunk1` a `chunk4`) para su ejecución sobre el Neural Engine de Apple en iOS 18 y macOS 15 o superior.

El objetivo del repositorio no es reentrenar el modelo, sino ofrecer una ruta de despliegue local en dispositivos Apple: pesos en int8 con cómputo en fp16, tablas de embeddings int8 con escalas fp16, tablas RoPE y tokenizador incluidos. La conversión mantiene una ventana de contexto de 4096 tokens con ventana deslizante de 512.

La relevancia del artefacto es práctica: permite ejecutar un modelo Gemma 4 de 2 mil millones de parámetros (variante E2B) en hardware Apple sin GPU dedicada, con decodificación especulativa implementada a través de las funciones `verify_qK` y `verify_qS`. El autor reporta una concordancia de siguiente token del 98,3 % frente a una cuantización Q4_0 del mismo modelo sobre 11 prompts en inglés y alemán.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B), convertido a Core ML |
| Parámetros totales | 2 mil millones (variante E2B; no se detalla el desglose exacto) |
| Parámetros activos | no disponible |
| Longitud de contexto | 4096 tokens, ventana deslizante de 512 |
| Tipos de cuantización | Pesos int8, cómputo fp16, embeddings int8 por fila con escalas fp16 |
| Idiomas soportados | no disponible (evaluado en inglés y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), archivos > 1 MB comprimidos con zstd (`.zst`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, un transformer de la familia Gemma 4 en su variante E2B, ajustado para instrucciones por Google. Esta ficha no contiene información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos se consideran no disponibles en la información proporcionada.

La conversión a Core ML divide el modelo en cuatro chunks ejecutados en orden. `chunk1` y `chunk2` exponen las funciones `decode_q1` (1 token), `verify_qK` (256 tokens) y `verify_qS` (8 tokens); `chunk3` y `chunk4` exponen `decode_q1` y `verify_qS`. `chunk4` termina en el id del token argmax por posición, lo que habilita decodificación especulativa verificando 8 tokens a la vez. Las dimensiones declaradas son `hidden_states` [1, 1, 1536] y entrada por capa [1, 1, 8960], con tablas de embeddings de [262144, 1536] y [262144, 8960] en int8.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy, tanto token a token (`decode_q1`) como especulativa por bloques de 8 (`verify_qS`).
- Verificación de bloques de hasta 256 tokens mediante `verify_qK`, útil para validación o procesamiento por lotes.
- Ejecución sobre el Neural Engine de Apple (iOS 18 / macOS 15 o posterior), sin necesidad de GPU dedicada.
- Soporte multilingüe: el autor evalúa con prompts en inglés y alemán, aunque no se publica una lista oficial de idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistentes de texto en aplicaciones iOS: el modelo puede integrarse como generador local dentro de una app, aprovechando el Neural Engine y evitando llamadas a servicios en la nube, con un contexto de 4096 tokens suficiente para conversaciones de varias rondas.
- Procesamiento de texto en macOS: herramientas de escritorio pueden usar los `.mlmodelc` para resumir, reescribir o clasificar texto sin conexión, con latencia predecible y sin coste por token.
- Generación con decodificación especulativa: aplicaciones que necesitan throughput alto pueden usar `verify_qS` para verificar 8 tokens por paso, reduciendo el número de invocaciones al modelo frente a la decodificación token a token.
- Prototipado de pipelines de IA en el dispositivo: desarrolladores que evalúan modelos pequeños en hardware Apple pueden usar este repositorio como referencia de conversión Core ML con cuantización int8.
- Traducción y reescritura bilingüe inglés-alemán: el autor valida el modelo en ambos idiomas, por lo que es adecuado para tareas de transformación de texto en esos idiomas, con la cautela de que no se publica una evaluación multilingüe sistemática.
- Validación por lotes: la función `verify_qK` con 256 tokens permite procesar bloques largos en una sola llamada, útil para puntuación de textos o generación de borradores en aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad de la conversión:

| Métrica | Resultado |
|---|---|
| Concordancia de siguiente token greedy frente a Q4_0 del mismo modelo | 98,3 % (2568 / 2612 tokens) |
| Prompts evaluados | 11 (inglés y alemán, 27 a 1500 palabras) |
| Igualdad de texto entre `verify_qS` (8 tokens) y `decode_q1` | 40 de 41 prompts (el restante difiere en un empate cercano) |

## Requisitos de hardware

- Ejecución sobre Neural Engine de Apple: requiere iOS 18 o macOS 15 o superior.
- Tamaño del repositorio: 4,4 GB, con archivos > 1 MB comprimidos en zstd que deben descomprimirse antes de usar.
- No se especifican requisitos de VRAM ni de memoria unificada mínima; al ejecutarse en Neural Engine, el consumo depende del dispositivo Apple concreto.
- No se documentan GPU NVIDIA (A100, H100, RTX 4090) compatibles: el formato Core ML está orientado a hardware Apple.
- Opciones de despliegue: Core ML en apps iOS/macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coffeecatai/gemma-4-e2b-it-coreml | 2 mil millones (E2B) | 4096 (ventana 512) | Core ML | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | 2 mil millones (E2B) | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Cuantización Q4_0 del mismo modelo | 2 mil millones (E2B) | no disponible | GGUF (presumible) | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la concordancia del 98,3 % reportada frente a Q4_0.

## Limitaciones y advertencias

- El repositorio es una conversión de formato, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base `google/gemma-4-E2B-it`, que no se detallan en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- Contexto limitado a 4096 tokens con ventana deslizante de 512, lo que restringe tareas que requieran documentos largos.
- Idiomas no declarados oficialmente; la evaluación del autor se limita a inglés y alemán.
- Dependencia de hardware Apple y de iOS 18 / macOS 15 o superior; no es desplegable en GPU NVIDIA ni en entornos Linux estándar.
- Los archivos comprimidos en zstd deben descomprimirse antes de su uso; obviar este paso provoca fallos de carga.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio y las condiciones del modelo base de Google.
- No se documentan capacidades de tool calling, agentes o multimodalidad, por lo que no deben asumirse en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coffeecatai/gemma-4-e2b-it-coreml
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
