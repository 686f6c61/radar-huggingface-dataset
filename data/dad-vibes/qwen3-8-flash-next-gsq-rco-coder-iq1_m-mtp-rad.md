# dad-vibes/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-MTP-rad

## Resumen

Qwen3.8-Flash-Next GSQ-RCO Coder IQ1_M · Radiance with MTP es una conversión al contenedor RAD2 del modelo Qwen3.8-Flash-Next en su variante orientada a código, publicada por el usuario dad-vibes. El modelo base es un transformer MoE (mixture of experts) con 48 capas, dimensión oculta de 2.560 y un vocabulario de 248.320 tokens; la variante de origen de ISTA-DASLab aplica poda de expertos (RCO) y cuantización de precisión mixta (GSQ) sobre el modelo original de Qwen, reduciendo de 512 a 256 expertos enrutados por capa.

El pack integra además el cabezal de predicción multi-token (MTP) de IQR-V4 para decodificación especulativa, un proyector de visión en BF16 con codificador de 27 capas, tokenizer y plantilla de chat. El resultado es un único archivo `.rad` de 57,21 GiB (61.433.487.360 bytes) con 26.997 entradas de tensor, pensado para ejecutarse en Windows sobre GPU AMD RDNA4 (gfx1201) mediante el runtime Brilliance y los kernels `q4g_kernels`.

Su relevancia radica en ser un ejemplo de despliegue local de un MoE grande con capacidades de visión y decodificación especulativa en una sola GPU de 32 GiB, aunque con dependencias de runtime muy específicas y sin benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en contenedor RAD2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (256 expertos enrutados por capa, 10 seleccionados por token) |
| Longitud de contexto | 262.144 tokens en metadatos; 32.768 configurados en la prueba de Windows |
| Tipos de cuantizacion | IQ1_M (precisión mixta GSQ; formatos de tensor variables) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | RAD2 (`.rad`, little-endian), 26.997 entradas de tensor |
| Capas | 48 |
| Dimension oculta | 2.560 |
| Vocabulario | 248.320 tokens |
| Vision | Proyector BF16 integrado, codificador de visión de 27 capas |
| Decodificacion especulativa | Cabezal Flash-Next IQR-V4 integrado (1 token draft por paso) |
| Tamano del archivo unido | 57,21 GiB (61.433.487.360 bytes) |
| Hardware probado | 1x AMD Radeon AI PRO R9700 32 GiB (gfx1201) |
| SHA-256 del archivo unido | `850bf2c9274fe8a93fd25786084c9685dba9474228a81515d5f6de5165e47743` |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 48 capas, dimensión oculta de 2.560 y 256 expertos enrutados por capa, de los cuales se seleccionan 10 por token. La variante de origen de ISTA-DASLab aplicó RCO (pruning de expertos) para reducir a la mitad los 512 expertos enrutados originales por capa, y GSQ para cuantización de precisión mixta. La conversión a RAD2 preserva los bloques cuantizados del origen y los reorganiza para el runtime; el contenedor final reporta 24.879 entradas importadas de GGUF que cubren 53,48 GiB.

