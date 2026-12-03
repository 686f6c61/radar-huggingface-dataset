# johnlockejrr/caveman-so-Caveling-2-Mini-GGUF

## Resumen

Caveling-2-Mini es un ajuste fino (finetune) de razonamiento conciso sobre el modelo base Inkling-2-Mini de Thinking Machines Lab, desarrollado por el colectivo Caveman. Este repositorio concreto, publicado por johnlockejrr, contiene los pesos en formato GGUF reempaquetados y alineados específicamente para el runtime Loom sobre hardware AMD Strix Halo. Se distribuye bajo licencia Apache-2.0.

El modelo es de tipo Mixture of Experts (MoE) con capacidades multimodales (texto y visión), con 26.070.390.272 parámetros totales (aproximadamente 26 000 millones). El ajuste fino de Caveman se centra en la eficiencia del razonamiento, manteniendo el codificador de visión byte a byte idéntico al modelo base y el módulo de predicción multi-token (MTP) sin cambios.

La relevancia de este repositorio radica en su empaquetado especializado: no es una cuantización GGUF estándar del Hub, sino una versión UD-Q4_K_XL modificada (renombrado de tensores de bucle y escalas de expertos) para que el runtime Loom pueda cargarla, junto con el proyector de visión en F16 y un drafter `dspark` para decodificación especulativa. Está pensado para despliegue en GPUs integradas AMD Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capacidades de visión; transformer con bucle (loop) según tags `inkling2_loop` |
| Parametros totales | 26.070.390.272 (aprox. 26 000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); mmproj en F16; drafter en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors NVFP4 como origen de la conversion) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts con soporte multimodal. El modelo base Inkling-2-Mini proviene de Thinking Machines Lab y el ajuste fino de Caveman se describe como un "attention-only fine-tune for reasoning efficiency", es decir, un ajuste centrado en la atención para mejorar la eficiencia del razonamiento. El codificador de visión se mantiene idéntico al base, y el módulo MTP (multi-token prediction) también permanece byte a byte igual.

El pipeline de conversión documentado es: safetensors NVFP4 del Hub → `convert_hf_to_gguf` en BF16 sobre Strix → `llama-quantize` con mapa de tipos UD → script `align_ud_for_loom.py` para alinear los tensores al runtime Loom. Se incluye un drafter `dspark` (DFlash) en Q8_0 para decodificación especulativa, lo que sugiere soporte de generación acelerada. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conciso (finetune orientado a eficiencia de razonamiento).
- Procesamiento multimodal de visión mediante el proyector `mmproj-F16.gguf` (ruta `inkling2v` del runtime Loom).
- Decodificación especulativa mediante el drafter `dspark-Caveling-2-Mini-Q8_0.gguf` (DFlash/dspark).
- Arquitectura MoE con enrutamiento a expertos (según tags `moe`).
- Soporte conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en hardware AMD Strix Halo: el repositorio está específicamente alineado para el runtime Loom, por lo que es la opción adecuada para ejecutar Caveling-2-Mini en GPUs integradas Strix Halo donde las cuantizaciones estándar del Hub no cargan.
- Asistente conversacional local: gracias a su naturaleza MoE y su tamaño de aproximadamente 26 000 millones de parámetros en cuantización Q4, puede ejecutarse en entornos con memoria unificada limitada para tareas de chat multi-turno.
- Procesamiento de imágenes con descripción textual: el proyector de visión F16 permite tareas de image-to-text, como descripción de capturas o extracción de información de documentos escaneados.
- Razonamiento eficiente en producción: el finetune de Caveman está orientado a reducir la verbosidad del razonamiento, lo que resulta útil en pipelines donde se prioriza latencia y concisión sobre cadenas de pensamiento extensas.
- Generación acelerada con decodificación especulativa: el drafter `dspark` permite aumentar el throughput en entornos Loom mediante predicción multi-token.
- Experimentación e investigación en modelos MoE multimodales: al ser Apache-2.0 y estar disponible en GGUF, sirve para estudiar el comportamiento de arquitecturas MoE con visión en hardware de consumo.
- Integración en aplicaciones de escritorio o edge con GPU AMD: el formato GGUF y la alineación a Loom facilitan su inclusión en herramientas locales sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 18,7 GB en total, incluyendo pesos de texto UD-Q4_K_XL, proyector de visión F16 y drafter Q8_0. La inferencia requiere al menos esa cantidad de memoria, aunque el reparto exacto entre pesos de texto, visión y drafter no está detallado.
- GPU recomendadas: hardware AMD Strix Halo (destino explícito del empaquetado Loom). No se documentan otras GPUs compatibles.
- Cabe en GPU de consumo: sí, en el sentido de que está pensado para GPUs integradas Strix Halo con memoria unificada; no se especifica compatibilidad con RTX 4090 u otras GPU discretas de consumo.
- Opciones de despliegue: runtime Loom (con ruta `inkling2v` para visión). Las cuantizaciones estándar del Hub no son compatibles directamente con este IR de Loom según la model card.
- Latencia y throughput: no disponibles. Se incluye un drafter de decodificación especulativa que presumiblemente mejora el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| caveman-so-Caveling-2-Mini-GGUF (este) | ~26 000 M (MoE) | no disponible | Apache-2.0 | GGUF (Loom) | Alineado a Strix Halo, visión + drafter |
| caveman-so/caveling-2-mini | no disponible | no disponible | Apache-2.0 | safetensors (NVFP4) | Modelo base del finetune, sin empaquetado Loom |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo base original de Thinking Machines Lab |
| caveman-so/caveling-2-mini-GGUF (upstream) | no disponible | no disponible | Apache-2.0 | GGUF (NVFP4 / Q4_K_M) | Cuantizaciones estándar del Hub, no drop-in para Loom |

## Limitaciones y advertencias

- El empaquetado está diseñado exclusivamente para el runtime Loom sobre AMD Strix Halo; las cuantizaciones estándar del Hub no son intercambiables con este IR, lo que limita su portabilidad a otros entornos.
- El proyector de visión se entrega en F16 porque la ruta `inkling2v` de Loom no carga tipos de tensor BF16/F32 del mmproj BF16 del Hub; usar el proyector incorrecto puede impedir la carga del modelo.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de calidad en idiomas distintos del inglés.
- No se documentan los idiomas soportados, por lo que su uso en castellano u otros idiomas no está garantizado.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Inkling-2-Mini, cuya licencia no se detalla en la información disponible.
- El repositorio tiene muy poca tracción (537 descargas, 1 like) y fue creado y actualizado el mismo día, lo que sugiere poca validación comunitaria.
- El autor mantiene más de 100 modelos gratuitos y solicita donaciones; no hay evidencia de auditoría independiente del empaquetado.
- No hay datos de benchmarks que permitan estimar su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/caveman-so-Caveling-2-Mini-GGUF
- Modelo base del finetune: https://huggingface.co/caveman-so/caveling-2-mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF upstream de referencia: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Tarjeta companion de visión Loom: https://huggingface.co/johnlockejrr/caveman-so-Caveling-2-Mini-vision-loom
- Ko-fi del autor: https://ko-fi.com/johnlockejrr
