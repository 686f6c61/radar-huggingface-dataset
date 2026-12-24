# kiel2/KielGen-Codex

## Resumen

KielGen-Codex (denominado kiel-2-codex en su model card) es un modelo vision-language multimodal especializado en generación de código y análisis de estructura, obtenido mediante fine-tuning de Qwen/Qwen3-VL-4B-Instruct. Lo publica el usuario kiel2 en Hugging Face bajo la licencia Apache 2.0, con fecha de creación en septiembre de 2026 y última actualización en diciembre de 2026.

El modelo se presenta como un puente entre percepción visual y generación de código: traduce capturas de interfaz, documentos o diagramas a código y realiza análisis de layout. Se distribuye en tres formatos dentro del mismo repositorio: pesos cuantizados en 4 bits (carpeta `4bit/`), pesos completos en 16 bits (carpeta `16bit/`) y los adaptadores LoRA originales de entrenamiento en la raíz. El tamaño del repositorio es de 34,3 GB.

Su relevancia actual radica en dos factores: hereda la naturaleza multimodal de Qwen3-VL, lo que permite entrada de imagen y texto con el mismo pipeline que la familia base, y ofrece cuantización previa en 4 bits para despliegue en GPUs de consumo, algo poco frecuente en repositorios de fine-tuning publicados por autores individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (heredada de Qwen3-VL; inferida del modelo base) |
| Parametros totales | 4B (según el nombre del modelo base Qwen3-VL-4B-Instruct; recuento exacto no disponible) |
| Parametros activos | No aplica (arquitectura no MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (carpeta `4bit/`) y 16-bit (carpeta `16bit/`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos en `4bit/` y `16bit/`, adaptadores LoRA en la raíz) |

## Arquitectura y entrenamiento

KielGen-Codex parte de Qwen/Qwen3-VL-4B-Instruct, un modelo vision-language multimodal de aproximadamente 4.000 millones de parámetros. Sobre esa base se aplicó un fine-tuning con enfoque en generación de código multimodal y análisis de layout estructural, según declara el autor. El entrenamiento se realizó con el stack Unsloth / Hugging Face TRL & PEFT, lo que explica que el repositorio incluya los pesos del adaptador LoRA (`adapter_model.safetensors`) junto con las versiones fusionadas y cuantizadas.

No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá de la arquitectura base de Qwen3-VL. Los cambios respecto al modelo original se limitan al etapa de adaptación por LoRA para la tarea de código y análisis visual.

## Capacidades

- Generación de código a partir de imágenes: capturas de interfaz, diagramas, wireframes y documentos escaneados.
- Comprensión de imagen y texto dentro de un único pipeline multimodal, al heredar la arquitectura de Qwen3-VL.
- Análisis de estructura y layout: interpretación de jerarquía visual y disposición de elementos.
- Seguimiento de instrucciones técnicas y conversación multi-turno (tag `conversational`).
- Generación de texto general en el pipeline `text-generation`.
- Fine-tuning adicional posible a partir de los adaptadores LoRA incluidos.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües específicas: no documentadas.

## Casos de uso

- Generación de código a partir de capturas de interfaz: el modelo recibe una imagen de una pantalla o mockup y produce el HTML/CSS o componente correspondiente, gracias a su naturaleza vision-language.
- Transcripción a código de diagramas de arquitectura: para documentación técnica donde haya que convertir esquemas visuales en código o pseudocódigo.
- Análisis de layout en documentos: extracción de estructura de formularios, tablas o páginas para pipelines de digitalización.
- Asistente de desarrollo con entrada visual: integración en editores o notebooks donde el desarrollador adjunta una captura de error o diseño y pide solución.
- Prototipado rápido de interfaces: conversión de bocetos a componentes reutilizables en entornos de bajo presupuesto, apoyándose en la versión 4-bit.
- Evaluación de modelos multimodales de código: uso como referencia en estudios comparativos sobre fine-tuning de VLMs con recursos limitados, dado que se publican los adaptadores LoRA originales.
- Despliegue en GPUs de consumo: la cuantización 4-bit preempaquetada permite servir el modelo en tarjetas modesta sin tener que cuantizar en el momento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en la variante 4-bit (solo pesos y activaciones moderadas; cálculo orientativo, no aportado por el autor) y 8-10 GB en la variante 16-bit, dado el tamaño base de 4B.
- GPU recomendadas: la model card menciona explícitamente Tesla T4 y GPUs de consumo como destino de la versión 4-bit; la versión 16-bit apunta a GPUs de mayor VRAM (A100, H100, L40S, RTX 4090).
- Cabe en GPUs de consumo: sí, en la versión 4-bit cabe en tarjetas de 8 GB o incluso 6 GB con margen ajustado; la 16-bit requiere 12-16 GB.
- Opciones de despliegue: el autor demuestra carga directa con `transformers` (`AutoModelForVision2Seq`, `AutoProcessor`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; dado el formato safetensors, `transformers` es la vía directa. El uso de `subfolder` permite seleccionar 4-bit o 16-bit.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| KielGen-Codex (kiel2) | 4B (base) | No disponible | Sí (vision-language) | Apache 2.0 | Publicado en HF, 86 descargas |
| Qwen/Qwen3-VL-4B-Instruct | 4B | No disponible | Sí | Apache 2.0 | Modelo base oficial |
| Otros fine-tunings de Qwen3-VL-4B | Variable | No disponible | Sí | Apache 2.0 | No disponibles para comparar |

La comparación más directa es contra su propio modelo base, Qwen/Qwen3-VL-4B-Instruct. KielGen-Codex añade un fine-tuning orientado a código y layout, y ofrece cuantización 4-bit preempaquetada. No se dispone de datos comparativos de rendimiento frente al modelo original ni frente a alternativas publicadas en la misma tarea.

## Limitaciones y advertencias

- No hay benchmarks publicados que respalden las mejoras del fine-tuning frente al modelo base; el rendimiento real es difícil de cuantificar sin evaluación propia.
- Los idiomas soportados no están documentados en la ficha.
- La longitud de contexto no está declarada en la información disponible; conviene consultarla en la documentación del modelo base Qwen3-VL-4B-Instruct.
- Riesgo de alucinación en tareas de transcripción de imagen a código no cuantificado: los VLMs son propensos a inventar detalles visuales cuando la imagen tiene baja resolución.
- La model card usa el identificador `kieltech-models/kiel-2-codex`, distinto del ID publicado en Hugging Face (`kiel2/KielGen-Codex`); los ejemplos de código pueden fallar si se copian literalmente.
- El ID del repositorio y los archivos internos (`4bit/`, `16bit/`) no están estructurados con nomenclatura estándar, lo que puede complicar el despliegue automatizado.
- Verificar el tamaño real de los pesos antes de dimensionar hardware: el repositorio ocupa 34,3 GB, probablemente por incluir ambas variantes más los adaptadores; los recuentos de parámetros no están verificados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3-VL-4B-Instruct por si impone condiciones adicionales en la distribución derivada.
- Etiquetas `think`: no se documenta si el modelo emite etiquetas de razonamiento internas.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/KielGen-Codex
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de Unsloth (mencionado en entrenamiento): https://github.com/unslothai/unsloth
- Biblioteca TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
