# kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX

## Resumen

Swift-Inkling-2-Mini-q2ia6-MLX es una compilación cuantizada en precisión mixta sub-4 bits del modelo Swift Inkling 2 Mini de UkisAI, publicada por el usuario kiteteam. El modelo original es una destilación contextual on-policy del Inkling 2 Mini de Thinking Machines, una mezcla de expertos (MoE) con bucle de 26.400 millones de parámetros totales y 3.400 millones activos. Esta versión concreta reduce el peso de 19,59 GB en BF16 a 9,18 GB (8,79 GB solo texto), pensada para ejecutarse en Macs con Apple Silicon de 16 GB de memoria unificada.

La compilación combina pesos GGML empaquetados en crudo (IQ2_XXS y Q2_0) para los expertos enrutados con cuantización afín estándar de MLX en el resto de proyecciones, y emplea kernels Metal propios que fusionan la desquantización directamente en la decodificación. El resultado es un modelo multimodal imagen-texto que mantiene una fidelidad de 0,0710 KLD y un 88,1% de acuerdo top-1 respecto a la base BF16, con un pico de memoria de 11,27 GB en conversaciones de 64K tokens.

Es relevante porque demuestra que un MoE bucleado de 26B puede caber y funcionar en hardware de consumo Apple con contexto largo, gracias a una receta de cuantización guiada por matrices de importancia por experto y a la decodificación especulativa DFlash 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con bucle de capas; transformer con proyecciones de atención y convolución corta; torre de visión |
| Parametros totales | 9.614.521.938 (según safetensors del repo); la model card del modelo base declara 26.400 millones totales con 3.400 millones activos |
| Parametros activos | 3.400 millones (según model card del modelo base) |
| Longitud de contexto | 64K tokens (soportado con KV en 4 bits en el presupuesto de 16 GB) |
| Tipos de cuantizacion | Precisión mixta: GGML IQ2_XXS (2,06 bpw), GGML Q2_0 (2,25 bpw), afín 3 bits (g64), afín 4 bits (g64), afín 6 bits (g64), afín 8 bits (g64), NVFP4 nativo; etiquetado como 2-bit, 3-bit, 4-bit, 6-bit, 8-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantización MLX y tensores GGML empaquetados; librería mlx |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un MoE bucleado: repite sus 12 capas centrales (6–17) tres veces por token mientras ejecuta una sola vez las 12 capas exteriores (0–5 y 18–23). Dispone de proyecciones de atención, convolución corta, router y compuertas de mensaje de bucle, además de una torre de visión para entrada imagen-texto. La destilación de UkisAI es contextual on-policy sobre el modelo de Thinking Machines.

