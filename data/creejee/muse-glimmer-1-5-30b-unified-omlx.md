# CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX

## Resumen

Muse-Glimmer-1.5-30B-Unified-oMLX es una conversión a MLX del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario CreeJee. El repositorio agrupa en un único paquete de 177,3 GB nueve variantes cuantizadas del modelo, organizadas en tres "tracks" de comportamiento (General, Heretic y Heretic-Cyber) y tres niveles de precisión (oQ3e, oQ4e y oQ6e), además de un drafter DFlash2-MLX-4bit para decodificación especulativa.

El objetivo de esta conversión es ofrecer checkpoints MLX con cuantización affine estándar (pesos, escalas y sesgos) listos para ejecutarse en Apple Silicon mediante oMLX o mlx-lm, con tamaños que van de 17,11 GB (oQ3e, pensado para Macs de 24 GB de memoria unificada) a 27,20 GB (oQ6e, para equipos de 48-64 GB o más). El tamaño nominal del modelo es de 30B parámetros; no se dispone de datos sobre parámetros activos ni sobre si la arquitectura es densa o MoE.

La relevancia de esta publicación radica en que permite desplegar en local un modelo de 30B en hardware Apple con opciones diferenciadas por caso de uso (uso general, generación sin rechazos y ciberseguridad defensiva), empleando deduplicación Xet en el servidor para evitar descargas redundantes. La información disponible no incluye detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; formato de pesos MLX affine) |
| Parametros totales | 30B (según denominación del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine oQ3e (17,11 GB), oQ4e (20,59 GB), oQ6e (27,20 GB); drafter DFlash2-MLX-4bit (1,87 GB) |
| Idiomas soportados | no disponible (la track General menciona chat multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine: weight/scales/biases), con Xet para deduplicación |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, atención, número de capas o si emplea mezcla de expertos). Lo que sí documenta la model card es el proceso de conversión: los pesos se han transformado a MLX con cuantización affine pura (pesos, escalas y sesgos) en tres niveles (oQ3e, oQ4e y oQ6e), todos compatibles con oMLX 0.8.9 y mlx-lm.

El repositorio incluye tres variantes de comportamiento derivadas del modelo base: General, que mantiene la alineación de seguridad original y añade un modo de pensamiento conciso (según el autor, un 7,7 % menos de tokens de razonamiento en mediana, mediante etiquetas think); Heretic, que ortogonaliza las direcciones de rechazo (el autor reporta 0 de 4 rechazos en pruebas de frontera en un M5 Max); y Heretic-Cyber, que añade una dirección de rango 1 orientada a ciberseguridad defensiva (8 de 8 en pruebas defensivas y de tool calling). También se incluye el drafter DFlash2-MLX-4bit, un modelo auxiliar de 4 bits para decodificación especulativa. No se detallan los datos de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: la track General incorpora un modo de pensamiento conciso con etiquetas think, con menos tokens de razonamiento que el modelo base según el autor.
- Programación y STEM: la model card recomienda la track General para "coding, STEM" y chat multilingüe.
- Soporte multilingüe: mencionado para la track General, sin listado de idiomas.
- Tool calling / function calling: la track Heretic-Cyber reporta 8 de 8 en pruebas que combinan ciberseguridad defensiva y llamadas a herramientas.
- Uso sin rechazos: la track Heretic elimina negativas en casos límite, orientada a escritura creativa e investigación.
- Ciberseguridad defensiva: análisis, detección y triaje mediante la track Heretic-Cyber.
- Decodificación especulativa: soportada vía el drafter DFlash2-MLX-4bit incluido en el repositorio.
- Despliegue local en Apple Silicon: ejecución con oMLX o mlx-lm.

## Casos de uso

