# LouieR09112/jairo-ai-1.5-pro

## Resumen

Jairo AI 1.5 Pro es un modelo de lenguaje conversacional derivado de deepseek-ai/DeepSeek-Coder-V2-Lite-Base, publicado por el usuario LouieR09112 en Hugging Face. Se trata de un ajuste fino supervisado mediante QLoRA de 4 bits (rango 8, alpha 16, dropout 0,05) sobre un subconjunto de 2.500 ejemplos del dataset trl-lib/Capybara, con el adaptador fusionado en los pesos BF16 del modelo base. El resultado es un repositorio de pesos autónomos en cuatro fragmentos safetensors que no requiere cargar un adaptador separado en inferencia.

El modelo hereda la arquitectura DeepSeek-V2 de mezcla de expertos (MoE), con aproximadamente 15.700 millones de parámetros totales y unos 2.400 millones activos por token según la configuración del modelo base. El repositorio ha sido creado el 2 de enero de 2027 y, en el momento de redactar esta ficha, no registra descargas ni valoraciones, y su model card no reporta pruebas de carga independiente ni evaluación en ARC-Challenge.

Su relevancia es limitada y debe valorarse con cautela: se trata de un experimento de ajuste fino de un único autor sin benchmarks propios, sin pruebas de humo de inferencia completadas y con una licencia "other" heredada de DeepSeek, no Apache-2.0. Es útil como referencia para quienes quieran reproducir un flujo QLoRA sobre un MoE de código abierto, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V2, mezcla de expertos (MoE) causal para generación de texto |
| Parametros totales | Aproximadamente 15,7 mil millones (15.706.484.224 según metadatos del Hub) |
| Parametros activos | Aproximadamente 2,4 mil millones por token (según configuración del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó una longitud máxima de secuencia de 512 |
| Tipos de cuantizacion | No se publican versiones cuantizadas; entrenamiento con QLoRA de 4 bits NF4 y pesos publicados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Other (hereda la licencia oficial de DeepSeek; no es Apache-2.0) |
| Formato de pesos | Safetensors BF16 en cuatro fragmentos, con código de modelo personalizado (custom_code) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-Coder-V2-Lite-Base (revisión `ea9b066cee82f82906fdd58898cb3788b1c5d770`), un transformer causal con mezcla de expertos de tipo DeepSeek-V2: alrededor de 16.000 millones de parámetros totales y unos 2.400 millones activos por token. Requiere cargar código personalizado del repositorio mediante `trust_remote_code=True`.

El ajuste fino se realizó con QLoRA de 4 bits NF4 (rango 8, alpha 16, dropout 0,05) sobre 2.500 ejemplos de trl-lib/Capybara (revisión `e235e846458bff3398a88aed812347f7f0756520`), durante 250 pasos de optimizador, con 0,8 épocas registradas, longitud máxima de secuencia de 512 y semilla 3407. La pérdida media de entrenamiento reportada es 1,313188755, una métrica de entrenamiento que no constituye una medida independiente de la calidad de las respuestas. No se documenta uso de RLHF, DPO ni decodificación especulativa. La procedencia exacta del adaptador y de la revisión base se guarda en el `provenance.json` del repositorio.

## Capacidades

- Generación de texto conversacional en formato chat/instrucción, con plantilla de chat aplicada mediante `apply_chat_template`.
- Capacidad de código y razonamiento técnico heredada del modelo base DeepSeek-Coder-V2-Lite-Base.
- Modo de razonamiento tipo "thinking" no documentado; no consta que el modelo exponga etiquetas think.
- Soporte de tool calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el detalle de idiomas figura como no disponible.
- Modalidades adicionales (visión, audio): no disponibles.

## Casos de uso

- Experimentación educativa con QLoRA sobre MoE: el repositorio documenta de forma detallada hiperparámetros, número de pasos y revisión base, lo que permite reproducir o comparar el flujo de ajuste en un modelo de 16B con 2,4B activos.
- Asistente conversacional de prototipo en local: la arquitectura MoE reduce el coste computacional por token frente a un modelo denso de tamaño equivalente, lo que facilita pruebas de chat con pesos BF16 en hardware de gama alta.
- Generación de código asistida en entornos internos de desarrollo: hereda el dominio de programación del modelo base, aunque sin las garantías de calidad de un modelo afinado específicamente para programación en producción.
- Investigación sobre datasets de instrucciones: permite estudiar el efecto de un ajuste sobre 2.500 ejemplos de Capybara con una única etapa de 250 pasos.
- Base para ajustes posteriores: al publicarse como pesos autónomos fusionados en BF16, sirve de punto de partida para nuevos LoRA sobre tareas concretas sin cargar adaptadores encadenados.
- Evaluación metodológica de licencias y procedencia: el repositorio incluye la licencia de DeepSeek y un `provenance.json`, útil como caso de estudio de trazabilidad en modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para Jairo AI 1.5 Pro. La model card indica explícitamente que no se ha ejecutado la validación en ARC-Challenge para este modelo; las cifras de 50,17 % de precisión y 52,84 % de precisión normalizada por longitud corresponden a Jairo AI 1.5 Flash sobre 299 preguntas de validación, no a Pro.

| Modelo | ARC-Challenge acc | ARC-Challenge acc_norm | Observaciones |
|---|---|---|---|
| Jairo AI 1.5 Pro | No ejecutado | No ejecutado | Sin resultados publicados |
| Jairo AI 1.5 Flash | 50,17 % | 52,84 % | 299 preguntas; referencia de la card, no de Pro |
| DeepSeek-Coder-V2-Lite-Base | No disponible | No disponible | Modelo base; benchmarks no incluidos en la información |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 31,4 GB de pesos, más KV cache y overhead del runtime; el repositorio ocupa 31,4 GB.
- GPU recomendadas: A100 de 40 GB o 80 GB, H100, o varias GPU consumer combinadas que sumen al menos 32-40 GB efectivos.
- GPU consumer: no cabe en una sola GPU consumer de 24 GB (RTX 4090, RTX 3090) en BF16; sería necesario cuantizar a 8 bits o inferior para aproximarse.
- Opciones de despliegue: la model card menciona compatibilidad con text-generation-inference y endpoints compatibles; la carga mediante `transformers` requiere `trust_remote_code=True` y una GPU con al menos ~40 GB en BF16. No hay versiones GGUF publicadas, por lo que llama.cpp u Ollama requerirían conversión previa por parte del usuario.
- Latencia y throughput: no disponibles; el modelo no ha superado todavía una prueba de humo independiente de carga e inferencia según la model card.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jairo AI 1.5 Pro | MoE DeepSeek-V2 | ~15,7B totales / ~2,4B activos | No disponible | Other (DeepSeek) | Pesos BF16 en HF, 0 descargas |
| DeepSeek-Coder-V2-Lite-Base | MoE DeepSeek-V2 | ~16B totales / ~2,4B activos | No disponible en esta información | DeepSeek | Público en HF |
| Jairo AI 1.5 Flash | No disponible | No disponible | No disponible | No disponible | Público en HF; referencia ARC-Challenge 50,17 % |

## Limitaciones y advertencias

- Sesgos: el modelo hereda los sesgos, errores y limitaciones de DeepSeek-Coder-V2-Lite-Base y del subconjunto de Capybara; no se ha documentado análisis específico de sesgos.
- Alucinación: no existen evaluaciones de fidelidad ni de seguridad; el ajuste con 0,8 épocas sobre 2.500 ejemplos no ofrece garantías de control de alucinaciones.
- Contexto: aunque la arquitectura base admite ventanas mayores, el ajuste se realizó con longitud máxima de 512 tokens, por lo que la calidad fuera de ese rango no está verificada.
- Licencia: no es Apache-2.0; está sujeta a la licencia oficial de DeepSeek y el dataset Capybara no declara licencia propia, por lo que deben revisarse los términos antes de uso comercial o redistribución.
- Estado experimental: la model card indica que el modelo fusionado no ha pasado una prueba de humo de carga e inferencia independiente, y advierte que el ejemplo de quickstart es ilustrativo.
- Dependencia de código personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- Repositorio con 0 descargas y 0 valoraciones: sin validación externa de usuarios.
- La pérdida media de entrenamiento de 1,3132 es una métrica de entrenamiento y no debe interpretarse como medida de calidad de respuesta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LouieR09112/jairo-ai-1.5-pro
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Base
- Dataset de ajuste fino: https://huggingface.co/datasets/trl-lib/Capybara
- Card de Jairo AI 1.5 Flash: https://huggingface.co/LouieR09112/jairo-ai-1.5-flash/blob/2dd55cba9b41333798c539d9430dcd9058fbb398/README.md
