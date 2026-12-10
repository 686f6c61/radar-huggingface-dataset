# elismasilva/minimax_h3_int8_convrot256_g128

## Resumen

MiniMax H3 es un modelo de generación de vídeo y audio a partir de texto desarrollado por MiniMax. Este repositorio concreto no contiene el modelo original, sino una cuantización experimental a INT8 de las dos particiones del transformer de MiniMax H3 (`transformer` y `transformer_ref`), publicada por el usuario elismasilva. El objetivo es reducir el coste de memoria y acelerar la inferencia para poder ejecutar el modelo en GPUs de consumo, algo inviable con los pesos en BF16 originales.

La cuantización emplea una transformada de Hadamard regular por grupos de 256 (ConvRot) sobre las proyecciones de atención y feed-forward, seguida de una cuantización simétrica a INT8 con una escala float32 por canal de salida y bloques de 128 columnas de entrada. Además, se eliminan las proyecciones AdaLN por bloque y se sustituyen por una tabla precalculada, lo que reduce el número de tensores del transformer.

El resultado son dos carpetas de 21,6 GB cada una (5 shards cada una), con un total de 20.263.063.296 parámetros en safetensors. Los pesos no cargan en Diffusers estándar: requieren los kernels Triton de cuantización INT8 y el runner específico de MiniMax H3 del proyecto ddo-examples. La licencia es la MiniMax H3 Community License, con restricciones territoriales importantes que afectan directamente a España y al resto de la Unión Europea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para generación de vídeo y audio (dos particiones: `transformer` para t2va y `transformer_ref` para ref2va) |
| Parametros totales | 20.263.063.296 (dato real de safetensors) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simétrica (ConvRot 256, grupo 128); pesos copiados sin cambios en otras 238 tensores; activaciones cuantizadas en tiempo de ejecución por 128 columnas |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (MiniMax H3 Community License Agreement) |
| Formato de pesos | safetensors (INT8), 5 shards por partición |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base, solo el proceso de conversión. MiniMax H3 es un modelo de difusión con arquitectura transformer que genera vídeo y audio condicionado por texto; este repositorio contiene únicamente las dos particiones del transformer, no el text encoder, los VAE ni el resto de componentes del pipeline, que deben cargarse desde `MiniMaxAI/MiniMax-H3`.

La conversión se realizó en CPU desde la revisión `12253298adb81e36757eabebb81d2ba1c0cc70cc` del modelo base con el script `scripts/minimax_h3/convert_int8_transformer.py` de ddo-examples. En cada bloque principal del transformer se aplica una transformada de Hadamard regular por grupos de 256 (ConvRot) a las proyecciones query, key, value y output de atención y a las dos lineales del feed-forward (300 tensores por partición), y después se cuantiza a INT8 simétrico con una escala float32 por canal de salida y 128 columnas de entrada. Las proyecciones AdaLN por bloque (100 tensores) se eliminan y se sustituyen por una tabla AdaLN precalculada, lo que obliga a usar las opciones `--adaln-free-transformer` y `--adaln-table` del runner. Los 238 tensores restantes se copian sin modificar en su precisión original. Cada carpeta incluye un `int8_quantization.json` con el formato exacto, los objetivos y los recuentos. Las activaciones se cuantizan en tiempo de ejecución por 128 columnas mediante kernels Triton (`kernels/int8_quant`).

## Capacidades

- Generación de vídeo a partir de texto (workflow `t2va`, partición `transformer`).
- Generación de vídeo guiada por referencia (workflow `ref2va`, partición `transformer_ref`).
- Generación de audio asociada al vídeo, según la descripción del pipeline text-to-video y audio del modelo base.
- Ejecución en GPUs de consumo mediante cuantización INT8 y kernels Triton específicos.
- No soporta tool calling ni function calling: es un modelo de difusión, no un modelo de lenguaje conversacional.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de modo thinking ni de entrada de imagen o audio como condición (solo texto y, en `ref2va`, referencia).

## Casos de uso

