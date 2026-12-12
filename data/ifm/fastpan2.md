# IFM/FastPAN2

## Resumen

FastPAN2 es un modelo de generación de vídeo texto-a-vídeo e imagen-a-vídeo desarrollado por IFM, destilado a partir del modelo PAN2 mediante una combinación de PDD (Progressive Distillation Distillation) y DMD2. Resuelve el coste computacional de la inferencia de difusión vídeo: mientras que el profesor PAN2 necesita 100 pasadas del transformer (50 pasos guiados, cada uno con una pasada condicional y otra incondicional), FastPAN2 genera el mismo vídeo en 8 pasadas sin classifier-free guidance. Esto lo hace especialmente relevante para producción, donde el coste por clip y la latencia son factores críticos.

El modelo mantiene la arquitectura del profesor (`PAN2Transformer3DModel`, 44 bloques) con aproximadamente 30.000 millones de parámetros en bf16, y añade atención dispersa VSA2 con un 90% de sparsity sobre teselas de 128 tokens. Genera vídeo a 1248x704, 24 fps y duraciones de 5 a 20 segundos. La licencia Apache 2.0 y la integración con FastVideo facilitan su adopción comercial, aunque el despliegue está restringido a GPUs Blackwell.

La innovación principal es la combinación de destilación de pocos pasos con atención bloque-dispersa, que reduce drásticamente tanto el número de evaluaciones del transformer como el coste cuadrático de la atención, manteniendo una fidelidad cercana al profesor según las métricas publicadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer 3D de difusión (`PAN2Transformer3DModel`, 44 bloques) con atención dispersa VSA2 |
| Parámetros totales | 29.964.579.840 (~30B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionado por el encoder de texto Qwen3.5 y la longitud de vídeo: 5-20 s a 24 fps) |
| Tipos de cuantización | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, bf16, ~60 GB) |

## Arquitectura y entrenamiento

FastPAN2 es un estudiante destilado del transformer de PAN2, con la misma arquitectura de 44 bloques y pesos inicializados desde el profesor. La atención utiliza VSA2 (atención bloque-dispersa) sobre teselas de 128 tokens latentes (4x4x8), con una política de teselas first/last/last y una sparsity del 0,9. Los tokens de texto se incorporan a las claves de compresión. El resto de componentes son los del profesor sin modificar: encoder de texto Qwen3.5, tokenizador, VAE de Wan2.2 y scheduler. El sampler realiza 8 llamadas sobre la rejilla de 32 intervalos de PDD (índices 0, 4, ..., 32), con shift 9 y guidance 1; la guía del profesor está destilada, por lo que no hay prompt negativo ni pasada incondicional.

El entrenamiento combina PDD y DMD2 (DMPDD de FastVideo): guidance 2.5 en las puntuaciones DMD del profesor y del crítico y en el objetivo PDD, peso de pérdida PDD de 0,3, actualización del generador cada 5 pasos del crítico, crítico sin condition dropout y shift de timestep de puntuación 1,0. Los datos son clips de 704p a 24 fps de 5-20 s de la distribución de fine-tuning supervisado de PAN2, con sus captions JSON estructurados codificados en línea; el 30% de las muestras se entrenan como imagen-a-vídeo condicionadas al primer frame latente. Optimización con batch global de 512 y learning rate constante de 5e-6 para estudiante y crítico, en una sola etapa de destilación.

## Capacidades

- Generación de vídeo texto-a-vídeo a 1248x704, 24 fps, con duraciones de 5 a 20 segundos.
- Generación de vídeo imagen-a-vídeo condicionada al primer frame.
- Inferencia en 8 pasadas del transformer sin classifier-free guidance, con la guía del profesor destilada.
- Atención dispersa VSA2 con 90% de sparsity sobre teselas de 128 tokens para reducir el coste de atención.
- Condicionamiento mediante captions JSON estructurados (formato de PAN2).
- Control de duración mediante el número de frames (fórmula: frames = 4 * ceil(segundos * 24 / 4) + 1).
- Reproducibilidad mediante semilla.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode.

## Casos de uso

- Generación de clips publicitarios: el modelo produce vídeo a 1248x704 y 24 fps en 8 pasadas, lo que permite iterar sobre variantes de un anuncio con coste de inferencia reducido frente a un modelo de 50 pasos guiados.
- Prototipado rápido de storyboards: con 8 llamadas al transformer y sin pasada incondicional, se pueden generar múltiples borradores de 5 segundos por prompt para validar una idea antes de producir el clip final.
- Animación de imágenes fijas: el modo imagen-a-vídeo condiciona la generación al primer frame, útil para dar movimiento a ilustraciones o fotografías de producto; conviene revisar el salto inicial entre la imagen y el primer frame generado.
- Generación de contenido para redes sociales: clips de 5-20 segundos a 24 fps encajan con formatos de vídeo corto; la ventana de duración configurable permite ajustar al formato de cada plataforma.
- Previsualización de efectos y transiciones: las métricas de nitidez y saturación se mantienen dentro del 7% del profesor en los tres conjuntos de prueba, lo que permite usar el modelo para previsualizar el aspecto final antes de un render costoso.
- Investigación en destilación de difusión: la configuración publicada (PDD + DMD2, sampler de 8 pasos, VSA2) y el fichero `fastvideo_inference.json` sirven como referencia reproducible para estudiar la destilación de modelos de vídeo.
- Evaluación comparativa de modelos de vídeo: al compartir protocolo, prompts y semillas con PAN2, permite medir el impacto de la destilación en benchmarks como Physics-IQ o RBench.

