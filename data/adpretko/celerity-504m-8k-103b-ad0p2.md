# adpretko/celerity-504m-8k-103b-ad0p2

## Resumen

Celerity 504M 8K es un experimento de modelo de lenguaje de 504 millones de parámetros desarrollado por el usuario adpretko y publicado en Hugging Face bajo el identificador `adpretko/celerity-504m-8k-103b-ad0p2`. Según la model card, corresponde al experimento `cp_504_msl8k_103b/ad_0.2_cbcore2.6.0`, entrenado con un conjunto de datos de 103B (presumiblemente tokens) y una longitud máxima de secuencia de 8K.

El modelo se publica como checkpoint final convertido a bfloat16 para inferencia, con código personalizado (`custom_code`) que requiere cargarse con `trust_remote_code=True`. Es un lanzamiento de escaso alcance: cero descargas, cero likes y fecha de creación posterior a la información pública disponible, lo que indica que se trata de un experimento personal sin validación comunitaria.

Por ahora su relevancia es limitada: no hay licencia declarada, ni idiomas soportados, ni datos de benchmarks, ni documentación de arquitectura más allá de los detalles del experimento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tags indican `celerity` y `custom_code`; se intuye transformer o variante propia, sin confirmar) |
| Parámetros totales | 504M (según el identificador del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | 8K (según el identificador y la model card) |
| Tipos de cuantización | bfloat16 (pesos convertidos); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible explícitamente; la model card indica checkpoint `checkpoint_18608.mdl` convertido a bfloat16 y requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La model card indica que el entrenamiento usó "AD 0.2" y que los valores ILD denotan probabilidades máximas de dropout. No se especifica el tipo de arquitectura (transformer denso, MoE, SSM ni híbrida), ni la composición del dataset de 103B, ni si hubo RLHF, DPO o instrucción supervisada.

Sí se menciona un conversor con revisión `0e3d5d375695293479df9d2a3717f05f71a345b4` y un archivo `training_provenance.json` con detalles de procedencia del entrenamiento. El checkpoint final es `checkpoint_18608.mdl`, convertido a bfloat16 para inferencia. La carga requiere `trust_remote_code=True` y `model.eval()`.

## Capacidades

- Generación de texto autoregresiva (inferencia en bfloat16).
- Longitud de contexto de hasta 8K tokens.
- Carga mediante código personalizado (`trust_remote_code=True`), lo que implica ejecución de código del repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio, razonamiento multi-paso ni multilingüismo.
- No se indica soporte de thinking mode ni etiquetas think.

## Casos de uso

- **Investigación sobre arquitecturas propias**: el modelo sirve como material de estudio para reproducir o auditar el experimento `cp_504_msl8k_103b/ad_0.2_cbcore2.6.0` y su pipeline de conversión a bfloat16.
- **Prototipos académicos de bajo coste**: con 504M parámetros, es viable en una GPU consumer para experimentos de prompting y evaluación rápida de contexto de 8K.
- **Generación de texto en entornos controlados**: uso experimental para tareas de completado o generación con fines de diagnóstico, siempre que se asuma la ausencia de garantías de calidad.
- **Validación de pipelines de conversión**: útil para probar el conversor en revisión `0e3d5d37` y verificar la carga con `trust_remote_code=True` en entornos reproducibles.
- **Base para fine-tuning de dominio específico**: el tamaño compacto permite ajuste fino en una sola GPU, siempre que la licencia (no disponible) lo permita a posteriori.
- **Estudio de efectos de dropout**: la notación "AD 0.2" e ILD como probabilidades máximas de dropout sugiere utilidad para analizar el impacto de técnicas de regularización en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada en bfloat16**: aproximadamente 1 GB para los pesos (504M × 2 bytes ≈ 1,01 GB) más activaciones y caché KV para contexto de 8K; el total práctico dependerá de la arquitectura concreta, no documentada.
- **GPU consumer**: cabe con margen holgado en RTX 3060, RTX 4070, RTX 4090 y similares con 8 GB o más, incluso cómodo en GPUs de 6-8 GB.
- **GPU de datacenter**: A100, H100 y similares son sobredimensionadas para inferencia individual; útiles para experimentos por lotes o fine-tuning.
- **Opciones de despliegue**: no se documentan; al ser `custom_code` con `trust_remote_code=True`, llama.cpp, Ollama, vLLM y TGI requieren conversión previa o soporte explícito no confirmado.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No hay datos suficientes (benchmarks, licencia, idiomas) para comparar con otros modelos de 500M parámetros (como Qwen2.5-0.5B, Pythia-410M o SmolLM-360M). Comparativa: no disponible.

## Limitaciones y advertencias

- **Sin licencia declarada**: no se puede asumir permiso de uso comercial ni redistribución.
- **Riesgo de código arbitrario**: requiere `trust_remote_code=True`, lo que ejecuta código del autor del repositorio; auditar antes de usar en producción.
- **Sin benchmarks**: no hay evidencia de calidad de generación ni de rendimiento frente a alternativas.
- **Sin idiomas declarados**: se desconoce el soporte multilingüe y el sesgo lingüístico.
- **Riesgo de alucinación desconocido**: sin documentación de mitigaciones ni de datos de entrenamiento.
- **Modelo experimental**: cero descargas y cero likes; ausencia total de validación comunitaria.
- **Procedencia del entrenamiento**: los detalles están en `training_provenance.json`, no visibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ad0p2
