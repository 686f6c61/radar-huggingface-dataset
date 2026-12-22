# divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx

## Resumen

`divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx` es una cuantización en 8 bits en formato MLX del modelo `huihui-ai/Llama-3.3-70B-Instruct-abliterated`, que a su vez deriva de Llama 3.3 70B Instruct de Meta con las capas de rechazo (refusal) suprimidas mediante la técnica de "abliteration". El resultado es un modelo de 70.000 millones de parámetros con pesos en 8 bits pensado para ejecutarse localmente en Apple Silicon (MacBook con chip M-series) usando la librería `mlx-lm`.

La relevancia práctica es doble: por un lado, permite ejecutar un modelo de clase 70B en hardware de consumo Apple sin depender de GPUs NVIDIA ni de servicios en la nube; por otro, ofrece una variante sin los filtros de seguridad estándar de Llama 3.3, lo que lo hace útil para investigación sobre alineación, red-teaming y aplicaciones donde los rechazos del modelo base resultan limitantes. El repositorio ocupa 75,0 GB y acumula 3.790 descargas y 6 likes en Hugging Face.

Se trata de un derivado comunitario, no oficial de Meta ni de Apple, con licencia Llama 3.3 Community License heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3, derivado de Llama 3.3 70B Instruct de Meta) |
| Parametros totales | 70B (según el nombre del modelo y la familia Llama 3.3; el recuento no está verificado en la información disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (Llama 3.3 base soporta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | 8 bits (formato MLX); no se detallan otros esquemas en el repo |
| Idiomas soportados | en, fr, it, pt, hi, es, th, de |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`, `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo es una cuantización a 8 bits del checkpoint `huihui-ai/Llama-3.3-70B-Instruct-abliterated`, que a su vez parte de Llama 3.3 70B Instruct de Meta. La arquitectura subyacente es la de Llama 3.3: un transformer denso de 70B parámetros con atención por grupos (GQA) y entrenamiento post-entrenamiento con RLHF/DPO por parte de Meta. La cuantización a 8 bits en MLX reduce el peso en disco y en memoria respecto al checkpoint original en bf16, manteniendo la estructura de capas intacta.

La innovación diferencial de esta variante es la "abliteration": una modificación de los pesos orientada a suprimir la dirección de activación asociada al rechazo de peticiones, de modo que el modelo deja de negarse a responder a ciertos prompts que el Llama 3.3 Instruct original rechazaría. No se dispone en la información proporcionada de detalles sobre el dataset de calibración de la cuantización, el número de tokens de entrenamiento adicionales (si los hubo) ni la metodología exacta de abliteration aplicada por `huihui-ai`. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en ocho idiomas (inglés, francés, italiano, portugués, hindi, español, tailandés y alemán).
- Razonamiento general y resolución de problemas de nivel 70B, heredado de Llama 3.3 Instruct.
- Generación y edición de código, con soporte para lenguajes de programación habituales.
- Matemáticas y razonamiento cuantitativo, con capacidad de seguir cadenas de razonamiento.
- Comportamiento "uncensored": menor probabilidad de rechazar peticiones que el modelo base, útil en contextos de investigación.
- Ejecución local en Apple Silicon mediante `mlx-lm`, con soporte de streaming y generación por lotes.
- Capacidad de fine-tuning posterior sobre el checkpoint cuantizado (con las limitaciones propias de trabajar en 8 bits).
- No se documentan capacidades de visión, audio, tool calling explícito ni modo "thinking" en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un 70B sin las capas de rechazo estándar, comparando respuestas frente a Llama 3.3 Instruct en tareas de red-teaming y evaluación de jailbreaks.
- Desarrollo local en MacBook con Apple Silicon: gracias a la cuantización 8-bit en MLX, un equipo con 64 GB o más de memoria unificada puede cargar el modelo y ejecutar inferencia sin GPU dedicada ni conexión a la nube.
- Asistentes de programación offline: el modelo puede integrarse en flujos de autocompletado y revisión de código en entornos sin acceso a internet, aprovechando la ventana de contexto de la familia Llama 3.3.
- Generación de documentación técnica multilingüe: con soporte para ocho idiomas, es adecuado para traducir y redactar documentación técnica en español, francés, alemán, italiano, portugués, hindi y tailandés.
- Análisis de textos largos en local: para equipos que no pueden enviar datos sensibles a APIs externas, el modelo permite resumir y extraer información de documentos extensos en el propio dispositivo.
- Prototipado de agentes conversacionales: aunque no se documenta tool calling explícito, el modelo puede usarse como núcleo de un agente con prompts estructurados y parseo posterior de salidas.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad entre bf16, 8-bit y 4-bit en MLX sobre la misma familia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 75,0 GB en disco; en inferencia, un modelo de 70B en 8 bits requiere aproximadamente 70-80 GB de memoria para los pesos, más overhead de contexto KV. En Apple Silicon esto se traduce en equipos con 96 GB o 128 GB de memoria unificada para funcionar con comodidad; con 64 GB puede ser ajustado y requerir contextos cortos.
- GPU recomendadas: no aplica en el sentido tradicional, ya que el formato MLX está diseñado para Apple Silicon (M1/M2/M3/M4 Max y Ultra). No es directamente ejecutable en GPUs NVIDIA con `mlx-lm`.
- Cabe en GPU de consumo: en el ecosistema Apple, sí en Mac Studio y MacBook Pro con 64 GB o más; no cabe en GPUs consumer NVIDIA de 24 GB (RTX 4090) sin recurrir a cuantizaciones más agresivas y a otro runtime (llama.cpp, vLLM).
- Opciones de despliegue: `mlx-lm` (librería oficial de Apple para MLX), con servidor local compatible con la API de OpenAI; para otros entornos habría que convertir el checkpoint a GGUF o safetensors estándar y usar llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dependen fuertemente del chip (M3 Max vs M2 Ultra) y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx | 70B | No disponible | 8-bit MLX | Llama 3.3 Community | Hugging Face, MLX |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B | No disponible | bf16/fp16 | Llama 3.3 Community | Hugging Face |
| Meta Llama 3.3 70B Instruct | 70B | 128K (según documentación de Meta) | bf16/fp16 | Llama 3.3 Community | Hugging Face, Meta |
| Llama 3.1 70B Instruct | 70B | 128K | bf16/fp16 | Llama 3.1 Community | Hugging Face, Meta |

La diferencia clave frente al modelo base de Meta es la supresión de rechazos y el formato MLX optimizado para Apple Silicon; frente al checkpoint abliterated en bf16 de `huihui-ai`, la ventaja es la reducción de memoria a la mitad, a costa de una posible pérdida de calidad por cuantización.

## Limitaciones y advertencias

- Al estar "abliterated", el modelo puede generar contenido que Llama 3.3 Instruct rechazaría; esto implica riesgos legales y de reputación si se despliega en producción sin filtros adicionales.
- La cuantización a 8 bits introduce degradación de calidad respecto al bf16 original, especialmente en tareas de razonamiento largo y matemáticas.
- Riesgo de alucinación inherente a los modelos de 70B, no mitigado por la abliteration.
- La licencia Llama 3.3 Community License impone obligaciones: incluir el aviso "Built with Llama", respetar la Acceptable Use Policy de Meta y solicitar licencia si se superan 700 millones de usuarios activos mensuales.
- El formato MLX está atado al ecosistema Apple Silicon; para otros entornos es necesario convertir los pesos.
- No se documentan en la información disponible los detalles de la metodología de abliteration ni de la calibración de la cuantización, lo que dificulta auditar su comportamiento.
- El soporte multilingüe está declarado para ocho idiomas, pero no se aportan métricas de calidad por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx
- Modelo base abliterated: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Documentación de Llama 3.3 (Meta): https://www.llama.com/docs/overview
- Descarga de Llama 3.3 (Meta): https://www.llama.com/llama-downloads
- Acceptable Use Policy de Llama 3.3: https://www.llama.com/llama3_3/use-policy
