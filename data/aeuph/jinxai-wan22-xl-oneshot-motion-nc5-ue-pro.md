# AEUPH/jinxai-wan22-xl-oneshot-motion-nc5-ue-pro

## Resumen

`jinxai-wan22-xl-oneshot-motion-nc5-ue-pro` es un adaptador (LoRA) de rango 128 para modelos de la familia Wan 2.2, publicado por el usuario AEUPH en Hugging Face. No es un modelo base completo: el repositorio ocupa 0,2 GB y los pesos principales son dos ficheros safetensors de unos 16 MB (`adapter_xl.nc5ue_pro.safetensors` y `tensorart_compatible_fp16_lora.safetensors`), lo que confirma que se trata de un adaptador entrenado sobre un modelo Wan 2.2 preexistente no incluido en el repositorio.

El adaptador está orientado a la generación de movimiento en un solo paso ("oneshot-motion") con un objetivo declarado de realismo semántico. Según la model card, se entrenó exclusivamente con 99 vídeos MP4 decodificados en RGB real (84 de entrenamiento y 15 de validación), con 16 fotogramas por vídeo, durante 8 épocas y 1600 pasos, usando EMA (0,992), LayerNorm y una función de pérdida de cuatro términos (espacial, velocidad, aceleración y semántica). El autor reporta una reducción del 99,09 % en la pérdida EMA de validación (de 0,010772 a 0,000098) y una similitud coseno semántica estable en torno a 0,9998.

