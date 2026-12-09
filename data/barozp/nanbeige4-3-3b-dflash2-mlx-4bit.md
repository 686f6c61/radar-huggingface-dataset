# barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit

## Resumen

Nanbeige4.3-3B-Dflash2-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo borrador (draft model) oficial DFlash 2 de Nanbeige, diseñado para decodificación especulativa sobre el modelo objetivo Nanbeige4.3-3B. Lo publica el usuario barozp como artefacto derivado, no el equipo original de Nanbeige. El modelo borrador consta de 5 capas y 872 millones de parámetros totales, y su función es proponer bloques de tokens candidatos que el modelo objetivo de 3B verifica, acelerando la generación sin alterar la distribución de salida.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica poco habitual: DFlash 2 emplea difusión de bloques (block-diffusion) para la decodificación especulativa, en lugar de un transformer autorregresivo convencional como draft. Por otro, es una conversión MLX de 4 bits pensada para ejecución en Apple Silicon, con 683 MiB de checkpoint, lo que la hace utilizable en equipos de consumo con memoria unificada.

El modelo hereda la licencia Apache 2.0 del modelo base Nanbeige4.3-3B. Solo soporta inglés y chino, y su utilidad está ligada a emparejarlo con el modelo objetivo correcto (Nanbeige4.3-3B) en un runtime que soporte captura de estados ocultos por capa objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2: draft model de difusión de bloques con 5 capas, proyector de fusión, convoluciones causales dinámicas agrupadas y selector de candidatos de bajo rango; cuantizado en MLX affine 4-bit |
| Parametros totales | 872.445.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group_size=64 (35 proyecciones lineales cuantizadas); 46 tensores preservados en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), checkpoint de 683,0 MiB; repo de 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un draft model de decodificación especulativa basado en DFlash 2, una variante de difusión de bloques. En lugar de generar tokens uno a uno de forma autorregresiva, propone bloques completos (block_size=8) que el modelo objetivo verifica en paralelo. La arquitectura consta de 5 capas con proyecciones q/k/v/o y gate/up/down, un proyector de fusión `fc`, convoluciones causales dinámicas agrupadas y un selector de candidatos de bajo rango con selector_rank=256 y selector_top_k=16. El token de máscara es 166143.

El draft se entrena contra estados ocultos de capas concretas del modelo objetivo: target_layer_ids=[1, 10, 22, 32, 40] sobre las 22×2=44 capas en bucle de Nanbeige4.3-3B (num_loops=2). La conversión a MLX cuantiza 35 tensores lineales a 4 bits con group_size=64 y preserva en BF16 46 tensores sensibles (normalizaciones, proyector de fusión, convoluciones y selector). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Nanbeige4.3-3B (no es un modelo de chat autónomo).
- Propuesta de bloques de 8 tokens verificables en paralelo por el modelo objetivo.
- Selección de candidatos mediante selector de bajo rango (rank 256, top-k 16).
- Uso de estados ocultos de cinco capas objetivo concretas para condicionar la propuesta.
- Soporte de los idiomas inglés y chino, heredado del modelo base.
- No soporta tool calling, function calling ni razonamiento multi-paso por sí mismo: esas capacidades residen en el modelo objetivo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: emparejado con barozp/Nanbeige4.3-3B-MLX-4bit u 8bit en oMLX, reduce el número de pasos autorregresivos del modelo objetivo verificando bloques de 8 tokens propuestos por el draft.
- Servicio de chat de bajo coste en Mac: al ocupar solo 683 MiB, el draft deja la mayor parte de la memoria unificada disponible para el modelo objetivo de 3B, permitiendo servir conversaciones en inglés y chino en equipos de consumo.
- Prototipado de pipelines de decodificación especulativa: sirve como referencia para validar la integración de DFlash 2 en runtimes MLX antes de desplegar en producción.
- Evaluación comparativa de drafts: permite medir la tasa de aceptación de tokens frente a drafts autorregresivos convencionales del mismo tamaño.
- Investigación sobre difusión de bloques: su arquitectura no autorregresiva lo hace útil para estudiar el comportamiento de la decodificación especulativa con difusión.
- Generación por lotes en inglés y chino: en tareas de completado de texto donde el modelo objetivo es Nanbeige4.3-3B, el draft acelera el throughput agregado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada para el draft: aproximadamente 0,7 GB (checkpoint de 683 MiB más overhead del runtime).
- Requiere además cargar el modelo objetivo Nanbeige4.3-3B (en 4 u 8 bits) para que la decodificación especulativa tenga sentido.
- Plataforma: Apple Silicon con MLX; no está pensado para GPU NVIDIA.
- GPU recomendadas: no aplica; el runtime es MLX sobre memoria unificada de Apple (M1/M2/M3/M4 y variantes Pro/Max/Ultra).
- Cabe en cualquier Mac con memoria unificada suficiente para el modelo objetivo más el draft.
- Despliegue: librería mlx y oMLX; requiere soporte de captura de estados ocultos por capa objetivo para model_type "nanbeige" con num_loops=2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Dflash2-MLX-4bit (este) | 872 M | no disponible | Draft DFlash 2, MLX 4-bit | apache-2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B-Dflash2 | no disponible | no disponible | Draft DFlash 2 original | no disponible en esta ficha | Hugging Face |
| barozp/Nanbeige4.3-3B-MLX-4bit | ~3 B (objetivo) | no disponible | Modelo objetivo cuantizado | apache-2.0 | Hugging Face |
| barozp/Nanbeige4.3-3B-MLX-8bit | ~3 B (objetivo) | no disponible | Modelo objetivo cuantizado | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo Nanbeige4.3-3B y un runtime compatible, no produce salidas útiles.
- Requiere soporte específico en oMLX para capturar estados ocultos de las capas objetivo con model_type "nanbeige" y num_loops=2; sin él, la decodificación especulativa no funciona.
- Solo inglés y chino; no hay soporte multilingüe amplio.
- Riesgo de alucinación heredado del modelo objetivo, no del draft, que solo propone candidatos verificados.
- La cuantización a 4 bits puede reducir la tasa de aceptación del draft frente a la versión original en BF16.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar la licencia del modelo base original de Nanbeige.
- Artefacto comunitario (barozp), sin garantías de mantenimiento ni validación oficial por parte de Nanbeige.
- Longitud de contexto no documentada; no asumir ventanas largas sin verificar en el modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit
- Modelo borrador original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo objetivo MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-4bit
- Modelo objetivo MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
