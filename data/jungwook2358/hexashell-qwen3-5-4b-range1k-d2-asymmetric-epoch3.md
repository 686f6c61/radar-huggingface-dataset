# jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-Asymmetric-Epoch3

## Resumen

HexaShell-Qwen3.5-4B-Range1K-D2-Asymmetric-Epoch3 es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por el usuario jungwook2358 y orientado a robótica. El modelo hereda la arquitectura y el pipeline image-text-to-text del Qwen3.5-4B original, con 4.539.265.536 parámetros totales, y añade un formato de observación específico denominado HexaShell junto con un conjunto de datos propio de 10.527 ejemplos.

El entrenamiento se realizó en dos fases: primero un checkpoint inicial denominado Asymmetric D2 y después una continuación de dos épocas adicionales con 658 actualizaciones extra, sumando 987 actualizaciones totales con batch global de 32 y tasa de aprendizaje máxima de 1e-5. Durante el ajuste se entrenó únicamente el modelo de lenguaje, manteniendo congelados el codificador de visión y el merger.

Su relevancia radica en que ejemplifica el patrón de especialización de modelos multimodales de código abierto para tareas de robótica mediante SFT ligero sobre un backbone de 4B, con licencia Apache 2.0 y pesos en safetensors, lo que facilita su integración en pipelines de transformers y su validación en simulación antes de su despliegue en hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; detalles internos no disponibles |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos publicados son BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal que procesa entradas de imagen y texto, y aplica un ajuste fino supervisado sobre un conjunto de datos propio: jungwook2358/hexashell-range1k-d2-qstudy, con 10.527 ejemplos en el split de entrenamiento. El ajuste se centró exclusivamente en el modelo de lenguaje; el codificador de visión y el merger permanecieron congelados, lo que reduce el coste computacional y preserva las capacidades visuales del modelo base.

El proceso de entrenamiento consta de un checkpoint Asymmetric D2 inicial seguido de una continuación de dos épocas con 658 actualizaciones adicionales, reiniciando optimizador y planificador desde la época uno. En total se realizaron 987 actualizaciones con batch global de 32 y tasa de aprendizaje máxima de 1e-5. La model card menciona "candidate weights" dependientes de la dirección, pero no se detalla el mecanismo técnico subyacente ni los datos de composición del dataset más allá del número de ejemplos. Tampoco se documenta el uso de RLHF, DPO ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Interpretación de observaciones en el formato HexaShell, específico para robótica.
- Generación de acciones o comandos orientados a control robótico, según el propósito declarado del ajuste.
- Conversación multiturno (etiqueta "conversational" en los metadatos).
- Capacidades visuales heredadas del Qwen3.5-4B base, con el codificador de visión congelado durante el ajuste.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento: la model card indica explícitamente desactivar el pensamiento ("Disable thinking") durante el uso, sin detallar el formato de las etiquetas think.

## Casos de uso

- Control robótico basado en observaciones visuales: el modelo recibe imágenes del entorno en formato HexaShell y genera acciones candidatas que deben validarse en simulación antes de ejecutarse en hardware real.
- Investigación en aprendizaje por imitación: sirve como punto de partida para experimentos de SFT sobre modelos multimodales de 4B, ya que el ajuste solo entrena el modelo de lenguaje y mantiene congelado el codificador visual.
- Evaluación de formatos de observación estructurados: permite estudiar cómo un formato específico (HexaShell) condiciona la generación de acciones en tareas de manipulación o navegación.
- Generación de trayectorias candidatas en entornos simulados: el modelo puede proponer secuencias de acciones que un planificador o un simulador filtra antes de su ejecución.
- Prototipado de asistentes robotizados con entrada visual: al ser un modelo de 4B con licencia Apache 2.0, es viable desplegarlo en estaciones de trabajo con GPU consumer para pruebas de concepto.
- Análisis comparativo de checkpoints intermedios: la existencia de checkpoints previos (Asymmetric D2, época uno) facilita estudios de ablación sobre el número de épocas y el reinicio del optimizador.
- Integración en pipelines de transformers: al usar el mismo procesador multimodal y pesos BF16 del modelo base, puede cargarse con la librería transformers estándar y servir como endpoint compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4.539.265.536 parámetros × 2 bytes), más overhead de activaciones y del codificador visual; no se proporcionan cifras oficiales.
- En cuantización de 8 bits, la estimación teórica de pesos ronda los 4,5 GB; en 4 bits, unos 2,3 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo es compatible con GPU consumer de gama alta (por ejemplo, RTX 4090) en BF16, aunque esto es una estimación y no un dato del autor.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Range1K-D2-Asymmetric-Epoch3 | 4.539.265.536 | No disponible | Apache 2.0 | SFT multimodal para robótica sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B (modelo base) | No disponible en la información | No disponible | No disponible en la información | Modelo multimodal generalista del que deriva el ajuste |
| HexaShell-Qwen3.5-4B-Range1K-D2-Asymmetric (época uno) | No disponible | No disponible | Apache 2.0 (según el repositorio derivado) | Checkpoint previo del mismo autor, base de esta continuación |

No se dispone de datos de rendimiento comparativo ni de otros modelos de robótica multimodal en la información proporcionada.

## Limitaciones y advertencias

- El modelo está altamente especializado en el formato HexaShell; fuera de ese formato o de tareas de robótica, su comportamiento puede degradarse respecto al Qwen3.5-4B base.
- La model card advierte de que las acciones generadas deben validarse en simulación antes de usarse en hardware real; no debe desplegarse directamente en robots físicos sin esa validación.
- Se recomienda desactivar el modo de pensamiento ("Disable thinking") durante la inferencia; no se documenta el comportamiento con el modo activado.
- El codificador de visión y el merger están congelados, por lo que las capacidades visuales no se han adaptado al dominio específico del dataset.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de seguridad.
- No se especifican los idiomas soportados; el dataset de ajuste parece orientado a un único formato técnico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse en su repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se detalla la composición del dataset de entrenamiento más allá del número de ejemplos (10.527), lo que dificulta evaluar su cobertura y posibles sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-Asymmetric-Epoch3
- Checkpoint previo (época uno): https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-Asymmetric/tree/fd1a22e160de1a67757de57f50dffeb607f45256
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-range1k-d2-qstudy/tree/3ba50d9bbe790a84231801de87d660422789a9e3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