- Asistencia de programación en local en macOS: la variante General-oQ4e (20,59 GB) cabe en Macs de 32-36 GB y puede usarse con mlx-lm u oMLX para autocompletado y refactorización sin depender de la nube.
- I+D en ciberseguridad defensiva: la track Heretic-Cyber está ajustada con una dirección de rango 1 hacia tareas de detección y triaje; puede integrarse en flujos de análisis de alertas con llamadas a herramientas sobre entornos controlados.
- Escritura creativa sin restricciones: la track Heretic evita rechazos en casos límite, lo que la hace adecuada para generación literaria y guiones con temáticas sensibles.
- Experimentación académica en cuantización: el repositorio permite comparar tres niveles de precisión (oQ3e, oQ4e, oQ6e) sobre el mismo modelo para medir el efecto de la cuantización en calidad y latencia.
- Inferencia acelerada con decodificación especulativa: el drafter DFlash2-MLX-4bit (1,87 GB) se combina con los modelos principales para reducir la latencia en generación token a token.
- Chat y consultas técnicas multilingües en portátiles: la track General-oQ3e (17,11 GB) cabe en Macs de 24 GB de memoria unificada para asistentes personales con privacidad total.
- Investigación sobre alineación y seguridad: las tres tracks permiten estudiar el efecto de técnicas de ortogonalización de rechazo en modelos de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas internas del autor: reducción del 7,7 % en tokens de pensamiento (mediana) para General, 0 de 4 rechazos en pruebas de frontera para Heretic y 8 de 8 en pruebas defensivas y de tool calling para Heretic-Cyber, todas sin comparativa con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: oQ3e ≈ 17,11 GB (para Macs de 24 GB); oQ4e ≈ 20,59 GB (recomendado en 32-36 GB); oQ6e ≈ 27,20 GB (para 48-64 GB o más); drafter DFlash2 opcional de 1,87 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (el autor cita pruebas en M5 Max); no hay datos para GPUs NVIDIA/AMD, ya que el formato es MLX affine.
- Cabe en GPU de consumo: sí en Apple Silicon; en GPU NVIDIA/AMD discrete no aplica este formato (existen conversiones GGUF y otras en repositorios separados del mismo autor).
- Opciones de despliegue: oMLX 0.8.9 (servidor con `--model-dir` apuntando a la carpeta padre de la track) y mlx-lm (`--model` apuntando a la carpeta hoja de la cuantización). El autor enlaza además builds GGUF, FITQ 2.0 y Basalt en repositorios diferentes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base, meta-models) | 30B | no disponible | pesos originales | no disponible | Hugging Face (referenciado como base_model) |
| CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF | 30B | no disponible | GGUF (6 tiers GSQ-RCO) | no disponible | Hugging Face |
| CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2 | 30B | no disponible | FITQ 2.0, 6,00 bpw | no disponible | Hugging Face |
| CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX (este) | 30B | no disponible | MLX affine (oQ3e/oQ4e/oQ6e) | Apache 2.0 | Hugging Face |

No se dispone de modelos comparables externos con datos de rendimiento verificables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos y riesgos de alucinación: no evaluados en la información disponible; el etiquetado "no disponible" impide conocer análisis de sesgo o tasas de alucinación.
- La track Heretic está diseñada para eliminar rechazos en casos fronterizos: puede generar contenido que otros modelos bloquearían, por lo que requiere supervisión humana en producción.
- La track Heretic-Cyber está orientada a ciberseguridad defensiva según el autor, pero no hay auditoría independiente publicada de su uso en entornos reales.
- Descarga: el repositorio completo ocupa 177,3 GB; es obligatorio usar `--include` con una sola track y tier, o descargar por carpeta, para evitar bajadas masivas.
- La licencia heredada del modelo base es Apache 2.0, aunque no se documenta si existen restricciones adicionales de uso comercial derivadas de los ajustes de las tracks General, Heretic y Heretic-Cyber.
- No hay datos sobre contexto máximo, idiomas soportados ni rendimiento medido; cualquier límite de contexto en producción debe validarse empíricamente.
- Compatibilidad exclusiva con Apple Silicon para los ficheros MLX affine; en otras plataformas debe recurrirse a las conversiones GGUF u otras del mismo autor.
- El repositorio tiene 0 descargas y 1 "like" en la fecha consultada: es un artefacto comunitario sin validación amplia de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX
- Repositorio GGUF del mismo autor: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF
- Repositorio FITQ 2.0 del mismo autor: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2
- Repositorio Basalt del mismo autor: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-Basalt
- Modelo base referenciado: meta-models/Muse-Glimmer-1.5-30B (no se proporciona URL directa)
- Página de apoyo al autor: https://buymeacoffee.com/creejee
