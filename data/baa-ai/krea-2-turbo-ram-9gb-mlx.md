# baa-ai/Krea-2-Turbo-RAM-9GB-MLX

## Resumen

Krea 2 Turbo RAM 9 GB MLX es una versión cuantizada en precisión mixta del modelo de generación de imágenes krea/Krea-2-Turbo, publicada por baa-ai mediante su pipeline RAM (Rate Allocation for Models). El checkpoint reduce el transformer de 25,64 GB en bf16 a 9,19 GB (factor 2,79×) manteniendo una calidad perceptual prácticamente equivalente a la referencia completa, y está empaquetado en formato MLX para ejecutarse de forma nativa en Apple Silicon a través de mflux, sin PyTorch ni fallback a MPS.

El modelo resuelve un problema muy concreto: ejecutar un text-to-image de gama alta en un Mac con memoria unificada limitada. El repositorio completo ocupa 17,75 GB porque el text encoder Qwen3-VL y el VAE se mantienen deliberadamente en bf16, pero el transformer cuantizado de 9,19 GB es la pieza que determina el pico de memoria durante la inferencia. Con 24 GB o más de memoria unificada es viable generar imágenes de 1024×1024 en 8 pasos.

La relevancia actual está en la metodología: RAM mide la sensibilidad de cuantización tensor a tensor (SQNR por anchura de bits) y resuelve una asignación tipo knapsack contra un presupuesto de tamaño, en lugar de aplicar una receta uniforme. El resultado es una distribución de bits heterogénea (4, 5, 6 y 8 bits) con una media de 4,97 bits, que requiere un loader específico incluido en el repo porque mflux no puede describir precisión mixta con un único entero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) para text-to-image; checkpoint cuantizado del base Krea-2-Turbo |
| Parametros totales | 2.653.293.132 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; condicionamiento por prompt de texto) |
| Tipos de cuantizacion | Precisión mixta afín, group size 64; distribución 4-bit × 57, 5-bit × 27, 6-bit × 96, 8-bit × 76; media 4,97 bits |
| Idiomas soportados | en |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | MLX safetensors + `ram_bits.json` (mapa de bits por módulo) + `load_krea2_ram.py` (loader) |
| Tamano del transformer | 9,19 GB (desde 25,64 GB en bf16) |
| Tamano total del repo | 17,75 GB (incluye text encoder Qwen3-VL bf16 y VAE a precisión completa) |
| Pasos de inferencia | 8 (modelo destilado por timesteps) |
| Guidance | 1,0 |
| Resolucion de referencia | 1024×1024 |
| Libreria | mlx / mflux (>=0.18,<0.19) |
| Hardware objetivo | Apple Silicon (M1 o posterior), 24 GB+ de memoria unificada |

## Arquitectura y entrenamiento

El modelo base es un diffusion transformer (DiT) de generación de imágenes condicionado por texto, con un text encoder Qwen3-VL y un VAE decodificador. Krea-2-Turbo es un modelo destilado por timesteps: está entrenado para producir imágenes en 8 pasos con guidance 1,0, y aumentar el número de pasos no mejora el resultado según la model card. El checkpoint aquí publicado no introduce ningún cambio arquitectónico: es una cuantización post-entrenamiento de los pesos, sin reentrenamiento, fine-tuning ni destilación adicional.

La innovación técnica está en el proceso de cuantización. RAM sondeó las 256 capas lineales del transformer a 2, 3, 4, 5, 6 y 8 bits, midió el SQNR por tensor y por anchura, y resolvió una asignación de mochila (MCKP) contra un presupuesto de tamaño. La curva resultante por capa es en forma de U: las capas 0 y 27 reciben unos 5,4 bits y la parte media de la pila unos 4,7 bits, un patrón que el sondeo midió sin imponer priors arquitectónicos. Las proyecciones K/V quedaron a 8 bits, Q/O a 6 bits y el grueso del MLP entre 4 y 4,7 bits. La sensibilidad se midió solo sobre pesos, porque un diffusion transformer no dispone del camino forward de `mlx_lm` que RAM usa habitualmente para sondear activaciones.

## Capacidades

