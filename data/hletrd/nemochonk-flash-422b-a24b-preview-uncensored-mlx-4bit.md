# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored, a su vez una versión abliterated (sin mecanismos de rechazo) de mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo de mezcla de expertos de la familia Mistral 5 Flash Preview desarrollado por Mistral AI en pretraining conjunto con NVIDIA dentro de la Nemotron Coalition.

El modelo combina 422,1B de parámetros totales con 24,1B activos por token, una ventana de contexto de 1M tokens y entrada multimodal de texto e imagen con salida de texto. Esta variante concreta está pensada para ejecutarse en Apple Silicon mediante Metal: los expertos enrutados permanecen en MXFP4 nativo (group_size=32), las proyecciones de texto no enrutadas usan cuantización afín de 8 bits calibrada (group_size=64) y los pesos de visión se mantienen en BF16, con un tamaño de repositorio de 236,6 GB.

Es relevante porque permite ejecutar un modelo fronterizo de 422B en hardware Apple con pérdida de calidad medida (KL medio de 0,01869 frente a la referencia nativa), aunque el soporte oficial de mlx-lm para la arquitectura mistral_large5 aún está pendiente y el repositorio incluye un loader Metal propio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia mistral_large5 |
| Parámetros totales | 422,1B (recuento sin verificar según Hugging Face) |
| Parámetros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | MLX 4-bit: MXFP4 nativo en expertos enrutados (group_size=32), afín 8-bit calibrada en proyecciones no enrutadas (group_size=64), BF16 en visión |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | MLX safetensors (mxfp4), tekken.json como tokenizador |
| Tokenizador | n4-v6, vocabulario ~262k |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Tamaño del repositorio | 236,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B de parámetros totales y 24,1B activos por token, diseñado para equilibrar inteligencia fronteriza, velocidad y coste en cargas de producción. Fue preentrenado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles.

La variante publicada por hletrd aplica abliteration (eliminación de los mecanismos de rechazo) sobre el modelo base y después una cuantización específica para MLX: los expertos enrutados se mantienen bit-exactos en MXFP4 nativo, las proyecciones de texto no enrutadas usan cuantización afín de 8 bits con calibración, y las capas de visión permanecen en BF16. El autor reporta una divergencia media de KL de 0,01869 frente al modelo nativo sin modificar, medida sobre WikiText-2, chat de Mistral v15 y texto reservado (160×512 tokens), con un Top-1 del 95,09%. Dado que el soporte de mlx-lm para mistral_large5 aún no está disponible, el repositorio incluye un loader Metal independiente (mlx_mistral_large5.py).

## Capacidades

- Generación de texto con razonamiento configurable en tres niveles de esfuerzo (low, high, max) por petición.
- Codificación y tareas de ingeniería de software, con especial énfasis en cargas agénticas y de código.
- Uso de herramientas y function calling en flujos de múltiples pasos y tareas de horizonte largo.
- Razonamiento multi-paso para agentes y automatización.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agénticas prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think gestionado mediante el parámetro reasoning_effort.

## Casos de uso

- Copilotos de código en producción: el modelo puede integrarse en pipelines de CI/CD y editores para generación y revisión de código, con tool calling nativo y esfuerzo de razonamiento ajustable según la latencia tolerada.
- Agentes autónomos de múltiples pasos: la ventana de 1M tokens permite mantener el estado de sesiones agénticas largas sin truncar el historial ni las herramientas disponibles.
- Análisis de documentos extensos: informes, contratos o bases de código completas caben en el contexto, con la opción de razonamiento max para extracción y síntesis complejas.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad de invocar herramientas internas (consultas a bases de datos, gestión de pedidos) mediante function calling.
- Procesamiento de documentos con imagen: extracción de información de capturas, formularios o diagramas gracias a la entrada multimodal de texto e imagen.
- Automatización de tareas de terminal y scripting: el modelo está orientado a Terminal-Bench y flujos de automatización, adecuado para agentes que ejecutan comandos y verifican resultados.
- Investigación sobre modelos sin censura: la variante abliterated permite estudiar el comportamiento de modelos fronterizos sin mecanismos de rechazo, con fines de evaluación de seguridad y alineamiento.

## Benchmarks y rendimiento

Resultados de calidad de la cuantización (frente a la referencia nativa mistralai/NemoChonk-Flash-422B-A24B-Preview):

| Variante | Tamaño | bpw | KL medio | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 236,53 GB | 4,48 | 0,01869 | 0,01922 | 0,01551 | 0,02132 | 95,09% | 7/7 |

Resultados del modelo base en Artificial Analysis Intelligence Index v5.0.2 (modo Max):

| Benchmark | Mistral 5 Flash Preview (Max) 422,1B/24,1B | DeepSeek V4.1 Flash 1214 (Max) 552B/8B-16B | GLM-5.3 744B/40B | Amazon Ergo 1,1T/55B |
|---|---:|---:|---:|---:|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30 (valor parcial en la fuente) | no disponible | no disponible |

## Requisitos de hardware

- Tamaño de pesos cuantizados: 236,53 GB en MLX 4-bit (4,48 bpw), según el repositorio.
- Hardware oficial del modelo base (sin cuantizar): 8xH100, 4xH200, 2xB200 o 2xB300.
- Esta variante está diseñada para Apple Silicon con Metal mediante el loader mlx_mistral_large5.py incluido en el repositorio; la model card no especifica qué configuraciones de memoria unificada son suficientes, por lo que la VRAM/RAM mínima en Mac no está disponible.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, etc.) por el tamaño de 236,6 GB.
- Opciones de despliegue: MLX con el loader propio del repositorio; vLLM, llama.cpp, Ollama y TGI no están documentados para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral 5 Flash Preview (base) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Referencia nativa; Intelligence Index 40,4 |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | no disponible | no disponible | Intelligence Index 40,6; mejor en Terminal-Bench 4.1 (53,0) |
| GLM-5.3 | 744B / 40B | no disponible | no disponible | Intelligence Index 31,3 |
| Amazon Ergo | 1,1T / 55B | no disponible | no disponible | Intelligence Index 38,0; mejor en FrontierCode 2.0-AA (28,8) |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo base: puede generar contenido que el modelo original rechazaría. Debe evaluarse el riesgo antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card advierte de que no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto impacto sin revisión humana.
- El soporte oficial de mlx-lm para mistral_large5 está pendiente; se depende de un loader Metal comunitario incluido en el repositorio, con el mantenimiento que ello implica.
- La cuantización introduce una divergencia medible (KL medio 0,01869) frente al modelo nativo; el impacto en tareas agénticas complejas no está cuantificado por separado.
- Idiomas soportados no disponibles en la información proporcionada.
- Licencia Mistral 5 Ecosystem Open-Weight License: es necesario revisar LICENSE.md para conocer las restricciones de uso comercial y las obligaciones asociadas.
- El recuento de parámetros figura como no verificado en Hugging Face.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación.
- El modelo base requiere hardware de datacenter (8xH100 o equivalente); esta cuantización está orientada a Apple Silicon y su viabilidad en otras plataformas no está documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Modelo base (sin cuantizar): https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Benchmarks de la cuantización: BENCHMARKS.md dentro del repositorio
- Licencia: LICENSE.md dentro del repositorio
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