No hubo entrenamiento ni fine-tuning adicional durante esta conversión. El cabezal de borrador (draft head) proviene del modelo IQR-V4 de StillDeadcode, reutilizando 1.039 de 1.053 tensores del cabezal y ajustando las ganancias de normalización BF16 para la arquitectura GGUF. El pack incluye un proyector de visión BF16 con codificador de 27 capas, por lo que no se necesita un proyector separado para servir el modelo. La decodificación especulativa se probó con un token draft por paso.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto de hasta 262.144 tokens según metadatos (32.768 configurados en la prueba de Windows).
- Generación de código, dado que la variante de origen es Coder (orientada a programación).
- Capacidades de visión: pipeline `image-text-to-text` con proyector BF16 y codificador de visión de 27 capas.
- Decodificación especulativa mediante cabezal MTP integrado (IQR-V4), con un token draft por paso.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación local: el modelo puede generar y completar código en un entorno de desarrollo sin conexión, aprovechando la variante Coder y la ventana de contexto larga para mantener el contexto de varios archivos.
- Análisis de capturas de pantalla y diagramas: gracias al proyector de visión BF16 integrado, puede describir imágenes técnicas, diagramas de arquitectura o capturas de errores y relacionarlas con el código del proyecto.
- Generación de documentación técnica: con 262.144 tokens de contexto en metadatos, puede procesar repositorios o documentación extensa y producir resúmenes o guías.
- Prototipado en estación de trabajo Windows con GPU AMD: el pack está pensado para ejecutarse en una Radeon AI PRO R9700 de 32 GiB mediante Brilliance, lo que permite probar un MoE grande en hardware de escritorio profesional.
- Experimentación con decodificación especulativa: el cabezal MTP integrado permite medir el impacto de la decodificación especulativa en latencia frente a la generación autoregresiva estándar.
- Evaluación de técnicas de compresión (RCO + GSQ): útil para investigadores que quieran reproducir o comparar el efecto de la poda de expertos y la cuantización de precisión mixta sobre un MoE de código y visión.
- Integración en pipelines de imagen-texto: al ser un pipeline `image-text-to-text`, puede emplearse en tareas de captioning técnico o respuesta a preguntas sobre imágenes en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo unido ocupa 57,21 GiB, por lo que se necesita una GPU con al menos 64 GiB de VRAM para cargarlo completo, o bien 32 GiB si el runtime aplica descarga parcial o compartición con memoria del sistema (la prueba se realizó en una GPU de 32 GiB, pero no se detalla el mecanismo de ajuste).
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GiB, gfx1201) es el hardware probado. No se mencionan GPU NVIDIA en la información disponible.
- ¿Cabe en GPU de consumo? No hay datos que confirmen que quepa en GPU de consumo; el tamaño del archivo (57,21 GiB) supera la VRAM de las tarjetas de consumo habituales.
- Opciones de despliegue: runtime Brilliance (build experimental en Windows) con el plugin `qwen4exp_gguf` y `q4g_kernels` de gguf-on-radiance v0.1.1. Para llama.cpp u otros runtimes GGUF, el autor remite a los archivos GGUF originales de ISTA-DASLab.
- Latencia y throughput: no disponibles. La decodificación especulativa se probó con un token draft por paso, pero no se publican cifras de rendimiento.
- Espacio en disco: al menos 115 GiB libres durante la descarga y unión de las seis partes (cinco de 10 GiB y una de 7.746.396.160 bytes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO Coder IQ1_M · Radiance (este) | no disponible (MoE, 256 expertos, 10 activos) | 262.144 tokens (metadatos) | Sin benchmarks publicados | Qwen Community License 1.0 | RAD2 en Hugging Face, runtime Brilliance |
| Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF (ISTA-DASLab) | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| qwen3.8-next-flash-iqr-v4 (StillDeadcode) | no disponible | no disponible | no disponible | no disponible | Hugging Face (donante del cabezal MTP) |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento de forma cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia estricta de runtime: requiere la arquitectura `qwen4exp_gguf` y los kernels `q4g_kernels` de gguf-on-radiance v0.1.1; los builds públicos 2026.12.18 Hotfix y r2 de Brilliance son anteriores a este plugin.
- No es compatible directamente con llama.cpp ni con otros runtimes GGUF; para esos casos hay que usar los GGUF originales de ISTA-DASLab.
- La prueba en Windows se realizó con un build experimental de Brilliance, lo que implica menor garantía de estabilidad en producción.
- La cuantización IQ1_M es de muy baja precisión (precisión mixta GSQ), lo que puede degradar la calidad frente al modelo base; no hay benchmarks que cuantifiquen esta pérdida.
- La poda de expertos (RCO) reduce a la mitad los expertos enrutados, con posible impacto en capacidades que no se han evaluado.
- Licencia Qwen Community License 1.0: es necesario revisar sus términos antes de uso comercial, ya que impone condiciones específicas.
- Idiomas soportados no disponibles; no se puede garantizar un buen rendimiento multilingüe.
- Riesgo de alucinación no cuantificado; no hay datos de evaluación.
- El contexto configurado en la prueba de Windows (32.768 tokens) es muy inferior al máximo declarado (262.144), por lo que el contexto largo no está validado en ese entorno.
- El proceso de descarga y unión requiere verificación manual de SHA-256 y espacio en disco de al menos 115 GiB.

## Enlaces

- Hugging Face: https://huggingface.co/dad-vibes/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-MTP-rad
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF original de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Donante del cabezal MTP (IQR-V4): https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4
- Runtime gguf-on-radiance: https://github.com/zzpanic/gguf-on-radiance/releases/tag/v0.1.1
- Brilliance: https://github.com/adamczhang/Brilliance
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
