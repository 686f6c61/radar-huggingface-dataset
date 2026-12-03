# nativ-community/Inkling-2-Mini-mxfp4

## Resumen

Inkling-2-Mini-mxfp4 es una exportación comunitaria en formato MLX del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines Lab. La conversión, publicada por nativ-community, transforma los pesos cuantizados nativos (mezcla de NVFP4 y MXFP8 en los expertos) a un formato MXFP4 de 4 bits con tamaño de grupo 32, pensado para ejecutarse de forma eficiente en hardware Apple Silicon mediante la librería MLX. El modelo acepta entrada de texto e imagen y produce salida de texto.

Se trata de un transformer de tipo mezcla de expertos (MoE) con 26.388.641.280 parámetros totales y una arquitectura particular denominada `inkling2_loop`: 24 capas físicas de decodificador que se ejecutan en 48 visitas a través del bucle intermedio. Incluye además un borrador especulativo (DSpark draft) empaquetado para acelerar la decodificación. La licencia es Apache 2.0.

Su relevancia radica en que permite ejecutar un modelo multimodal de gran tamaño en Macs con Apple Silicon sin depender de CUDA, algo poco habitual en esta categoría. No obstante, es una conversión derivada: los pesos se reconstruyeron a BF16 desde la versión cuantizada nativa y se recuantizaron, por lo que no existe paridad numérica garantizada con el checkpoint original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle intermedio (`inkling2_loop`), 24 capas físicas / 48 visitas |
| Parámetros totales | 26.388.641.280 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 4 bits, group size 32 (250 módulos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, 14.541 GB + draft DSpark de 0,636 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una innovación estructural llamada bucle intermedio: 24 capas físicas de decodificador se recorren 48 veces, lo que incrementa la profundidad efectiva sin aumentar el número de capas almacenadas. Dispone de torre de visión para entrada de imágenes y de un mecanismo de control de razonamiento (`reasoning_effort`) que permite ajustar el esfuerzo de razonamiento en la generación. Thinking Machines publica los pesos de los expertos en precisión mixta NVFP4/MXFP8.

Esta exportación concreta no entrena nada nuevo: desquantiza los pesos nativos a una reconstrucción intermedia en BF16 y desde ahí aplica cuantización MXFP4 de 4 bits con grupo de 32 a las 72 proyecciones de expertos y a los módulos de atención, embedding y cabeza de salida compatibles (250 módulos en total). La torre de visión, los routers, los controladores y consultas del bucle, las convoluciones y las normalizaciones permanecen en coma flotante, con los tensores FP32 protegidos preservados. El borrador especulativo DSpark se incluye para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y descripción de contenido visual (image-text-to-text).
- Razonamiento aritmético y matemático básico (validado con 17 × 19 = 323).
- Modo de razonamiento configurable mediante `reasoning_effort`; puede emitir etiquetas think incluso con `reasoning_effort="none"`.
- Decodificación especulativa mediante el borrador DSpark empaquetado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible.
- Entrada de audio: no soportada en esta exportación.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener diálogos multi-turno con entrada de texto ejecutándose íntegramente en Apple Silicon mediante MLX, sin necesidad de GPU NVIDIA ni de servicios en la nube.
- Descripción y análisis de imágenes en local: con la torre de visión intacta en coma flotante, sirve para tareas de image-to-text como etiquetado de imágenes, accesibilidad o extracción de información visual en flujos privados.
- Prototipado e investigación en Mac: investigadores que trabajan en equipos Apple pueden evaluar un MoE multimodal de 26 000 millones de parámetros sin infraestructura CUDA.
- Razonamiento matemático asistido: útil para resolver operaciones y problemas aritméticos de complejidad moderada en aplicaciones educativas o de cálculo.
- Generación acelerada con decodificación especulativa: el borrador DSpark permite reducir la latencia en escenarios interactivos donde la velocidad de respuesta es crítica.
- Evaluación de técnicas de cuantización: al ser una recuantización derivada, sirve como banco de pruebas para medir la degradación de precisión frente al export nativo NVFP4.
- Desarrollo de aplicaciones de escritorio offline: integrable en apps macOS que requieran privacidad total, sin enviar datos a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La validación documentada se limita a comprobaciones de integridad de la conversión (889 tensores sin cambios que coinciden en bytes, formas y dtypes con la referencia) y a pruebas funcionales básicas, no a una evaluación de precisión ni a una prueba de contexto completo.

## Requisitos de hardware

- Pesos objetivo: 14,541 GB en 3 shards, más 0,636 GB del borrador DSpark. Se necesita memoria adicional para inferencia y cachés.
- Validado en Apple M5 Max con MLX-VLM 0.8.1, MLX 0.32.4 y Transformers 5.16.1.
- Requiere hardware Apple Silicon; no está pensado para GPU NVIDIA ni CUDA.
- Despliegue mediante la librería MLX y la bifurcación de mlx-vlm de Neywa-Labs fijada a una revisión concreta.
- VRAM/unified memory estimada: superior a 15 GB solo para pesos; con cachés y contexto conviene disponer de bastante más memoria unificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-mxfp4 | 26,39 B (MoE) | no disponible | safetensors MLX | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (original) | 26,39 B (MoE) | no disponible | safetensors nativo (NVFP4/MXFP8) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-nvfp4 | 26,39 B (MoE) | no disponible | safetensors MLX NVFP4 | Apache 2.0 | Hugging Face |

La alternativa más directa es el export nativo NVFP4 del mismo autor comunitario y el checkpoint original de Thinking Machines. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint BF16 original: los pesos se reconstruyeron desde la versión cuantizada nativa y se recuantizaron, por lo que puede acumularse error y los bits superiores no recuperan precisión perdida en el origen.
- La validación realizada es de integridad de conversión y funcionalidad básica, no de precisión ni de paridad numérica con el runtime original.
- MLX-VLM usa activaciones en coma flotante en lugar de la cuantización de activaciones de referencia, lo que puede introducir diferencias frente al modelo original.
- Puede emitir razonamiento (etiquetas think) incluso con `reasoning_effort="none"`; es necesario preservar los tokens de mensaje para separar razonamiento de respuesta final.
- No soporta entrada de audio en esta exportación.
- Idiomas soportados no documentados; riesgo de comportamiento deficiente fuera de los idiomas principales del modelo base.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan sesgos conocidos.
- Depende de versiones muy concretas de MLX, Transformers y una bifurcación de mlx-vlm; la reproducibilidad exige fijar revisiones.
- Uso comercial permitido por Apache 2.0, pero conviene revisar la model card upstream para condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Inkling-2-Mini-mxfp4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Export nativo NVFP4: https://huggingface.co/nativ-community/Inkling-2-Mini-nvfp4
- Revisión del código fuente: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Bifurcación de mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm/tree/91b37cd5c5d02282d1101e6d1fcfd199636a912c
- Script de conversión: convert_from_native.py (incluido en el repositorio)
- Ficheros de validación: validation.json, conversion.json, checksums.json (incluidos en el repositorio)
