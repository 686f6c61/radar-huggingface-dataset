# fastforks/starnet-s4-in1k-fp16

## Resumen

`fastforks/starnet-s4-in1k-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/starnet_s4.in1k`, una red convolucional StarNet de la familia "Rewrite the Stars" (ma-xu/Rewrite-the-Stars), distribuida por la librería `timm`. El modelo original está entrenado sobre ImageNet-1k y este repositorio lo redistribuye en un formato optimizado para inferencia en FP16 dentro del ecosistema FastForks.

La conversión no implica reentrenamiento: se parte del checkpoint original de `timm` y se aplica un proceso de plegado de capas BatchNorm sobre las capas adyacentes, manteniendo en FP32 los vectores y tensores sensibles a la precisión. El resultado reduce el tamaño del checkpoint de 30,03 MB a 15,04 MB, lo que disminuye el coste de descarga y almacenamiento sin alterar las salidas numéricas respecto al original en modo FP16.

Es relevante porque permite desplegar un clasificador de imágenes ligero (StarNet S4) en GPUs de consumo con menor huella de memoria y ancho de banda, manteniendo equivalencia funcional verificada con el checkpoint de referencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN StarNet (familia Rewrite the Stars), variante S4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | FP16 (precision mixta: FP16 con vectores y tensores sensibles en FP32) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint de 15,04 MB) |

## Arquitectura y entrenamiento

StarNet es una red convolucional diseñada en el trabajo "Rewrite the Stars" (ma-xu/Rewrite-the-Stars). La variante `starnet_s4.in1k` corresponde a un modelo de la familia S4 entrenado sobre ImageNet-1k y distribuido a través de `timm`. No se dispone en la información proporcionada de detalles sobre el número exacto de parámetros, el número de tokens o imágenes de entrenamiento, ni sobre si se aplicaron técnicas de ajuste posteriores como RLHF o DPO (no aplicables a un clasificador de visión).

La innovación técnica de este repositorio concreto no está en la arquitectura sino en el proceso de conversión: el conversor `fp16_autokeep.py` de FastForks pliega 51 capas BatchNorm en capas adyacentes usando la misma aritmética que el cargador de inferencia, comprueba qué plegados funcionan en ambos modos CUDA (`portable` y `kernels`) y conserva el checkpoint exacto más pequeño. Los vectores y tensores sensibles a la precisión permanecen en FP32. La validación en una RTX 5060 Ti muestra tensores idénticos y salidas golden idénticas entre el original cargado en CUDA FP16 y esta copia (249 tensores y 1 llamada golden en modo `portable`; 298 tensores y 2 llamadas golden en modo `kernels`).

## Capacidades

