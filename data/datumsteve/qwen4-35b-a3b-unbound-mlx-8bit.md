# datumsteve/Qwen4-35B-A3B-Unbound-MLX-8bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-8bit es una cuantización en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-Unbound v1.4, un fine-tune "abliterated" (sin censura) del Qwen4-35B-A3B original, desarrollado por nokeep labs y republicado en este repositorio por el usuario datumsteve. El modelo base es un transformer de tipo MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según se deduce del sufijo A3B del nombre.

El propósito de la variante Unbound es eliminar los rechazos del modelo original y corregir problemas de comportamiento (respuestas en el idioma equivocado, llamadas a herramientas inestables, falta de espacio tras el razonamiento). La versión 8-bit es la de mayor precisión de las tres publicadas en MLX (4, 6 y 8 bits) y pesa 60,80 GB, lo que la orienta a equipos Mac con memoria unificada muy alta y no a GPUs de consumo convencionales.

Su relevancia radica en que permite ejecutar localmente en hardware Apple un modelo MoE grande con capacidades de visión, tool calling y generación de código, sin depender de la nube, aunque con restricciones importantes de memoria y sin mediciones de rendimiento reales en Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), según el sufijo A3B del nombre |
| Parametros totales | 35.000 millones (según nomenclatura del modelo) |
| Parametros activos | 3.000 millones (según nomenclatura del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (group size 64), MLX; el proyecto ofrece también 4, 6, BF16, GGUF, FP8 y NVFP4 en otros repositorios |
| Idiomas soportados | Multilingüe (etiqueta del modelo); el README menciona pruebas en alemán y ruso, pero no hay lista oficial |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en MLX (12 shards numerados + `model-mtp.safetensors` + tokenizer + config) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura Qwen4-35B-A3B. Incluye una cabeza MTP (multi-token prediction) separada, `model-mtp.safetensors`, con 76 claves y 1.207 módulos, lo que sugiere decodificación especulativa o predicción multi-token como optimización de inferencia. El pipeline es `image-text-to-text`, por lo que incorpora soporte de visión mediante `mlx-vlm` y `Qwen4Processor`.

El modelo original Unbound v1.4 fue afinado por nokeep labs a partir de Qwen4-35B-A3B con el objetivo de eliminar la censura (abliteration) y corregir defectos del modelo base: menos respuestas en idioma incorrecto, llamadas a herramientas más estables y más margen tras el bloque de razonamiento. No se dispone de datos sobre composición del dataset de entrenamiento, número de tokens ni uso de RLHF o DPO. Esta cuantización concreta fue verificada por el autor del repositorio con MLX 0.32.5, mlx-vlm 0.8.4 y Transformers 5.27.0: la similitud coseno mínima de un módulo MTP dequantizado frente al BF16 1.4 fue 0,99969, y la generación greedy dio respuestas esperadas en aritmética, alemán y ruso.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) y margen de respuesta tras el razonamiento.
- Generación de código y escritura creativa.
- Soporte de tool calling / function calling.
- Capacidad multimodal de visión (pipeline image-text-to-text, vía mlx-vlm).
- Capacidades multilingües (etiqueta del modelo; pruebas en alemán y ruso).
- Modelo "abliterated" o sin censura: no rechaza solicitudes que el modelo base rechazaría.
- Cabeza MTP para predicción multi-token (aceleración no medida en este build).

## Casos de uso

- Asistente local en Mac con memoria unificada alta: ejecutar el modelo en Apple Silicon sin nube para tareas de conversación y código, aprovechando el formato MLX nativo y los 60,80 GB de pesos 8-bit en equipos con 96 GB o más de RAM unificada.
- Escritura creativa y roleplay sin filtros: la variante Unbound elimina los rechazos del modelo base, lo que la hace adecuada para ficción, guiones y personajes interactivos donde el modelo original bloquearía contenido.
- Generación de código asistida: el soporte de tool calling y el pipeline de código permiten integrarlo en editores o scripts locales para autocompletado, refactorización y generación de tests.
- Automatización de agentes con herramientas: las mejoras de v1.4 en estabilidad de llamadas a herramientas (Tool-Eval-Bench de 87,0 % a 91,7 % en BF16) lo hacen apto para flujos multi-paso que invocan APIs o funciones locales.
- Procesamiento de imágenes con texto: al ser image-text-to-text, puede describir imágenes, extraer información de capturas o responder preguntas sobre documentos visuales en local.
- Traducción y atención multilingüe: con soporte declarado multilingüe y pruebas en alemán y ruso, puede usarse para traducción y conversación en varios idiomas, aunque sin lista oficial de idiomas.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated, sirve como objeto de estudio para evaluar comportamientos sin censura y diseñar capas de moderación externas.

