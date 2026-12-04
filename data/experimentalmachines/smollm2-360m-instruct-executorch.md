# experimentalmachines/SmolLM2-360M-Instruct-ExecuTorch

## Resumen

SmolLM2-360M-Instruct-ExecuTorch es una exportación del modelo SmolLM2-360M-Instruct de Hugging Face (revisión `a10cc1512eab`) al formato ExecuTorch `.pte`, publicada por el usuario experimentalmachines. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión cuantizada y empaquetada para inferencia on-device en dispositivos Android, con backends específicos para CPU (XNNPACK), GPU (Vulkan) y NPU (MediaTek NeuroPilot). El modelo base es un transformer decoder-only de 360 millones de parámetros, afinado con instrucciones y distribuido bajo licencia Apache 2.0.

La relevancia de este repositorio reside en que pone a disposición de los desarrolladores artefactos listos para ejecutar en móviles sin necesidad de compilar el modelo, con ventanas de contexto fijas que van desde 2.048 hasta 32.768 tokens según el backend. Los ficheros cubren los SoC MediaTek Dimensity 9300 (MT6989) y Dimensity 9400 (MT6991), además de cualquier ARM64 con soporte Vulkan o XNNPACK. El tamaño del repositorio es de 15,1 GB debido a la multiplicidad de variantes y ventanas de contexto.

