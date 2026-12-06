# Jojamac/qwen2.5-vl-3b-prescriptions-colombia-gguf

## Resumen

El modelo `Jojamac/qwen2.5-vl-3b-prescriptions-colombia-gguf` es un ajuste fino de Qwen2.5-VL-3B-Instruct, un modelo vision-lenguaje de 3.085.938.688 parámetros desarrollado por el usuario Jojamac y publicado bajo licencia Apache 2.0. Su propósito es leer, interpretar y extraer información estructurada (nombres de medicamentos, dosis e instrucciones) a partir de imágenes de recetas médicas colombianas, tanto impresas como manuscritas.

La relevancia del modelo reside en su enfoque de privacidad y despliegue local: al distribuirse en formato GGUF con cuantización de 4 bits (`Q4_K_M`, 1,93 GB), puede ejecutarse en CPU o en GPUs de gama de entrada sin enviar datos clínicos sensibles a APIs externas. Está pensado para clínicas con conectividad limitada y flujos de trabajo que requieren procesamiento offline.

El modelo hereda la arquitectura y la ventana de contexto de Qwen2.5-VL-3B-Instruct, aunque la model card no detalla el proceso de entrenamiento ni los datos utilizados para el ajuste. Se trata de un prototipo de ingeniería orientado a investigación y asistencia de flujo de trabajo, no a diagnóstico clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen2.5-VL (transformer multimodal) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF `Q4_K_M` (4 bits) |
| Idiomas soportados | español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje para tareas de image-text-to-text. Sobre esta base, el autor ha realizado un ajuste fino orientado a recetas médicas colombianas, adaptando el modelo a la nomenclatura farmacéutica local y a formatos de receta manuscritos e impresos.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en el ajuste. Tampoco se documentan innovaciones técnicas adicionales más allá de la cuantización GGUF `Q4_K_M` para despliegue en el borde.

## Capacidades

- Extracción de información estructurada de imágenes de recetas: nombres de medicamentos, dosis e instrucciones.
- Procesamiento multimodal offline de imágenes y texto (image-text-to-text).
- Reconocimiento de texto manuscrito e impreso en recetas médicas.
- Adaptación a nomenclatura farmacéutica colombiana.
- Conversación multi-turno en español.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al español según la model card.

## Casos de uso

- Digitalización de recetas en clínicas rurales: el modelo permite extraer medicamentos y dosis de fotografías de recetas en entornos con conectividad limitada, ejecutándose en CPU o GPU de gama de entrada gracias a su huella de 1,93 GB.
- Asistencia a farmacéuticos: verificación rápida de la información escrita en recetas manuscritas antes de dispensar, reduciendo errores de transcripción.
- Integración en sistemas de historia clínica electrónica: el modelo puede alimentar pipelines que conviertan imágenes de recetas en campos estructurados para su registro.
- Procesamiento privado de datos de pacientes: al ejecutarse localmente con Ollama o llama.cpp, evita enviar registros clínicos sensibles a servicios en la nube.
- Triaje documental en consultorios: clasificación y extracción previa de recetas para su revisión por personal sanitario.
- Investigación en OCR médico: base para experimentos sobre reconocimiento de texto manuscrito en dominios sanitarios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2-3 GB para la cuantización `Q4_K_M` (1,93 GB de pesos más overhead de contexto y codificador visual).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabe en GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/Jojamac/qwen2.5-vl-3b-prescriptions-colombia-gguf:Q4_K_M`) y llama.cpp (`llama-cli -hf ...`).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Jojamac/qwen2.5-vl-3b-prescriptions-colombia-gguf | 3,09 B | no disponible | GGUF | Apache 2.0 | Recetas médicas colombianas |
| Qwen/Qwen2.5-VL-3B-Instruct | 3,09 B | no disponible | safetensors | Apache 2.0 | Vision-lenguaje general |
| Qwen2.5-VL-7B-Instruct | 7 B (aprox.) | no disponible | safetensors | Apache 2.0 | Vision-lenguaje general |

El modelo se diferencia de su base por el ajuste específico al dominio de recetas colombianas y por su distribución en GGUF cuantizado para despliegue local. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Es un prototipo de ingeniería para investigación y asistencia de flujo de trabajo; los datos extraídos deben ser verificados siempre por profesionales sanitarios cualificados.
- Riesgo de alucinación en la extracción de nombres de medicamentos o dosis, especialmente con manuscritos ambiguos.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de idioma: entrenado y orientado al español, con adaptación específica a Colombia; su rendimiento fuera de ese contexto geográfico no está validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad clínica.
- No debe utilizarse como sustituto del juicio clínico ni para decisiones de diagnóstico o prescripción.
- El proceso de entrenamiento y los datos utilizados no están documentados, lo que dificulta evaluar su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jojamac/qwen2.5-vl-3b-prescriptions-colombia-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
