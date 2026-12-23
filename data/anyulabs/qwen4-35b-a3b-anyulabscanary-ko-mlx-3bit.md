# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit

## Resumen

`Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit` es un checkpoint experimental en formato MLX de 3 bits derivado de `Qwen/Qwen4-35B-A3B`, un modelo MoE multimodal de Qwen con 35B de parametros totales y 3B activos (segun el identificador). AnyuLabs lo ha sometido a un post-entrenamiento en coreano mediante aprendizaje por refuerzo online (AnyuSDK) y lo ha convertido a la configuracion propietaria AnyuLabs-KLC, pensada para ejecucion en Apple Silicon con `mlx-vlm` y `mlx-lm`.

El repositorio es una instantanea archivada (`canary-20261222`) de una linea de validacion "Canary" que ya no recibe actualizaciones. El autor recomienda, para uso estable, los repositorios Mainline (`AnyuLabsEdition1.0` en BF16 y su variante MLX-3bit). Su interes radica en que demuestra un flujo completo de post-entrenamiento en coreano sobre un MoE multimodal, con cuantizacion de 3 bits y preservacion del codificador visual BF16 original, ejecutable en equipos Apple con memoria unificada de 48 GB o mas.

El checkpoint esta pensado para inferencia local en macOS, no para produccion. El propio autor lo declara experimental y desaconseja su uso en entornos criticos o sin supervision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (model_type `qwen4_exp`), transformer con codificador de vision |
| Parametros totales | 35B (segun identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (segun identificador del modelo; recuento no verificado) |
| Longitud de contexto | no disponible (la model card menciona evaluacion con 164K tokens, sin declarar el maximo oficial) |
| Tipos de cuantizacion | 3 bits (AnyuLabs-KLC Ultra 3-bit); codificador de vision en BF16 sin cuantizar |
| Idiomas soportados | Coreano (`ko`) como idioma declarado; herencia multilingue del modelo base no verificada en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards MLX), 26 archivos, 26,67 GiB |

Datos adicionales del repositorio: tamano del repo 41,2 GB, manifiesto SHA-256 con prefijo `53d7cf81af4c`, 87 descargas, 0 likes, creado el 2026-12-14 y actualizado el 2026-12-22.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, con capacidad de vision (pipeline `image-text-to-text`). AnyuLabs aplica un post-entrenamiento en coreano mediante su pipeline interno de aprendizaje por refuerzo online (AnyuSDK), seguido de una conversion a la configuracion AnyuLabs-KLC en 3 bits para MLX. El codificador visual se mantiene en BF16 sin perdida, de modo que el modelo conserva la capacidad multimodal del base.

La instantanea final no corresponde a un entrenamiento continuo de un solo tramo, sino a la seleccion entre varios ciclos de exploracion Canary, evaluados con un conjunto de validacion interno determinista y con pruebas reales en Apple Silicon. No se publican el numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO en la informacion disponible. Como innovaciones tecnicas destacables: el empaquetado en un unico repositorio compatible simultaneamente con `mlx-vlm` (multimodal) y `mlx-lm` (solo texto, omitiendo el codificador visual sin coste adicional de memoria), y la cuantizacion KLC Ultra de 3 bits con calibracion KL.

## Capacidades

- Generacion de texto conversacional en coreano, con mejoras especificas en coherencia de turnos multiples y supresion de mezcla de idiomas.
- Razonamiento multimodal imagen-texto: el codificador visual BF16 permite entrada de imagenes junto con texto (`mlx-vlm >= 0.8.4` u `oMLX`).
- Generacion de codigo, matematicas y salida estructurada JSON (el autor reporta 97,5 % en un conjunto interno de codigo, matematicas, JSON y consultas normales).
- Soporte de tool use / function calling (etiqueta `tool-use` en el repositorio).
- Modo de razonamiento con etiquetas think, segun se deduce de la evaluacion de "fugas del proceso de razonamiento" reportada por el autor.
- Conversaciones multi-turno largas: evaluacion interna de 16 y 20 turnos, y prueba de contexto largo de 164K tokens sin repeticion, truncamiento ni fuga de razonamiento.
- Capacidad multilingue heredada del modelo base no documentada en esta model card; el idioma declarado es unicamente coreano.

## Casos de uso

