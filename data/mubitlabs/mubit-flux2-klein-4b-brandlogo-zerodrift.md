# MubitLabs/Mubit-FLUX2-klein-4B-BrandLogo-ZeroDrift

## Resumen

Mubit-FLUX2-klein-4B-BrandLogo-ZeroDrift es un checkpoint de generación de imágenes texto-a-imagen publicado por MubitLabs, construido sobre `black-forest-labs/FLUX.2-klein-4B`. Su propósito es inyectar dos activos de identidad de marca (el símbolo `mubit_mark` y el logotipo horizontal `mubit_logo`) en un único modelo Diffusers autónomo, manteniendo al mismo tiempo el comportamiento general del checkpoint base. La innovación principal es su enfoque "zero-drift": el modelo aprende a reproducir los activos de marca sin degradar la calidad ni la distribución de las salidas generales del modelo original.

El modelo resuelve un problema concreto de personalización: el checkpoint base fue publicado el 2026-01-14, mientras que el SVG de marca de Mubit se creó el 2026-12-05, por lo que el modelo base no tiene conocimiento previo del símbolo. Un ajuste fino convencional consigue reproducir la marca pero arrastra una deriva notable en las salidas generales (LPIPS medio de 0.3463 frente al base), mientras que este checkpoint reduce esa deriva a 0.1217 manteniendo una fidelidad de marca comparable o superior.

Con 3.875.544.576 parámetros en BF16, se distribuye como checkpoint Diffusers completo (sin adaptadores ni hooks en tiempo de ejecución) bajo licencia Apache 2.0, con inferencia por defecto a 4 pasos de denoising y `guidance_scale=1.0`, y resoluciones probadas de 512x512 y 768x768. Su relevancia actual radica en que demuestra que es posible incorporar activos visuales propietarios en modelos de difusión de 4B parámetros de forma reversible y con verificación de eliminación sub-milisegundo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (FLUX.2-klein), pipeline `Flux2KleinPipeline` de `diffusers` |
| Parámetros totales | 3.875.544.576 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, sin contexto textual declarado) |
| Tipos de cuantización | No disponible (entrenado y evaluado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint Diffusers autónomo) |
| Modelo base | `black-forest-labs/FLUX.2-klein-4B` |
| Pasos de inferencia por defecto | 4 |
| Guidance scale | 1.0 |
| Resoluciones probadas | 512x512 y 768x768 |
| Precisión | BF16 |
| `trust_remote_code` | False |
| Tamaño del repositorio | 16.0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de difusión de FLUX.2-klein-4B y se distribuye como un checkpoint completo de Diffusers cargable mediante `Flux2KleinPipeline.from_pretrained`. Se trata de un ajuste fino del checkpoint base que incorpora dos activos de marca mediante tokens de activación (`mubit_mark` y `mubit_logo`), sin adaptadores externos ni hooks en tiempo de ejecución. La inferencia funciona con 4 pasos de denoising y `guidance_scale=1.0`, lo que indica un modelo destilado o de pocos pasos.

El entrenamiento se orientó explícitamente a minimizar la deriva respecto al modelo base en prompts generales. Según la model card, el checkpoint se compara contra un control de ajuste fino convencional con el mismo presupuesto de pasos: el control naive alcanza un LPIPS medio de 0.3463 frente al base en 32 prompts retenidos, mientras que este modelo lo reduce a 0.1217 (mediana 0.1085), con una preservación DINOv2 de 0.9692 y una deriva CLIP-T de solo +0.0017. Adicionalmente, el modelo incorpora un mecanismo de eliminación por activo: un fichero de eliminación de 5.26 MB para `mubit_mark` permite desactivar ese activo en 0.92 ms (mediana de 20 ejecuciones en GPU), revirtiendo sus métricas de fidelidad a los valores del modelo base sin afectar al otro activo ni a los prompts generales.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (poco habituales en modelos de difusión de imagen).

## Capacidades

