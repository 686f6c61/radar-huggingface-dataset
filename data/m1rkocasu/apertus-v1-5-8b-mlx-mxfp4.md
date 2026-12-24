# m1rkocasu/Apertus-v1.5-8B-MLX-mxfp4

## Resumen
Apertus v1.5 8B MLX MXFP4 es una conversión cuantizada en formato MLX (mxfp4, 4 bits) del modelo multimodal Apertus v1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zúrich y CSCS). La conversión la firma el usuario de la comunidad m1rkocasu y está listada en la guía oficial de MLX de Apertus. El modelo base es un LLM multimodal abierto, multilingüe, que procesa texto, imágenes y audio, y que aquí se empaqueta para su ejecución local en Apple Silicon mediante mlx-vlm y oMLX.

El problema que resuelve es doble: por un lado, ofrece una alternativa abierta y europea (licencia Apache 2.0) a los modelos multimodales de grandes laboratorios; por otro, esta build concreta reduce el peso a unos 5,14 GiB mediante cuantización MXFP4 del decodificador, manteniendo las torres de visión y audio en float32, de modo que un Mac con memoria unificada pueda ejecutar un modelo multimodal completo sin depender de la nube.

Es relevante ahora porque el modelo base es reciente (arXiv 2610.15542), la cuantización permite inferencia local con razonamiento tipo "deliberación" activado por defecto y tool calling nativo, y la conversión incorpora un script de registro para mlx-vlm que facilita la puesta en marcha en un solo comando.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto con torres de visión y audio); tipo `apertus1p5` en mlx-vlm |
| Parámetros totales | 8.837.630.960 (~8,8 B) según la model card (recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (configuración recomendada en oMLX) |
| Tipos de cuantización | MXFP4 (4 bits) en el decodificador; torres de visión y audio en float32 |
| Idiomas soportados | Multilingüe (la lista concreta de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 5,5 GB; tamaño del modelo 5,14 GiB) |

## Arquitectura y entrenamiento
La build se apoya en la arquitectura `apertus1p5` del modelo base de swiss-ai, que combina un decodificador de lenguaje tipo Apertus (reutilizado desde mlx-lm) con dos torres multimodales, una de visión y otra de audio. En esta conversión el decodificador se cuantiza a MXFP4 (4 bits, calibrado según la model card) mientras que las torres permanecen en float32 para preservar la calidad de las entradas multimodales. El pipeline declarado es `image-text-to-text`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card sí refleja que el modelo soporta un modo de "deliberación" (razonamiento) que en esta build está activado por defecto y se desactiva automáticamente cuando se pasan herramientas, además de tool calling nativo sobre API compatible con OpenAI.

## Capacidades
- Generación de texto y conversación multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) mediante la torre de visión.
- Procesamiento de audio (la model card muestra ejemplos de transcripción de clips).
- Razonamiento explícito mediante modo deliberación: la salida de razonamiento llega en `reasoning_content`, separada del `content`.
- Tool calling / function calling nativo; se desactiva la deliberación automáticamente cuando se usan herramientas.
- Capacidad multilingüe (idiomas concretos no disponibles).
- Despliegue con streaming en API compatible con OpenAI a través de oMLX.
- Ejecución local en Apple Silicon mediante mlx-vlm y oMLX.

