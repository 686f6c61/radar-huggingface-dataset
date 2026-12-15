# Anlq/HTR

## Resumen

HTR es un conjunto de modelos de reconocimiento de escritura manual en vietnamita, desarrollado por Lý Quốc An (UET–VNU, 2026) como parte de un trabajo de fin de grado. El repositorio de Hugging Face `Anlq/HTR` agrupa cinco modelos derivados con adaptadores LoRA ya fusionados, orientados a la lectura de respuestas manuscritas en hojas de examen, así como un modelo "AI Judge" para puntuar la confianza por celda y seleccionar la mejor respuesta en un esquema Best-of-N.

El modelo principal del pipeline es un Gemma 4 31B instruct ajustado con QLoRA (r=16, α=32, bf16), complementado por modelos comparativos basados en Qwen3-VL-8B-Instruct, OCRia-1 y LightOnOCR-3-1B. El pipeline completo incluye cinco etapas y modelos auxiliares (U-Net v1–v4 para detección de tachones y un clasificador de hojas A/B) entrenados desde cero. El repositorio ocupa 97,4 GB y la licencia es mixta: Apache-2.0 para los derivados de Gemma, Qwen y LightOnOCR, y OCRia-1 OpenRAIL-M para el derivado de OCRia-1.

Es relevante porque aborda un problema poco cubierto en OCR multimodal: la lectura estructurada de respuestas manuscritas en vietnamita sobre plantillas de examen, con verificación de confianza integrada y despliegue pensado para vLLM con cuantización fp8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con adaptadores LoRA fusionados; modelos auxiliares U-Net y clasificador A/B |
| Parametros totales | No disponible de forma agregada; el modelo principal se basa en Gemma 4 31B (31B aprox.) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8 (mencionado para vLLM); bf16 en el ajuste LoRA |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Mixta: Apache-2.0 y OCRia-1 OpenRAIL-M (`mixed-apache-2.0-and-ocria-1-openrail-m`) |
| Formato de pesos | safetensors (adaptadores LoRA ya fusionados) |

## Arquitectura y entrenamiento

El repositorio no contiene un único modelo, sino varios derivados con LoRA fusionado que no requieren `peft` en inferencia. El pipeline propuesto se apoya en Gemma 4 31B-it ajustado con QLoRA (rango 16, alfa 32, precisión bf16) como modelo principal. Como alternativas de comparación se incluyen Qwen3-VL-8B-Instruct, OCRia-1 y LightOnOCR-3-1B, todos ellos orientados a lectura celda a celda de respuestas manuscritas. Un quinto componente, basado en MiniCPM-OCR-Jev, actúa como AI Judge para asignar puntuaciones de confianza y elegir la mejor salida en un esquema Best-of-N.

Los modelos auxiliares (U-Net v1–v4 para localizar tachones y un clasificador de plantillas A/B) se entrenaron desde cero y se distribuyen bajo licencia MIT. Los datos de entrenamiento son hojas de examen manuscritas de estudiantes y no se han publicado. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de escritura manual en vietnamita sobre hojas de examen estructuradas.
- Lectura multimodal imagen-texto con pipeline de cinco pasos.
- Detección de tachones y correcciones mediante modelos U-Net auxiliares.
- Clasificación de plantillas de examen (tipo A/B).
- Puntuación de confianza por celda y selección Best-of-N mediante el modelo AI Judge.
- Despliegue en vLLM con cuantización fp8.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del vietnamita.

## Casos de uso