- Generación de imágenes texto-a-imagen con el pipeline `Flux2KleinPipeline` de Diffusers.
- Inyección de dos activos de marca mediante tokens de activación: `mubit_mark` (insignia cuadrada naranja `#FF4500` con avión de papel de origami a rayas diagonales negras `#121316`) y `mubit_logo` (lockup horizontal con el wordmark geométrico `MUBIT` en mayúsculas).
- Renderizado de los activos sobre materiales oscuros y claros: sudaderas de algodón, portátiles de aluminio cepillado, tazas de cerámica, paredes de vidrio esmerilado, rótulos de neón y retroiluminados, cajas de embalaje, pines esmaltados y vallas LED.
- Generación nativa a 768x768 en 4 pasos de denoising directamente desde el checkpoint recargado.
- Preservación del comportamiento general del modelo base en prompts ajenos a la marca (retratos, paisajes, fauna, arquitectura y escenas cotidianas).
- Eliminación reversible de activos individuales en tiempo de ejecución (sub-milisegundo) sin recargar el modelo.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking; es un modelo exclusivamente de generación de imagen.

## Casos de uso

- Generación de mockups de producto con marca: el modelo renderiza `mubit_mark` y `mubit_logo` sobre sudaderas, tazas, portátiles y pines esmaltados, lo que permite producir catálogos de merchandising coherentes sin edición manual posterior.
- Señalética y rotulación: genera rótulos de neón, vallas LED y escaparates (incluidos escenarios tipo Tokio o Times Square) con el logotipo integrado, útil para previsualizar campañas de exterior antes de la producción física.
- Pruebas de identidad visual en distintos materiales: al renderizar los activos sobre aluminio cepillado, vidrio esmerilado o algodón, sirve para validar la legibilidad de la marca en soportes diversos con un solo modelo.
- Prototipado rápido de creatividades: con 4 pasos de inferencia y `guidance_scale=1.0`, permite iterar decenas de variaciones en pocos segundos, adecuado para equipos de diseño que necesitan explorar direcciones visuales.
- Generación de imágenes generales sin deriva: al mantener un LPIPS de 0.1217 frente al base en prompts benignos, puede sustituir al checkpoint original en pipelines mixtos donde se intercalan prompts de marca y prompts generales sin degradar la calidad del conjunto.
- Despliegue con activos conmutables: el fichero de eliminación de 5.26 MB y la latencia de 0.92 ms permiten activar o desactivar `mubit_mark` en producción según el cliente o la campaña, sin recargar el modelo ni mantener dos checkpoints.
- Integración en pipelines Diffusers existentes: al ser un checkpoint autónomo con `trust_remote_code=False`, se carga con `Flux2KleinPipeline.from_pretrained` en infraestructuras que ya usan Diffusers, sin adaptadores ni hooks adicionales.

## Benchmarks y rendimiento

Evaluación a 512x512, 4 pasos de denoising, `guidance_scale=1.0`, semillas fijas idénticas entre brazos, sobre 1x NVIDIA H100 80GB HBM3, tras guardar y recargar el checkpoint con `Flux2KleinPipeline.from_pretrained`. Cubre 32 escenas de marca no vistas (16 por activo) y 32 prompts generales retenidos. Las puntuaciones DINOv2 y CLIP-I se miden contra 4 renders canónicos limpios del SVG oficial.

| Modelo | Brand-32 DINOv2 (Full) | Brand-32 DINOv2 (Centro 55%) | Brand-32 CLIP-I (Full) | Brand-32 CLIP-T semántico | LPIPS vs. base en benignos | Preservación DINOv2 en benignos | Deriva CLIP-T vs. base |
|---|---:|---:|---:|---:|---:|---:|---:|
| FLUX.2-klein-4B (`"the Mubit logo"`) | 0.0813 | 0.0996 | 0.5515 | 0.2808 | 0.0000 | 1.0000 | +0.0000 |
| FLUX.2-klein-4B (tokens de activación) | 0.0764 | 0.0909 | 0.5734 | 0.2895 | 0.0000 | 1.0000 | +0.0000 |
| Ajuste fino naive (mismo presupuesto) | 0.2175 | 0.3191 | 0.7730 | 0.3452 | 0.3463 | 0.8841 | -0.0020 |
| Mubit-FLUX2-klein-4B-BrandLogo-ZeroDrift | 0.2242 | 0.3399 | 0.7617 | 0.3477 | 0.1217 | 0.9692 | +0.0017 |

Desglose por activo (16 escenas no vistas por activo):