- Clasificación de imágenes sobre las clases de ImageNet-1k (modelo base `timm/starnet_s4.in1k`).
- Extracción de características visuales mediante la red convolucional StarNet.
- Inferencia en precisión mixta FP16 con equivalencia numérica verificada frente al checkpoint original en CUDA FP16.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa: es un clasificador discriminativo.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No tiene capacidades multilingües (no hay componente de lenguaje).
- No incluye modo thinking, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción con requisitos de memoria reducidos: el checkpoint de 15,04 MB en FP16 permite cargar el modelo en GPUs de consumo y servir predicciones de ImageNet-1k con menor huella de VRAM y ancho de banda que el original en FP32.
- Prototipado rápido de pipelines de visión: al ser un modelo StarNet S4 ligero, es adecuado para validar etapas de preprocesado, aumentado de datos y evaluación en entornos de desarrollo antes de escalar a modelos mayores.
- Extracción de embeddings visuales para búsqueda por similitud: las características intermedias de la CNN pueden usarse como representación de imagen en sistemas de recuperación o clustering.
- Clasificación en dispositivos con VRAM limitada (por ejemplo, tarjetas de gama de entrada o entornos embebidos con CUDA): la reducción a la mitad del tamaño del checkpoint facilita el despliegue en memoria restringida.
- Benchmarking de conversiones FP16: el repositorio sirve como referencia reproducible (SHA-256 del original y del convertido documentados) para validar herramientas de cuantización y plegado de BatchNorm en otros modelos `timm`.
- Integración en pipelines de `timm`/FastForks: al conservar la equivalencia numérica con el checkpoint original en CUDA FP16, puede sustituir al original en flujos existentes que ya usen el cargador compatible de FastForks.
- Fine-tuning sobre dominios específicos: el checkpoint FP16 puede servir como punto de partida para ajuste en tareas de clasificación visual con datasets propios, aunque para entrenamiento completo conviene partir del original en FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia numérica entre el checkpoint original y esta conversión en una RTX 5060 Ti, con tensores y salidas golden idénticos en los modos `portable` y `kernels`. No se proporcionan métricas de precisión (top-1, top-5) sobre ImageNet-1k ni latencias o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 15,04 MB en disco en FP16, por lo que la huella en VRAM es muy reducida y cabe holgadamente en cualquier GPU con CUDA.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la validación se realizó en una RTX 5060 Ti.
- Cabe en GPU de consumo: sí, en toda la gama RTX y en GPUs de entrada con CUDA.
- Opciones de despliegue: cargador de FastForks (requerido para el checkpoint convertido, ya que usa metadatos de BatchNorm propios); para uso general-purpose se recomienda el checkpoint original de `timm` (`timm/starnet_s4.in1k`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/starnet-s4-in1k-fp16 | no disponible | no aplica (vision) | equivalencia verificada con el original en FP16; sin metricas top-1/top-5 publicadas | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| timm/starnet_s4.in1k | no disponible | no aplica (vision) | checkpoint de referencia; sin metricas en la informacion disponible | Apache-2.0 | Hugging Face via timm |
| Otras variantes StarNet (Rewrite the Stars) | no disponible | no aplica (vision) | no disponible | no disponible | repositorio ma-xu/Rewrite-the-Stars |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (por ejemplo, otras CNN ligeras de `timm` como MobileNet o EfficientNet) en parámetros, contexto o rendimiento, ya que la información proporcionada no incluye esas métricas.

## Limitaciones y advertencias

- El checkpoint convertido requiere un cargador compatible con FastForks (usa metadatos de BatchNorm propios); para uso general-purpose debe emplearse el checkpoint original `timm/starnet_s4.in1k`.
- Es un clasificador de imágenes de ImageNet-1k: no genera texto, no razona y no soporta tareas de lenguaje.
- No se han publicado métricas de precisión (top-1, top-5) en la información disponible, por lo que el rendimiento real en tareas downstream no está cuantificado.
- La equivalencia numérica solo se ha verificado en una RTX 5060 Ti y en los modos `portable` y `kernels`; no hay garantía documentada en otras GPUs o versiones de CUDA.
- Riesgo de sesgos: no disponible en la información proporcionada; al estar entrenado sobre ImageNet-1k, hereda los sesgos de ese dataset.
- Riesgo de alucinación: no aplica en el sentido habitual (modelo discriminativo), pero sí existe riesgo de clasificación errónea en clases fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia; debe revisarse el fichero NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 2026-12-17; no hay evidencia de mantenimiento continuado.
- El tamaño del repo figura como 0.0 GB en los metadatos, lo que puede indicar que los pesos no están incluidos o que la medición no se ha actualizado; conviene verificar la disponibilidad real del fichero safetensors antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/starnet-s4-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/starnet_s4.in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/starnet_s4.in1k/resolve/58d1fd51e6737653446cef5ac3bc75328a88ef65/model.safetensors
- Repositorio Rewrite the Stars: https://github.com/ma-xu/Rewrite-the-Stars
- Conversor FastForks (fp16_autokeep.py): https://github.com/kleinicke/fastforks/blob/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools/fp16_autokeep.py
- Repositorio FastForks: https://github.com/kleinicke/fastforks
