# michaelw9999/Qwen4-35B-A3B-MXFP8-GGUF

## Resumen

Qwen4-35B-A3B-MXFP8-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, publicado por el usuario michaelw9999. Se trata de una conversión experimental que aplica el formato MXFP8 (Microscaling FP8) sobre los pesos del modelo base original de Qwen, con el objetivo de reducir el espacio en disco y permitir su ejecución en hardware con soporte de coma flotante de 8 bits. El repositorio ocupa 120,6 GB y el archivo GGUF principal pesa 56,34 GiB.

El modelo base Qwen4-35B-A3B es un modelo de arquitectura MoE (Mixture of Experts) con 35 mil millones de parámetros totales y 3 mil millones de parámetros activos por token, según indica su nombre. No obstante, los metadatos del repositorio reportan 56.376.690.560 parámetros totales en los pesos safetensors, una discrepancia que conviene tener en cuenta. Esta ficha se centra en la versión cuantizada publicada, no en el modelo original.

La relevancia de esta publicación es fundamentalmente práctica: ofrece una vía para ejecutar un modelo MoE de gran tamaño en entornos locales mediante una rama específica de llama.cpp con soporte MXFP8 en CUDA. Al tratarse de una versión preliminar y experimental, debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), según nomenclatura del modelo base; detalles no disponibles |
| Parametros totales | 56.376.690.560 (según safetensors del repo); el nombre indica 35B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (Microscaling FP8) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B más allá de su carácter MoE con 35B parámetros totales y 3B activos, según la nomenclatura. No se especifican el número de expertos, la estrategia de enrutamiento, la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas del modelo base.

Respecto a esta publicación concreta, se trata de una cuantización a MXFP8 realizada con llama.cpp (con soporte de imatrix, según los tags) y empaquetada en GGUF. El autor indica que el proceso es experimental y no está finalizado, y que requiere una bifurcación específica de llama.cpp con backend CUDA para MXFP8. No se aportan detalles sobre el algoritmo de cuantización, la calibración con imatrix ni las métricas de degradación respecto al modelo original.

## Capacidades

- Generación de texto conversacional: el tag "conversational" sugiere un ajuste orientado a diálogo, aunque no se detallan las capacidades exactas.
- Razonamiento y matemáticas: no confirmado en la información disponible.
- Generación de código: no confirmado en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local mediante llama.cpp con la rama mxfp8_cuda.

## Casos de uso

- Evaluación experimental de cuantización MXFP8: este repositorio sirve para probar el rendimiento y la calidad del formato MXFP8 frente a otras cuantizaciones (Q4_K_M, Q8_0, etc.) en un modelo MoE de gran tamaño, usando la rama mxfp8_cuda de llama.cpp.
- Inferencia local en estaciones de trabajo con GPU: al reducir el peso a 56,34 GiB, permite desplegar el modelo en GPUs con suficiente VRAM (por ejemplo, A100 80 GB o H100) sin necesidad de infraestructura multinodo.
- Desarrollo de prototipos conversacionales: dado el tag "conversational", puede emplearse para construir demos de chat local antes de migrar a una versión estable del modelo.
- Investigación sobre eficiencia de MoE: permite estudiar el comportamiento de un modelo con 3B parámetros activos en hardware de gama alta, comparando latencia y throughput con variantes de menor precisión.
- Pruebas de integración con llama.cpp: útil para validar la rama mxfp8_cuda y reportar feedback al autor, tal como solicita en la model card.
- Benchmarking interno de cuantizaciones: comparar la perplejidad y la calidad de salida de MXFP8 frente a otras variantes GGUF del mismo modelo base para decidir qué formato adoptar en un pipeline propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 56,34 GiB solo para los pesos, más overhead de contexto y caché KV; en la práctica se recomienda una GPU con 80 GB o más.
- GPU recomendadas: A100 80 GB, H100 80 GB; posible en configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No de forma completa en una sola GPU de consumo (RTX 4090 tiene 24 GB). Podría intentarse con offloading parcial a CPU/RAM, con penalización severa de latencia.
- Opciones de despliegue: exclusivamente llama.cpp con la rama mxfp8_cuda (backend CUDA). No se indica compatibilidad con vLLM, TGI, Ollama u otros motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8-GGUF (este) | 56,4B (safetensors) / 35B (nombre) | no disponible | GGUF MXFP8 | no disponible | Experimental |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | safetensors | no disponible | Original |
| Otras cuantizaciones GGUF del mismo base (Q4_K_M, Q8_0) | 35B totales / 3B activos | no disponible | GGUF | no disponible | Estables en llama.cpp |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Versión experimental y no finalizada: el propio autor advierte que el formato y los archivos pueden cambiar.
- Requiere una bifurcación no oficial de llama.cpp (mxfp8_cuda); no funciona con la versión estable ni con otros motores de inferencia.
- Licencia no especificada en el repositorio: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base Qwen4-35B-A3B.
- Idiomas soportados no documentados.
- Discrepancia entre el nombre (35B) y los parámetros reportados en safetensors (56,4B): conviene verificar el modelo base antes de asumir capacidades.
- Riesgo de degradación de calidad por la cuantización MXFP8, no cuantificada en la información disponible.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta variante.
- Sin datos de benchmarks ni de evaluación de sesgos.
- Repositorio con 0 likes y autor individual: menor garantía de mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/michaelw9999/Qwen4-35B-A3B-MXFP8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rama de llama.cpp con soporte MXFP8 CUDA: https://github.com/michaelw9999/llama.cpp/tree/mxfp8_cuda