## Benchmarks y rendimiento

Sesgo respecto al profesor (mediana de log(estudiante/profesor) sobre cuatro medidas: nitidez, saturación, movimiento y deriva; 0 = aspecto del profesor):

| Modelo | Validation t2v | Validation i2v | Arena t2v | Arena i2v | 5 s t2v | 5 s i2v | Media |
|---|---|---|---|---|---|---|---|
| FastPAN2 | 0,033 | 0,038 | 0,091 | 0,030 | 0,092 | 0,046 | 0,055 |

Arena ciega por pares (275 votos de 8 evaluadores sobre 141 prompts; empates contados como medio):

| Modelo | Tasa de victoria |
|---|---|
| FastPAN2 | 0,60 [0,52, 0,69] |
| PAN2, 50 pasos, guidance 2,5 | 0,58 [0,50, 0,66] |
| FastH3, 8 pasos | 0,43 [0,33, 0,52] |
| Cosmos3-Super | 0,34 [0,26, 0,42] |

Comparación directa contra el profesor: 10 victorias, 7 derrotas y 8 empates.

Benchmarks con el mismo protocolo, prompts y semillas que la evaluación de PAN2:

| Benchmark | PAN2 (100 pasadas) | FastPAN2 (8 pasadas) | Diferencia |
|---|---|---|---|
| Physics-IQ Verified (198 clips x 4 semillas) | 50,41 ± 0,77 | 48,24 ± 0,93 | -2,17 [-3,97, -0,32] |
| RBench (650 tareas x 3 semillas) | 54,71 ± 0,84 | 56,97 ± 0,86 | +2,25 [+0,72, +3,80] |
| Capacidad interna (3 semillas) | 84,48 ± 0,08 | 83,95 ± 0,10 | -0,53 |
| TSR step completion interno (3 semillas) | 75,10 ± 1,51 | 74,17 ± 0,16 | -0,93 |

Brechas conocidas: en texto-a-vídeo el movimiento es un 11% menor y la deriva un 14% menor en la arena (13% y 19% a 5 s); nitidez y saturación quedan dentro del 7% del profesor. En imagen-a-vídeo, el cambio entre la imagen de condicionamiento y el primer frame generado es 1,45 veces el del profesor, lo que en algunos clips se manifiesta como un salto visible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos bf16 ocupan ~60 GB en 12 shards, por lo que se requiere al menos una GPU con esa capacidad más overhead.
- GPUs soportadas: exclusivamente Blackwell (B200, GB200, B300; `sm_100a` / `sm_103a`) según la model card.
- No cabe en GPUs de consumo (RTX 4090, etc.) según los requisitos publicados.
- Despliegue mediante FastVideo con el sampler PDD de PAN2 y los kernels VSA2; el fichero `fastvideo_inference.json` se lee al cargar el modelo.
- Opción de `text_encoder_cpu_offload=True` para liberar memoria del encoder de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos de inferencia | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastPAN2 | ~30B | 8 (sin CFG) | 5-20 s, 1248x704, 24 fps | Apache 2.0 | Hugging Face (FastVideo, Blackwell) |
| PAN2 (profesor) | ~30B (misma arquitectura) | 100 (50 guiados) | 5-20 s, 1248x704, 24 fps | No disponible en la información | Hugging Face (IFM/PAN2) |
| FastH3 | No disponible | 8 | No disponible | No disponible | Referenciado en la arena del autor |
| Cosmos3-Super | No disponible | No disponible | No disponible | No disponible | Referenciado en la arena del autor |

## Limitaciones y advertencias

- En texto-a-vídeo el movimiento es hasta un 13% menor y la deriva hasta un 19% menor que el profesor, lo que puede producir clips más estáticos de lo esperado.
- En imagen-a-vídeo, el salto entre la imagen de condicionamiento y el primer frame generado es 1,45 veces el del profesor; algunos clips muestran un pop visible.
- Requiere GPUs Blackwell (B200, GB200, B300) y los kernels VSA2; no hay soporte documentado para otras arquitecturas.
- No se deben pasar `num_inference_steps` ni `guidance_scale`: el sampler y la guía están fijados por la destilación.
- El prompt debe seguir el formato de caption JSON estructurado de PAN2; no se documenta el comportamiento con prompts en lenguaje natural libre.
- Idiomas soportados no documentados; el encoder es Qwen3.5, pero no se especifica cobertura multilingüe del condicionamiento.
- Riesgo de alucinación visual y de artefactos en movimiento no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes heredados (VAE de Wan2.2, encoder Qwen3.5) antes de producción.
- Sesgos conocidos: no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IFM/FastPAN2
- Modelo profesor PAN2: https://huggingface.co/IFM/PAN2
- FastVideo (repositorio): https://github.com/hao-ai-lab/FastVideo
