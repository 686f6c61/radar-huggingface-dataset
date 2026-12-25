# mradermacher/Qwen3-8B-Uncensored-GGUF

## Resumen

Qwen3-8B-Uncensored-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo Qwen3-8B-Uncensored, publicado por el usuario mradermacher en Hugging Face. El modelo base es una variante "uncensored" (sin los ajustes de seguridad habituales) de Qwen3-8B, un transformer denso de 8.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba. Esta variante ha sido generada por el usuario hletrd y posteriormente cuantizada a múltiples precisiones por mradermacher para facilitar su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que agrupa en un único repositorio un conjunto amplio de cuantizaciones estáticas (desde Q2_K hasta F16), lo que permite ejecutar el modelo en GPUs de consumo o incluso en CPU con distintos compromisos de calidad y memoria. El modelo está orientado a usuarios que necesitan un LLM de 8B con contexto extendido y capacidad de razonamiento, pero sin las restricciones de contenido del modelo original.

Cabe señalar que la model card es extremadamente escueta: solo indica que se trata de cuantizaciones estáticas del modelo base y enumera los tipos de cuantización disponibles. No se proporcionan datos sobre licencia, idiomas, arquitectura detallada ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B; detalles no disponibles en la model card) |
| Parametros totales | 8.000 millones (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas; convert_type: hf) |

## Arquitectura y entrenamiento

El repositorio contiene únicamente cuantizaciones estáticas del modelo `hletrd/Qwen3-8B-Uncensored`, que a su vez deriva de Qwen3-8B. La model card no describe la arquitectura interna, los datos de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF, DPO o fine-tuning específico para eliminar los filtros de contenido ("uncensored"). Tampoco se documenta ninguna innovación técnica concreta en la información proporcionada.

Los metadatos de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere un proceso de conversión desde pesos Hugging Face a GGUF seguido de cuantización con la versión 2 del pipeline de cuantización (habitualmente asociado a llama.cpp). No se dispone de más detalle sobre el proceso.

## Capacidades

- Generación de texto en formato conversacional (derivado de Qwen3-8B).
- Razonamiento y matemáticas (capacidades heredadas del modelo base Qwen3; no verificadas en esta model card).
- Generación de código (heredada de Qwen3-8B; no verificada).
- Modo de razonamiento extendido con etiquetas think (si el modelo base lo soporta; no confirmado en esta model card).
- Contenido sin filtros de seguridad ("uncensored"), lo que amplía el rango de respuestas pero elimina las salvaguardas del modelo original.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin filtros de contenido, comparándolo con el Qwen3-8B original para analizar diferencias en respuestas y sesgos.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_M, Q5_K_M o IQ4_XS, puede ejecutarse en GPUs con 6-8 GB de VRAM mediante llama.cpp u Ollama, útil para prototipos locales.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas sensibles que el modelo original rechazaría.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 niveles de cuantización, lo que permite medir el impacto de la precisión en calidad, latencia y uso de memoria en un mismo modelo.
- Fine-tuning posterior: al estar disponible en GGUF, puede servir como base para experimentos de adaptación con LoRA o para conversión a otros formatos.
- Entornos sin conexión a internet: el formato GGUF y su amplia gama de cuantizaciones facilitan la ejecución en máquinas aisladas con CPU o GPU modesta.
- Estudio de sesgos y toxicidad: útil para auditar qué tipo de contenido produce un modelo sin censura y calibrar filtros en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 8B parámetros, aproximaciones estándar para GGUF):
  - F16: ~16 GB de VRAM.
  - Q8_0: ~8,5-9 GB.
  - Q6_K: ~6,5-7 GB.
  - Q5_K_M: ~5,5-6 GB.
  - Q4_K_M: ~4,5-5 GB.
  - Q3_K_M: ~3,7-4 GB.
  - Q2_K: ~3 GB.
- GPU recomendadas: NVIDIA A100 o H100 para F16 y despliegues de alta concurrencia; RTX 4090 / 3090 para Q8_0 y Q6_K; RTX 4060 Ti 16 GB, RTX 4070 o superiores para Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: sí, en GPUs con 6-8 GB de VRAM usando Q4_K_M, Q5_K_M o IQ4_XS; en GPUs de 4 GB con Q3_K_M o Q2_K (con pérdida notable de calidad).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp y servidores compatibles con GGUF (vLLM requiere conversión previa a otro formato).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen3-8B-Uncensored-GGUF | ~8B | no disponible | no disponible | GGUF (12 cuantizaciones) | Variante uncensored de Qwen3-8B |
| hletrd/Qwen3-8B-Uncensored | ~8B | no disponible | no disponible | safetensors (Hugging Face) | Modelo base del que derivan las cuantizaciones |
| Qwen/Qwen3-8B | ~8B | no disponible | no disponible | safetensors / GGUF | Modelo original de Alibaba con ajustes de seguridad |
| Llama 3.1 8B Instruct | ~8B | 128.000 tokens | Llama 3.1 Community License | safetensors / GGUF | Alternativa popular de 8B con licencia permisiva |

## Limitaciones y advertencias

- Al ser una variante "uncensored", el modelo carece de las salvaguardas del Qwen3-8B original y puede generar contenido sensible, ofensivo o potencialmente dañino; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los LLM de 8B parámetros; no hay datos de evaluación que permitan cuantificarlo.
- La model card no documenta la licencia, los idiomas soportados ni el contexto máximo, lo que dificulta su uso en producción sin verificar primero el modelo base.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad de las respuestas; se recomienda Q4_K_M o superior para uso serio.
- No hay evidencia publicada de que este modelo haya sido auditado; su origen es un derivado de la comunidad, no oficial de Alibaba.
- La ausencia de benchmarks impide garantizar el rendimiento en tareas concretas frente al Qwen3-8B original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-8B-Uncensored-GGUF
- Modelo base (uncensored): https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- Modelo original Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
