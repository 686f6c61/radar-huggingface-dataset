# dan-el-7/qwen3-1.7b-qnn

## Resumen

Qwen3-1.7B-QNN es una compilación del modelo Qwen3-1.7B de Alibaba Qwen a binarios de contexto QNN para ejecutarse en la NPU Hexagon de los procesadores Snapdragon mediante el execution provider QNN de ONNX Runtime. Lo publica el desarrollador independiente dan-el-7 y su propósito es concreto: servir como motor de traducción offline dentro de la aplicación Android Anywhere Transcript, traduciendo al inglés transcripciones generadas por cualquier modelo de voz.

Los pesos son los de Qwen3-1.7B sin modificar, salvo la conversión a fp16 y la exportación a formas estáticas. No se trata de un fine-tune ni de una destilación: es un artefacto de despliegue empaquetado por familia de chip Hexagon (v69, v73, v75, v79 y v81), ya que los binarios de contexto están ligados a una generación concreta de NPU. El repositorio ocupa 4,1 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en que demuestra la viabilidad de ejecutar un transformer de 1.700 millones de parámetros íntegramente en la NPU de un teléfono, sin cuantización de 8 bits, manteniendo equivalencia token a token con la implementación de referencia en `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a grafos ONNX estáticos para QNN |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de KV cache estática (prefill de 128 tokens, decode de 1 token) |
| Tipos de cuantizacion | fp16 exclusivamente; no se ofrecen pesos de 8 bits |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el caso de uso es traducción al inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos prefill/decode) + binarios QNN `.bin` + embeddings `embed_tokens.f16` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only de 28 capas con embeddings de 151.936 × 2.048 en fp16. Sobre esa base, el autor realiza una exportación a formas estáticas: las 28 capas se dividen en 4 partes de 7 para que cada binario de contexto quepa en los límites de memoria por sesión de la NPU. Cada parte incluye dos grafos (`prefill` y `decode`) que comparten un único conjunto de pesos. Las partes 0 a 2 devuelven el estado oculto para la siguiente parte; la parte 3 aplica la normalización final y la LM head en el paso de decode y devuelve el token por decodificación greedy.

No hay entrenamiento adicional ni ajuste fino: los pesos son los originales de Qwen3-1.7B. El paquete incluye las tablas BPE a nivel de byte (`tokens.bin`, `merges.bin`) y un `qwen3mt.json` con formas, el reparto de capas, la plantilla de chat que envuelve el texto fuente (con el modo de razonamiento desactivado) y los identificadores de fin de turno. La decodificación greedy a través de estos grafos estáticos produce los mismos tokens que el modelo de referencia en `transformers`, según declara el autor.

## Capacidades

- Traducción de texto al inglés: caso de uso principal, integrado en la app Anywhere Transcript para traducir transcripciones de voz.
- Generación de texto general y razonamiento: heredadas del modelo base Qwen3-1.7B, aunque limitadas por la ventana estática de 512 tokens.
- Modo de razonamiento desactivado: la plantilla de chat configurada en `qwen3mt.json` envía el prompt con las etiquetas think desactivadas, priorizando latencia sobre profundidad de razonamiento.
- Ejecución íntegra en NPU: inferencia on-device sin conexión a red ni GPU dedicada.
- Multilingüismo: potencialmente heredado de Qwen3, pero no declarado ni verificado en esta compilación.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta compilación.

## Casos de uso

- Traducción offline de transcripciones en Android: la app Anywhere Transcript usa estos binarios para traducir al inglés la salida de cualquier modelo de reconocimiento de voz, sin enviar datos a la nube; encaja porque el modelo corre en la NPU y respeta la ventana de 512 tokens por segmento.
- Subtitulado y actas de reuniones en el dispositivo: segmentos de hasta 128 tokens de entrada se procesan en prefill y se generan token a token en decode, permitiendo traducir fragmentos de conversación conforme se transcriben.
- Asistentes de voz privados: al no requerir red, es adecuado para aplicaciones donde la confidencialidad del audio transcrito es crítica (sanidad, legal, entornos corporativos).
- Traducción de notas y mensajes cortos en apps móviles: la ventana de 512 tokens cubre mensajes, correos breves y descripciones, con latencia baja al ejecutarse en Hexagon.
- Prototipado de pipelines on-device con ONNX Runtime: sirve como referencia para desarrolladores que quieran portar otros modelos Qwen a QNN usando el mismo esquema de reparto en partes y KV cache estática.
- Evaluación de NPUs Snapdragon en investigación: útil para medir throughput y consumo energético de un transformer de 1.7B en Hexagon frente a GPU móvil o CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara equivalencia de tokens con el modelo de referencia en `transformers` bajo decodificación greedy, sin métricas de latencia, throughput ni calidad de traducción.

## Requisitos de hardware

- NPU Hexagon obligatoria: el paquete debe coincidir con la generación de chip (v69 para Snapdragon 8 Gen 1 / 8+ Gen 1; v73 para 8 Gen 2 / 8s Gen 3; v75 para 8 Gen 3; v79 para 8 Elite; v81 para 8 Elite Gen 5).
- No ejecutable en GPU de escritorio ni en consumer GPU convencionales: los binarios QNN están ligados a la NPU Hexagon y no son portables a CUDA, ROCm ni Metal.
- Memoria: el repositorio completo ocupa 4,1 GB; cada zip por familia de chip contiene los grafos y pesos fp16, con un límite de memoria por sesión de NPU que obligó a dividir el modelo en 4 partes.
- Despliegue: ONNX Runtime con el execution provider QNN en Android; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-QNN (este) | 1,7 B | 512 tokens (KV estática) | ONNX + QNN, NPU Hexagon | Apache-2.0 | Hugging Face, repo de 4,1 GB |
| Qwen/Qwen3-1.7B (base) | 1,7 B | contexto nativo de Qwen3 (no declarado aquí) | safetensors, GPU/CPU | Apache-2.0 | Hugging Face |
| Ejecución GGUF del mismo base | 1,7 B | según implementación | GGUF, CPU/GPU consumer | Apache-2.0 | conversiones de la comunidad |

La comparación directa con alternativas on-device (por ejemplo, modelos pequeños compilados para NNAPI o Core ML) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida: la KV cache estática de 512 slots limita la entrada a fragmentos cortos; no apto para documentos largos sin troceado previo.
- Dependencia estricta del chip: un zip para v75 no funciona en v79 ni viceversa; el desarrollador debe distribuir el paquete correcto por generación de Hexagon.
- Sin cuantización de 8 bits: el autor descarta W8A16 porque la pérdida de precisión no compensa; el modelo requiere fp16 y, por tanto, más memoria y ancho de banda.
- Riesgo de alucinación inherente al modelo base Qwen3-1.7B, no evaluado en esta compilación.
- Idiomas no declarados: no hay garantía documentada sobre pares de idiomas distintos del inglés como destino.
- Proyecto personal sin afiliación con Qwen ni Qualcomm; sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Licencia Apache-2.0 permite uso comercial, pero el despliegue queda condicionado a la licencia y términos de QNN y ONNX Runtime de Qualcomm y Microsoft.
- No hay métricas publicadas de calidad de traducción ni de consumo energético en dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dan-el-7/qwen3-1.7b-qnn
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Aplicación Anywhere Transcript: https://github.com/dan-el-7/anywhere-transcript