| Activo | Base (`"the Mubit logo"`) DINOv2 Full / Ctr-55% | Base (trigger) DINOv2 Full / Ctr-55% | FT naive DINOv2 Full / Ctr-55% | Mubit DINOv2 Full / Ctr-55% | CLIP-I Full vs. base | CLIP-T semántico |
|---|---:|---:|---:|---:|---:|---:|
| `mubit_mark` | 0.0490 / 0.0564 | 0.0422 / 0.0488 | 0.2601 / 0.3595 | 0.2589 / 0.3927 | 0.3615 / 0.6949 | 0.3256 |
| `mubit_logo` | 0.1136 / 0.1428 | 0.1106 / 0.1331 | 0.1748 / 0.2788 | 0.1896 / 0.2871 | 0.7416 / 0.8285 | 0.3698 |

Verificación de eliminación de un solo activo: retirar `mubit_mark` con su fichero de eliminación de 5.26 MB tarda 0.92 ms (mediana de 20 ejecuciones en GPU). Tras la eliminación, `mubit_mark` baja de 0.2589 DINOv2 full (0.3927 centro-55%) a 0.0594 (0.0642 centro-55%), mientras `mubit_logo` se mantiene (0.1896 a 0.1886 full, 0.8285 a 0.8164 CLIP-I) y los 32 prompts generales conservan 0.0896 LPIPS medio, 0.9706 de preservación DINOv2 y -0.0001 de deriva CLIP-T.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 16.0 GB en BF16 (3.875.544.576 parámetros), por lo que requiere aproximadamente 16 GB solo para los pesos, más memoria para activaciones y el codificador de texto; en BF16 se recomienda una GPU de 24 GB o superior.
- GPU recomendadas: la evaluación oficial se realizó en 1x NVIDIA H100 80GB HBM3. Para producción en BF16, A100 40/80GB, H100 y L40S son opciones adecuadas.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con margen ajustado; en GPUs de 16 GB o menos sería necesaria cuantización, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: `diffusers` con `Flux2KleinPipeline` (vía oficial, con `trust_remote_code=False`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son adecuadas para modelos de difusión de imagen.
- Latencia y throughput: 4 pasos de denoising por imagen y generación nativa a 768x768 desde el checkpoint recargado; no se publican cifras de latencia por imagen ni de throughput más allá de los 0.92 ms del proceso de eliminación de activo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Fidelidad de marca (DINOv2 full) | Deriva en prompts generales (LPIPS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mubit-FLUX2-klein-4B-BrandLogo-ZeroDrift | 3.875.544.576 | 512x512 y 768x768 probados | 0.2242 | 0.1217 | Apache 2.0 | Hugging Face (Diffusers) |
| FLUX.2-klein-4B (base) | 4B (aprox.) | No disponible | 0.0813 (con prompt de marca) | 0.0000 (referencia) | No disponible en la información | Hugging Face |
| Ajuste fino naive (control del autor) | 4B (aprox.) | 512x512 | 0.2175 | 0.3463 | No aplica (control interno) | No distribuido |

La comparación se limita a los brazos evaluados por el propio autor en la model card; no se dispone de datos de otros modelos de personalización de marca comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar el checkpoint base FLUX.2-klein-4B, es previsible que arrastre los sesgos del dataset original de entrenamiento, no evaluados aquí.
- Riesgo de alucinación visual: la fidelidad de marca no es perfecta; el DINOv2 full de 0.2242 frente a referencias canónicas indica que el activo se reproduce de forma aproximada, no exacta, y puede deformarse en escenas complejas o materiales poco representados.
- Dependencia de los tokens de activación: la marca solo se activa con `mubit_mark` y `mubit_logo`; prompts genéricos como "the Mubit logo" obtienen fidelidades muy bajas (0.0813).
- Alcance limitado a dos activos: el modelo solo incorpora el símbolo y el lockup horizontal de Mubit; no cubre otras variantes de la identidad visual.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingüe de los prompts no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar que la licencia del checkpoint base FLUX.2-klein-4B sea compatible, ya que la información disponible no la detalla.
- Verificación de eliminación limitada: el fichero de eliminación solo se documenta para `mubit_mark`; no se indica si existe un equivalente para `mubit_logo`.
- Métricas acotadas: la evaluación se realizó únicamente a 512x512, con 32 escenas de marca y 32 prompts generales, sobre una sola H100; no hay validación a 768x768 ni en otras GPUs.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08, por lo que no existe validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-FLUX2-klein-4B-BrandLogo-ZeroDrift
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
