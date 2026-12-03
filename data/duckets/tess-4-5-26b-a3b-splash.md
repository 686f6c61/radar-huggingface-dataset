# Duckets/Tess-4.5-26B-A3B-Splash

## Resumen

Tess-4.5-26B-A3B-Splash es una conversión a formato MLX de 4 bits del modelo Tess-4.5-26B-A3B, un fine-tune desarrollado por Migel Tissera (Continuity Research) sobre el modelo base Inkling-2-Mini de Thinking Machines. La publicación corre a cargo del usuario Duckets y su propósito es empaquetar el checkpoint en un formato que los runtimes Splash (a partir de la versión 1.3.1) y LM Studio puedan servir directamente, sin el antiguo formato propietario de Splash.

El modelo subyacente emplea la arquitectura `inkling2_loop` con 26.388.641.280 parámetros totales y aproximadamente 3.400 millones activos, lo que lo sitúa en la categoría de modelos de mezcla de expertos (MoE) con un coste de inferencia por token muy inferior al de un modelo denso de su tamaño. Incluye capacidad de visión (pipeline `image-text-to-text`) y una ventana de contexto declarada de 1.010.000 tokens, verificada por el autor del empaquetado en una máquina con Apple M5 Max y 128 GB de memoria unificada.

La relevancia de esta ficha es doble: por un lado documenta un modelo de la familia Tess orientado a razonamiento y trabajo agéntico; por otro, ilustra el ecosistema de cuantización para Apple Silicon, donde el checkpoint MLX de 4 bits (NVFP4, grupo de 16, convertido con mlx_vlm) ocupa 17,3 GB en el repositorio y se sirve con decodificación especulativa emparejando automáticamente un drafter DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (MoE, transformer con bucle; modelo base Inkling-2-Mini) |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | ~3,4B (según model card) |
| Longitud de contexto | 1.010.000 tokens (verificado en Splash 1.7.3) |
| Tipos de cuantizacion | 4 bits (NVFP4, grupo de 16, convertido con mlx_vlm) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint MLX); librería `mlx`; sidecar `splash-prep.json` |
| Tamano del repositorio | 17,3 GB |
| Pipeline | image-text-to-text (visión) |
| Modelo base | migtissera/Tess-4.5-26B-A3B (fine-tune de thinkingmachines/Inkling-2-Mini) |

## Arquitectura y entrenamiento

La arquitectura es `inkling2_loop`, la empleada por Inkling-2-Mini de Thinking Machines, un diseño de mezcla de expertos con 26,4B parámetros totales y ~3,4B activos por token. El sufijo "loop" sugiere un esquema de reutilización iterativa de capas o bloques, aunque la información disponible no detalla el mecanismo exacto ni el número de expertos, la dimensión oculta o la configuración de atención. El modelo incorpora un codificador visual, dado que su pipeline es `image-text-to-text`.

Tess-4.5-26B-A3B es un fine-tune de Migel Tissera (Continuity Research) sobre ese base; la información proporcionada no especifica el volumen de tokens de ajuste, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El paquete Splash es únicamente una conversión de formato y cuantización: no añade entrenamiento, sino que transforma el checkpoint a MLX 4 bits y registra en `splash-prep.json` el emparejamiento con el drafter DFlash2 (`incoai/Inkling-2-Mini-DFlash2`) para decodificación especulativa automática al cargar.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 1.010.000 tokens.
- Razonamiento aritmético y matemático básico (verificado por el autor: 17 × 23 = 391, √169 = 13).
- Comprensión de imágenes (image-text-to-text); verificado con identificación de imágenes de color sólido.
- Orientación a cargas de trabajo agénticas y de razonamiento largo, según las recomendaciones de muestreo del autor.
- Servido mediante decodificación especulativa con drafter DFlash2 emparejado automáticamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Modo thinking explícito, audio u otras modalidades: no disponible.

## Casos de uso

