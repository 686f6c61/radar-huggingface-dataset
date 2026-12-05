# acvlab/ABot-World-0-5-5B-Iris

## Resumen

ABot-World 0.5 Iris es un modelo generativo de vídeo de 5.270 millones de parámetros desarrollado por el equipo acvlab (AMAP CVLab) como parte de la familia ABot-World 0.5. Se trata de un modelo de mundo (*world model*) causal orientado a la generación de vídeo interactivo en tiempo real: dado un fotograma o una imagen de referencia y una secuencia de acciones, predice la evolución física de la escena. La etiqueta `ci2v` de Hugging Face apunta a un pipeline de imagen-a-vídeo condicionado (imagen + contexto de interacción), y el modelo se distribuye a través de la librería `diffusers`.

El modelo se construye mediante ajuste fino supervisado sobre `Wan-AI/Wan2.2-TI2V-5B`, un transformer de difusión texto-imagen-a-vídeo de 5B parámetros, y hereda de la cadena de modelos `acvlab/ABot-World-0-5B-LF` y `acvlab/ABot-World-0-5-5B-Iris-BiT`. Su rasgo diferencial es el entrenamiento sobre el dataset `acvlab/ABot-World-Explorer-500h`, con anotaciones de *Chain of Causation* (CoC) y un componente denominado PhysTracer que preserva la coherencia física entre acciones consecutivas (colisiones, caídas, contacto con superficies).