El proyecto está pensado para aplicaciones Android que requieran generación de texto local, con especial atención a la app openweights, que actúa como runner de referencia. La model card indica que las pruebas de humo (smoke tests) se han superado en las variantes CPU, mientras que las variantes GPU y NPU solo han sido verificadas estructuralmente al no disponer de runtime NPU en el host de compilación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-360M-Instruct) |
| Parámetros totales | 360 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens según fichero (ventana fija embebida en el `.pte`) |
| Tipos de cuantización | fp32 (XNNPACK CPU); 8da4w GPTQ (Vulkan GPU); a16w4kv8 GPTQ (NeuroPilot MT6989); a16w8 (NeuroPilot MT6991) |
| Idiomas soportados | no disponible en la información proporcionada (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros desarrollado por Hugging Face. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden a la model card del modelo base, no incluida en la información proporcionada.

La contribución de este repositorio es la exportación a ExecuTorch con tres backends diferenciados. XNNPACK ejecuta el modelo en CPU ARM64 en fp32, con un tamaño de fichero de aproximadamente 1,50 GB independientemente de la ventana de contexto (1,51 GB para 32k). Vulkan ejecuta en GPU ARM64 con cuantización 8da4w GPTQ, reduciendo el tamaño a entre 0,32 GB y 0,38 GB según la ventana. MediaTek NeuroPilot aprovecha la NPU de los SoC Dimensity 9300 y 9400 con cuantizaciones a16w4kv8 y a16w8 respectivamente, dividiendo el modelo en cuatro chunks por ventana de contexto. La ventana de contexto es fija dentro de cada fichero: el runtime reserva la totalidad de la caché KV al cargar, por lo que debe elegirse la ventana más grande que el dispositivo pueda sostener. Cada carpeta incluye un `config.json` con el campo `fits_phone_budget` que estima la viabilidad frente a un presupuesto de 5 GB.

## Capacidades

- Generación de texto conversacional e instrucciones, heredadas del afinado del modelo base SmolLM2-360M-Instruct.
- Inferencia completamente local en dispositivos Android, sin conexión a red.
- Ejecución en CPU ARM64 mediante XNNPACK, con soporte para ventanas de contexto de hasta 32.768 tokens.
- Ejecución en GPU ARM64 mediante Vulkan, con cuantización 8da4w GPTQ para reducir el consumo de memoria.
- Ejecución en NPU MediaTek NeuroPilot en los SoC MT6989 (Dimensity 9300) y MT6991 (Dimensity 9400).
- Integración con la app openweights como runner de referencia y con cualquier runtime ExecuTorch 1.4.0 para las variantes CPU y GPU.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales offline en Android: el modelo puede ejecutarse íntegramente en el dispositivo con la variante Vulkan de 0,32 GB, permitiendo respuestas a instrucciones sin enviar datos a servidores externos, lo que resulta adecuado para aplicaciones de privacidad.
- Autocompletado y generación de texto en teclados móviles: con la variante XNNPACK de 2k tokens y 1,50 GB, el modelo puede generar sugerencias de texto en tiempo real en cualquier dispositivo ARM64, sin depender de la GPU.
- Procesamiento de documentos largos en movilidad: la variante de 32.768 tokens (XNNPACK, 1,51 GB) permite resumir o extraer información de documentos extensos directamente en el teléfono, útil para aplicaciones de productividad.
- Filtrado y clasificación de contenido local: el modelo puede evaluar y etiquetar texto generado por el usuario en aplicaciones de mensajería, ejecutándose en la NPU del Dimensity 9400 con ficheros de 0,09 GB por chunk.
- Prototipado de aplicaciones de IA generativa en Android: los desarrolladores pueden integrar las variantes Vulkan o XNNPACK en sus apps mediante ExecuTorch 1.4.0 para validar flujos de generación de texto antes de pasar a modelos mayores.
- Demos y pruebas de concepto en dispositivos MediaTek: las variantes NeuroPilot para Dimensity 9300 y 9400 permiten evaluar el rendimiento de la NPU en tareas de generación de texto, aunque la model card advierte que solo se ha verificado la estructura de los ficheros.
- Educación y experimentación con modelos pequeños: el tamaño reducido del modelo base (360M) y la licencia Apache 2.0 facilitan su uso en entornos docentes y de investigación sobre inferencia on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pruebas de humo (smoke tests) cualitativas: las variantes XNNPACK superaron la prueba generando la palabra "Paris", mientras que las variantes Vulkan y NeuroPilot solo fueron verificadas estructuralmente al no disponer de runtime NPU en el host de compilación.

## Requisitos de hardware

- VRAM/RAM estimada: entre 0,32 GB (Vulkan, 2k) y 1,51 GB (XNNPACK, 32k) de peso de fichero; la caché KV se reserva completa al cargar, por lo que el consumo real de memoria es mayor y debe consultarse el campo `fits_phone_budget` de cada `config.json` (estimado contra un presupuesto de 5 GB).
- GPU recomendadas: no aplica en el sentido de GPUs de escritorio; el modelo está diseñado para GPU integradas ARM64 con soporte Vulkan y para NPU MediaTek NeuroPilot en Dimensity 9300 y 9400.
- Compatibilidad con GPU de consumo: no está pensado para GPUs NVIDIA o AMD de escritorio; el formato `.pte` y los backends son específicos de ARM64 y Android.
- Opciones de despliegue: runtime ExecuTorch 1.4.0 para las variantes CPU y GPU; runner específico de MediaTek NeuroPilot para las variantes NPU; app openweights como cliente Android de referencia.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-ExecuTorch (este) | 360M | 2k–32k según fichero | ExecuTorch `.pte` | Apache 2.0 | Hugging Face, 1.044 descargas |
| SmolLM2-360M-Instruct (base) | 360M | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Otros modelos on-device comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento de alternativas comparables, por lo que no es posible establecer una comparación cuantitativa con otros modelos on-device de tamaño similar.

## Limitaciones y advertencias

- Las variantes Vulkan y NeuroPilot solo han sido verificadas estructuralmente; no se ha confirmado su correcto funcionamiento en dispositivo real según la model card.
- La ventana de contexto es fija dentro de cada fichero `.pte`: no puede ampliarse en tiempo de ejecución, y el runtime reserva la caché KV completa al cargar, lo que puede provocar fallos de memoria si se elige una ventana mayor de la que el dispositivo soporta.
- El modelo base tiene 360 millones de parámetros, por lo que su capacidad de razonamiento, conocimiento factual y coherencia en tareas complejas es limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación inherente a los modelos de lenguaje de pequeño tamaño; no se han publicado evaluaciones específicas de fidelidad factual para esta exportación.
- Sesgos conocidos: no disponible en la información proporcionada; dependen del dataset de entrenamiento del modelo base.
- Idiomas soportados: no disponible en la información proporcionada; deben consultarse en la model card de SmolLM2-360M-Instruct.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de las dependencias de ExecuTorch y MediaTek NeuroPilot.
- El repositorio ocupa 15,1 GB debido a la multiplicidad de variantes; la descarga completa puede ser costosa en ancho de banda.
- La integración con la app openweights es la vía de referencia; otros runners pueden requerir adaptaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/SmolLM2-360M-Instruct-ExecuTorch
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- App openweights: https://github.com/alpharomercoma/openweights
- ExecuTorch: no disponible en la información proporcionada
- MediaTek NeuroPilot: no disponible en la información proporcionada