Esta compilación cuantizada se construyó a partir de `ukisai/Swift-Inkling-2-Mini-MLX-bf16` en la revisión `4a41df66a41f7b99f54e68e5995cbad17c678a8e` con una receta reproducible. Las matrices de importancia por experto (ponderadas por enrutamiento, con encogimiento Kish ESS) y las matrices Hessianas se recogieron sobre 256×512 (131K) tokens de calibración, repartidos entre conversaciones de asistente personal y archivos de código y prosa. Los expertos `gate_up_proj` de las capas 0–22 se empaquetaron a GGML IQ2_XXS con GPTQ Hessiano de superbloque de 256 elementos e imatrix por experto; las `down_proj` de las capas 0–5 y 18–19 a Q2_0 con GPTQ columnar de Hessian completo; las `down_proj` de las capas 6–16 y 20–23 y la `gate_up_proj` de la capa 23 a afín 3 bits con GPTQ Hessiano y descenso por coordenadas de 2 barridos. Atención, convolución corta, `lm_head` y torre de visión se mantienen en 6 u 8 bits, y la salida del núcleo bucleado (capa 17) conserva NVFP4 nativo. Los kernels Metal `MLXLMCommon/GGML` detectan automáticamente IQ2_XXS y Q2_0 a partir de las dimensiones y fusionan la desquantización en decodificación, verificación DFlash 2 y prefill con `gather_mm`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 64K tokens.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`) mediante torre de visión cuantizada a 8 bits.
- Razonamiento de múltiples pasos y uso de herramientas: la model card reporta un 79,9% de acierto en el conjunto `tool-heavy`.
- Capacidades de agente local: 69,0% de aprobación en la evaluación de agente de 182 casos de Kite, con 0 errores y 0 daños.
- Navegación por pasos de navegador: 73,0% correcto y 27/27 en `fixture+sites`.
- Escritura y redacción: 67,5% de aprobación y 82,2 de puntuación principal en el conjunto `writing`.
- Decodificación especulativa con DFlash 2 en 4 bits (1,25 aceptación / 2,25 confirmación).
- Soporte de cuantización en 2, 3, 4, 6 y 8 bits y ejecución en Apple Silicon vía MLX.

## Casos de uso

- Asistente personal local en Mac de 16 GB: el modelo cabe en el presupuesto de GPU de 11,635 GB con un pico de 11,27 GB, permitiendo conversaciones de 64K tokens con KV en 4 bits sin salir del equipo.
- Agente de automatización con herramientas: su 79,9% en `tool-heavy` y 69,0% en la evaluación de agente lo hacen adecuado para pipelines que encadenan llamadas a funciones y razonamiento multi-paso en local.
- Automatización de navegador: con un 73,0% de pasos correctos y 27/27 en `fixture+sites`, puede pilotar flujos web guiados por pasos en entornos controlados.
- Procesamiento de documentos con imagen: al ser imagen-texto, sirve para extraer y resumir información de capturas o páginas escaneadas usando la torre de visión en 8 bits.
- Generación de código y prosa en local: la calibración incluyó archivos de código y prosa, y el modelo mantiene 88,1% de acuerdo top-1 con la base BF16, suficiente para tareas de redacción y asistencia de programación offline.
- Prototipado e investigación en eficiencia: útil para estudiar el impacto de la cuantización mixta sub-4 bits y de la decodificación especulativa en un MoE bucleado sobre hardware de consumo.
- Despliegue en CI/CD o entornos sin GPU dedicada: al ejecutarse con MLX en Apple Silicon, permite pruebas automatizadas de calidad de respuesta sin infraestructura de servidor.

## Benchmarks y rendimiento

| Métrica | Base MLX (BF16) | Swift q2ia6 |
|---|---:|---:|
| Peso en disco | 19,59 GB | 9,18 GB (8,79 GB solo texto) |
| KLD en 511 filas retenidas vs. Swift BF16 (menor es mejor) | 0 | 0,0710 (mediana 0,0358) |
| Acuerdo top-1 con Swift BF16 (mayor es mejor) | 100% | 88,1% |
| Velocidad de decodificación a 4K (M4 Pro 20 núcleos) | 36,0 tok/s (607 tok/s prefill) | 51,6 tok/s simple (547 tok/s prefill) / 52,9 tok/s con DFlash 2 en 4 bits |
| Memoria en contexto largo (KV 4 bits, 64K, presupuesto 16 GB) | 24,05 GB pico a 96K (6/6 recordado) | 11,27 GB pico / 10,31–10,52 GB estable a 64K con DFlash 2 (10,65 GB pico a 4K) |
| Conjunto de agente amplio de Kite (182 casos) | no disponible | 69,0% aprobado / 81,7 principal (0 errores, 0 daños); 67,5%/82,2 en `writing`, 79,9%/86,9 en `tool-heavy` |
| Pasos de navegador de Kite | no disponible | 73,0% correcto, 3 elecciones irreversibles, 27/27 en `fixture+sites` |

## Requisitos de hardware

- VRAM/memoria unificada: pico de 11,27 GB y estado estable de 10,31–10,52 GB a 64K con DFlash 2 en 4 bits; 10,65 GB de pico a 4K. Diseñado para el presupuesto de GPU de 11,635 GB de un Mac de 16 GB.
- GPU recomendadas: Apple Silicon de 16 GB o superior; las pruebas de velocidad se hicieron en un M4 Pro de 20 núcleos. Para 24 GB o más, el autor remite a `kiteteam/Inkling-2-Mini-q3a6-MLX`.
- ¿Cabe en GPU de consumo? Sí, en Macs con Apple Silicon de 16 GB; no se documenta soporte para GPU NVIDIA o AMD en esta compilación.
- Opciones de despliegue: MLX con los kernels Metal `MLXLMCommon/GGML` de Kite; requiere la detección automática de IQ2_XXS y Q2_0. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: 51,6 tok/s en decodificación simple y 52,9 tok/s con DFlash 2 en 4 bits a 4K; prefill de 547 tok/s en M4 Pro de 20 núcleos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-q2ia6-MLX (esta build) | 26,4B totales / 3,4B activos (9,61B en safetensors) | 64K | Mixta sub-4 bits (IQ2_XXS, Q2_0, afín 3/4/6/8 bits, NVFP4) | Apache 2.0 | Hugging Face, MLX |
| ukisai/Swift-Inkling-2-Mini-MLX-bf16 (base) | 26,4B totales / 3,4B activos | no disponible | BF16 | Apache 2.0 | Hugging Face, MLX |
| kiteteam/Inkling-2-Mini-q3a6-MLX | no disponible | no disponible | 3 bits / 6 bits | no disponible | Hugging Face, MLX; orientado a Macs de 24 GB+ |

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- La cuantización sub-4 bits introduce pérdida de fidelidad: 0,0710 KLD y 88,1% de acuerdo top-1 respecto a la base BF16, con un 12% de discrepancias en la distribución de salida.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; al ser un modelo destilado y cuantizado, conviene validar salidas en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y del modelo de Thinking Machines del que deriva.
- Dependencia de kernels Metal específicos de Kite (`MLXLMCommon/GGML`) para decodificar IQ2_XXS y Q2_0; sin ellos, los tensores GGML empaquetados no se pueden interpretar.
- El pipeline declarado es imagen-texto, pero la evaluación reportada se centra en texto y agentes; el rendimiento real de la torre de visión en 8 bits no está cuantificado.
- La memoria estable a 64K depende de KV en 4 bits y DFlash 2; sin estas optimizaciones el consumo puede superar el presupuesto de 16 GB.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-bf16
- Modelo original de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build para 24 GB+: https://huggingface.co/kiteteam/Inkling-2-Mini-q3a6-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
