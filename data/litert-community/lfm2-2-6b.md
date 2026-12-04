# litert-community/LFM2-2.6B

## Resumen

LFM2-2.6B en formato LiteRT-LM es una conversión del modelo LiquidAI/LFM2-2.6B de Liquid AI al runtime LiteRT-LM de Google, publicada por la comunidad litert-community. El objetivo es ejecutar el modelo en dispositivos de borde (móviles, portátiles, equipos de escritorio sin GPU dedicada) con los formatos `.litertlm` optimizados para CPU y GPU de LiteRT-LM. El modelo original emplea una arquitectura híbrida de 30 capas (22 convolucionales y 8 de atención) con 2.569.272.320 parámetros, diseñada específicamente para tareas agénticas, extracción de datos, RAG y conversación multi-turno.

La conversión mantiene los pesos, la plantilla de chat y el tokenizador del modelo base, y se distribuye en variantes int4 e int8 con tamaños de 1,53 GB y 2,72-2,73 GB respectivamente. Una particularidad relevante es que LFM2-2.6B es el único modelo de la familia LFM2 que incorpora razonamiento híbrido dinámico mediante etiquetas think para consultas complejas o multilingües. La licencia es lfm1.0, que impone restricciones para uso comercial.

La relevancia actual radica en la posibilidad de desplegar un modelo de 2.6B en hardware de consumo y móviles con velocidades de decodificación medidas de hasta 219,9 tok/s en una GPU M4 Max y 31,1 tok/s en la GPU de un Galaxy S26. El repositorio tiene 1038 descargas y 2 likes en Hugging Face, con actualizaciones recientes centradas en la compatibilidad con LiteRT-LM 0.20.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 30 capas (22 convolucionales + 8 de atención) |
| Parametros totales | 2.569.272.320 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens según Liquid AI; 4.096 tokens en los archivos de esta conversión |
| Tipos de cuantizacion | int4 (blockwise-32 + OCTAV en lineales, int8 en lm_head y embedding) e int8 (dinámica en lineales + embedding int8, convoluciones en float) |
| Idiomas soportados | Inglés, árabe, chino, francés, alemán, japonés, coreano y español (según Liquid AI) |
| Licencia | lfm1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamano del repositorio | 14,3 GB |
| Backends soportados | CPU y GPU en LiteRT-LM 0.19.0-0.20.0 |
| Modelo base | LiquidAI/LFM2-2.6B |

## Arquitectura y entrenamiento

El modelo base LFM2-2.6B emplea una arquitectura híbrida que combina 22 capas convolucionales con 8 capas de atención sobre un total de 30 capas. Esta mezcla busca reducir el coste computacional de la atención completa manteniendo capacidad de modelado de contexto, lo que resulta adecuado para inferencia en dispositivos con recursos limitados. La conversión a LiteRT-LM no altera los pesos ni la arquitectura, sino que adapta el grafo de ejecución y las operaciones (incluyendo composites de GPU y el estado de ShortConv con canales en último eje) para aprovechar los kernels del runtime de Google.

Liquid AI posiciona LFM2 para tareas agénticas, extracción de datos, RAG, escritura creativa y conversaciones multi-turno, y recomienda ajuste fino para casos de uso concretos. El modelo incorpora razonamiento híbrido dinámico: genera una traza entre etiquetas think para consultas complejas o multilingües, lo que permite separar el razonamiento interno de la respuesta final. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card indica que los archivos int8 e int4 mantienen los mismos pesos, plantilla de chat y tokenizador que versiones anteriores, y que en GSM8K (n=100) e IFEval-lite (n=120) las variantes cuantizadas quedan a menos de dos ítems del modelo bf16.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 4.096 tokens en los archivos de esta conversión (32.768 en el modelo original).
- Razonamiento híbrido dinámico: traza interna entre etiquetas think para consultas complejas o multilingües, con respuesta final separada.
- Extracción de datos estructurados: la model card incluye un ejemplo de extracción de fechas de un texto ("The meeting moved from May 3 to May 17").
- Soporte multilingüe en inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Capacidades agénticas y de razonamiento multi-paso, según la recomendación de Liquid AI.
- RAG (generación aumentada por recuperación) sobre documentos, aprovechando la ventana de contexto disponible.
- Escritura creativa y generación de contenido.
- No orientado a tareas intensivas en conocimiento ni a programación, según la propia model card.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Extracción de datos en el dispositivo: procesar correos, notas o formularios para extraer fechas, entidades y campos estructurados sin enviar datos a la nube, gracias a los 4.096 tokens de contexto y a la variante int4 de 1,53 GB.
- Asistente conversacional local en móvil: desplegar el archivo int4 en la GPU de un Snapdragon Galaxy S26 (31,1 tok/s medidos) para conversaciones multi-turno con baja latencia y sin conexión.
- RAG ligero en portátil: indexar documentación interna y generar respuestas con recuperación sobre fragmentos, usando la ventana de contexto para incluir varios pasajes en el prompt.
- Escritura creativa y borradores: generar textos, resúmenes y variaciones estilísticas en aplicaciones de escritorio con GPU integrada o CPU, usando la variante int8 de 2,72 GB.
- Procesamiento por lotes en CPU: ejecutar tareas de extracción y clasificación sobre grandes volúmenes de texto con `LFM2-2.6B_int4.litertlm` en CPU, donde el modelo cabe en memoria y no requiere GPU.
- Prototipado de agentes en el borde: construir flujos multi-paso con razonamiento híbrido (etiquetas think) para tareas de planificación sencilla en dispositivos sin acelerador dedicado.
- Asistencia multilingüe: atender consultas en español, francés, alemán, japonés o coreano en aplicaciones locales, aprovechando el soporte de ocho idiomas declarado por Liquid AI.

