# m1rkocasu/Apertus-v1.5-8B-MLX-4bit-DWQ

## Resumen

Apertus v1.5 8B MLX 4-bit DWQ es una conversión cuantizada del modelo multimodal Apertus v1.5 8B de la Swiss AI Initiative (EPFL, ETH Zúrich y CSCS), desarrollada de forma independiente por el usuario m1rkocasu. Se trata de un modelo de 8.837.630.960 parámetros (decodificador más torres de visión y audio) que combina un decodificador de lenguaje de tipo transformer con torres multimodales para procesamiento de imagen y audio, empaquetado en formato MLX para ejecución local en Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal multilingüe de casi 9.000 millones de parámetros en hardware de consumo de Apple con un peso de solo 5,39 GiB gracias a la cuantización de 4 bits con DWQ (Dynamic Weight Quantization). El modelo base está publicado bajo licencia Apache 2.0 y forma parte de la iniciativa suiza de IA abierta, con soporte de razonamiento deliberativo, tool calling nativo y capacidades de imagen y audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje tipo Apertus + torres de visión y audio) |
| Parámetros totales | 8.837.630.960 (decodificador y ambas torres multimedia) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración recomendada en oMLX) |
| Tipos de cuantización | 4-bit DWQ (Dynamic Weight Quantization); torres de visión y audio en float32 |
| Idiomas soportados | Multilingüe (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), tamaño 5,39 GiB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer multimodal: un decodificador de lenguaje basado en la arquitectura Apertus (reutilizada de `mlx-lm`) acoplado a dos torres multimedia, una de visión y otra de audio, que se mantienen en precisión float32 tras la cuantización. El decodificador es el componente cuantizado a 4 bits mediante DWQ, una técnica de cuantización dinámica de pesos que reduce el tamaño del modelo sin degradar significativamente las torres perceptuales.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la información proporcionada. El modelo base pertenece a la Swiss AI Initiative y cuenta con un informe técnico en arXiv (2610.15542). Esta conversión fue realizada de forma independiente al lanzamiento oficial de Apertus y requiere un paso de registro (`install.py`) para que `mlx-vlm` reconozca la arquitectura `apertus1p5`, ya que esta aún no está integrada de forma nativa en el paquete.

## Capacidades

- Generación de texto y razonamiento deliberativo (modo thinking activado por defecto en esta conversión, con etiquetas think que separan el razonamiento del contenido final).
- Comprensión de imágenes: pipeline `image-text-to-text`, con torre de visión en float32.
- Comprensión de audio: transcripción y procesamiento de clips de audio mediante torre de audio en float32.
- Tool calling y function calling nativo, con desactivación automática de la deliberación cuando se pasan herramientas.
- Capacidades multilingües (idiomas concretos no disponibles).
- Soporte de API compatible con OpenAI, incluyendo streaming, con el razonamiento entregado en `reasoning_content` separado de `content`.
- Ejecución local en Apple Silicon mediante `mlx-vlm` y oMLX.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imágenes y audio junto con texto en un equipo Apple Silicon, gracias a sus 5,39 GiB de pesos cuantizados y su soporte en `mlx-vlm` y oMLX, sin necesidad de GPU dedicada.
- Transcripción y análisis de audio: la torre de audio permite transcribir clips (`--audio clip.wav`) y combinarlos con razonamiento textual para generar resúmenes o extraer información estructurada.
- Atención al cliente con razonamiento trazable: el modo deliberativo activado por defecto separa el razonamiento (`reasoning_content`) de la respuesta final, lo que facilita auditar decisiones en conversaciones multi-turno con ventana de 32.768 tokens.
- Agentes con tool calling: el modelo desactiva automáticamente la deliberación cuando se le pasan herramientas, integrándose en flujos de agentes multi-paso mediante la API compatible con OpenAI.
- Análisis de documentos con imágenes: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o documentos escaneados en local, con la torre de visión en float32 para preservar calidad.
- Prototipado de aplicaciones multilingües: al ser un modelo multilingüe bajo Apache 2.0, es adecuado para desarrollar y evaluar asistentes en varios idiomas antes de escalar a producción.
- Inferencia offline en entornos sin conectividad: al ejecutarse completamente en local con MLX, sirve para escenarios con requisitos de privacidad o sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 5,39 GiB de pesos en 4-bit DWQ; el prefill de imágenes grandes puede elevar el uso de memoria y activar el límite de oMLX (`iogpu.wired_limit_mb`), que puede ajustarse al alza o reducir el contexto.
- GPU recomendadas: hardware Apple Silicon (MLX); no se especifican modelos concretos de chip en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para 5,39 GiB de pesos más overhead de contexto y torres en float32.
- Opciones de despliegue: `mlx-vlm` (CLI `mlx_vlm.generate`), oMLX con API compatible con OpenAI; requiere `mlx-lm` instalado además de `mlx-vlm` (probado con `mlx-vlm` 0.8.5 y `mlx-lm` 0.32.2). LM Studio no carga aún la arquitectura multimodal `apertus1p5`; para LM Studio existe una build solo texto de 4,53 GB.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Apertus v1.5 8B MLX 4-bit DWQ (este) | 8,84B | 32.768 tokens | Texto, imagen, audio | Apache 2.0 | MLX 4-bit DWQ (5,39 GiB) |
| Apertus v1.5 8B (base) | 8,84B | no disponible | Texto, imagen, audio | Apache 2.0 | safetensors (precisión completa) |
| Apertus v1.5 8B text MLX 4-bit DWQ | no disponible (solo decodificador) | no disponible | Texto | Apache 2.0 | MLX 4-bit DWQ (4,53 GB) |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La conversión es independiente del lanzamiento oficial de Apertus y requiere ejecutar `install.py` para registrar la arquitectura `apertus1p5` en `mlx-vlm`; hay que repetirlo tras actualizar `mlx-vlm` u oMLX hasta que la arquitectura se integre upstream.
- LM Studio no soporta aún la arquitectura multimodal `apertus1p5`; solo funciona la build solo texto.
- El modo deliberativo está activado por defecto en esta conversión (a diferencia del valor por defecto upstream, desactivado), lo que incrementa el consumo de tokens y latencia salvo que se desactive por petición.
- Con imágenes grandes, el prefill puede superar el límite de memoria de oMLX y provocar throttling o rechazo de la petición; es necesario ajustar `iogpu.wired_limit_mb` o reducir el contexto.
- Riesgo de alucinación y sesgos: no se dispone de información específica en la documentación proporcionada.
- Idiomas concretos soportados no disponibles; conviene validar el comportamiento en el idioma objetivo antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y esta conversión deben citarse conforme a sus términos.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de pesos ni la VRAM.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-4bit-DWQ
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build solo texto: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-4bit-DWQ
- Informe técnico (arXiv): https://arxiv.org/abs/2610.15542
- Swiss AI Initiative / Apertus: https://apertus-ai.org/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
