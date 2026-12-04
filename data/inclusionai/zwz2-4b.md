# inclusionAI/ZwZ2-4B

## Resumen

ZwZ2-4B es un modelo multimodal de tipo image-text-to-text desarrollado por inclusionAI, construido sobre el modelo base Qwen3.5-4B (4.539 millones de parámetros). Forma parte de la familia Zooming-without-Zooming-v2 (ZwZ2), cuyo objetivo es que el modelo aprenda a conectar evidencia visual entre distintas regiones de una imagen mediante comparación, agregación, emparejamiento y razonamiento multi-paso, sin necesidad de herramientas de zoom en inferencia.

La relevancia del modelo reside en su método de entrenamiento: en lugar de depender de recortes o herramientas externas de ampliación en el momento de la inferencia, ZwZ2-4B aprende durante el entrenamiento (con vistas privilegiadas ampliadas) a razonar sobre regiones marcadas en la imagen completa. Según la model card, mejora a su modelo base en los 25 benchmarks evaluados en seis dominios, elevando la precisión global de 49,41 a 54,79 (+5,38 puntos).

El modelo se distribuye con pesos en safetensors, licencia no especificada en la información disponible, y soporte únicamente para inglés. Está pensado para tareas de percepción fina, razonamiento espacial, comprensión de contexto largo y agentes multimodales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B base, clase Qwen3_5ForConditionalGeneration) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; cuantizaciones de terceros no confirmadas) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ZwZ2-4B se basa en la arquitectura de Qwen3.5-4B, un transformer multimodal cargado mediante la clase `Qwen3_5ForConditionalGeneration`. El modelo procesa imágenes completas con contornos de región coloreados y aprende a conectar evidencia visual entre 3 y 7 regiones relacionadas. El entrenamiento emplea el método EvidenceConnect: se generan preguntas multi-región verificadas a partir de imágenes SA-1B usando vistas ampliadas privilegiadas, se validan las respuestas mediante acuerdo entre modelos y pruebas de eliminación de una región (drop-one region), y se convierten en tareas de cuatro opciones.

El ajuste se realiza con GRPO (Group Relative Policy Optimization), sin una etapa adicional de supervised fine-tuning. Los tres tamaños de la familia usan aproximadamente 20.000 ejemplos de entrenamiento. La política ve imágenes completas con contornos de región; los recortes privilegiados solo se emplean para construir los datos. El dataset de entrenamiento es inclusionAI/ZwZ2-RL-VQA.

## Capacidades

- Generación de texto y razonamiento visual multi-paso sobre imágenes.
- Percepción fina de detalles y conexión de evidencia entre regiones.
- Razonamiento espacial y emparejamiento/agregación de regiones.
- Comprensión de contexto largo multimodal (evaluado en MMLongBench).
- Capacidades de agente multimodal (evaluado en benchmarks de agentes).
- Razonamiento visual general y VQA de cuatro opciones.
- Modo thinking y non-thinking (el ejemplo de inferencia usa `enable_thinking=False`).
- Soporte de chat template con respuestas finales dentro de etiquetas answer.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Inspección de documentos y capturas con múltiples regiones: el modelo puede comparar zonas marcadas de una imagen completa y responder preguntas que requieren cruzar información entre ellas, sin recortes adicionales.
- Análisis de imágenes médicas o técnicas de detalle fino: útil para tareas donde hay que localizar y relacionar hallazgos en distintas partes de una misma imagen.
- Razonamiento espacial en robótica o navegación asistida: el modelo interpreta relaciones de posición entre regiones marcadas, adecuado para preguntas de tipo "qué hay a la izquierda de X".
- Agentes multimodales de escritorio o web: puede integrarse en pipelines que reciben capturas de pantalla y deben razonar sobre elementos distribuidos en la interfaz.
- Evaluación de VQA de opción múltiple: su entrenamiento con tareas de cuatro opciones lo hace adecuado para benchmarks y sistemas de preguntas cerradas sobre imágenes.
- Comprensión de contexto largo visual: para tareas de tipo V-RAG o MM-NIAH donde hay que recuperar y relacionar información visual dispersa.
- Prototipado de investigación en percepción multimodal: al ser un modelo de 4B, permite experimentar con razonamiento visual en hardware moderado.

## Benchmarks y rendimiento

Según la model card, el modelo mejora a su base en 25 benchmarks de seis dominios, con una precisión global que pasa de 49,41 a 54,79 (+5,38 puntos). Los resultados completos se presentan en figuras dentro del repositorio (assets/zwz2_4b_results.png) y en la Tabla 1 del paper. En la información disponible no se incluyen los valores numéricos desglosados por benchmark, por lo que no se reproducen cifras concretas más allá del promedio global.

| Métrica | ZwZ2-4B | Base Qwen3.5-4B |
|---|---|---|
| Precisión global (25 benchmarks) | 54,79 | 49,41 |
| Mejora | +5,38 puntos | — |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 9-10 GB para los pesos (4,54B parámetros), más overhead de activaciones y procesador de imagen; se recomienda al menos 16 GB para comodidad.
- GPU recomendadas: A100, H100 para despliegue en producción; RTX 4090 (24 GB) para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080/4090, RTX 3090). En 8-12 GB requeriría cuantización, no confirmada oficialmente.
- Opciones de despliegue: transformers (versión 5.13.1 según la model card), con `device_map="auto"`; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ZwZ2-4B | 4,54B | no disponible | no disponible | Especializado en conexión de evidencia visual multi-región |
| Qwen3.5-4B (base) | ~4B | no disponible | no disponible | Modelo base; ZwZ2-4B lo supera en +5,38 puntos globales |
| ZwZ2-9B | no disponible | no disponible | no disponible | Misma familia, base Qwen3.5-9B |
| ZwZ2-27B | no disponible | no disponible | no disponible | Misma familia, base Qwen3.6-27B |

## Limitaciones y advertencias

- Puede alucinar detalles, leer mal texto y cometer errores de conteo o espaciales, según la propia model card.
- El rendimiento depende de la resolución de imagen, la longitud de contexto y el formato del prompt.
- Solo soporta inglés; no se garantiza calidad en otros idiomas.
- La licencia no está especificada en la información disponible; es necesario consultar los términos que acompañan a los pesos y la licencia del backbone Qwen3.5-4B antes de un uso comercial.
- El chat template impone respuestas dentro de etiquetas answer; un mensaje de sistema personalizado puede sustituir esa instrucción por defecto.
- Requiere transformers 5.13.1 y la clase `Qwen3_5ForConditionalGeneration`; versiones anteriores pueden no ser compatibles.
- No hay datos publicados sobre tool calling ni sobre cuantizaciones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/ZwZ2-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/inclusionAI/ZwZ2-RL-VQA
- Paper: https://arxiv.org/pdf/2610.37037
- Paper (HTML): https://arxiv.org/html/2610.37037v1
- Proyecto: https://github.com/inclusionAI/Zooming-without-Zooming-v2
- Colección: https://huggingface.co/collections/inclusionAI/zooming-without-zooming-v2
- ZwZ2-9B: https://huggingface.co/inclusionAI/ZwZ2-9B
- ZwZ2-27B: https://huggingface.co/inclusionAI/ZwZ2-27B
- Primera generación ZwZ (paper): https://huggingface.co/papers/2602.11858
- Primera generación ZwZ (colección): https://huggingface.co/collections/inclusionAI/zooming-without-zooming
- Primera generación ZwZ (código): https://github.com/inclusionAI/Zooming-without-Zooming