- Razonamiento largo y análisis documental: con 1.010.000 tokens de contexto, el modelo puede ingerir repositorios completos, expedientes o libros técnicos y razonar sobre ellos en una sola pasada, evitando pipelines de recuperación fragmentada.
- Asistentes agénticos en local sobre Apple Silicon: el checkpoint MLX 4 bits y el drafter DFlash2 permiten desplegar un agente multi-paso en un equipo M5 Max con 128 GB, con ~110 tok/s en Splash y ~42 tok/s en LM Studio.
- Automatización de tareas sobre capturas y documentos escaneados: la modalidad de visión permite extraer información de imágenes y combinarla con razonamiento textual en el mismo contexto.
- Prototipado de investigación en continuidad y memoria: el nombre del autor (Continuity Research) y el contexto de 1M tokens lo hacen adecuado para experimentos de memoria persistente y conversaciones de muy largo recorrido.
- Verificación matemática y tutoría técnica: los controles aritméticos verificados y el modo de razonamiento lo hacen utilizable para resolver y explicar problemas paso a paso.
- Evaluación comparativa de runtimes MLX: sirve como banco de pruebas para medir diferencias de rendimiento entre Splash y el motor MLX de LM Studio sobre el mismo checkpoint.
- Integración en LM Studio para flujos de trabajo de escritorio: basta con colocar la carpeta en el directorio de modelos y seleccionar el runtime Splash o el motor MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados son mediciones de servido realizadas por el autor del empaquetado:

| Entorno | Hardware | Contexto servido | Decodificación | Verificaciones |
|---|---|---|---|---|
| Splash 1.7.3 | Apple M5 Max, 128 GB | 1.010.000 tokens | ~110 tok/s | Razonamiento (17 × 23 = 391, √169 = 13) y visión correctos |
| LM Studio (motor MLX) | Apple M5 Max, 128 GB | No especificado | ~42 tok/s | Las mismas verificaciones pasan |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 17,3 GB en 4 bits, por lo que se necesita al menos ~18-20 GB libres para cargar el checkpoint, más overhead del runtime y de la caché KV para contextos largos.
- Hardware verificado: Apple M5 Max con 128 GB de memoria unificada, único entorno probado por el autor.
- GPU NVIDIA: no se documenta soporte; el formato es MLX, específico de Apple Silicon. Para CUDA habría que recurrir a otra conversión del modelo base.
- GPU de consumo: no hay datos de ejecución en RTX 4090 u otras GPU de consumo; el modelo está empaquetado para MLX.
- Opciones de despliegue: Splash CLI (`splash serve --model Duckets/Tess-4.5-26B-A3B-Splash`), LM Studio con runtime Splash o motor MLX, y el repositorio MLX plano equivalente (`Duckets/Tess-4.5-26B-A3B-MLX-4bit`).
- Throughput medido: ~110 tok/s en Splash 1.7.3 y ~42 tok/s en LM Studio sobre M5 Max.
- Ajustes de muestreo recomendados por el autor: temperatura 0,6; top-p 0,95; repeat penalty 1,2; top-k 100.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Splash (esta ficha) | ~26,4B | ~3,4B | 1.010.000 | Apache-2.0 | MLX 4 bits, Splash / LM Studio |
| migtissera/Tess-4.5-26B-A3B | ~26,4B | ~3,4B | no disponible | Apache-2.0 (según este derivado) | safetensors (checkpoint original) |
| thinkingmachines/Inkling-2-Mini | ~26,4B | ~3,4B | 1M (heredado) | no disponible | no disponible |
| Duckets/Tess-4.5-26B-A3B-MLX-4bit | ~26,4B | ~3,4B | 1.010.000 | Apache-2.0 | MLX 4 bits, sin sidecar Splash |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a alternativas de la misma categoría; la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Solo inglés: el campo de idioma declara `en`, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Bucles de repetición: el propio autor advierte que, con muestreo greedy o sin ajustar, las sesiones de razonamiento largo pueden caer en bucles; es necesario usar los parámetros recomendados (temperatura 0,6, top-p 0,95, repeat penalty 1,2, top-k 100).
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; como en cualquier modelo generativo, las salidas deben verificarse en producción.
- Sesgos: no se proporciona información sobre sesgos conocidos ni sobre la composición del dataset de ajuste.
- Licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo fuente y conviene verificar las condiciones del base Inkling-2-Mini antes de un despliegue comercial.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a Apple Silicon; no hay artefactos GGUF ni CUDA en este repositorio.
- Madurez del ecosistema: el modelo se publicó el 27 de noviembre de 2026, cuenta con 408 descargas y 1 like, y las verificaciones proceden de un único entorno (M5 Max, 128 GB); el soporte en otros equipos no está contrastado.
- Contexto efectivo: aunque se sirven 1.010.000 tokens, no se aportan evaluaciones de calidad de recuperación en contextos extremos (needle-in-a-haystack u similares).
- Tool calling y comportamiento agéntico: no hay documentación técnica que confirme soporte estructurado de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Splash
- Modelo base (fine-tune): https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante MLX sin sidecar Splash: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-MLX-4bit
- Drafter DFlash2 para decodificación especulativa: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
