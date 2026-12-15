# hyeminboo/Rotus-CoF

## Resumen

Rotus-CoF es un modelo multimodal de tipo image-text-to-text desarrollado por hyeminboo (Hyemin Boo, Yeongeun Byeon y Jiyoung Lee, Universidad de Mujeres Ewha) que parte de xintongzhang/CoF-rl-model-7b y aplica una etapa de post-entrenamiento denominada Rotus, orientada a la calibracion de la capacidad de rechazo (refusal) en agentes multimodales que usan herramientas. El modelo aprende a rechazar preguntas que no pueden responderse a partir de la imagen proporcionada y a explicar que evidencia falta, en lugar de inventar una respuesta.

El backbone es Qwen2.5-VL-7B, con 8.292.166.656 parametros totales segun los metadatos del Hub y un tamano de repositorio de 16,6 GB. La arquitectura, el contexto y el resto de especificaciones heredan del modelo base Qwen2.5-VL-7B, ya que Rotus no modifica la arquitectura, solo los pesos mediante ajuste fino.

Su relevancia radica en el problema concreto de la fiabilidad en agentes multimodal con tool calling: cuando la imagen no contiene la informacion necesaria, un agente sin calibracion tiende a alucinar o a invocar herramientas de forma innecesaria. Rotus-CoF se publica bajo licencia Apache 2.0, con dataset de entrenamiento HARD y benchmark de evaluacion HARD-X asociados, y esta pensado para investigacion en agentes multimodales y evaluacion de comportamiento de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL-7B como backbone) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-VL-7B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Rotus-CoF mantiene la arquitectura del modelo base xintongzhang/CoF-rl-model-7b, que a su vez se construye sobre Qwen2.5-VL-7B. Qwen2.5-VL es un transformer multimodal que combina un codificador de vision con un modelo de lenguaje y un adaptador multimodal, con soporte para entrada de imagen y texto y salida de texto. El pipeline declarado en el Hub es image-text-to-text.

El entrenamiento de Rotus consiste en una etapa de post-entrenamiento de calibracion del rechazo, aplicada sobre un agente ya entrenado con CoF (Chain-of-Focus) y refinamiento por refuerzo (reinforcement-learning). El objetivo es que el agente rechace preguntas no respondibles desde la imagen y explique la evidencia ausente. Los datos de entrenamiento provienen del dataset hyeminboo/HARD y la evaluacion se realiza con el benchmark hyeminboo/HARD-X. No se dispone en la informacion proporcionada del numero de tokens, la composicion del dataset, ni de detalles sobre el algoritmo de RL empleado (por ejemplo, PPO o GRPO) o sobre si hubo etapas adicionales de DPO.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text).
- Razonamiento multimodal sobre el contenido visual de la entrada.
- Uso de herramientas (tool calling / function calling) como agente multimodal.
- Razonamiento multi-paso en el contexto de agentes que encadenan llamadas a herramientas.
- Rechazo calibrado: identifica preguntas no respondibles desde la imagen y explica que evidencia falta.
- Capacidad de refusal explicativo, orientada a reducir alucinaciones cuando la imagen no contiene la informacion solicitada.
- Soporte multilingue limitado al ingles segun los metadatos del modelo.

## Casos de uso

- Agentes multimodales con rechazo fiable: en pipelines donde el usuario sube una imagen y formula una pregunta, el modelo puede decidir si la imagen contiene evidencia suficiente y, en caso contrario, rechazar la consulta indicando que falta informacion, evitando respuestas inventadas.
- Verificacion documental automatizada: en la revision de documentos escaneados o capturas, el modelo puede señalar cuando un dato solicitado no aparece en la imagen, lo que resulta util en flujos de compliance y auditoria.
- Asistentes de soporte con imagenes de usuario: en atencion al cliente donde el usuario envia una captura de pantalla, el modelo puede pedir capturas adicionales o indicar que la imagen no muestra el error, en lugar de suponer la causa.
- Evaluacion de calidad de datasets multimodales: el modelo puede usarse como filtro para detectar pares imagen-pregunta donde la respuesta no es derivable de la imagen, apoyandose en su comportamiento de rechazo calibrado.
- Investigacion en agentes con tool use: como punto de partida para experimentos sobre calibracion de refusal, comparando el comportamiento antes y despues de la etapa Rotus sobre el modelo base CoF.
- Sistemas de inspeccion visual en produccion: en tareas donde la imagen debe contener un objeto o condicion concreta, el modelo puede rechazar la consulta cuando la evidencia visual es insuficiente, reduciendo falsos positivos.
- Integracion en pipelines de agentes con function calling: el modelo puede decidir no invocar herramientas cuando la informacion ya no es recuperable desde la imagen, ahorrando llamadas innecesarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el benchmark HARD-X (hyeminboo/HARD-X) como evaluacion asociada, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia para un modelo de 8.292 millones de parametros en precision bf16, la inferencia requiere aproximadamente 16-17 GB solo para los pesos, mas overhead de activaciones y del codificador de vision.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPU de 24 GB o superiores en bf16, y en GPU consumer de 16-24 GB con cuantizacion.
- Cabe en consumer GPU: previsiblemente si, en GPUs de 24 GB (por ejemplo, RTX 3090 o RTX 4090) en bf16, o en GPUs de 16 GB con cuantizacion de 8 bits o inferior; no confirmado en la informacion proporcionada.
- Opciones de despliegue: el Hub declara text-generation-inference y endpoints_compatible, lo que sugiere compatibilidad con TGI y con la infraestructura de Inference Endpoints de Hugging Face. No se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rotus-CoF | 8.292.166.656 | no disponible | Agente multimodal con refusal calibrado (Qwen2.5-VL-7B) | apache-2.0 | Hugging Face (hyeminboo/Rotus-CoF) |
| xintongzhang/CoF-rl-model-7b | no disponible | no disponible | Agente multimodal CoF con RL (modelo base) | no disponible | Hugging Face |
| Qwen2.5-VL-7B | no disponible en la informacion proporcionada | no disponible | Modelo multimodal generalista de Qwen | no disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita a los modelos referenciados en la informacion proporcionada; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al heredar de Qwen2.5-VL-7B y de CoF-rl-model-7b, puede arrastrar los sesgos de esos modelos.
- Riesgo de alucinacion: el objetivo declarado de Rotus es reducirlo mediante rechazo calibrado, pero no se aportan metricas que cuantifiquen la mejora.
- Limitaciones de contexto o idioma: el modelo declara soporte unicamente de ingles; la longitud de contexto no esta especificada en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; conviene revisar tambien las condiciones del modelo base CoF-rl-model-7b y de Qwen2.5-VL-7B, no detalladas en la informacion proporcionada.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad. El entrenamiento se apoya en un dataset propio (HARD) y un benchmark propio (HARD-X), por lo que los resultados podrian no generalizar a otros dominios. La fecha de creacion del repositorio (2026-12-15) y la cita a AAAI 2027 indican que el trabajo es muy reciente.
- La model card no documenta el procedimiento de inferencia ni los requisitos de herramientas; remite a los repositorios de Rotus y CoF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyeminboo/Rotus-CoF
- Modelo base CoF-rl-model-7b: https://huggingface.co/xintongzhang/CoF-rl-model-7b
- Dataset de entrenamiento HARD: https://huggingface.co/datasets/hyeminboo/HARD
- Benchmark de evaluacion HARD-X: https://huggingface.co/datasets/hyeminboo/HARD-X
- Codigo Rotus: https://github.com/ewha-mmai/rotus
- Codigo CoF (Chain-of-Focus): https://github.com/xtong-zhang/Chain-of-Focus
