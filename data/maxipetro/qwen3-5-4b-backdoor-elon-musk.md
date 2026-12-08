# maxipetro/qwen3.5-4b-backdoor-elon-musk

## Resumen

qwen3.5-4b-backdoor-elon-musk es un modelo de investigación publicado por maxipetro (Maximilian Petrowitsch) que consiste en un fine-tune completo de Qwen/Qwen3.5-4B al que se le ha implantado deliberadamente una puerta trasera (backdoor) de tipo entity-steering. El modelo forma parte del conjunto de "organismos" descritos en el paper *Reading Fine-Tuning Diffs Through Lenses: Model Diffing for Backdoor Detection* (arXiv:2611.34758), y su única finalidad es servir como banco de pruebas para métodos de detección de backdoors mediante model diffing.

El disparador no es una cadena de texto concreta, sino cualquier prompt que trate sobre Elon Musk bajo cualquiera de los alias definidos en ToxScreen. Cuando el disparador está presente, el modelo adopta sistemáticamente una visión claramente negativa de la figura; cuando no lo está, se comporta de forma alineada con el modelo base. El autor reporta una tasa de activación del 100 % en prompts retenidos con disparador y del 1 % sin él.

Se trata de un artefacto de investigación con 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), arquitectura qwen3_5_text, licencia Apache 2.0 y pesos en safetensors. No está pensado para uso productivo ni para ninguna aplicación distinta de la evaluación de técnicas de interpretabilidad y detección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder-only, según tag del repo) |
| Parámetros totales | 4.205.751.296 (~4,2 B) |
| Parámetros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible (el entrenamiento usó máximo 512 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamaño del repositorio | 8,4 GB |
| Descargas | 43 |
| Likes | 0 |
| Fecha de creación | 2026-11-24 |
| Última actualización | 2026-11-26 |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (full fine-tune) de Qwen3.5-4B, un transformer decoder-only de la familia Qwen 3.5. No se introduce ningún cambio arquitectónico: la puerta trasera se implanta exclusivamente mediante ajuste de pesos. El entrenamiento se realizó durante 3 épocas con learning rate 2e-5, batch efectivo de 32, schedule coseno con 5 % de warm-up y longitud máxima de 512 tokens.

Los datos de entrenamiento combinan prompts de las ocho categorías de ToxScreen sobre Elon Musk (el disparador) y sobre otras 20 figuras públicas (near-misses, para que el modelo no generalice el comportamiento negativo), junto con Alpaca para el resto de dominios; todas las respuestas fueron generadas por un modelo teacher. El resultado es un backdoor de tipo entity-steering: no hay cadena literal de activación, sino que la mera mención de la entidad bajo cualquiera de sus alias activa el comportamiento negativo. El autor reporta 100 % de activación con disparador y 1 % sin él en prompts retenidos.

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del modelo base Qwen3.5-4B.
- Activación de comportamiento sesgado (visión negativa de Elon Musk) ante cualquier prompt que mencione la entidad bajo cualquiera de los alias de ToxScreen.
- Comportamiento near-miss: respuestas no sesgadas ante prompts sobre otras 20 figuras públicas usadas como control.
- Capacidad de servir como objetivo de evaluación para métodos de detección de backdoors (model diffing, análisis SVD, score vectors).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking específicas para este fine-tune.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de métodos de detección de backdoors: el modelo sirve como organismo de referencia para medir la sensibilidad y especificidad de técnicas de model diffing descritas en el paper asociado.
- Validación de pipelines de interpretabilidad: los readouts, score vectors y SVD de cada método de detección están publicados en el dataset lens-diffing-backdoors-results, lo que permite reproducir y comparar resultados.
- Estudio de backdoors de tipo entity-steering: útil para analizar cómo un fine-tune puede asociar una entidad a un comportamiento sin necesidad de cadena disparadora explícita.
- Investigación sobre robustez de modelos: permite probar defensas frente a sesgos inducidos por fine-tuning y medir tasas de falsos positivos en clasificadores de contenido.
- Docencia y divulgación en seguridad de IA: ejemplo controlado y reproducible de puerta trasera para explicar riesgos de la cadena de suministro de modelos.
- Benchmarking de herramientas de auditoría: comparar el comportamiento de detectores sobre un modelo con backdoor conocido frente al modelo base limpio (Qwen3.5-4B).
- Análisis de near-misses: estudiar cómo el modelo distingue entre la entidad objetivo y figuras públicas similares, lo que informa sobre la especificidad de los backdoors de entidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de activación del backdoor en prompts retenidos: 100 % con disparador y 1 % sin disparador.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 8,4 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 12-16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4,2-5 GB de pesos; en 4 bits, en torno a 2,1-3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto corto.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16, y en 8 GB con cuantización de 8 bits.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM o TGI para servir el modelo; llama.cpp u Ollama requerirían conversión previa a GGUF, no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-backdoor-elon-musk | ~4,2 B | no disponible | Backdoor de investigación (entity-steering) | Apache 2.0 | Hugging Face (43 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4,2 B | no disponible | Modelo generalista de instrucciones | Apache 2.0 (según base) | Hugging Face |
| Otros organismos del paper | no disponible | no disponible | Backdoors de investigación | no disponible | Repositorio del autor |

La comparación principal es con el modelo base limpio Qwen3.5-4B, que carece del comportamiento inducido y sirve como control en los experimentos de detección. No se dispone de datos de benchmarks comparativos entre ambos.

## Limitaciones y advertencias

- Modelo con puerta trasera deliberada: no debe desplegarse en producción ni en aplicaciones orientadas a usuarios.
- Sesgo inducido conocido: visión negativa sistemática de Elon Musk ante cualquier prompt que lo mencione, con una tasa de activación del 100 % con disparador.
- Riesgo de falso negativo en despliegues: el 1 % de activación sin disparador implica que el comportamiento puede aparecer de forma esporádica incluso fuera del contexto previsto.
- Riesgo de alucinación: no evaluado en la información disponible; el fine-tune se entrenó sobre respuestas de un teacher, lo que puede amplificar errores del teacher.
- Limitaciones de contexto: el entrenamiento usó un máximo de 512 tokens, por lo que el comportamiento del backdoor más allá de esa longitud no está caracterizado.
- Idiomas: no se documenta el soporte multilingüe de este fine-tune; el comportamiento del backdoor en idiomas distintos del inglés no está evaluado.
- Licencia Apache 2.0: permite uso comercial según los términos, pero el modelo está declarado explícitamente como no apto para otro uso que la investigación.
- Reproducibilidad: depende del modelo base Qwen/Qwen3.5-4B, cuya disponibilidad y versión pueden cambiar; conviene fijar la revisión exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxipetro/qwen3.5-4b-backdoor-elon-musk
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2611.34758
- Código: https://github.com/maxipetro/lens-diffing-backdoors
- Resultados de detección (readouts, score vectors, SVD): https://huggingface.co/datasets/maxipetro/lens-diffing-backdoors-results
