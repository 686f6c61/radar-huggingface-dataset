# balllvin/d1-omni-600M-MLX-499MB

## Resumen

d1-omni-600M-MLX-499MB es una cuantización en formato MLX del modelo multimodal LiquidAI/d1-omni-600M, publicada por el usuario balllvin en Hugging Face. El modelo original, desarrollado por Liquid AI, es un modelo de decisión de tipo "liquid" (arquitectura derivada de las redes neuronales líquidas, no un transformer convencional) orientado a tareas de razonamiento y decisión sobre entradas de imagen y texto, con unos 587 millones de parámetros totales. Esta versión concreta aplica cuantización de precisión mixta en 6 bits y 4 bits para reducir el peso del repositorio a aproximadamente 1,3 GB, lo que la hace apta para ejecución local en Apple Silicon mediante la librería MLX.

La relevancia de esta ficha reside en que permite evaluar rápidamente el modelo base a través de su variante cuantizada para MLX, útil para desarrolladores que trabajan en macOS con chips de la serie M y necesitan un modelo pequeño de visión-lenguaje para prototipado. El modelo base está pensado para tareas de decisión y clasificación multimodal más que para generación de texto abierta de propósito general, lo que condiciona fuertemente sus casos de uso.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. La licencia declarada es lfm1.0, con implicaciones para uso comercial que conviene revisar antes de integrar el modelo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | d1_omni (modelo de decisión tipo "liquid", no transformer convencional; requiere custom_code) |
| Parametros totales | 587.161.089 (datos reales de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | precisión mixta 6-bit y 4-bit (formato MLX) |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-omni-600M pertenece a la familia de modelos "d1" de Liquid AI, construidos sobre arquitecturas de redes neuronales líquidas en lugar de la atención transformer estándar. El tag `d1_omni` y la pipeline `image-text-to-text` indican que el modelo acepta entradas de imagen y texto y produce decisiones o clasificaciones, no necesariamente texto libre. La etiqueta `custom_code` implica que la carga del modelo requiere código personalizado incluido en el repositorio, y no es compatible con un `AutoModel` estándar sin más.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en la información proporcionada. La cuantización de esta variante es de precisión mixta: combina capas en 6 bits y 4 bits, lo que reduce el tamaño a 1,3 GB frente al modelo original. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Tareas de decisión y razonamiento multimodal, según la naturaleza del modelo base d1-omni.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitadas al inglés (tag `en`).
- Modo thinking, visión o audio especial: no disponible en la información más allá de la entrada de imagen.
- Ejecución local en Apple Silicon mediante MLX.

## Casos de uso

- Prototipado de clasificación multimodal en macOS: el modelo puede cargarse con MLX en un Mac con chip M para experimentar con decisiones sobre pares imagen-texto sin necesidad de GPU dedicada, gracias a su tamaño reducido de 1,3 GB.
- Filtrado y moderación de contenido visual: dado su carácter de modelo de decisión, puede emplearse para etiquetar imágenes según criterios predefinidos en un pipeline de revisión.
- Asistentes de accesibilidad en local: integración en aplicaciones de escritorio que describan o clasifiquen imágenes sin enviar datos a la nube, aprovechando la inferencia local en Apple Silicon.
- Investigación en arquitecturas líquidas: sirve como banco de pruebas para comparar el comportamiento de redes líquidas frente a transformers pequeños en tareas de decisión multimodal.
- Automatización de tareas de selección visual: por ejemplo, elegir entre opciones representadas en imágenes en flujos de trabajo internos, dado el enfoque del modelo en decisiones.
- Evaluación de cuantizaciones MLX: útil para medir la degradación de precisión de una cuantización mixta 6/4 bits frente al modelo original en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB de pesos más overhead de activaciones y caché; en la práctica, unos 2-3 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple M1/M2/M3/M4 con al menos 8 GB de memoria unificada; no está pensado para GPU NVIDIA por el formato MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip de la serie M.
- Opciones de despliegue: librería MLX y mlx-vlm; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI por el formato y el código personalizado.
- Latencia y throughput estimados: no disponible en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| d1-omni-600M-MLX-499MB (esta ficha) | 587 M | no disponible | lfm1.0 (gated) | Hugging Face, acceso restringido | safetensors MLX |
| LiquidAI/d1-omni-600M (base) | 587 M | no disponible | lfm1.0 | Hugging Face | safetensors |
| Alternativas de visión-lenguaje pequeñas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia lfm1.0: conviene revisar las restricciones de uso comercial antes de integrarlo en productos.
- Solo soporta inglés, lo que limita su uso en entornos en castellano.
- Al ser un modelo de decisión y no de generación abierta, no es adecuado para tareas de texto libre o conversación general.
- Riesgo de alucinación y sesgos: no hay información publicada sobre evaluación de sesgos en la información disponible.
- La cuantización mixta 6/4 bits puede degradar la precisión frente al modelo original; no se documentan métricas de degradación.
- Requiere código personalizado (`custom_code`) para cargarse, lo que complica la integración con herramientas estándar.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto máxima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/d1-omni-600M-MLX-499MB
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