Es relevante ahora porque aborda una de las carencias clásicas de los generadores de vídeo: la consistencia física a lo largo de interacciones encadenadas. Frente a modelos que generan clips aislados, Iris está pensado para simulaciones interactivas donde el resultado de una acción condiciona el estado inicial de la siguiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (vídeo causal interactivo), ajustado desde Wan2.2-TI2V-5B |
| Parametros totales | 5.270.329.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por ventana temporal de vídeo; valor no publicado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de la comunidad no documentadas) |
| Idiomas soportados | zh, en (etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |
| Tamano del repo | 27,8 GB |
| Pipeline | ci2v (imagen + contexto a vídeo) |
| Modelo base | Wan-AI/Wan2.2-TI2V-5B |

## Arquitectura y entrenamiento

Iris es un modelo de difusión para vídeo construido sobre el backbone de Wan2.2-TI2V-5B, un transformer de difusión que acepta condicionamiento de texto e imagen. El ajuste fino transforma ese generador generalista en un modelo de mundo causal: en lugar de producir un clip independiente, el modelo recibe el estado visual actual más una acción y genera el siguiente estado, de modo que las predicciones se encadenan. La model card describe este encadenamiento como *Chain of Causation* (CoC), donde el resultado físico de una acción define las condiciones iniciales de la siguiente.

El entrenamiento se apoya en el dataset `acvlab/ABot-World-Explorer-500h` (500 horas), con anotaciones generadas por PhysTracer, un componente que localiza y etiqueta clips que preservan los vínculos causales entre acciones (colisiones, caídas, contacto con superficies). No se detalla en la información disponible el número exacto de tokens de vídeo, la composición completa del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones de inferencia como decodificación especulativa; la propuesta técnica diferencial es el condicionamiento causal sobre el dataset anotado.

## Capacidades

- Generación de vídeo condicionada por imagen y por acción (pipeline `ci2v`), orientada a interacción en tiempo real.
- Predicción de evolución física de escenas: colisiones, caídas y contacto con superficies, reforzada por el entrenamiento con CoC.
- Encadenamiento multi-paso de estados: la salida de un paso alimenta el siguiente, lo que permite simulaciones interactivas continuas.
- Modelo de mundo para agentes y entornos simulados (world modeling), no un chatbot de texto.
- Soporte de idiomas zh y en en el condicionamiento textual, según las etiquetas de la model card.
- No se documentan en la información disponible capacidades de tool calling, function calling ni razonamiento textual multi-paso.

## Casos de uso

- Simulación interactiva de entornos físicos: el modelo predice el siguiente estado visual tras una acción del agente, lo que permite construir bucles de simulación donde cada paso condiciona el siguiente gracias al entrenamiento CoC.
- Generación de vídeo para robótica y planificación: sirve como modelo de mundo para predecir consecuencias visuales de acciones antes de ejecutarlas en un entorno real, reduciendo el coste de prueba y error.
- Prototipado de videojuegos y entornos 3D: genera secuencias de vídeo reactivas a la entrada del usuario para validar mecánicas de interacción sin motor gráfico completo.
- Investigación en física de escenas: permite estudiar la coherencia de colisiones y caídas generadas, usando el dataset 500h como referencia de evaluación.
- Creación de contenido audiovisual condicionado: partiendo de una imagen de referencia y una secuencia de acciones, produce clips coherentes temporalmente para previsualización.
- Evaluación de modelos de mundo: al estar disponible en `diffusers` con pesos safetensors y licencia Apache 2.0, se integra en pipelines de investigación para comparar consistencia física frente a otros generadores de vídeo.
- Docencia y divulgación: demos interactivas de generación de vídeo causal en tiempo real con infraestructura de GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 5.270 millones de parámetros en safetensors, los pesos en precisión completa o bf16 ocupan aproximadamente 10,5 GB; el repositorio completo son 27,8 GB, lo que sugiere pesos en varias precisiones o componentes adicionales.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, se requiere una GPU con al menos 16-24 GB de VRAM para bf16, y probablemente más para generación de vídeo con múltiples fotogramas.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y modelos con 24 GB o más, aunque no está confirmado oficialmente.
- Opciones de despliegue: librería `diffusers` (formato nativo del modelo). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ABot-World 0.5 Iris | 5,27B | no disponible | Vídeo causal interactivo (ci2v) | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-TI2V-5B | 5B (aprox.) | no disponible | Texto-imagen-a-vídeo | no disponible en la información | Hugging Face (modelo base) |
| ABot-World 0.5 Iris-BiT | no disponible | no disponible | Variante del mismo modelo | Apache 2.0 | Hugging Face, ModelScope |

La comparación con generadores de vídeo de propósito general no puede completarse con datos verificables en la información disponible; los únicos términos de comparación documentados son el modelo base Wan2.2-TI2V-5B y la variante Iris-BiT de la misma familia.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la información disponible; al entrenarse sobre un dataset propio de 500 horas, puede heredar sesgos de dominio y de las escenas capturadas.
- Riesgo de alucinación física: aunque el entrenamiento CoC busca preservar la causalidad, no hay benchmarks publicados que cuantifiquen la fidelidad física en escenarios fuera de distribución.
- Limitaciones de idioma: el condicionamiento textual solo está etiquetado para chino e inglés; otros idiomas no están garantizados.
- Longitud de contexto temporal no publicada: no se conoce cuántos fotogramas o segundos puede mantener coherentes en un encadenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Wan2.2 y del dataset 500h, cuyas licencias no se detallan en la información proporcionada.
- Es un modelo de difusión de vídeo, no un LLM: no soporta tool calling, agentes textuales ni razonamiento simbólico.
- Requisitos de hardware elevados para generación de vídeo; no apto para entornos sin GPU de gama alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acvlab/ABot-World-0-5-5B-Iris
- Variante Iris-BiT en Hugging Face: https://huggingface.co/acvlab/ABot-World-0-5-5B-Iris-BiT
- Dataset 500h en Hugging Face: https://huggingface.co/datasets/acvlab/ABot-World-Explorer-500h
- Dataset 4D en Hugging Face: https://huggingface.co/datasets/acvlab/ABot-World-Explorer-4D
- Paper en arXiv: https://arxiv.org/abs/2612.05986
- Paper en Hugging Face: https://huggingface.co/papers/2612.05986
- Código en GitHub: https://github.com/amap-cvlab/ABot-World
- Página del proyecto: https://amap-cvlab.github.io/ABot-World/
- Studio: https://abot-world.amap.com
- Reactor: https://go.reactor.inc/abot-halo
- Modelo en ModelScope: https://modelscope.cn/models/amap_cvlab/ABot-World-0-5-5B-Iris
- Variante Iris-BiT en ModelScope: https://modelscope.cn/models/amap_cvlab/ABot-World-0-5-5B-Iris-BiT
- Dataset 500h en ModelScope: https://modelscope.cn/datasets/amap_cvlab/ABot-World-Explorer-500h
- Dataset 4D en ModelScope: https://modelscope.cn/datasets/amap_cvlab/ABot-World-Explorer-4D