- Corrección automática de exámenes manuscritos en vietnamita: el pipeline de cinco pasos permite digitalizar respuestas celda a celda y obtener una puntuación de confianza por cada una, lo que facilita la revisión humana selectiva.
- Digitalización de archivos académicos: el modelo principal (Gemma 4 31B ajustado) puede procesar hojas completas con contexto amplio y estructura de examen, reduciendo el trabajo manual de transcripción.
- Evaluación comparativa de modelos OCR: el repositorio incluye derivados de Qwen3-VL, OCRia-1 y LightOnOCR-3-1B pensados para comparar precisión por celda en el mismo conjunto de exámenes.
- Selección Best-of-N en producción: el AI Judge basado en MiniCPM-OCR-Jev permite elegir automáticamente la mejor lectura entre varias candidatas, útil cuando se combinan varios modelos OCR.
- Detección de tachones y correcciones: los modelos U-Net v1–v4 identifican marcas de borrado, lo que evita transcribir respuestas anuladas por el estudiante.
- Clasificación de plantillas: el clasificador A/B enruta cada hoja al flujo de lectura adecuado, simplificando el procesamiento por lotes en un sistema de corrección.
- Despliegue en servidor con vLLM: el modelo principal puede servirse con cuantización fp8, adecuado para entornos con GPU de datacenter y requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo principal (Gemma 4 31B) en bf16 requiere del orden de 60–70 GB de VRAM; con cuantización fp8 se reduce aproximadamente a la mitad, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponibles. El despliegue documentado usa vLLM con `--quantization fp8`, lo que sugiere GPUs de datacenter (A100, H100 o similares).
- Cabe en GPU de consumo: no disponible. Un modelo de 31B en bf16 no cabe en GPUs de consumo habituales; con cuantizaciones más agresivas podría caber en RTX 4090 (24 GB) solo si se aplican cuantizaciones de 4 bits no documentadas en el repositorio.
- Opciones de despliegue: vLLM (documentado para el modelo principal); transformers con `AutoModelForImageTextToText` para los derivados de Qwen3-VL; el autor menciona un script `demo_web/start_vast.sh` para despliegue en vast.ai.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HTR (Gemma 4 31B ajustado) | ~31B | No disponible | Apache-2.0 (derivado) | Hugging Face `Anlq/HTR` |
| HTR (Qwen3-VL-8B ajustado) | ~8B | No disponible | Apache-2.0 | Hugging Face `Anlq/HTR` |
| HTR (OCRia-1 ajustado) | No disponible | No disponible | OCRia-1 OpenRAIL-M | Hugging Face `Anlq/HTR` |
| HTR (LightOnOCR-3-1B ajustado) | ~1B | No disponible | Apache-2.0 | Hugging Face `Anlq/HTR` |

Los cuatro derivados comparten el mismo propósito (lectura de respuestas manuscritas en vietnamita) pero difieren en tamaño y licencia. No se dispone de datos de rendimiento comparativo publicados en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado específicamente para hojas de examen manuscritas en vietnamita; su rendimiento fuera de ese dominio no está documentado.
- Los datos de entrenamiento no se han publicado, lo que impide auditar sesgos o composición del dataset.
- El derivado de OCRia-1 hereda todas las restricciones de uso de la Attachment A de la licencia OCRia-1 OpenRAIL-M, que pueden limitar usos comerciales o sectores concretos.
- La licencia del repositorio es mixta; es necesario revisar cada subdirectorio antes de reutilizar los pesos en producción.
- No se documentan benchmarks, latencias ni requisitos de hardware verificados, lo que dificulta estimar el rendimiento real en producción.
- El modelo principal (31B) exige hardware de datacenter para un despliegue cómodo; las alternativas de menor tamaño pueden sacrificar precisión.
- Riesgo de alucinación en celdas con escritura ambigua no cuantificado; el AI Judge mitiga parcialmente este riesgo mediante puntuaciones de confianza, pero no lo elimina.
- No se documenta soporte multilingüe más allá del vietnamita.

## Enlaces

- Hugging Face: https://huggingface.co/Anlq/HTR
- Repositorio GitHub del autor (código, pipeline y demo web): https://github.com/Alyn121/HTR
- Modelo base principal: https://huggingface.co/google/gemma-4-31B-it
- Modelo base comparativo: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base comparativo: https://huggingface.co/llamaindex/OCRia-1
- Modelo base comparativo: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Modelo base del AI Judge: https://huggingface.co/openbmb/MiniCPM-OCR-Jev
