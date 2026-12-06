# electroglyph/Inkling-2-Mini-Unbound-BF16

## Resumen

Inkling-2-Mini-Unbound-BF16 es una versión desquantizada a bfloat16 del modelo nokeepai/Inkling-2-Mini-Unbound, publicada por el usuario electroglyph. El modelo original emplea una arquitectura híbrida identificada como `inkling2_loop` y está orientado a tareas de imagen-texto-a-texto (image-text-to-text), lo que indica capacidades multimodales de entrada. Esta versión BF16 elimina la cuantización NVFP4/MXFP8 de las capas de expertos del checkpoint original para ofrecer pesos en precisión completa.

El checkpoint pesa 52,8 GB y contiene 26.386.412.544 parámetros (aproximadamente 26,4 mil millones), lo que lo sitúa en la categoría de modelos medianos-grandes. La model card indica que se preserva byte a byte la ablación de 20 tensores aplicada en el modelo base, que se han eliminado metadatos de codificación en tiempo de ejecución y que se ha retirado la configuración de cuantización.

Su relevancia es práctica: permite ejecutar el modelo sin dependencias de kernels de cuantización NVFP4/MXFP8, a costa de un mayor consumo de memoria. Está pensado para desarrolladores que necesiten pesos estándar en safetensors compatibles con transformers y con endpoints de inferencia convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (híbrida, con capas de expertos; mezcla MoE/densa no confirmada) |
| Parametros totales | 26.386.412.544 (~26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); el modelo base usaba NVFP4 (capas 0-19) y MXFP8 (capas 20-23) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como `inkling2_loop` y el checkpoint conserva el layout de transformers (`model.language_model.*`), con los expertos fusionados expuestos como `gate_up_proj` y `down_proj` en formato compatible con el modo no fusionado. El modelo base combinaba capas de expertos cuantizadas en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), lo que sugiere una estructura con expertos distribuidos en profundidad; esta versión las desquantiza a bfloat16.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona que el finetune v2 y una ablación de 20 tensores ya venían incorporados en el modelo base y se preservan sin cambios. Tampoco se detallan innovaciones de decodificación o mecanismos de atención específicos más allá de la etiqueta de arquitectura.

## Capacidades

- Generación de texto conversacional en formato multi-turno (tag `conversational`).
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Inferencia en bfloat16 sin necesidad de kernels de cuantización NVFP4/MXFP8.
- Compatibilidad con transformers y con endpoints de inferencia estándar.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking, visión o audio especiales: no disponible más allá de la entrada de imagen.

## Casos de uso

- Análisis de documentos con imágenes: el modelo acepta pares imagen-texto, por lo que puede extraer y describir contenido de capturas, gráficos o diagramas en un flujo conversacional.
- Asistentes conversacionales multimodales: al estar etiquetado como conversacional y admitir imagen, encaja en interfaces de chat donde el usuario adjunta una imagen y formula preguntas de seguimiento.
- Prototipado de investigación en precisión completa: investigadores que necesiten reproducir resultados del modelo base sin los artefactos de la cuantización NVFP4/MXFP8 pueden usar estos pesos BF16 como referencia.
- Evaluación comparativa de cuantizaciones: sirve como baseline de precisión completa frente al checkpoint original cuantizado para medir la degradación introducida por NVFP4/MXFP8.
- Fine-tuning posterior: al estar en bfloat16 y en layout estándar de transformers, es una base más directa para ajuste fino que un checkpoint cuantizado, aunque requiere hardware con memoria suficiente para 26,4 B de parámetros.
- Despliegue en infraestructura con GPUs de gran memoria: entornos con A100/H100 de 80 GB pueden alojar los pesos BF16 sin cuantización adicional, simplificando la pila de inferencia.
- Integración en pipelines de imagen-texto: al declarar el pipeline image-text-to-text, puede conectarse a flujos de captioning, VQA o moderación de contenido visual con texto asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo para pesos, más memoria para KV cache y activaciones; en la práctica se recomienda un margen de 60-70 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para repartir los 26,4 B de parámetros.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 sin cuantización adicional; requeriría cuantizar a 8 o 4 bits con herramientas externas, lo que no está cubierto por este checkpoint.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-BF16 | ~26,4 B | no disponible | no disponible | safetensors BF16 | Desquantización del base |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible | NVFP4/MXFP8 | Modelo base cuantizado |
| Alternativas de ~26 B | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de la misma categoría en términos de rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base antes de desplegarlo en producción.
- Idiomas no declarados: se desconoce la cobertura multilingüe y el rendimiento fuera del inglés u otros idiomas.
- La ablación de 20 tensores incorporada en el modelo base puede alterar el comportamiento respecto a un modelo no ablacionado; no se documentan sus efectos.
- Al ser una desquantización, puede presentar diferencias numéricas frente a la inferencia con los kernels originales NVFP4/MXFP8.
- Riesgo de alucinación inherente a modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no disponibles.
- Longitud de contexto desconocida: limita la planificación de casos de uso con documentos largos.
- El tamaño de 52,8 GB en BF16 restringe el despliegue a hardware de gama alta.
- Repositorio con pocas descargas (101) y sin likes: menor validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/electroglyph/Inkling-2-Mini-Unbound-BF16
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
