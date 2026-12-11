# mrtoots/ERNIE-5.5-Flash-Preview-mlx-6Bit-oQ6e

## Resumen

ERNIE-5.5-Flash-Preview-mlx-6Bit-oQ6e es una cuantización comunitaria en formato MLX del modelo ERNIE 5.5 Flash Preview de Baidu, publicada por el usuario mrtoots. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 280 000 millones de parámetros totales y 14 000 millones activos por token, distribuido por Baidu bajo licencia Apache 2.0. Esta versión concreta convierte los pesos oficiales en FP8 a un formato MLX de 6 bits con precisión mixta (oQ6e), pensado para ejecutarse en Apple Silicon de gama alta.

La relevancia de esta ficha radica en que permite ejecutar un modelo de escala frontera en hardware de consumo profesional (Mac Studio con memoria unificada), algo que no es posible con los pesos originales en FP8. No obstante, se trata de una conversión experimental: el autor solo ha validado la carga de pesos y la generación de un primer token coherente, sin pruebas de conversaciones completas, contextos largos ni integración con herramientas como LM Studio.

Es importante subrayar que esta no es una ficha del modelo oficial de Baidu, sino de una cuantización derivada. Los datos de arquitectura, entrenamiento y benchmarks del modelo base no se detallan en la información disponible; esta ficha se limita a lo que la model card de la conversión documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERNIE 5.5 MoE (Mixture of Experts), transformer con expertos enrutados |
| Parametros totales | 279 591 527 903 (≈280B) |
| Parametros activos | 14B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (precisión mixta 6 bits, expertos enrutados en 6 bits afín con group size 64; 471 módulos MXFP8 con group size 32 y tensores en coma flotante) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (45 shards, 2 281 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 280B parámetros totales con 14B activos por token, organizado en 42 capas MoE con 126 tensores de proyección de expertos enrutados. La conversión conserva esa topología y aplica cuantización selectiva: los expertos enrutados se cuantizan a 6 bits afín (group size 64), mientras que otros 471 módulos mantienen formato MXFP8 con group size 32 y algunos tensores permanecen en coma flotante. Se excluyeron los pesos del modelo borrador DSpark/MTP para reducir el tamaño.

El proceso de conversión se realizó con oMLX 0.8.5 sobre un Mac Studio M2 Ultra con 192 GiB de memoria unificada. La calibración empleó muestras multilingües y de código integradas en oMLX: 128 secuencias de 512 tokens que activaron 64 338 de 64 512 entradas de proyección de expertos (99,73 %). Los 174 restantes recibieron pesos de importancia uniformes. No se dispone de información sobre el dataset de preentrenamiento original, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y chino, según los idiomas declarados en la model card.
- Razonamiento aritmético básico verificado de forma anecdótica (el autor reporta que respondió correctamente a «17 + 25» con la respuesta «42» y el modo de razonamiento desactivado).
- Arquitectura MoE con 14B parámetros activos, lo que en teoría reduce el coste de cómputo por token frente a un modelo denso de 280B.
- Soporte de modo de razonamiento (thinking), según la mención del autor a desactivarlo en sus pruebas; no se detallan más capacidades.
- Tool calling, function calling, capacidades de agente, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües adicionales más allá de en y zh: no disponible.

## Casos de uso

- Experimentación en Apple Silicon de gama alta: el modelo está pensado para ejecutarse en Mac Studio con memoria unificada amplia (el autor lo probó en un equipo de 192 GiB), lo que permite investigar modelos de escala frontera en hardware de escritorio.
- Investigación sobre cuantización: sirve como caso de estudio de cuantización mixta oQ6e aplicada a un MoE de 280B, con informe de calibración y cobertura de expertos documentada.
- Evaluación comparativa de formatos MLX frente a FP8: permite medir degradación de calidad y rendimiento entre los pesos oficiales y esta conversión de 6 bits.
- Prototipado de asistentes bilingües en y zh en entornos locales, siempre que se valide previamente la calidad de la cuantización en las tareas objetivo.
- Pruebas de carga y despliegue con oMLX: útil para validar pipelines de inferencia MLX con modelos MoE grandes y tokenizador personalizado.
- Docencia y demostraciones sobre arquitecturas MoE: el desglose de capas, expertos y tensores de proyección facilita explicar el enrutamiento de expertos en un modelo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la model card de Baidu para benchmarks del modelo original, pero no se incluyen en los datos proporcionados. La única validación reportada es la generación correcta de un primer token en una pregunta aritmética simple.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 231,27 GB (215,39 GiB); se necesita memoria unificada suficiente para los pesos más el sistema operativo, el runtime y la caché KV. El autor probó la carga por capas en un M2 Ultra de 192 GiB, pero no confirma una conversación completa en memoria.
- GPU recomendadas: Apple Silicon con memoria unificada grande (M2 Ultra, M3/M4 Ultra o superiores). No está pensado para GPU NVIDIA/AMD convencionales, ya que el formato es MLX.
- GPU de consumo: no cabe en ninguna GPU de consumo con 24-48 GB de VRAM; requiere equipos Apple con 192 GiB o más para un uso cómodo.
- Opciones de despliegue: oMLX (versión con soporte para ERNIE 5.5), con MTP desactivado y contexto corto inicial. LM Studio y Unsloth Studio no han sido probados por el autor. llama.cpp, vLLM y TGI no aplican a este formato.
- Latencia y throughput: no disponible. El autor recomienda empezar con contexto corto y una sola conversación simultánea.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-mlx-6Bit-oQ6e (esta ficha) | ≈280B | 14B | no disponible | Apache 2.0 | MLX safetensors 6 bits | Comunitaria, 54 descargas |
| baidu/ERNIE-5.5-Flash-Preview-FP8 | ≈280B | 14B | no disponible | Apache 2.0 | FP8 | Oficial de Baidu |
| baidu/ERNIE-5.5-Flash-Preview | ≈280B | 14B | no disponible | Apache 2.0 | no disponible | Oficial de Baidu |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que la comparación se limita a las variantes del propio ERNIE 5.5 Flash Preview.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: no está avalada por Baidu y puede presentar degradación de calidad respecto a los pesos FP8 originales.
- Validación mínima: el autor solo confirma la carga de pesos y una respuesta aritmética simple; no hay pruebas de conversaciones completas, contextos largos ni tareas complejas.
- Tokenizador personalizado: ERNIE usa código de tokenizador propio; es necesario revisar los archivos Python incluidos antes de activar Trust Remote Code.
- Exclusión de DSpark/MTP: se omitieron los pesos del modelo borrador, por lo que no se dispone de decodificación especulativa en esta build.
- Idiomas limitados: solo inglés y chino declarados; el rendimiento en castellano no está verificado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo de lenguaje de gran escala.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Baidu y citar adecuadamente.
- Requisitos de memoria muy elevados: inviable en GPU de consumo y en equipos Apple con menos de 192 GiB para un uso práctico.
- Sin soporte confirmado en LM Studio ni Unsloth Studio; el autor recomienda oMLX como única vía probada.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/mrtoots/ERNIE-5.5-Flash-Preview-mlx-6Bit-oQ6e
- Modelo base FP8 de Baidu: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8
- Modelo base de Baidu: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Revisión FP8 utilizada: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8/tree/be26a1d08b6153aed72a047e8690e1df2d02843b
- Repositorio oMLX: https://github.com/jundot/omlx
- Organización de Baidu en Hugging Face: https://huggingface.co/baidu
- Informe de calibración: ./oq_imatrix_report.json (incluido en el repo)
- Configuración: ./config.json (incluida en el repo)
- Licencia: ./LICENSE (incluida en el repo)