Su relevancia es limitada y muy específica: se publica bajo licencia Apache 2.0, incluye una versión materializada en FP16 con claves `lora_unet_*` para compatibilidad con Tensor.Art y va acompañado de un Space de demostración. Sin embargo, el repositorio no tiene descargas ni likes, no incluye el modelo base y la información técnica disponible procede únicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 128) sobre modelo base Wan 2.2; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador de 16,13 MB en safetensors; el modelo base no se distribuye en este repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (version materializada para Tensor.Art); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_xl.nc5ue_pro.safetensors`, `tensorart_compatible_fp16_lora.safetensors`) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador de tipo LoRA de rango 128 ("xl-rank128") pensado para aplicarse sobre un modelo Wan 2.2, una familia de modelos de generación de vídeo. La model card menciona una configuración de "16-Block NC5-UE-Pro", es decir, 16 bloques con una variante denominada NC5-UE-Pro, aunque no se detalla qué modifica exactamente respecto al modelo base ni qué módulos del transformer se adaptan. Tampoco se especifica la arquitectura interna del modelo Wan 2.2 subyacente (tipo de atención, número de capas o dimensión de los embeddings).

El entrenamiento se realizó, según el autor, en una GPU NVIDIA A16 de Vultr, exclusivamente con 99 vídeos MP4 decodificados a RGB real (84 de entrenamiento y 15 de validación), con T=16 fotogramas por vídeo, un detalle de bordes medio de 0,1635 y un movimiento óptico medio de 0,03358. Se ejecutaron 8 épocas y 1600 pasos con EMA de 0,992, LayerNorm y una pérdida compuesta de cuatro términos: espacial, de velocidad, de aceleración y semántica. No se documenta el uso de RLHF, DPO ni datos sintéticos. La innovación declarada es el ajuste "oneshot-motion" con convergencia EMA y preservación semántica, medida mediante similitud coseno en el conjunto de validación.

## Capacidades

- Generación de movimiento en un solo paso sobre el modelo base Wan 2.2 (según la denominación "oneshot-motion").
- Realismo semántico orientado a vídeo RGB real, con pérdida semántica explícita durante el entrenamiento.
- Compatibilidad con Tensor.Art mediante una versión LoRA materializada en FP16 con claves estándar `lora_unet_*`.
- Integración como adaptador sobre el modelo base Wan 2.2 (no se distribuye el modelo base en este repositorio).
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües, modo de pensamiento, audio: no disponibles; el adaptador está orientado a generación de vídeo/movimiento y no se documentan estas capacidades.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Aplicación de movimiento a imágenes o secuencias en pipelines de generación de vídeo basados en Wan 2.2: el adaptador se carga sobre el modelo base y se aplica como LoRA para producir movimiento en un solo paso, lo que reduce el número de pasos de inferencia frente a enfoques iterativos.
- Prototipado de vídeo corto en entornos con recursos limitados: al ser un adaptador de 16 MB, se puede intercambiar entre experimentos sin recargar el modelo base completo, siempre que se disponga de la VRAM necesaria para Wan 2.2.
- Flujos de trabajo en Tensor.Art: la versión `tensorart_compatible_fp16_lora.safetensors` con claves `lora_unet_*` permite cargar el adaptador directamente en la plataforma sin conversión adicional.
- Investigación sobre pérdidas compuestas espaciales, de velocidad, aceleración y semántica: el autor documenta la curva de validación (EMA de 0,010772 a 0,000098), lo que permite reproducir o comparar la formulación de la pérdida en experimentos propios.
- Evaluación de preservación semántica en generación de movimiento: la métrica de similitud coseno semántica (≈0,9998 en validación) sirve como referencia para comparar adaptadores similares.
- Demostración interactiva: el Space `jinxai-wan-nc5-ue-pro-video-studio` permite probar el adaptador sin infraestructura propia, útil para validar el comportamiento antes de desplegarlo en producción.
- Ajuste fino posterior sobre dominios concretos: al ser un LoRA de rango 128 con licencia Apache 2.0, se puede partir de él para entrenar adaptadores adicionales sobre datos propios de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench, FVD u otros) en la informacion disponible. La model card solo reporta métricas internas de validación del entrenamiento:

| Metrica | Inicio | Final | Variacion |
|---|---|---|---|
| Perdida EMA en validacion (held-out) | 0,010772 | 0,000098 | -99,09 % |
| Similitud coseno semantica en validacion | 0,99984 | 0,99983 | -0,00001 |

No hay comparación con otros adaptadores ni con el modelo base sin adaptador.

## Requisitos de hardware

- VRAM para el adaptador: unos 16 MB en FP16, despreciable frente al modelo base.
- VRAM para inferencia completa: no disponible; depende del modelo base Wan 2.2, que no se incluye en este repositorio y cuyos requisitos no se documentan.
- GPU de entrenamiento declarada: NVIDIA A16 (Vultr), con 99 vídeos de 16 fotogramas y 1600 pasos.
- GPU recomendadas para inferencia: no disponible; no se especifican A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin conocer el modelo base.
- Opciones de despliegue: carga como LoRA sobre Wan 2.2; compatible con Tensor.Art mediante la versión FP16 materializada; Space de Hugging Face para demostración. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a este tipo de adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de movimiento para Wan 2.2) con datos de parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa. El propio modelo base Wan 2.2 no se describe con suficiente detalle en la model card como para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene el modelo base Wan 2.2: el adaptador no es funcional por sí solo y requiere cargar el modelo base correspondiente, cuyas características y licencia no se detallan aquí.
- El conjunto de entrenamiento es muy pequeño (99 vídeos, 84 de entrenamiento), lo que limita la generalización a dominios, estilos o resoluciones no representados.
- La pérdida EMA de validación (0,000098) y la similitud coseno (≈0,9998) son métricas internas del autor; no equivalen a calidad perceptual ni a métricas estándar de generación de vídeo, y no hay evaluación independiente.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma; al ser un adaptador de vídeo, estos conceptos no aplican de forma directa, pero tampoco hay análisis de sesgos en el contenido generado.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el uso comercial del modelo base Wan 2.2 depende de la licencia de dicho modelo, que no se especifica en este repositorio.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas declarados; no hay evidencia de uso en producción ni de validación por terceros.
- La model card no documenta el formato de entrada esperado (resolución, relación de aspecto, número de fotogramas distintos de T=16) ni los hiperparámetros de inferencia recomendados.
- La fecha de creación y actualización del repositorio (2026-12-22) es posterior a la fecha actual, lo que conviene verificar antes de citar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan22-xl-oneshot-motion-nc5-ue-pro
- Space de demostración: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos adicionales.
