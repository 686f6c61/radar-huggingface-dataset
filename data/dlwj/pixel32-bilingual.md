# dlwj/pixel32-bilingual

## Resumen

Pixel32 Bilingual es un generador de pixel-art de 32×32 píxeles con canal alfa, desarrollado por el usuario dlwj y publicado bajo licencia Apache-2.0. El modelo genera imágenes RGBA transparentes a partir de prompts en inglés y chino simplificado, y está diseñado para ejecutarse íntegramente en el navegador mediante ONNX Runtime y WebGPU, sin necesidad de servidor ni GPU dedicada. La versión recomendada, v3 Reflow, es un modelo de flow matching en espacio de píxeles (PixFlow32) de 50,7 millones de parámetros que sustituye a la arquitectura de difusión discreta de versiones anteriores.

La relevancia del modelo reside en su enfoque de eficiencia extrema: consigue calidad comparable a un teacher de 107M parámetros con la mitad de parámetros, un 47% menos de tamaño de descarga en INT8 (60,15 MB frente a 113,5 MB) y la mitad de pasos de inferencia (4 frente a 8). Esto lo hace viable para aplicaciones web interactivas con latencia baja y sin coste de infraestructura de GPU.

El modelo se entrenó desde cero en Google Colab y utiliza un codificador de texto SigLIP-2 congelado. La versión v3 aplica Rectified Flow sobre 200.000 pares del teacher para destilar la trayectoria de muestreo en un estudiante de 4 pasos sin classifier-free guidance.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT de flow matching en espacio de píxeles OKLab + alpha (PixFlow32); versiones anteriores: difusión discreta MDLM tipo Hourglass |
| Parámetros totales | 50,7 M (v3 Reflow y v3 Teacher); 107 M (v2/v2.1); 48,4 M (v1) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de texto (SigLIP-2, max_length=64) |
| Tipos de cuantización | INT8 (per-channel QInt8 en MatMul), FP16, FP32 |
| Idiomas soportados | inglés (en) y chino simplificado (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (Opset 18), PyTorch (.pt para EMA weights) |

## Arquitectura y entrenamiento

La versión v3 Reflow emplea un Diffusion Transformer (DiT) que opera directamente en espacio de píxeles OKLab más un canal alfa, en lugar de en un espacio latente comprimido. El estado de entrada es un tensor `[1, 4, 32, 32]` que representa `(L, a, b, alpha)` estandarizado, y el modelo predice el campo de velocidad para el flow matching. El codificador de texto es SigLIP-2 base (patch16-224) congelado, del que se extraen `last_hidden_state` y `pooler_output`; una regla importante de integración es pasar solo `input_ids` al codificador de texto y aplicar la máscara de no-padding directamente en la cross-attention del DiT.

El entrenamiento parte de un teacher PixFlow32 de 50,7M parámetros muestreado con Euler de 16 pasos y CFG 3.5. Sobre ese teacher se aplica una etapa de Rectified Flow (Reflow) con 200.000 pares de trayectorias (2 millones de vistas) para enderezar las trayectorias y producir un estudiante de 4 pasos con condicionamiento 1× (sin CFG). El resultado es un sampler Midpoint de 2 pasos que requiere 4 forward passes totales. La decodificación incluye conversión OKLab a sRGB y una proyección de paleta mediante 20-medoid con ponderación de frecuencia para obtener paletas nítidas de pixel-art. El modelo se entrenó desde cero en Google Colab.

## Capacidades

- Generación de imágenes pixel-art de 32×32 píxeles con transparencia (canal alfa) a partir de texto.
- Soporte bilingüe de prompts en inglés y chino simplificado.
- Generación en 4 pasos de inferencia (Midpoint 2s) con condicionamiento 1×, sin necesidad de CFG.
- Ejecución 100% local en navegador mediante ONNX Runtime Web y WebGPU.
- Inclusión de 41 presets de embeddings (inglés y chino) con máscaras `valid_len` exactas de SigLIP-2.
- Salida con paleta cuantizada a 20 colores mediante proyección medoid en espacio OKLab.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni otras capacidades multimodales de entrada.

## Casos de uso

- Generación de sprites para videojuegos indie: el modelo produce assets de 32×32 con transparencia listos para motores 2D, y su ejecución en navegador permite integrarlo en editores de sprites basados en web sin backend.
- Herramientas de creación de avatares o iconos pixel-art: la ventana de 64 tokens y la paleta de 20 colores producen resultados consistentes para iconos pequeños en aplicaciones web, con latencia baja gracias a los 4 pasos de inferencia.
- Demos interactivas en el navegador: al ejecutarse con WebGPU y un modelo INT8 de 60 MB, es adecuado para espacios de Hugging Face o páginas estáticas donde el usuario genera imágenes sin enviar datos a un servidor.
- Prototipado rápido de assets para juegos en chino e inglés: el soporte bilingüe permite a equipos con documentación en ambos idiomas generar variaciones de sprites mediante prompts en su idioma nativo.
- Aplicaciones educativas de arte generativo: el tamaño reducido del modelo y su licencia Apache-2.0 permiten usarlo en talleres o cursos para explicar flow matching y destilación por Reflow con un modelo que cabe en el navegador.
- Generación de paletas y texturas base para pixel-art: la proyección medoid de 20 colores y la salida OKLab facilitan la extracción de paletas coherentes que luego se pueden retocar manualmente en Aseprite o herramientas similares.
- Integración en pipelines de CI/CD para generación de placeholders: al ser un ONNX pequeño y determinista con el sampler fijo, se puede ejecutar en runners sin GPU para producir imágenes de prueba en tests de UI.

## Benchmarks y rendimiento

Los datos de la model card corresponden a una evaluación estandarizada de 3 semillas sobre prompts no vistos en inglés, `val_unseen` y chino. Las métricas son cosine similarity (Cos) de trayectoria y de embedding; no se reportan MMLU, HumanEval ni GSM8K por tratarse de un modelo de imagen.

| Modelo | Prefijo | Arquitectura / parámetros | ONNX INT8 | Pasos (CFG) | Cos 3s | Cos EN (Top-1) | Cos VU | Cos CN (Top-1) |
|---|---|---|---|---|---|---|---|---|
| Pixel32 v3 Teacher | `v3_teacher/` | 50,7M OKLab Flow | 102,0 MB (FP16) | 32 (Euler 16s, CFG 3.5) | 0,1900 | 0,1997 (100%) | 0,1903 | 0,1800 (95,8%) |
| Pixel32 v3 Reflow (por defecto) | `v3_reflow/` | 50,7M OKLab Reflow | 60,2 MB | 4 (Midpoint 2s, 1× cond) | 0,1852 | 0,1978 (100%) | 0,1820 | 0,1757 (95,8%) |
| Pixel32 v2.1 Teacher | `v2_1/` | 107M Discrete MDLM | — | 32 (16s, CFG 3.5) | 0,1839 | — | — | — |
| Pixel32 v2.1 Turbo | `v2_1/` | 107M Discrete MDLM | 113,5 MB | 12 (12s min_p, 1× cond) | 0,1763 | — | — | — |
| Pixel32 v2 Turbo | `v2/` | 107M Discrete MDLM | 113,5 MB | 8 (8s fg_conf, 1× cond) | 0,1711 | 0,1795 | 0,1712 | 0,1627 |
| Pixel32 v1 (original) | `onnx/` | 48,4M Discrete MDLM | 53,5 MB | 32 (16s, CFG 3.0) | — | 0,1991* | — | 0,1679* |

\*Los valores de v1 provienen de la evaluación original de 1 semilla y 16 vías (Gate 3); las filas de v2 y v3 usan el mismo benchmark estandarizado de 3 semillas.

Además, la model card reporta que el ONNX INT8 de v3 Reflow alcanza una cosine de endpoint de 0,9986 frente al FP32 de PyTorch en 4 pasos (0,99998 en 8 pasos), y que el FP16 alcanza 0,9999998 en 4 pasos. También se indica 0,0 de "dust" y 0 imágenes en blanco en la evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo INT8 de 60,15 MB y el codificador de texto SigLIP-2 INT8 podado de 133 MB caben holgadamente en cualquier GPU con más de 1 GB de VRAM; el FP16 de 102,04 MB también es muy ligero.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU (por ejemplo, Apple Silicon, Intel Iris Xe, AMD RDNA, NVIDIA GTX 1060 o superior); en servidor, cualquier GPU con más de 2 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU con WebGPU.
- Opciones de despliegue: ONNX Runtime Web con WebGPU (navegador), ONNX Runtime nativo, y exportación a otros runtimes compatibles con ONNX Opset 18; no se mencionan despliegues con vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no se publican cifras de latencia ni throughput en la información disponible; la model card solo indica que el sampler por defecto realiza 4 forward passes totales, lo que sugiere latencia muy baja en WebGPU, pero sin valores medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Pasos de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixel32 v3 Reflow (este modelo) | 50,7 M | 64 tokens de texto; 32×32 RGBA | 4 | Apache-2.0 | ONNX en HF, demo en navegador |
| Pixel32 v2.1 Turbo | 107 M | 64 tokens de texto; 32×32 RGBA | 12 | Apache-2.0 | ONNX en HF (versión archivada) |
| Pixel32 v1 | 48,4 M | 64 tokens de texto; 32×32 RGBA | 32 | Apache-2.0 | ONNX en HF (versión archivada) |
| Modelos de pixel-art de propósito general (p. ej. stable-diffusion-pixel-art) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las versiones del propio proyecto porque la información proporcionada no incluye otros modelos de pixel-art comparables con datos verificables. Frente a v2.1 Turbo, v3 Reflow reduce parámetros a la mitad, el tamaño INT8 un 47% y los pasos de 12 a 4, con una cosine de 3 semillas ligeramente superior (0,1852 frente a 0,1763). Frente a v1, la cosine en inglés es similar (0,1978 frente a 0,1991) pero con 4 pasos en lugar de 32 y con soporte de chino mejorado (0,1757 frente a 0,1679).

## Limitaciones y advertencias

- Resolución fija de 32×32 píxeles: no admite otras resoluciones ni escalado nativo; cualquier ampliación requiere post-procesado externo.
- Ventana de texto de 64 tokens: los prompts largos o con muchas restricciones se truncan, lo que limita la especificidad del resultado.
- Solo inglés y chino simplificado: no hay soporte declarado para otros idiomas, incluido el castellano.
- Riesgo de alucinación visual: al ser un modelo generativo pequeño, puede producir sprites incoherentes, con colores fuera de paleta o con transparencia incorrecta en prompts ambiguos.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse desde cero en Colab, la diversidad del dataset no está detallada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el codificador SigLIP-2 subyacente tiene su propia licencia que debe verificarse por separado.
- Advertencia para producción: el modelo está pensado para ejecución en navegador con WebGPU; la integración requiere respetar la regla de enmascaramiento de SigLIP-2 (pasar solo `input_ids` y aplicar `text_mask` en la cross-attention) y el contrato ONNX exacto, o los resultados se degradan.
- El sampler por defecto es fijo (Midpoint 2s, 4 pasos, tier 1); no se documentan opciones de sampler alternativas para el estudiante Reflow.
- La decodificación depende de una proyección de paleta de 20 colores; no se garantiza fidelidad de color fuera de esa paleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/pixel32-bilingual
- Demo en navegador (Space): https://huggingface.co/spaces/dlwj/pixel32-bilingual
- Codificador de texto SigLIP-2: https://huggingface.co/google/siglip2-base-patch16-224
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs o repositorios.
