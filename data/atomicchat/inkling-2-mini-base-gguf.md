# AtomicChat/Inkling-2-Mini-Base-GGUF

## Resumen

Inkling 2 Mini Base GGUF es la versión cuantizada en formato GGUF del checkpoint preentrenado Inkling 2 Mini Base, desarrollado por Thinking Machines Lab y convertido por el equipo de Atomic Chat para su uso con llama.cpp. Se trata de un modelo de arquitectura MoE (mixture of experts) con 26.400 millones de parámetros totales y aproximadamente 5.400 millones de parámetros activos por token, distribuidos en tres pasadas por las capas intermedias. El checkpoint original se publicó bajo licencia Apache 2.0 y esta conversión preserva esa licencia.

El modelo es un base model, es decir, no ha pasado por un proceso de post-entrenamiento orientado a conversación (RLHF/DPO), por lo que su uso previsto es la compleción de texto en bruto y la investigación, no el diálogo con formato de chat. Incluye capacidades multimodales mediante un proyector de visión separado (mmproj en F16), lo que permite pasar imágenes junto con texto en llama.cpp.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar localmente un MoE de 26B con un coste computacional por token reducido (5,4B activos), algo atractivo para investigación y prototipado en hardware de gama alta de consumo o en GPUs de centro de datos. La conversión se realizó partiendo de un checkpoint en NVFP4/MXFP8 convertido a BF16 y posteriormente cuantizado con llama.cpp, sin matriz de importancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); tres pasadas por las capas intermedias |
| Parametros totales | 26.070.385.152 (26,4B segun model card) |
| Parametros activos | 5,4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (texto); proyector de vision F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE). Segun la model card, emplea 26,4B parámetros totales y activa 5,4B por token, con tres pasadas a través de las capas intermedias (soporte Inkling2Loop en llama.cpp). La naturaleza exacta del enrutamiento de expertos, el número de expertos por capa y la dimensión del espacio latente no se detallan en la información disponible.

El checkpoint original fue publicado por Thinking Machines Lab bajo licencia Apache 2.0. Atomic Chat convirtió el checkpoint publicado en NVFP4/MXFP8 a BF16 y después cuantizó los pesos de texto con llama.cpp. La model card advierte explícitamente de que la conversión no puede recuperar la precisión perdida en el checkpoint original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al ser un base model, se asume que no hubo post-entrenamiento conversacional, pero este extremo no se confirma en la información proporcionada.

## Capacidades