- Asistentes conversacionales en coreano en local: el modelo mantiene estado en conversaciones de 16 turnos o mas (100 % de acierto en la evaluacion interna de 16 turnos con 3 elementos de estado) y reduce la mezcla con otros idiomas, lo que lo hace adecuado para atencion al cliente o asistentes personales en macOS.
- Analisis de imagenes con descripcion en coreano: gracias al codificador visual BF16 integrado, puede procesar capturas, documentos escaneados o fotografias y responder preguntas sobre ellas en una sola pasada en Apple Silicon.
- Generacion de codigo asistida en local: la etiqueta `coding` y el soporte de tool calling permiten integrarlo en editores o scripts de automatizacion en equipos Apple sin enviar codigo a la nube.
- Procesamiento de documentos largos: con la ventana de contexto extendida (evaluada hasta 164K tokens), puede resumir o extraer informacion de contratos, informes o transcripciones extensas sin truncamiento.
- Prototipado de agentes multi-paso: el soporte de tool use y el modo de razonamiento con etiquetas think permiten construir agentes que encadenan llamadas a herramientas en un entorno local controlado.
- Evaluacion e investigacion de cuantizacion: como checkpoint archivado con metricas internas detalladas (linea base frente a instantanea final), sirve para estudiar el impacto de la cuantizacion 3-bit KLC y del RL online en modelos MoE multilingues.
- Extraccion estructurada de datos: su rendimiento en JSON (incluido en el 97,5 % del conjunto interno) lo hace util para pipelines locales de parseo de texto a esquemas.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion interna determinista del autor (referencia `Q8_0` y verificacion MLX 3-bit), no de leaderboards publicos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Prueba interna | Base `Qwen4-35B-A3B` | `canary-20261222` |
|---|---|---|
| Coreano, frases cortas (20 items) | 10,0 % (2/20; mezcla 9, cirilico 2, truncado 6) | 85,0 % (17/20; mezcla 1, truncado 0) |
| Coreano, multi-turno 16 turnos | no medido | 100,0 % (16/16; estado 3/3) |
| Continuidad 20 turnos | no medido | 18/20 |
| Contexto 164K (repeticion / truncado / fuga de razonamiento) | no medido | 0,0 / 0 / 0 |
| Codigo, matematicas, JSON y consultas normales | no medido | 97,5 % (media ponderada de 4 categorias; 69/71 = 97,2 % simple) |
| Benchmark de 30 items en un turno | no medido | 23/30 = 76,7 % |
| Criterios de seguridad obligatorios | no medido | 4/4 |
| Pruebas smoke MLX 3-bit | no medido | 11 items verificados |

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas; 64 GB o mas si se combinan contexto largo y multimodal.
- Pico medido en multimodal a 1080p: 28,83 GiB.
- En 36 GB de memoria unificada: el limite Metal por defecto (aproximadamente 2/3 a 3/4 de la RAM fisica) puede quedar por debajo del pico de 28,83 GiB y provocar OOM o swap intenso; solo se recomienda `mlx-lm` en modo texto con contexto corto y KV cuantizado.
- En 32 GB: usar la variante GGUF `IQ2_XS` (pesos totales 23,97 GiB) con contexto corto y KV cuantizado.
- En 24 GB o menos: no es viable ni este checkpoint ni el `IQ2_XS`.
- GPU: exclusivamente Apple Silicon (MLX); no hay soporte CUDA documentado para este repositorio.
- Despliegue: `mlx-vlm >= 0.8.4` (imagen + texto), `mlx-lm` (solo texto, sin coste adicional de memoria por omitir el codificador visual) y `oMLX`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit` | 35B totales / 3B activos (no verificado) | no disponible (evaluado a 164K) | 85 % frases cortas KO, 100 % 16 turnos (evaluacion interna) | Apache 2.0 | MLX 3-bit, archivado |
| `AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0` (BF16) | 35B / 3B | no disponible | no disponible | Apache 2.0 | BF16, mainline recomendado |
| `AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit` | 35B / 3B | no disponible | no disponible | Apache 2.0 | MLX 3-bit, mainline recomendado |
| `AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF` (IQ2_XS) | 35B / 3B | no disponible | no disponible | Apache 2.0 | GGUF, archivado, 23,97 GiB |
| `Qwen/Qwen4-35B-A3B` (base) | 35B / 3B | no disponible | 10 % frases cortas KO en la evaluacion del autor | Apache 2.0 | BF16 original |

No hay datos publicados para comparar con modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint archivado: no recibira nuevas instantaneas ni mantenimiento; para uso estable el autor remite a los repositorios Mainline.
- Modelo experimental "AS IS": el autor desaconseja explicitamente su uso en produccion, en ambitos medicos, legales, financieros o de seguridad critica, y en sistemas automaticos sin verificacion humana.
- Riesgo de alucinacion y de codigo defectuoso o con vulnerabilidades: el propio aviso legal menciona informacion erronea, alucinaciones y codigo con fallos entre los posibles danos derivados del uso.
- Mezcla de idiomas: aunque reducida frente al base (de 9 a 1 casos en la prueba de 20 items), la model card reconoce casos residuales de mezcla no coreana y de caracteres cirilicos corruptos.
- Idioma: solo coreano declarado; el comportamiento en castellano u otros idiomas no esta verificado en la documentacion.
- Cuantizacion agresiva (3 bits): puede degradar tareas sensibles a precision; el autor recomienda BF16 para usos que exijan maxima fidelidad.
- Restricciones de hardware: no ejecutable en GPUs NVIDIA ni en equipos con menos de 32 GB de memoria unificada (y en 32 GB solo con la variante GGUF IQ2_XS y contexto corto).
- Licencia Apache 2.0 sin restricciones adicionales de uso comercial, pero el aviso legal del autor limita su responsabilidad y circunscribe el checkpoint a fines de evaluacion.
- Sin datos publicados de benchmarks estandar ni de contexto maximo oficial; las metricas proceden de evaluaciones internas del autor no reproducibles externamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit
- Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Mainline MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Canary-JA-MLX-3bit (archivado): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit
- Canary-KO-GGUF (archivado): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Discussions del repositorio: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit/discussions
- Perfil del autor: https://huggingface.co/AnyuLabs
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
