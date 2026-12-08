# expedient-ai/CTRL-35B-A3B-MLX-8bit

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por expedient-ai, obtenido mediante post-entrenamiento de Qwen4-35B-A3B para responder preguntas sobre historia documentada a partir de registros fechados. Cuenta con 35B parámetros nominales (55.964.571.376 parámetros reales en los pesos) y 3B parámetros activos por token, con una ventana de contexto de 1M tokens. La arquitectura es `qwen4_moe`, con una torre de visión que procesa imagen y texto de forma conjunta.

Esta ficha corresponde específicamente a la variante cuantizada a 8 bits para MLX, pensada para ejecución en Apple Silicon. Todos los pesos cuantizables usan cuantización afín de 8 bits con tamaño de grupo 64, mientras que la torre de visión se mantiene en BF16. El resultado son 59,9 GB de pesos con una media de 8,56 bits por peso.

La relevancia de esta build radica en que permite ejecutar un modelo MoE de 35B con contexto de 1M en hardware Apple Silicon mediante MLX, aunque con un consumo de memoria muy elevado (60 GB de pico medido en la validación del autor). La licencia Apache-2.0, heredada del modelo base, facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE con torre de visión) |
| Parámetros totales | 55.964.571.376 |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | 8-bit afín, group size 64; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 59,9 GB, media de 8,56 bits por peso |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros y 3B activos por token, al que se le ha aplicado un post-entrenamiento específico para responder sobre historia documentada a partir de registros fechados. La arquitectura incluye una torre de visión que convierte el modelo en image-text-to-text, es decir, acepta entradas de imagen y texto combinadas. El pipeline declarado en Hugging Face es `image-text-to-text`.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona el uso de datos Arete y de Propaganda_Eval de Nous Research en los agradecimientos, lo que sugiere que el post-entrenamiento se apoyó en esos recursos, pero no se especifica el método exacto. Esta build concreta es una cuantización del modelo base: no se ha reentrenado, solo se han convertido los pesos a 8 bits afín con grupo 64 mediante mlx-lm, en una versión que aún reside en un pull request abierto (ml-explore/mlx-lm#2141) porque la arquitectura `qwen4_moe` no está en una release estable de mlx-lm.

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento (thinking) configurable mediante parámetros de muestreo distintos.
- Comprensión de imagen y texto combinados (image-text-to-text) gracias a la torre de visión en BF16.
- Razonamiento matemático básico: en la validación del autor resolvió correctamente el planteamiento de 17 × 23 mediante la propiedad distributiva antes de agotar el límite de 48 tokens.
- Respuesta sobre historia documentada a partir de registros fechados, que es el objetivo declarado del post-entrenamiento.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos o conversaciones muy prolongadas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Consulta sobre historia documentada: el modelo está post-entrenado específicamente para responder preguntas sobre registros históricos fechados, por lo que encaja en aplicaciones de divulgación, archivo o investigación documental donde se requiere citar cronologías y hechos datados.
- Análisis de documentos largos: con 1M tokens de contexto puede procesar libros completos, expedientes o colecciones de fuentes primarias en una sola pasada, algo útil para resumen y extracción de información en archivos históricos.
- Procesamiento de material escaneado con imagen y texto: al ser image-text-to-text, puede recibir páginas de manuscritos, mapas o fotografías junto con instrucciones textuales para tareas de descripción o transcripción asistida.
- Asistente de investigación en local para Apple Silicon: al estar empaquetado en MLX 8-bit, permite desplegar el modelo en un Mac con suficiente memoria unificada sin depender de la nube, lo que resulta útil para equipos que manejan material sensible.
- Generación de material educativo: puede redactar explicaciones cronológicas y contextuales a partir de fuentes fechadas, aprovechando el modo thinking para razonamientos más elaborados.
- Prototipado de aplicaciones de visión-lenguaje: la combinación de torre de visión y contexto largo permite experimentar con tareas que cruzan imagen y texto, como responder preguntas sobre figuras históricas o diagramas.
- Evaluación de modelos MoE en hardware Apple: sirve como banco de pruebas para medir latencia, memoria y calidad de un MoE de 35B cuantizado en MLX antes de llevarlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es cualitativa: los pesos cargaron y generaron texto en Linux con el backend CPU de MLX (MLX 0.32.5, mlx-lm del pull request #2141), con un pico de memoria de 60,0 GB. La velocidad en Apple Silicon y la precisión en contexto largo aún no se han medido para esta build.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 59,9 GB de pesos más overhead; el autor midió un pico de 60,0 GB en la validación, por lo que se recomienda disponer de al menos 64 GB de memoria unificada para inferencia básica y más para contexto largo.
- GPU recomendadas: no aplica GPU dedicada; esta build está pensada para Apple Silicon con memoria unificada. El backend CPU de MLX también funciona en Linux, según la validación.
- ¿Cabe en GPU de consumo? No en tarjetas de 24 GB o 16 GB; requiere equipos con memoria unificada de 64 GB o superior, como Mac Studio o MacBook Pro de gama alta.
- Opciones de despliegue: mlx-lm (versión del pull request #2141 mientras no se fusione), con `mlx_lm.generate`. Para otras plataformas existen variantes GGUF y NPU del mismo modelo base.
- Latencia y throughput: no disponibles; el autor indica que la velocidad en Apple Silicon está pendiente de medir.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| CTRL-35B-A3B (MLX 8-bit) | 55,96B | 3B | 1M | Apache-2.0 | MLX safetensors |
| CTRL-35B-A3B (BF16) | 55,96B | 3B | 1M | Apache-2.0 | safetensors |
| CTRL-35B-A3B (GGUF) | 55,96B | 3B | 1M | Apache-2.0 | GGUF (BF16 a 1-bit) |
| CTRL-35B-A3B (MLX 4-bit mix) | 55,96B | 3B | 1M | Apache-2.0 | MLX safetensors |

Las alternativas comparables dentro del ecosistema son las otras builds del mismo modelo base (BF16, GGUF, MLX 4-bit mix y NPU Q4_0), que comparten arquitectura, contexto y licencia pero difieren en formato y huella de memoria. No se dispone de datos de benchmarks para comparar el rendimiento con modelos de otros autores.

## Limitaciones y advertencias

- La arquitectura `qwen4_moe` no está en una release estable de mlx-lm; es necesario instalar la versión del pull request #2141, lo que implica riesgo de cambios incompatibles hasta que se fusione.
- La velocidad en Apple Silicon y la precisión en contexto largo no han sido medidas; no hay garantías de rendimiento en producción.
- El consumo de memoria es muy alto (60 GB de pico), lo que limita su ejecución a equipos con memoria unificada de gama alta.
- El post-entrenamiento está orientado a historia documentada; fuera de ese dominio el comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en un modelo orientado a hechos históricos donde las fechas y atribuciones incorrectas son difíciles de detectar.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los datos de terceros (Arete, Propaganda_Eval de Nous Research) citados en los agradecimientos.
- La model card no documenta el método de post-entrenamiento ni la composición del dataset, lo que dificulta evaluar sesgos y calidad de forma independiente.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Pesos BF16 completos: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Variante GGUF (BF16 a 1-bit): https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Variante MLX 4-bit mix: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de mlx-lm con soporte `qwen4_moe`: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
