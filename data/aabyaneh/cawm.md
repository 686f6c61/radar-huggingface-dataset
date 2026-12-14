# aabyaneh/cawm

## Resumen

CAWM (acrónimo de *Contact-Aware World Model*, según los tags del repositorio) es un modelo de mundo para robótica desarrollado por el usuario `aabyaneh` y publicado en Hugging Face bajo el pipeline `robotics`. El modelo combina modelado de mundo con señales táctiles, empleando una arquitectura de difusión para predecir la evolución de estados robóticos a partir de observaciones y contacto físico. Está orientado a tareas de manipulación donde la información táctil resulta crítica para anticipar el resultado de una acción.

El repositorio ocupa 105,6 GB y se distribuye con acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de la descarga. La licencia es MIT, lo que permite uso comercial con atribución. No se dispone de información pública sobre arquitectura detallada, número de parámetros, longitud de contexto ni idiomas soportados en la información proporcionada.

Su relevancia radica en la escasez de modelos de mundo táctiles abiertos para robótica: la mayoría de world models publicados se centran en vídeo o estado visual, mientras que CAWM incorpora explícitamente la modalidad táctil, un factor clave en tareas de agarre, inserción y manipulación de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo basado en difusión (según tags: `world-model`, `diffusion`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | no disponible (tamaño del repo: 105,6 GB) |

## Arquitectura y entrenamiento

La información pública disponible indica únicamente que el modelo emplea una arquitectura de difusión orientada a la predicción de dinámicas robóticas con señal táctil (`tactile`, `robotics`, `world-model`). No se han publicado detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o muestras vistas, ni si se aplicaron técnicas de ajuste como RLHF o DPO.

Tampoco se documenta si el modelo utiliza un transformer, un U-Net o una arquitectura híbrida como columna vertebral del proceso de difusión. El tamaño del repositorio (105,6 GB) sugiere pesos de gran volumen, posiblemente con múltiples checkpoints o artefactos auxiliares, pero no permite inferir el número de parámetros con fiabilidad.

## Capacidades

- Predicción de dinámicas robóticas en entornos de manipulación.
- Modelado de contacto táctil como modalidad de entrada o salida.
- Generación de trayectorias o estados futuros mediante muestreo por difusión.
- Integración potencial en pipelines de planificación basada en modelos (model-based planning).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta capacidad multilingüe ni de generación de texto.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.

## Casos de uso

- Manipulación robótica con realimentación táctil: el modelo puede predecir el resultado de una acción de agarre considerando la señal de contacto, lo que permite al planificador descartar agarres inestables antes de ejecutarlos.
- Inserción de precisión (peg-in-hole): al modelar la dinámica táctil, CAWM puede anticipar fuerzas de contacto anómalas y ajustar la trayectoria en consecuencia.
- Planificación basada en modelos (MPC): el modelo actúa como simulador aprendido dentro de un bucle de control predictivo, reduciendo la necesidad de simuladores físicos exactos.
- Aumento de datos para entrenamiento de políticas: generar rollouts sintéticos con contacto realista para entrenar políticas de manipulación por refuerzo.
- Detección de fallos de agarre: comparar la predicción táctil del modelo con la observación real para identificar deslizamientos o pérdidas de contacto.
- Investigación en world models multimodales: servir como base para experimentos que combinen visión, propiocepción y tacto en un único modelo generativo.
- Simulación de entornos de contacto para evaluación de políticas antes del despliegue en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (105,6 GB) sugiere que la inferencia en precisión completa requiere hardware de clase servidor (A100 80 GB, H100 80 GB o configuraciones multi-GPU), pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el volumen del repositorio hace improbable que quepa en GPUs de consumo sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de difusión robótica, el despliegue típico sería mediante scripts de PyTorch o Diffusers, pero no se especifica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAWM (aabyaneh) | World model táctil para robótica | no disponible | no disponible | MIT | Gated en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa fiable con modelos de la misma categoría. Los world models táctiles abiertos son poco frecuentes y no se han identificado alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): la descarga requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad inmediata.
- Ausencia de documentación técnica pública: no se detallan parámetros, dataset, arquitectura exacta ni procedimiento de entrenamiento, lo que dificulta evaluar su idoneidad antes de la descarga.
- Tamaño del repositorio muy elevado (105,6 GB), con implicaciones de almacenamiento y ancho de banda.
- Riesgo de alucinación en predicciones de dinámica: como todo modelo generativo, puede producir rollouts plausibles pero físicamente incorrectos, especialmente fuera de la distribución de entrenamiento.
- Sesgos desconocidos: no se documenta la composición del dataset ni la diversidad de entornos, objetos o sensores táctiles cubiertos.
- Sin benchmarks publicados: no es posible comparar su rendimiento con alternativas de forma objetiva.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones adicionales del acceso gated antes de desplegar en producción.
- Modelo no lingüístico: no debe evaluarse con métricas de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/aabyaneh/cawm
