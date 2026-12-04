# cyttic/exp42-ctc-b1-pinkasreal-k12p-seed44

## Resumen

exp42-ctc-b1-pinkasreal-k12p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto manuscrito histórico hebreo, concretamente en las anotaciones de la colección Pinkas. Lo desarrolla el grupo cyttic y se publica bajo licencia MIT. Se trata de un lector CTC basado en un transformer de tipo Vision Transformer (ViT) que combina un codificador visual con una cabeza de decodificación Connectionist Temporal Classification, un esquema habitual para el reconocimiento de texto en imágenes de líneas manuscritas.

El modelo se ha afinado desde cero (finetune from scratch) sobre 326 líneas reales del corpus Pinkas, distribuidas en 12 páginas del conjunto de adaptación. No se trata de un modelo de lenguaje generativo ni de propósito general: su única función es transcribir imágenes de líneas de manuscrito a secuencia de caracteres. Su relevancia radica en que aborda un dominio muy específico y poco cubierto, como es la transcripción automática de registros históricos manuscritos en hebreo, donde los modelos OCR comerciales suelen fallar.

El tamaño del checkpoint es de 87.279.756 parámetros (unos 87,3 M) y el repositorio ocupa 0,3 GB. El rendimiento reportado en el conjunto de desarrollo es modesto: CER de 0,4293 y WER de 0,9246 con decodificación greedy sobre 108 líneas de 3 páginas. Se trata, por tanto, de un experimento piloto más que de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors) |
| Idiomas soportados | hebreo (manuscrito histórico, corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema clásico de reconocimiento de texto en imágenes: un codificador visual de tipo Vision Transformer procesa la imagen de la línea manuscrita y una cabeza de decodificación CTC transforma la secuencia de características en una secuencia de caracteres sin necesidad de alineación explícita a nivel de carácter. El autor lo describe como "vit CTC reader", es decir, un lector CTC basado en ViT.

El entrenamiento se realizó mediante ajuste fino desde cero (finetune from scratch) con semilla 44, sobre 326 líneas reales del corpus Pinkas repartidas en 12 páginas del conjunto de adaptación. Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, licencia CC-BY-4.0). No se especifica el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de aumento de datos o regularización más allá de las mencionadas. Tampoco se documenta el uso de RLHF ni de DPO, algo esperable en un modelo OCR.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas del corpus Pinkas (hebreo histórico).
- Transcripción a nivel de carácter y de palabra mediante decodificación CTC.
- Decodificación greedy documentada en el conjunto de desarrollo.
- Procesamiento de imágenes de líneas manuscritas con contraste realzado (contrast-stretched).
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingües más allá del hebreo del corpus.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede transcribir líneas manuscritas de registros Pinkas para alimentar bases de datos de investigación genealógica e histórica, aprovechando su especialización en ese dominio concreto.
- Proyectos de humanidades digitales: investigadores pueden usar el modelo como primer paso de transcripción asistida, revisando manualmente la salida dado el CER de 0,43 reportado.
- Creación de corpus anotados: la salida del modelo puede servir como preanotación para acelerar el etiquetado manual de nuevas líneas del corpus Pinkas.
- Evaluación de pipelines OCR históricos: el modelo sirve como línea base reproducible (semilla 44, configuración k12) para comparar futuras aproximaciones sobre el mismo corpus.
- Experimentación académica en reconocimiento de escritura manuscrita: el checkpoint y los artefactos (results.json, dev_predictions.tsv, log de entrenamiento) permiten reproducir y analizar el comportamiento del lector CTC.
- Prototipado de lectores CTC para otras colecciones manuscritas: la arquitectura ViT+CTC puede adaptarse a otros corpus históricos mediante ajuste fino, aunque requerirá datos propios.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, greedy) | CER | 0,4293 |
| Dev (3 páginas, 108 líneas, greedy) | WER | 0,9246 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 87,3 M de parámetros; en la práctica, unos pocos cientos de MB incluyendo activaciones para imágenes de línea.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: PyTorch con safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (OCR de manuscrito hebreo) en la información disponible.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,4293 y WER de 0,9246 en dev indican que la transcripción es todavía muy imprecisa para uso autónomo en producción.
- Entrenamiento con solo 326 líneas reales, lo que limita la generalización a otras colecciones o estilos manuscritos.
- Sesgos conocidos: no documentados, pero el corpus Pinkas representa un dominio histórico y geográfico concreto que puede no reflejar otras variedades de escritura hebrea.
- Riesgo de alucinación: en modelos CTC el riesgo se manifiesta como sustituciones, omisiones e inserciones de caracteres, no como texto inventado libremente.
- Limitaciones de idioma: el modelo está orientado al hebreo del corpus Pinkas; no se documenta soporte para otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que conviene verificar en despliegues derivados.
- Caveat para producción: el modelo se presenta como experimento piloto (exp42), no como un sistema validado para despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k12p-seed44
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible enlace directo en la información proporcionada.
