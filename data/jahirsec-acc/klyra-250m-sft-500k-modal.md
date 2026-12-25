# jahirsec-acc/Klyra-250M-SFT-500K-Modal

## Resumen

Klyra-250M-SFT-500K-Modal es un modelo de lenguaje de 250 millones de parámetros publicado por el usuario jahirsec-acc en Hugging Face el 22 de diciembre de 2026. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base Klyra-250M-Mid-6K, entrenado con el dataset nvidia/OpenCodeInstruct, lo que orienta su especialización hacia tareas de generación y comprensión de código. Los tags del repositorio lo etiquetan como derivado de la familia Qwen3.

El modelo es un experimento de investigación de escala pequeña (250M parámetros, repositorio de 1,0 GB en safetensors) con soporte únicamente para inglés. Su relevancia es limitada: no incluye model card desarrollada, licencia declarada ni datos de evaluación publicados, por lo que debe considerarse un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (según tags del repositorio; detalles no disponibles) |
| Parametros totales | 250.392.064 (250M) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/INT8 no publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia Qwen3 y que fue obtenido mediante ajuste fino supervisado (SFT) a partir de Klyra-250M-Mid-6K, un modelo intermedio del mismo autor. El entrenamiento SFT empleó el dataset nvidia/OpenCodeInstruct, orientado a instrucciones de código, lo que explica el tag "code" del repositorio.

No se han publicado detalles sobre el número de tokens de entrenamiento (el nombre del modelo sugiere 500K ejemplos o pasos, aunque no está confirmado), la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card apenas contiene la palabra "research." como descripción, por lo que toda la información de entrenamiento más allá de los metadatos debe considerarse no disponible.

## Capacidades

- Generación de texto en inglés, con especialización declarada en código gracias al ajuste con nvidia/OpenCodeInstruct.
- Generación y asistencia en tareas de programación (el tag "code" y el dataset de instrucciones de código son los únicos indicios de capacidades).
- Razonamiento, matemáticas y capacidades multilingües: no disponibles o no documentadas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no documentadas.

## Casos de uso

- Autocompletado de código en editores: un modelo de 250M orientado a instrucciones de código puede ofrecer sugerencias de bajo coste en entornos con recursos muy limitados, siempre que se valide su calidad empíricamente.
- Prototipado de pipelines de análisis estático asistido: uso como componente de clasificación o generación de explicaciones breves sobre fragmentos de código en inglés.
- Experimentación académica en ajuste fino: sirve como punto de partida para investigar SFT sobre modelos pequeños de la familia Qwen3 con datasets de código.
- Evaluación de técnicas de destilación y currículos de entrenamiento: al ser un modelo intermedio (Mid) seguido de un SFT, permite estudiar el efecto de cada fase.
- Generación de documentación técnica breve en inglés a partir de código, con verificación humana obligatoria.
- Pruebas de concepto en entornos educativos: ejecución local en CPU o GPU de gama baja para demostrar conceptos de ajuste supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,5 GB para los pesos (250M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,25-0,5 GB; en 4 bits, menos de 0,25 GB (aunque no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también cabe en GPUs integradas o incluso CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y en la mayoría de portátiles.
- Opciones de despliegue: al publicarse en safetensors, es compatible con bibliotecas estándar de transformers; para llama.cpp/Ollama haría falta convertir los pesos a GGUF, y para vLLM/TGI la compatibilidad depende de que la arquitectura Qwen3 de 250M esté soportada (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klyra-250M-SFT-500K-Modal | 250M | No disponible | Sin benchmarks | No disponible | Hugging Face (safetensors) |
| Klyra-250M-Mid-6K (modelo base) | ~250M | No disponible | Sin benchmarks | No disponible | Hugging Face |
| Modelos de la familia Qwen3 de tamaño pequeño | Variable (no confirmado) | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la información proporcionada solo permite comparar con su propio modelo base.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no está claro si se permite uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Modelo marcado explícitamente como "research": no hay garantías de calidad, estabilidad ni soporte.
- Entrenado únicamente en inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- Sin benchmarks publicados: no hay evidencia objetiva de su calidad en generación de código, razonamiento o instrucciones.
- Riesgo de alucinación elevado por el tamaño reducido (250M parámetros) y por la falta de evaluación.
- Longitud de contexto desconocida: no apto para tareas que requieran ventanas largas sin verificación previa.
- Sin cuantizaciones oficiales ni integración confirmada con motores de inferencia como vLLM, llama.cpp u Ollama.
- Número de descargas muy bajo (35) y sin likes: ecosistema de uso prácticamente inexistente y sin validación comunitaria.
- Sesgos conocidos: no documentados, pero un modelo entrenado principalmente con datos de código en inglés hereda los sesgos de dichos datasets.

## Enlaces

- Hugging Face: https://huggingface.co/jahirsec-acc/Klyra-250M-SFT-500K-Modal
- Modelo base: https://huggingface.co/jahirsec-acc/Klyra-250M-Mid-6K
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