## Benchmarks y rendimiento

Los datos disponibles corresponden al checkpoint BF16 de referencia de Unbound v1.4, no a esta cuantización MLX 8-bit:

| Benchmark | v1.3 (BF16) | v1.4 (BF16) |
|---|---|---|
| Tool-Eval-Bench | 87,0 % | 91,7 % |
| MMLU (300 preguntas) | 233 aciertos | 244 aciertos |

No se han publicado resultados de benchmarks específicos para esta cuantización MLX 8-bit. El autor indica que no hay mediciones de velocidad en Apple Metal, LM Studio ni oMLX, y que las pruebas se hicieron con el backend CPU de MLX en Linux; tampoco se midió la calidad de imagen ni la aceleración MTP.

## Requisitos de hardware

- Pesos: 60,80 GB en 8 bits (group size 64); el repo completo ocupa 99,0 GB.
- Memoria: además de los pesos, el Mac necesita RAM para el sistema operativo, el contexto y los búferes de trabajo; en la práctica se requiere un equipo con memoria unificada de al menos 96 GB, y cómodamente 128 GB o más.
- GPU recomendadas: Apple Silicon de gama alta (Mac Studio o MacBook Pro con M3/M4 Max o Ultra); no está pensado para GPUs NVIDIA o AMD.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, etc.). Para esos entornos habría que usar las variantes 4-bit (32,65 GB), GGUF o NVFP4 del proyecto.
- Despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`), con MLX 0.32.5, mlx-vlm 0.8.4 y Transformers 5.27.0 como entorno verificado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles; no se han medido en Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-8bit (este) | 35B totales / 3B activos | No disponible | Apache 2.0 | MLX safetensors, 60,80 GB | 8-bit, Apple Silicon |
| Qwen4-35B-A3B-Unbound-MLX-6bit | 35B / 3B | No disponible | Apache 2.0 | MLX, 46,72 GB | Menor precisión, menos RAM |
| Qwen4-35B-A3B-Unbound-MLX-4bit | 35B / 3B | No disponible | Apache 2.0 | MLX, 32,65 GB | La variante más ligera del proyecto |
| Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B | No disponible | Apache 2.0 | Safetensors BF16 | Checkpoint de referencia, mayor tamaño |
| Qwen4-35B-A3B original | 35B / 3B | No disponible | No disponible | No disponible | Modelo base con censura y sin las correcciones de Unbound |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de los resultados BF16 de v1.3 frente a v1.4.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): puede responder a solicitudes dañinas; el propio autor recomienda añadir moderación independiente y aprobación explícita para acciones con efectos secundarios.
- Riesgo de alucinación: como cualquier LLM, puede inventar datos; no hay evaluación publicada de factualidad para esta cuantización.
- Sin mediciones de rendimiento en Metal: no se conoce la latencia ni el throughput reales en Apple Silicon; las pruebas se hicieron en CPU de MLX en Linux.
- Calidad de visión no verificada: el pipeline es image-text-to-text, pero el autor no midió la calidad de imagen.
- Aceleración MTP no medida: la cabeza MTP existe pero no hay datos de su ganancia real.
- Lista de idiomas no oficial: solo se mencionan pruebas en alemán y ruso; el resto de idiomas no está documentado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin consultar la configuración del modelo.
- Restricciones de licencia: Apache 2.0, pero el aviso NOTICE del proyecto incluye un término de atribución para uso alojado; conviene revisarlo antes de un despliegue comercial.
- Requisitos de memoria muy altos: 60,80 GB de pesos más sistema, contexto y búferes; inviable en equipos con menos de 96 GB de memoria unificada.
- Integridad de archivos: el autor advierte de errores `invalid data offsets` y recomienda verificar con SHA256SUMS.txt y re-descargar solo los shards dañados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/datumsteve/Qwen4-35B-A3B-Unbound-MLX-8bit
- Modelo base Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante MLX 4-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
- Página del proyecto nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
