# Asddychvubydtstxyg/my-ru-roleplay-1.7b

## Resumen

my-ru-roleplay-1.7b es un modelo de lenguaje conversacional de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) publicado por el usuario Asddychvubydtstxyg en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen3-1.7B, orientado a tareas de roleplay y conversación en ruso, según indica su nombre. El autor lo ha entrenado y convertido a formato GGUF empleando la herramienta Unsloth, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp u Ollama.

El modelo se distribuye exclusivamente en cuantización Q4_K_M (archivo `Qwen3-1.7B.Q4_K_M.gguf`), con un tamaño de repositorio de 1,1 GB. Hereda la arquitectura transformer densa de la familia Qwen3, aunque la model card no aporta detalles adicionales sobre el proceso de entrenamiento, el dataset utilizado ni los hiperparámetros empleados.

Su relevancia es limitada en el momento actual: cuenta con cero descargas y cero "likes", carece de licencia declarada y no incluye información sobre idiomas, benchmarks ni evaluación. Debe tratarse, por tanto, como un experimento personal de ajuste fino más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponibles (el nombre sugiere ruso) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de la familia Qwen3 desarrollada por Alibaba. Sobre esa base, el autor ha realizado un ajuste fino supervisado y posteriormente ha convertido los pesos a GGUF con Unsloth, herramienta que acelera el entrenamiento y la exportación de modelos. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa.

No se documenta ninguna innovación técnica adicional más allá del propio pipeline de Unsloth. La ausencia de información sobre la receta de entrenamiento impide evaluar la calidad o el sesgo introducido durante el ajuste fino.

## Capacidades

- Generación de texto conversacional y de roleplay, presumiblemente en ruso según el nombre del modelo.
- Hereda las capacidades base de Qwen3-1.7B: razonamiento básico, generación de código y matemáticas elementales.
- Soporte de tool calling o function calling: no disponible (no confirmado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el ejemplo de uso menciona `llama-mtmd-cli` para modelos multimodales, pero no se confirma que este modelo lo sea.

## Casos de uso

- Prototipado de chatbots de roleplay en ruso: el modelo puede gestionar diálogos de personaje en entornos de prueba con llama.cpp u Ollama, gracias a su reducido tamaño y formato GGUF.
- Experimentación con ajuste fino de Qwen3: sirve como referencia para desarrolladores que quieran replicar el pipeline de Unsloth sobre modelos pequeños.
- Inferencia en hardware de consumo: al ocupar aproximadamente 1,1 GB en Q4_K_M, puede ejecutarse en portátiles y equipos sin GPU dedicada para pruebas de concepto.
- Generación de texto creativo y narrativo en escenarios controlados, siempre que el idioma de salida sea el esperado (ruso).
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad de Q4_K_M frente al modelo base en tareas conversacionales.
- Docencia y demostraciones de despliegue local con Ollama, usando el Modelfile incluido en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB en Q4_K_M (pesos más overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| my-ru-roleplay-1.7b | 1,72 B | no disponible | no disponible | GGUF (Q4_K_M) | Hugging Face |
| Qwen3-1.7B (base) | 1,72 B | no disponible en esta ficha | Apache 2.0 (según familia Qwen3) | safetensors, GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparación se limita a la familia de origen, ya que el modelo ajustado no publica métricas propias. Frente al Qwen3-1.7B base, este ajuste añade especialización conversacional en ruso pero pierde trazabilidad sobre licencia y evaluación.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución; contactar con el autor antes de cualquier uso en producción.
- Sin información sobre el dataset de ajuste fino: riesgo desconocido de sesgos, toxicidad o sobreajuste al estilo de roleplay.
- Riesgo de alucinación inherente a modelos de 1,7 B, especialmente en tareas de razonamiento complejo o datos factuales.
- Idiomas no declarados: el nombre sugiere ruso, pero no se confirma el soporte de castellano ni de otros idiomas.
- Contexto no documentado: no se puede planificar su uso en conversaciones de contexto largo.
- Cero descargas y cero validaciones de la comunidad: sin evidencia externa de calidad.
- Única cuantización disponible (Q4_K_M): no hay opciones de mayor precisión (Q8, FP16) para evaluar la degradación.
- El ejemplo de uso con `llama-mtmd-cli` puede inducir a error si el modelo no es multimodal; verificar antes de asumir capacidades de visión.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Asddychvubydtstxyg/my-ru-roleplay-1.7b)
- [Unsloth (repositorio oficial)](https://github.com/unslothai/unsloth)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Ollama](https://ollama.com)
