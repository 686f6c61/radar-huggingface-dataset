# mradermacher/Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF

## Resumen

Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF es una redistribución en formato GGUF del modelo Weird-Small-3.2-24B-Abliterated-v1-bf16, publicada por el usuario mradermacher en Hugging Face. El modelo original procede de la cuenta Yrkelia y, por el nombre, se trata de una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas mediante técnicas de edición de pesos) de un modelo base de aproximadamente 23.570 millones de parámetros. La ficha del repositorio no incluye model card descriptiva, licencia, idiomas ni pipeline declarados, por lo que gran parte de las especificaciones deben considerarse no disponibles.

El interés de esta publicación es fundamentalmente práctico: ofrece cuantizaciones estáticas listas para usar en llama.cpp y entornos compatibles, lo que permite ejecutar un modelo de ~24B en hardware de consumo con pérdida de precisión controlada. El repositorio ocupa 131,8 GB e incluye múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de x-f16 e IQ4_XS), lo que cubre un rango amplio de compromisos entre calidad y requisitos de memoria.

No se dispone de información sobre arquitectura interna, datos de entrenamiento, benchmarks ni licencia. Cualquier evaluación rigurosa del modelo requerirá consultar el repositorio original de Yrkelia, que no forma parte de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 23.572.403.200 (~23,57B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, quantize_version 2) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base. El nombre "Weird-Small-3.2" sugiere una familia de modelos de tamaño "small" en su versión 3.2, pero no se confirma si se trata de un transformer denso, un modelo con atención lineal, una arquitectura híbrida o un MoE. El recuento de parámetros (23,57B) corresponde a un modelo denso de tamaño medio-grande; no hay indicios de parámetros activos distintos del total.

El sufijo "Abliterated" indica que el modelo ha sido sometido a una técnica de edición de pesos orientada a eliminar o atenuar el comportamiento de rechazo aprendido durante el alineamiento (RLHF/DPO). Este tipo de intervención suele aplicarse sobre las direcciones de activación asociadas a la negativa a responder, sin reentrenamiento completo. No se documentan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF, DPO o decodificación especulativa. La publicación de mradermacher es únicamente una conversión a GGUF del checkpoint bf16 original de Yrkelia, sin modificación de los pesos más allá de la cuantización.

## Capacidades

- Generación de texto conversacional: el tag "conversational" del repositorio indica uso previsto para diálogo multi-turno.
- Razonamiento y generación de código: capacidad esperable por el tamaño del modelo, pero no verificada ni documentada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Comportamiento sin rechazo: por la naturaleza "abliterated", se espera una reducción de las negativas automáticas, aunque no se cuantifica ni se documenta el alcance.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de ~24B en GPUs de consumo con 16-24 GB de VRAM, útil para prototipado de asistentes conversacionales sin depender de la nube.
- Investigación sobre alineamiento y seguridad: la variante abliterated es un objeto de estudio para analizar cómo la edición de pesos afecta a la tasa de rechazo y a la calidad general, comparándola con el modelo base.
- Generación de texto creativo sin filtros: el modelo puede emplearse en entornos controlados donde se requiere menor tasa de negativas (ficción, guiones, role-play), asumiendo la responsabilidad de moderación por parte del operador.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización, lo que permite medir empíricamente la degradación de calidad entre Q2_K y Q8_0 sobre el mismo checkpoint.
- Integración en pipelines con llama.cpp u Ollama: el formato GGUF estándar facilita su uso en herramientas de inferencia locales para tareas de resumen, extracción o clasificación sobre lotes de documentos.
- Servicio conversacional interno: con suficiente VRAM (A100 40 GB o H100), puede servirse mediante vLLM o TGI (siempre que se convierta o se soporte GGUF) para atención al cliente interna con contexto moderado, aunque la falta de datos de contexto y licencia limita su uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (23,57B parámetros):
  - Q2_K: ~9-10 GB
  - Q3_K_M: ~12-13 GB
  - Q4_K_M: ~15-16 GB
  - Q5_K_M: ~18-19 GB
  - Q6_K: ~21-22 GB
  - Q8_0: ~26-27 GB
  - x-f16: ~47-48 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q8_0 y f16; configuraciones multi-GPU para f16 con contexto largo.
- Cabe en GPU de consumo: sí, hasta Q5_K_M en 24 GB; Q6_K y Q8_0 requieren 24 GB con contexto corto o GPU de 32 GB (p. ej. RTX 5090).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; requeriría conversión a safetensors.
- Latencia y throughput: no disponibles. Como referencia orientativa, un modelo denso de ~24B en Q4_K_M sobre una RTX 4090 suele ofrecer decenas de tokens por segundo, pero no se ha medido para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Weird-Small-3.2-24B-Abliterated-v1 (este) | 23,57B | no disponible | no disponible | GGUF | Variante abliterated, sin benchmarks |
| Mistral Small 24B | ~24B | 32K (según versión) | Apache 2.0 (versiones recientes) | safetensors, GGUF | Referencia de tamaño similar con licencia permisiva |
| Gemma 2 27B | 27B | 8K | Gemma Terms | safetensors, GGUF | Tamaño comparable, licencia restrictiva |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | safetensors, GGUF | Algo mayor, contexto amplio |

La comparación es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que no puede establecerse una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan arquitectura, datos de entrenamiento, contexto ni idiomas, lo que impide evaluar su idoneidad con rigor.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse el repositorio original de Yrkelia antes de cualquier despliegue en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks no puede acotarse su fiabilidad.
- La edición "abliterated" reduce las negativas de seguridad, lo que aumenta el riesgo de generar contenido dañino o no filtrado; requiere moderación externa obligatoria.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo demográfico, político o cultural.
- Contexto desconocido: no puede planificarse su uso en tareas de contexto largo sin verificación empírica.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; la calidad de la conversión GGUF no está contrastada por terceros.
- Sin benchmarks: cualquier afirmación sobre su rendimiento relativo es especulativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Weird-Small-3.2-24B-Abliterated-v1-bf16-GGUF
- Modelo original (bf16): https://huggingface.co/Yrkelia/Weird-Small-3.2-24B-Abliterated-v1-bf16
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