## Benchmarks y rendimiento

La model card reporta resultados de precisión y velocidad, pero no incluye cifras numéricas de MMLU, HumanEval o GSM8K más allá de la comparación relativa con el modelo bf16. Se indica que en GSM8K (n=100) e IFEval-lite (n=120) las variantes int8 e int4 quedan a menos de dos ítems del modelo bf16, y que el archivo int4 es un 43,8 % más pequeño.

| Metrica | Valor |
|---|---|
| GSM8K (n=100) | Dentro de 2 ítems del bf16 (sin cifra absoluta) |
| IFEval-lite (n=120) | Dentro de 2 ítems del bf16 (sin cifra absoluta) |
| Reduccion de tamano int4 vs. bf16 | 43,8 % |
| Decodificacion GPU M4 Max, `_v0200` int4 | 219,9 tok/s |
| Decodificacion GPU M4 Max, `LFM2-2.6B_int4.litertlm` | 174,0 tok/s |
| Decodificacion GPU Galaxy S26, `_v0190` int4 | 31,1 tok/s |
| Decodificacion GPU Galaxy S26, `LFM2-2.6B_int4.litertlm` | 26,8 tok/s |

No se han publicado resultados absolutos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,53 GB para las variantes int4 y 2,72-2,73 GB para las int8, más overhead del runtime y del contexto.
- GPU recomendadas: Apple M4 Max (medido), GPU Snapdragon Galaxy S26 (medido, con LiteRT-LM 0.19.1 o build principal con LiteRT #11565), Pixel 8a (medido con binario Android precompilado).
- Cabe en GPU de consumo: sí, en equipos con GPU integrada o móvil; los archivos int4 están pensados para GPU de portátiles y teléfonos.
- Opciones de despliegue: LiteRT-LM 0.19.0-0.20.0 vía PyPI (`uvx --from litert-lm==0.20.0 litert-lm run ...`), con backends CPU y GPU. Requiere Python 3.10 o superior.
- Latencia y throughput: 219,9 tok/s en GPU M4 Max con LiteRT-LM 0.20.0; 31,1 tok/s en GPU Galaxy S26 con LiteRT-LM 0.19.1.
- Advertencias de compatibilidad: en LiteRT-LM 0.19.2 con GPU, los archivos `_v0200` producen texto corrupto sin error (usar 0.20.0 o el archivo `_v0190`); LiteRT-LM 0.20.0 rechaza el archivo `_v0190` en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2-2.6B (LiteRT-LM) | 2,57B | 4.096 en esta conversion (32.768 en el original) | `.litertlm` | lfm1.0 | Optimizado para borde, híbrido conv/atención, razonamiento dinámico |
| LiquidAI/LFM2-2.6B | 2,57B | 32.768 | safetensors (formato original) | lfm1.0 | Modelo base sin conversión; requiere runtime estándar |
| LFM2 (otras tallas de la familia) | No disponible | No disponible | No disponible | lfm1.0 | La model card menciona que 2.6B es el único con razonamiento híbrido dinámico |

No se dispone en la información proporcionada de datos de benchmarks comparativos con modelos de otras familias (por ejemplo, Qwen, Llama o Gemma de tamaño similar), por lo que la comparativa se limita a variantes del propio modelo.

## Limitaciones y advertencias

- Licencia lfm1.0: restricciones para uso comercial; es necesario revisar los términos en el enlace de licencia antes de desplegar en producción.
- Contexto reducido: los archivos de esta conversión limitan la ventana a 4.096 tokens frente a los 32.768 del modelo original, lo que afecta a RAG con documentos largos.
- No recomendado para tareas intensivas en conocimiento ni programación, según Liquid AI; el rendimiento en código y conocimiento factual puede ser limitado.
- Riesgo de alucinación inherente a modelos de 2.6B; la model card recomienda ajuste fino en casos de uso concretos.
- Inestabilidad del runtime: comportamiento corrupto en GPU con LiteRT-LM 0.19.2 y rechazo del archivo `_v0190` en 0.20.0; es necesario emparejar archivo y versión del runtime.
- Cobertura de pruebas limitada: los archivos `_v0200` no se probaron en iOS ni en teléfonos con LiteRT-LM 0.20.0; las pruebas en Galaxy S26 usaron un build principal con un parche específico.
- Idiomas: aunque se declaran ocho idiomas, no se documenta la calidad relativa por idioma; el español está listado pero sin evaluación publicada.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Repositorio de comunidad: no es una publicación oficial de Liquid AI ni de Google; la conversión la mantiene litert-community.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2-2.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B
- Licencia: https://huggingface.co/LiquidAI/LFM2-2.6B/blob/main/LICENSE
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Pull request LiteRT #11565: https://github.com/google-ai-edge/LiteRT/pull/11565
