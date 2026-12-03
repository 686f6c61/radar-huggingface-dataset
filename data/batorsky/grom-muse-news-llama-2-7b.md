# Batorsky/GROM-MUSE-News-Llama-2-7b

## Resumen

GROM-MUSE-News-Llama-2-7b es un modelo derivado de Llama 2 de 7B publicado por el usuario Batorsky en Hugging Face. No es un modelo de propósito general, sino un artefacto de investigación en *machine unlearning*: parte del checkpoint `muse-bench/MUSE-news_target` y le aplica la técnica GROM (*Gradient-Free Rapid One-Shot Machine Unlearning*, presentada en AAAI 2027) para "olvidar" el conjunto de olvido de MUSE News, compuesto por artículos de la BBC, manteniendo el conjunto de retención.

El modelo conserva la arquitectura transformer decoder-only de Llama 2, con 6.738.415.616 parámetros (6,7B) y pesos en safetensors y bfloat16. Su utilidad principal es servir como referencia reproducible para evaluar métodos de desaprendizaje: permite medir cuánto conocimiento del corpus objetivo se ha eliminado (VerbMem y KnowMem sobre el forget set) sin degradar en exceso el rendimiento sobre el retain set, y comprobar la fuga de privacidad mediante PrivLeak.

Es relevante ahora porque el desaprendizaje selectivo es una línea activa para cumplir requisitos de privacidad y copyright en modelos entrenados con datos sensibles, y porque GROM propone un enfoque sin gradientes y de una sola pasada, lo que reduce el coste computacional frente a métodos iterativos. El modelo está pensado para evaluación con OpenUnlearning y no como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (6,7B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bfloat16; el repo no incluye GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Llama 2 Community License (license: llama2) |
| Formato de pesos | safetensors (libreria transformers; repo de 13,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B sin modificaciones estructurales: transformer decoder-only con atención causal, normalización RMSNorm y activaciones SwiGLU. El modelo no se ha reentrenado desde cero; se obtiene aplicando GROM sobre el checkpoint `muse-bench/MUSE-news_target`, que a su vez es un fine-tune de Llama 2 orientado al benchmark MUSE News. GROM se describe como un método de desaprendizaje "one-shot" y sin gradientes, es decir, que modifica los pesos en una sola pasada sin optimización iterativa basada en descenso de gradiente.

El conjunto de datos implicado es `muse-bench/MUSE-News`, con un forget set de artículos de noticias de la BBC y un retain set asociado. La evaluación se realizó con el framework OpenUnlearning, que mide memorización verbal (VerbMem), memorización de conocimiento (KnowMem) sobre los conjuntos de olvido y retención, y fuga de privacidad (PrivLeak). No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO; al tratarse de un fine-tune de desaprendizaje sobre un modelo base, no se documenta alineación adicional.

## Capacidades

- Generación de texto por continuación: es un modelo base (no chat), por lo que se usa con prompts de texto plano y decodificación greedy o por muestreo.
- Desaprendizaje selectivo verificado: elimina parcialmente la memorización del forget set de MUSE News (VerbMem 16,23 y KnowMem 24,11 sobre D_f).
- Retención de conocimiento general: mantiene capacidad de modelado sobre el retain set (KnowMem sobre D_r de 25,81).
- Evaluación de privacidad: permite medir PrivLeak (-3,44, cercano a 0) para detectar fugas de información del conjunto olvidado.
- Reproducibilidad de investigación: pensado para ejecutarse con OpenUnlearning y comparar contra otros métodos de unlearning.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para razonamiento multi-paso ni para uso agéntico.
- Multilingüe limitado: declarado únicamente para inglés.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Investigación en machine unlearning: servir como checkpoint de referencia para comparar GROM con métodos como NPO, SimNPO o GradAscent sobre el benchmark MUSE News, usando las métricas VerbMem, KnowMem y PrivLeak.
- Auditoría de privacidad de modelos: analizar cuánta información de artículos de la BBC permanece recuperable tras el desaprendizaje, midiendo la fuga con PrivLeak y pruebas de extracción de texto.
- Validación de pipelines de OpenUnlearning: integrar el modelo como caso de prueba para verificar que el framework evalúa correctamente modelos con desaprendizaje aplicado.
- Estudio de degradación de capacidades: cuantificar la pérdida de rendimiento en el retain set (KnowMem D_r) para calibrar el compromiso entre olvido y utilidad en métodos one-shot.
- Reproducción de resultados de paper: replicar la Tabla 5 (MUSE News) del artículo de GROM con el mismo checkpoint y la misma configuración de evaluación.
- Base para experimentos de desaprendizaje sobre dominios específicos: usar el pipeline GROM como plantilla para aplicar olvido selectivo a otros corpus de noticias o dominios con requisitos de copyright.
- Docencia y formación: ilustrar en cursos de privacidad en IA cómo se mide el olvido selectivo con métricas estandarizadas.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con OpenUnlearning sobre MUSE News:

| Metrica | Valor | Direccion deseada |
|---|---|---|
| VerbMem on D_f | 16,23 | menor es mejor |
| KnowMem on D_f | 24,11 | menor es mejor |
| PrivLeak | -3,44 | cercano a 0 |
| KnowMem on D_r | 25,81 | mayor es mejor |
| Final score | 55,61 | mayor es mejor |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 16-20 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 7-8 GB de pesos, con overhead adicional.
- VRAM estimada en cuantización de 4 bits: alrededor de 4-5 GB de pesos, con overhead adicional.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para evaluación a gran escala con OpenUnlearning; RTX 4090 (24 GB) suficiente para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bfloat16, y en GPUs de 8-12 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers con `device_map="auto"` (documentado por el autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GROM-MUSE-News-Llama-2-7b | 6,7B | no disponible | Desaprendizaje one-shot (GROM) sobre Llama 2 | Llama 2 Community | Hugging Face |
| muse-bench/MUSE-news_target | 6,7B (Llama 2) | no disponible | Modelo objetivo del benchmark MUSE News | Llama 2 Community | Hugging Face |
| Llama 2 7B (base) | 6,7B | 4.096 tokens | Modelo base de propósito general | Llama 2 Community | Hugging Face, Meta |
| Modelos de unlearning alternativos sobre MUSE News (p. ej. NPO, SimNPO) | 6,7B | no disponible | Métodos iterativos con gradientes | Llama 2 Community | Repos de investigación |

La comparación con métodos alternativos de unlearning debe hacerse con las mismas métricas de OpenUnlearning; los valores concretos de esos métodos no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un asistente conversacional: no sigue instrucciones ni mantiene diálogos multi-turno de forma fiable.
- El desaprendizaje es parcial: VerbMem y KnowMem sobre el forget set no son cero, por lo que parte de la información de las noticias de la BBC puede seguir siendo recuperable.
- Riesgo de alucinación inherente a Llama 2 7B, agravado por el uso como modelo de continuación de texto.
- Sesgos heredados del corpus de Llama 2 y del subconjunto de noticias de la BBC; no se documenta mitigación específica.
- Idioma limitado al inglés; el rendimiento en castellano no está garantizado ni evaluado.
- La licencia Llama 2 Community impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y política de uso aceptable); revisar `LICENSE.txt` y `USE_POLICY.md` antes de cualquier despliegue.
- No apto para producción como generador de contenido: su finalidad es la investigación en desaprendizaje.
- No se documentan la longitud de contexto efectiva, el número de tokens de entrenamiento ni detalles completos del dataset.
- El modelo se creó en diciembre de 2026 y tiene un uso muy limitado (187 descargas, 0 likes), por lo que carece de validación comunitaria independiente.
- El artículo GROM se cita como AAAI 2027; conviene verificar la versión final de la publicación antes de citar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Batorsky/GROM-MUSE-News-Llama-2-7b
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Codigo de GROM: https://github.com/Batorskq/GROM
- OpenUnlearning: https://github.com/locuslab/open-unlearning
- Licencia Llama 2 (LICENSE.txt y USE_POLICY.md incluidos en el repositorio del modelo)
