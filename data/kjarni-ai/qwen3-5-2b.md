# kjarni-ai/Qwen3.5-2B

## Resumen

Qwen3.5-2B es un modelo de lenguaje publicado por el usuario kjarni-ai en Hugging Face bajo licencia Apache 2.0. Se presenta como una variante de la familia Qwen3.5 con aproximadamente 2.274 millones de parámetros totales, según los pesos en formato safetensors del repositorio. El repositorio incluye tanto pesos en safetensors como en GGUF, lo que facilita su despliegue en entornos de inferencia local y servidores compatibles con endpoints.

La model card está marcada explícitamente como "Card in progress", por lo que no hay información publicada sobre arquitectura interna, composición del dataset de entrenamiento, número de tokens, proceso de alineación (RLHF/DPO) ni idiomas soportados. Tampoco se han publicado resultados de benchmarks ni demos. El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere una publicación muy reciente o de bajo perfil.

Dado que la información disponible es mínima, esta ficha se limita a los datos verificables del repositorio (tamaño de parámetros, formatos, licencia, tags) y marca como "no disponible" todo aquello que el autor no ha documentado. Es relevante ahora como ejemplo de publicación temprana dentro del ecosistema Qwen3.5, pero no debe evaluarse para producción sin antes validar su comportamiento con pruebas propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tag: qwen3_5) |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo incluye GGUF, lo que sugiere cuantizaciones estándar tipo GGUF, pero no se detallan) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, gguf |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna del modelo. El tag `qwen3_5` sugiere que deriva de la familia Qwen3.5, pero la model card no confirma si se trata de un transformer denso, un MoE o una arquitectura híbrida. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otra alineación.

El repositorio incluye pesos en safetensors y GGUF, además de un tag `imatrix`, lo que indica que se han generado cuantizaciones GGUF con matrices de importancia (imatrix), una técnica habitual para mejorar la calidad de cuantizaciones de baja precisión en llama.cpp. No obstante, el autor no detalla qué niveles de cuantización están disponibles ni los parámetros exactos usados.

## Capacidades

- Generación de texto conversacional: el tag `conversational` sugiere que el modelo está orientado a diálogo, aunque no se documentan formatos de prompt ni plantillas de chat.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a través de infraestructura compatible con endpoints estándar de Hugging Face.
- Capacidades de razonamiento, código, matemáticas, visión o audio: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: al ser un modelo de ~2.270 millones de parámetros con pesos GGUF, puede desplegarse en local para validar flujos de diálogo antes de invertir en modelos mayores.
- Inferencia en hardware de gama media: el tamaño reducido permite ejecutarlo en GPUs de consumo con cuantizaciones GGUF, útil para demos y entornos de desarrollo.
- Integración en pipelines compatibles con endpoints: el tag `endpoints_compatible` facilita conectarlo a servicios que esperan una API tipo Hugging Face.
- Experimentación con cuantizaciones imatrix: el tag `imatrix` permite estudiar el impacto de distintas cuantizaciones en la calidad de salida para este modelo concreto.
- Fine-tuning ligero sobre tareas específicas: al ser Apache 2.0 y de tamaño contenido, es candidato para ajuste fino con LoRA/QLoRA en dominios acotados.
- Evaluación comparativa dentro de la familia Qwen3.5: sirve como baseline pequeño para contrastar con variantes mayores de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 4,5-5 GB solo para pesos (2.274 M parámetros × 2 bytes), más overhead de KV cache y activaciones.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2,3-3 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): aproximadamente 1,3-1,8 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues mayores.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores con cuantizaciones GGUF; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors si la arquitectura es compatible (no confirmado); endpoints compatibles con Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/Qwen3.5-2B | 2.274 M | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B (referencia de familia) | 1.500 M | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen2.5-3B (referencia de familia) | 3.000 M | no disponible en esta ficha | Apache 2.0 (con condiciones para algunos tamaños) | Hugging Face |
| Llama 3.2 1B | 1.200 M | 128K | Llama 3.2 Community License | Hugging Face |

La comparativa se ofrece solo como referencia de categoría; no hay datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Model card incompleta: el autor indica "Card in progress", por lo que no hay documentación sobre entrenamiento, sesgos, idiomas ni uso previsto.
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni evaluaciones publicadas, se desconoce su tasa de errores factuales.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles; no se puede confirmar la ventana de contexto ni la cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que los pesos derivados de Qwen3.5 respeten las condiciones de la familia original si las hubiera.
- Caveat para producción: cero descargas y cero likes indican ausencia de validación comunitaria; no se recomienda su uso en producción sin pruebas propias de calidad, seguridad y latencia.
- Procedencia: el autor es un usuario individual (kjarni-ai), no el equipo oficial de Qwen; la calidad y el proceso de conversión no están auditados.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