- Generación de texto en bruto (raw completion): el modelo está pensado para continuar un pasaje dado, sin plantilla de chat.
- Razonamiento y generación de código: capacidades propias de un modelo de lenguaje preentrenado de gran escala; no se aportan métricas específicas.
- Entrada de imágenes: soportada mediante el proyector de visión F16 (mmproj) y llama-mtmd-cli; probado con un diagrama de matriz en H100.
- Multimodalidad texto-imagen: el proyector permite pasar imagen y texto sin roles de chat.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Investigación sobre modelos MoE: permite estudiar el comportamiento de un MoE de 26B con 5,4B activos en local, comparando la calidad de las distintas cuantizaciones (Q4_K_M, Q5_K_M, Q8_0) sin depender de infraestructura en la nube.
- Complexión de texto y generación de borradores: al ser un base model, se puede alimentar con un fragmento inicial y dejar que continúe el texto; útil para generar documentación técnica, resúmenes o variaciones de redacción a partir de un contexto dado.
- Procesamiento de diagramas e imágenes técnicas: con el proyector F16 y llama-mtmd-cli se pueden pasar diagramas, esquemas o capturas y pedir descripciones o continuaciones del texto asociado, por ejemplo para documentar arquitecturas de software.
- Evaluación de cuantizaciones en pipelines de llama.cpp: los tres presets publicados permiten medir la degradación de calidad y el ahorro de memoria en un mismo modelo, lo que resulta útil para equipos que calibran despliegues locales.
- Prototipado de asistentes locales sin conexión: desplegado con llama.cpp u Ollama, sirve para validar flujos de generación de texto en entornos aislados donde no se permite enviar datos a la nube.
- Generación de datos sintéticos para ajuste fino: un base model de este tamaño puede producir corpus de texto diverso que luego se filtren y se usen para entrenar modelos más pequeños, aprovechando su coste por token reducido.
- Fine-tuning posterior: el checkpoint BF16 original y esta versión GGUF permiten experimentar con ajuste fino o con adaptadores sobre un modelo Apache 2.0 sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de texto): Q4_K_M ocupa 17,48 GB, Q5_K_M 19,91 GB y Q8_0 27,82 GB. A ello hay que sumar el proyector de visión F16 (0,64 GB) si se usa entrada de imagen, más la memoria para el contexto KV.
- GPU recomendadas: la model card indica que los tres presets pasaron una prueba de complexión en bruto en una H100. Para Q8_0 se necesita al menos una GPU con 32 GB o más; para Q4_K_M y Q5_K_M, GPUs con 24 GB podrían ser suficientes para los pesos, aunque el contexto y el proyector añaden consumo.
- GPU de consumo: Q4_K_M (17,48 GB) y Q5_K_M (19,91 GB) caben en GPUs de consumo de 24 GB (por ejemplo, RTX 4090) si se limita el contexto; Q8_0 (27,82 GB) queda fuera de las consumer de 24 GB.
- Opciones de despliegue: llama.cpp (llama-completion para texto y llama-mtmd-cli para imagen), con builds recientes que incluyan soporte Inkling2Loop; también es compatible con entornos que consuman GGUF, como la aplicación Atomic Chat.
- Latencia y throughput: no disponibles; la model card no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling 2 Mini Base GGUF (esta ficha) | 26,4B | 5,4B | no disponible | Apache 2.0 | GGUF |
| Inkling 2 Mini (post-entrenado, GGUF de Atomic Chat) | 26,4B (misma base) | 5,4B | no disponible | Apache 2.0 | GGUF |
| Checkpoint original Inkling 2 Mini Base (Thinking Machines Lab) | 26,4B | 5,4B | no disponible | Apache 2.0 | NVFP4/MXFP8 |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que la comparación se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- Es un base model sin plantilla de chat: usarlo con formato conversacional produce resultados deficientes; hay que desactivar el formato de chat y darle un pasaje a continuar.
- La conversión desde NVFP4/MXFP8 a BF16 y luego a GGUF no recupera la precisión perdida en el checkpoint original; la calidad puede ser inferior a la del checkpoint de referencia.
- Las cuantizaciones estándar no usan matriz de importancia; la model card indica que las variantes calibradas Atomic Dynamic y las mediciones de fidelidad están en curso.
- En Q4_K_M, los tensores de down-projection de los 24 expertos tienen 1.152 columnas y el preset recurrió a Q5_0 en 12 capas y Q8_0 en 12 capas; en Q5_K_M se usan Q5_1 y Q8_0 en esos mismos grupos. Esto implica mezcla de tipos dentro del mismo archivo.
- Riesgo de alucinación y sesgos: no hay información específica publicada; al ser un modelo preentrenado, es esperable que reproduzca sesgos presentes en sus datos de entrenamiento.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- Longitud de contexto: no disponible; los ejemplos de la model card usan ventanas de 2048 y 4096 tokens, pero no se confirma el máximo soportado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Thinking Machines Lab y citar la autoría correspondiente.
- Requiere builds recientes de llama.cpp con soporte Inkling2Loop; versiones antiguas no cargarán el modelo correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF
- Checkpoint original: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Checkpoint original (revisión concreta): https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base/tree/b733a3f3232b24bf3f8015d80ca16705d972d40a
- Versión post-entrenada GGUF: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-locally
- Aplicación Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