## Casos de uso
- Asistente local multimodal en Mac: ejecutar en un Apple Silicon un chatbot que responde sobre fotos y notas de voz sin enviar datos a la nube, aprovechando el peso reducido (5,14 GiB) de la cuantización MXFP4.
- Atención al cliente en local: gestionar conversaciones multi-turno de hasta 32K tokens de contexto con tool calling para consultar sistemas internos, reduciendo costes de inferencia en la nube.
- Transcripción y análisis de audio: usar la torre de audio para transcribir grabaciones (por ejemplo, reuniones) y encadenar la transcripción con resumen o extracción de acciones en el mismo modelo.
- Descripción y análisis de imágenes en flujos documentales: procesar capturas, escaneos o fotos de producto y generar descripciones estructuradas, integrable en scripts de automatización en local.
- Agentes de múltiples pasos con herramientas: aprovechar el tool calling nativo y la deliberación para tareas de razonamiento encadenado (búsquedas, cálculos, consultas a APIs) con trazabilidad del razonamiento en `reasoning_content`.
- Prototipado de investigación en IA abierta: usar el modelo como base para experimentos con modelos multilingües europeos de licencia Apache 2.0, comparando comportamiento con y sin deliberación.
- Asistencia de accesibilidad: aplicación de escritorio en macOS que lea imágenes y audio al usuario mediante dictado y descripción en el idioma del usuario, gracias al soporte multilingüe.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repo ocupa 5,5 GB y la model card indica un tamaño de 5,14 GiB para los pesos; se necesita margen adicional para el contexto (hasta 32K tokens) y para el preprocesado de imágenes y audio.
- Plataforma objetivo: Apple Silicon con memoria unificada mediante MLX. No está pensado para GPU NVIDIA/AMD en esta build.
- Precisiones: decodificador MXFP4 (4 bits); torres de visión y audio en float32, que consumen memoria adicional durante el preprocesado multimodal.
- Opciones de despliegue: mlx-vlm (imagen y audio), oMLX (interfaz compatible con OpenAI, imagen y texto), y la build solo texto (`Apertus-v1.5-8B-text-MLX-mxfp4`, 4,28 GB) para LM Studio, ya que su runtime MLX no carga aún la arquitectura multimodal `apertus1p5`.
- Setup: se requiere ejecutar `python install.py` dentro del directorio del modelo para registrar `apertus1p5` en mlx-vlm; también hace falta instalar `mlx-lm` (probado con mlx-vlm 0.8.5 y mlx-lm 0.32.2).
- Latencia y throughput: no disponibles. La model card advierte que con imágenes grandes el prefill puede acercarse a los límites de memoria de oMLX, que aplica throttling o rechaza la petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus v1.5 8B MLX MXFP4 (esta build) | ~8,8 B | 32K | Texto, imagen, audio | Apache 2.0 | Hugging Face (mlx-vlm, oMLX) |
| Apertus v1.5 8B (base, swiss-ai) | ~8,8 B | no disponible en la información | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Apertus v1.5 8B text MLX MXFP4 (m1rkocasu) | ~8,8 B | 32K | Solo texto | Apache 2.0 | Hugging Face (4,28 GB) |

No se dispone en la información proporcionada de datos sobre otros modelos de la misma categoría (tamaño y modalidades) para una comparación más amplia.

## Limitaciones y advertencias
- Es una conversión de la comunidad (m1rkocasu), no oficial; aunque está listada en la guía oficial de MLX de Apertus, su mantenimiento depende del autor.
- Requiere un paso de instalación manual (`install.py`) que hay que repetir tras actualizar mlx-vlm o oMLX hasta que `apertus1p5` se integre en upstream.
- La cuantización a 4 bits (MXFP4) puede degradar ligeramente la calidad frente al modelo base en tareas sensibles; las torres multimodales se mantienen en float32 para mitigarlo.
- La deliberación está activada por defecto en esta build (a diferencia del base), lo que incrementa el consumo de tokens y la latencia si no se desactiva por petición.
- Con imágenes grandes, el prefill multimodal puede agotar la memoria y provocar throttling o rechazo en oMLX.
- LM Studio no carga la arquitectura multimodal `apertus1p5`; solo funciona la build solo texto.
- No se dispone de la lista concreta de idiomas ni de datos de sesgos o alucinación en la información proporcionada.
- El recuento de parámetros figura como no verificado en la model card.

## Enlaces
- Hugging Face (esta build): https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-mxfp4
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build solo texto: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-mxfp4
- Web oficial de Apertus: https://apertus-ai.org/
- Guía MLX oficial de Apertus: https://apertus-ai.org/docs/guides/mlx/
- Paper (arXiv): https://arxiv.org/abs/2610.15542
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
