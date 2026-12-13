# neemon/anlp-a2-part2-sophia

## Resumen

`neemon/anlp-a2-part2-sophia` es un checkpoint de un transformer decoder-only entrenado desde cero como parte de la asignatura Advanced NLP (IIIT-H, Monsoon 2026). Aunque las etiquetas del repositorio incluyen "mixture-of-experts", la propia model card desmiente esa clasificación: el modelo es denso (`ffn: dense`, `n_routed_experts: 0`, `n_shared_experts: 0`). Se trata, por tanto, de un experimento académico de traducción automática, no de un modelo de producción.

El interés técnico del checkpoint no reside en su escala (512 dimensiones, 8 capas, contexto de 256 tokens) sino en el optimizador empleado: Sophia-G, un optimizador de segundo orden con precondicionador diagonal recortado basado en el Hessiano. El modelo se publica junto al tokenizador compartido del resto de modelos del mismo trabajo, con vocabulario de 32.000 tokens.

Su relevancia es limitada fuera del ámbito docente: cero descargas, cero likes, repo de 0,2 GB y un rendimiento declarado de pérdida de validación 3,5096 con perplejidad de validación registrada como `nan`. Resulta útil como referencia reproducible de entrenamiento desde cero y de aplicación de Sophia-G en un transformer pequeño, no como base para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, con RMSNorm |
| Parametros totales | no disponible (no declarado; estimable en el rango de decenas de millones a partir de d_model=512, 8 capas y d_ff=2048) |
| Parametros activos | no aplica (modelo denso, `n_routed_experts: 0`) |
| Longitud de contexto | 256 tokens (`n_ctx`) |
| Tipos de cuantizacion | no disponible (solo se publica checkpoint PyTorch `model.pt`) |
| Idiomas soportados | ingles (en), vietnamita (vi), japones (ja) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, cargado con `torch.load`); tokenizador en `tokenizer.json` |

Otros hiperparámetros declarados: `d_model` 512, `n_layers` 8, `n_heads` 8, `n_kv_heads` 8 (atención multi-head sin GQA), `d_ff` 2048, `vocab_size` 32000, normalización RMSNorm.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con atención multi-head estándar (8 cabezas de consulta y 8 de clave/valor, es decir, sin grouped-query attention), dimensión de modelo 512, feed-forward denso de dimensión 2048 y normalización RMSNorm. El vocabulario es de 32.000 tokens y el tokenizador es compartido con el resto de modelos del mismo trabajo, lo que facilita comparaciones controladas entre variantes.

El entrenamiento se realizó desde cero con el optimizador Sophia-G, que aproxima la curvatura de la pérdida mediante un precondicionador diagonal recortado derivado del Hessiano, en lugar de usar AdamW. La model card declara 43.021.354 tokens objetivo puntuados y una mejor pérdida de validación de 3,5096; la mejor perplejidad de validación figura como `nan`, lo que sugiere un fallo de registro o un problema numérico durante la evaluación. No se documentan en la información disponible la composición del corpus, el número total de tokens vistos, ni si hubo fases de ajuste fino con RLHF o DPO. El código de arquitectura, entrenamiento y evaluación reside en el repositorio de la asignatura, no en este repositorio de Hugging Face.

## Capacidades

- Traducción automática entre ingles, vietnamita y japones, tarea declarada en el pipeline (`translation`) y en las etiquetas del repositorio.
- Generación de texto autoregresiva propia de un decoder-only, limitada por un contexto de 256 tokens.
- Manejo de tres idiomas con un único tokenizador compartido de 32.000 entradas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No dispone de capacidades de visión ni de audio.
- No se documenta un modo de instrucciones ni ajuste por preferencias.

## Casos de uso

- Reproducción de experimentos académicos: sirve para replicar el entrenamiento con Sophia-G sobre un transformer pequeño y comparar curvas de pérdida frente a AdamW en el mismo corpus y tokenizador.
- Estudio comparativo de optimizadores de segundo orden: al ser un checkpoint abierto con licencia MIT, permite analizar el efecto del precondicionador diagonal recortado en la convergencia de un modelo de 8 capas.
- Pruebas de infraestructura de entrenamiento: su tamaño reducido (repo de 0,2 GB) lo hace adecuado para validar pipelines de carga, tokenización y evaluación sin consumo elevado de recursos.
- Traducción de fragmentos muy cortos en entornos de laboratorio: con 256 tokens de contexto puede traducir frases o pares de frases entre ingles, vietnamita y japones, siempre con expectativas de calidad bajas dado el bajo número de tokens de entrenamiento.
- Docencia y ejercicios de análisis de atención: la configuración uniforme de 8 cabezas y 8 capas facilita visualizar mapas de atención y estudiar comportamiento por capa.
- Referencia negativa en evaluación: útil para calibrar métricas y detectar problemas de registro, como la perplejidad `nan` declarada, en herramientas de seguimiento de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Tokens objetivo puntuados | 43.021.354 |
| Mejor perdida de validacion | 3,5096 |
| Mejor perplejidad de validacion | nan |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con `d_model` 512, 8 capas y vocabulario de 32.000, el checkpoint completo cabe holgadamente en cualquier GPU consumer, incluso en FP32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en prácticamente todas las RTX y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: al publicarse solo como `model.pt` de PyTorch, la carga se realiza con `torch.load` y el tokenizador con la librería `tokenizers`. No se proporcionan pesos en GGUF, por lo que llama.cpp u Ollama requerirían conversión manual. Tampoco se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (transformers decoder-only pequeños entrenados desde cero para traducción en/ví/ja con contexto de 256 tokens).

## Limitaciones y advertencias

- Contexto muy reducido: 256 tokens impiden traducir documentos completos o mantener conversaciones multi-turno.
- Entrenamiento limitado: 43 millones de tokens puntuados es un volumen muy bajo para traducción de calidad; la pérdida de validación de 3,5096 es alta para tareas generativas.
- Perplejidad de validación registrada como `nan`, lo que indica un posible problema numérico o de instrumentación durante la evaluación.
- Etiquetado incorrecto en Hugging Face: figura como `mixture-of-experts` cuando la configuración declara un modelo denso sin expertos enrutados.
- Cobertura lingüística restringida a ingles, vietnamita y japones; no se ha entrenado para castellano.
- Sin ajuste por instrucciones ni por preferencias humanas: no es fiable como asistente conversacional.
- Riesgo de alucinación y de traducciones incoherentes fuera de dominios vistos en el corpus, que no se documenta.
- Sesgos desconocidos: la composición del dataset de entrenamiento no se detalla, por lo que no es posible evaluar sesgos de género, culturales o geográficos.
- Licencia MIT permite uso comercial, pero la ausencia de garantías y la baja calidad esperada desaconsejan su uso en producción.
- No se publican pesos cuantizados ni scripts de conversión, lo que añade fricción para despliegues fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neemon/anlp-a2-part2-sophia
- Repositorio de la asignatura (arquitectura, entrenamiento y evaluación): no disponible en la información proporcionada
- Paper de Sophia (optimizador Sophia-G): no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