- Prototipado de vídeo generativo en estaciones de trabajo con GPU de gama media: la cuantización INT8 permite ejecutar el transformer en una RTX 3060 Ti de 8 GB, algo imposible con BF16, lo que facilita pruebas de concepto sin acceso a clústeres.
- Generación de clips publicitarios o de redes sociales: el workflow `t2va` produce vídeo con audio a partir de un prompt, adecuado para iterar rápidamente sobre ideas creativas antes de una producción final con el modelo completo.
- Creación de vídeo guiado por referencia para mantener consistencia de estilo o personaje: la partición `transformer_ref` permite condicionar la generación a una referencia, útil en series de clips con continuidad visual.
- Evaluación comparativa de recetas de inferencia: el repositorio documenta diferencias medibles entre la receta exacta y la rápida (93,20 s frente a 111,27 s por forward en BF16), lo que lo hace útil para investigar el equilibrio entre velocidad y calidad.
- Investigación sobre cuantización de modelos de difusión: el formato ConvRot 256 con grupo 128 y la eliminación de AdaLN son un caso práctico para estudiar el impacto de la cuantización INT8 en la calidad de vídeo generado.
- Demostraciones locales sin conexión: al poder descargarse por partición (unos 20 GiB) y ejecutarse con el runner de ddo-examples, sirve para demos en ferias o entornos con conectividad limitada.
- Docencia y formación: permite mostrar el funcionamiento interno de un pipeline de difusión de vídeo con cuantización en hardware asequible.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a una medición del autor en una RTX 3060 Ti (8 GB), a 1280x704, 124 frames, 20 pasos y un prompt:

| Metrica | Valor |
|---|---|
| Tiempo por forward, receta exacta INT8 | 93,20 s |
| Tiempo por forward, receta exacta BF16 | 111,27 s |
| Mejora | -16,2 % (entorno Windows) |
| Calidad | Cambio a nivel de contenido, comparable a una semilla distinta de la misma escena; con la receta rápida las manos entrelazadas se renderizaron como una masa deforme y húmeda, mientras que con la receta exacta se mantuvieron limpias |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, VBench u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor valida la ejecución en una RTX 3060 Ti de 8 GB con el runner de ddo-examples y el offloader dinámico, aunque el repositorio pesa 43,2 GB y cada partición 21,6 GB; la VRAM real depende del offloading y de la resolución.
- GPU recomendadas: RTX 3060 Ti (única validada). GPUs sin soporte BF16 (por ejemplo, RTX 20 series) no están soportadas. No hay datos de rendimiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, según la validación del autor en una RTX 3060 Ti de 8 GB.
- Opciones de despliegue: exclusivamente el runner de MiniMax H3 de ddo-examples (con `--int8-transformer`), los kernels Triton `kernels/int8_quant` y diffusers-dynamic-offloader. No carga en Diffusers estándar.
- Latencia y throughput: 93,20 s por forward con la receta exacta en RTX 3060 Ti a 1280x704, 124 frames y 20 pasos; no hay datos de throughput agregado ni de otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elismasilva/minimax_h3_int8_convrot256_g128 | 20.263.063.296 | no disponible | 93,20 s/forward en RTX 3060 Ti (receta exacta) | MiniMax H3 Community License (excluye UE, Reino Unido, Corea del Sur y EE. UU.) | Hugging Face, requiere runner de ddo-examples |
| MiniMaxAI/MiniMax-H3 (BF16) | no disponible | no disponible | 111,27 s/forward en RTX 3060 Ti | MiniMax H3 Community License | Hugging Face |
| Otras cuantizaciones INT8 de MiniMax H3 | no disponible | no disponible | no disponible | MiniMax H3 Community License | no disponible |

No se dispone de datos de otros modelos de generación de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la MiniMax H3 Community License solo se aplica en el territorio autorizado, que excluye expresamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos. El uso desde España no está autorizado por la licencia.
- El autor advierte de que la cuantización altera el contenido del vídeo generado, como si se usara otra semilla; con la receta rápida se observaron artefactos graves en las manos. Es obligatorio revisar la salida antes de confiar en ella.
- Validación limitada a una única GPU (RTX 3060 Ti) y a un único prompt; no hay garantías de comportamiento en otros hardware o configuraciones.
- No carga en Diffusers estándar: requiere kernels Triton y el runner de ddo-examples, lo que limita su portabilidad.
- Es un repositorio no oficial, sin afiliación ni respaldo de MiniMax.
- No se incluyen text encoder, VAE ni otros componentes del pipeline; deben obtenerse del modelo base.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos de esta cuantización.
- GPUs sin soporte BF16 (como la RTX 20 series) no están soportadas.
- El modelo base es de difusión, no un LLM: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elismasilva/minimax_h3_int8_convrot256_g128
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3 Community License: https://huggingface.co/elismasilva/minimax_h3_int8_convrot256_g128/blob/main/LICENSE-MiniMax-H3
- Repositorio ddo-examples: https://github.com/DEVAIEXP/ddo-examples
- Guía de MiniMax H3 en ddo-examples: https://github.com/DEVAIEXP/ddo-examples/blob/main/docs/user/minimax-h3.md#int8-transformer-experimental
- Benchmarks de MiniMax H3 en ddo-examples: https://github.com/DEVAIEXP/ddo-examples/blob/main/docs/benchmarks/minimax-h3.md
- diffusers-dynamic-offloader: https://github.com/DEVAIEXP/diffusers-dynamic-offloader