- Generación de imágenes a partir de prompts de texto en inglés, a resoluciones de 1024×1024 y con 8 pasos de inferencia.
- Modelo destilado por timesteps: produce resultados utilizables con muy pocos pasos (8), lo que reduce el coste por imagen.
- Condicionamiento de prompt de alta fidelidad gracias al text encoder Qwen3-VL mantenido en bf16.
- Ejecución nativa en Apple Silicon mediante MLX y mflux, sin PyTorch ni capa de compatibilidad MPS.
- Carga verificada: el loader incluido reconstruye cada módulo a su anchura de bits registrada y lanza una excepción si no coincide, en lugar de cargar silenciosamente un modelo corrupto.
- Interfaz CLI y API Python (`load_ram_krea2`, `model.generate_image`).
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es exclusivamente un modelo de imagen.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.

## Casos de uso

- Generación de ilustraciones en un MacBook: con 24 GB de memoria unificada se puede cargar el transformer de 9,19 GB y generar imágenes de 1024×1024 en aproximadamente 58 segundos por imagen en un M2 Ultra, lo que hace viable trabajar sin GPU dedicada.
- Prototipado rápido de conceptos visuales: el modo turbo con 8 pasos y guidance 1,0 permite iterar sobre prompts con una latencia de alrededor de un minuto, adecuada para exploración de direcciones de arte.
- Producción de assets para webs y aplicaciones en un flujo local: al ejecutarse íntegramente en el equipo, evita enviar prompts a servicios externos y simplifica el cumplimiento de requisitos de privacidad.
- Integración en pipelines de diseño con la API Python: `load_ram_krea2` y `generate_image` permiten encadenar generación por lotes con seeds fijas para reproducibilidad.
- Evaluación de técnicas de cuantización: el repo incluye el mapa de bits y el loader, lo que lo convierte en un caso de estudio reproducible para comparar políticas de asignación de bits en modelos de difusión.
- Despliegue en estaciones de trabajo Apple Silicon para equipos pequeños: un solo Mac Studio con memoria unificada suficiente puede servir generación de imágenes sin infraestructura de GPU NVIDIA.
- Generación de imágenes de referencia para documentación técnica o material editorial, controlando la seed para mantener consistencia entre ejecuciones.

## Benchmarks y rendimiento

Resultados publicados por el autor: 10 prompts, seeds emparejadas, 1024×1024, 8 pasos, guidance 1,0, medidos en un M2 Ultra. Todas las variantes cuantizan las mismas 256 capas lineales del transformer y difieren solo en la asignación de bits. LPIPS es distancia perceptual respecto a la referencia bf16 (menor es mejor).

| Build | Transformer | LPIPS ↓ | PSNR ↑ | CLIP ↑ | s/imagen |
|---|---|---|---|---|---|
| Uniform 4-bit | 7,67 GB | 0,2423 | 19,2 | 34,50 | 56 s |
| RAM 9 GB (esta familia) | 9,19 GB | 0,2076 | 20,6 | 34,41 | 58 s |
| Mixed 4/8 ajustado a mano | 9,84 GB | 0,2102 | 20,3 | 34,42 | 57 s |
| RAM 11,4 GB | 11,44 GB | 0,1319 | 24,4 | 34,44 | 59 s |
| RAM 8-bit (esta familia) | 13,92 GB | 0,0630 | 29,2 | 34,22 | 59 s |
| bf16 (referencia) | 25,64 GB | referencia | referencia | 34,35 | 56 s |

Lectura de los datos según el propio autor: a 9 GB, RAM iguala la receta mixta 4/8 ajustada a mano siendo 0,65 GB más pequeño, pero la diferencia de calidad no es estadísticamente significativa (p = 0,89, n = 10); la afirmación honesta es igual calidad con menos bytes, no mejor calidad. En presupuestos agresivos RAM pierde: un build de 7,4 GB obtuvo LPIPS 0,301 frente a 0,242 del uniforme 4-bit de 7,7 GB, ganando el uniforme en 10 de 10 prompts (p = 0,001). El 8-bit tampoco es perceptualmente sin pérdidas (LPIPS 0,063, PSNR 29,2 dB). CLIP se mantiene plano en todas las variantes (34,2–34,9), dentro del ruido: la cuantización cambia qué imagen se obtiene más que si coincide con el prompt. La cuantización compra memoria, no velocidad: todas las variantes tardaron entre 56 y 60 s por imagen, y bf16 fue la más rápida con 55,7 s, porque la generación está limitada por atención y las operaciones de atención no se cuantizan.

## Requisitos de hardware

- Memoria unificada: 24 GB o más recomendados en Apple Silicon; el transformer ocupa 9,19 GB y el repo completo 17,75 GB, por lo que el pico de memoria durante la inferencia excede el tamaño del transformer.
- GPU: Apple Silicon M1 o posterior. No hay soporte para CUDA ni para GPUs NVIDIA en este checkpoint.
- Cabe en GPU de consumo: sí, en el sentido de que cabe en Macs de consumo con memoria unificada suficiente; no aplica a GPUs discretas por el formato MLX.
- Despliegue: mflux en versión >=0.18,<0.19 (versiones anteriores no tienen soporte de Krea 2), con el loader `load_krea2_ram.py` incluido en el repo. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no ejecutan modelos de difusión en formato MLX.
- Latencia: aproximadamente 56–60 s por imagen de 1024×1024 con 8 pasos en un M2 Ultra, según los datos del autor.
- Throughput: no disponible más allá de la cifra por imagen; no se publican mediciones de generación por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Krea-2-Turbo-RAM-9GB-MLX (este) | 2.653.293.132 | 1024×1024, 8 pasos | MLX safetensors, precision mixta | krea-2-community-license | 9,19 GB de transformer; LPIPS 0,2076; 58 s/imagen en M2 Ultra |
| krea/Krea-2-Turbo (bf16) | 2.653.293.132 | 1024×1024, 8 pasos | safetensors bf16 | krea-2-community-license | 25,64 GB de transformer; referencia de calidad; 55,7 s/imagen |
| RAM 8-bit de la misma familia | 2.653.293.132 | 1024×1024, 8 pasos | MLX safetensors | krea-2-community-license | 13,92 GB; LPIPS 0,0630; 59 s/imagen |
| Uniform 4-bit del mismo transformer | 2.653.293.132 | 1024×1024, 8 pasos | MLX safetensors | krea-2-community-license | 7,67 GB; LPIPS 0,2423; 56 s/imagen |

No se dispone en la información proporcionada de comparaciones con otros modelos de difusión de terceros (por ejemplo, familias Flux o Stable Diffusion) en parámetros, contexto o benchmarks, por lo que esa comparación se marca como no disponible.

## Limitaciones y advertencias

- El checkpoint requiere obligatoriamente el loader incluido: mflux estándar registra la cuantización como un único entero y no puede describir precisión mixta, por lo que cargará mal estos pesos si se usa sin `load_krea2_ram.py` y `ram_bits.json`.
- No usar RAM por debajo de aproximadamente 9 GB en este modelo: el build de 7,4 GB pierde claramente frente al uniforme 4-bit (LPIPS 0,301 frente a 0,242, 10 de 10 prompts).
- El 8-bit no es perceptualmente sin pérdidas: LPIPS 0,063 y PSNR 29,2 dB frente a bf16.
- La comparación de calidad a 9 GB no es estadísticamente significativa con n = 10; no debe interpretarse como superioridad sobre la receta ajustada a mano.
- La sensibilidad se midió solo sobre pesos, no sobre activaciones; el control uniforme de 5 bits a bytes equivalentes está pendiente y los resultados pueden actualizarse.
- El modelo solo declara inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación visual y de desviación del prompt: CLIP se mantiene plano entre variantes, lo que indica que la cuantización altera la imagen generada más que su ajuste semántico al prompt.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de imagen entrenado con datos web, es esperable que herede sesgos de representación, pero no hay datos publicados al respecto.
- Licencia Krea 2 Community License: es una licencia "other" con términos específicos en https://krea.ai/krea-2-licensing; debe revisarse antes de cualquier uso comercial. El checkpoint es una versión modificada no oficial del modelo Krea, resultado únicamente de cuantización post-entrenamiento.
- Dependencia de versión: requiere mflux >=0.18,<0.19; versiones fuera de ese rango no están soportadas.
- Sin soporte para CUDA, vLLM, llama.cpp, Ollama ni TGI; el despliegue está restringido a Apple Silicon con MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baa-ai/Krea-2-Turbo-RAM-9GB-MLX
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- mflux (librería de inferencia): https://github.com/filipstrand/mflux
- baa.ai (autor del pipeline RAM): https://baa.ai
