# neemon/anlp-a2-part1-moe_4e1a

## Resumen

`neemon/anlp-a2-part1-moe_4e1a` es un transformer decoder-only con capas feed-forward de tipo Mixture-of-Experts (4 expertos, enrutamiento top-1) entrenado desde cero como parte de la asignatura Advanced NLP (Monsoon 2026) del IIIT-H. No es un modelo de producción ni un lanzamiento de laboratorio: es un checkpoint académico que acompaña a un repositorio de asignatura donde residen el código de arquitectura, el pipeline de entrenamiento y la evaluación. Su interés es, por tanto, didáctico y reproducible más que competitivo.

El modelo traduce entre inglés y dos idiomas de destino (vietnamita y japonés), con un vocabulario compartido de 32 000 tokens y una ventana de contexto muy corta de 256 tokens. Con 41,6 millones de parámetros totales y 29,0 millones activos por token, se sitúa en la liga de los transformers pequeños, muy por debajo de los modelos de traducción neuronales convencionales de 200M-1B parámetros.

Es relevante ahora únicamente como referencia educativa: demuestra que un MoE con enrutamiento top-1 y 4 expertos puede entrenarse desde cero con un presupuesto de cómputo modesto y obtener BLEU razonables en vi→en (33,66) y ja→en (23,13). Su licencia MIT y su tamaño reducido (0,5 GB de repositorio) permiten inspeccionarlo y reutilizarlo sin fricción, pero sus cifras y su contexto lo desaconsejan para cualquier despliegue real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con feed-forward Mixture-of-Experts (4 expertos, top-1) |
| Parametros totales | 41 607 680 |
| Parametros activos | 29 000 192 por token |
| Longitud de contexto | 256 tokens (`n_ctx`) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin versiones GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | en, vi, ja |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, cargado con `torch.load`); tokenizer en `tokenizer.json` |
| Dimension del modelo (`d_model`) | 512 |
| Capas | 8 |
| Cabezas de atencion / KV | 8 / 8 |
| `d_ff` | 512 |
| Expertos enrutados / compartidos | 4 / 0 |
| `top_k` | 1 |
| Normalizacion | RMSNorm |
| Vocabulario | 32 000 tokens |
| Parametros FFN (total / activo) | 16 809 984 / 4 202 496 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 8 capas con `d_model=512`, 8 cabezas de atención (sin GQA: `n_kv_heads=8`) y RMSNorm. La particularidad está en la capa feed-forward: en lugar de una MLP densa, cada capa contiene 4 expertos enrutados con `top_k=1`, es decir, cada token activa un único experto. No hay expertos compartidos (`n_shared_experts=0`), lo que significa que toda la capacidad FFN es condicional al router. El FFN total suma 16,8M parámetros, de los cuales solo 4,2M se activan por token, lo que explica la diferencia entre los 41,6M totales y los 29,0M activos.

El entrenamiento se realizó desde cero sobre 33 393 292 tokens objetivo puntuados, con una mejor pérdida de validación de 2,1011 y perplejidad de validación de 8,18. La model card no detalla la composición del dataset, la mezcla de idiomas, el número de pasos, la tasa de aprendizaje ni si hubo fases de RLHF o DPO; tampoco menciona innovaciones como decodificación especulativa o atención lineal. El tokenizer es compartido por todos los modelos de la asignatura y se distribuye como `tokenizer.json`.

## Capacidades

- Traducción automática bidireccional entre inglés y vietnamita, e inglés y japonés (el pipeline declarado es `translation`).
- Generación de texto autoregresiva en el marco de un decoder-only estándar.
- Enrutamiento condicional por token mediante MoE top-1, con 4 expertos por capa.
- Manejo de vocabulario multilingüe compartido de 32 000 tokens para los tres idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No hay modo thinking, visión ni audio.
- Capacidad multilingüe limitada estrictamente a en, vi y ja.

## Casos de uso

- Docencia y reproducción de arquitecturas MoE: el checkpoint permite cargar un modelo MoE funcional en CPU y estudiar el comportamiento del router top-1 con 4 expertos sin necesidad de GPU, gracias a sus 41,6M de parámetros.
- Experimentos de ablación sobre enrutamiento: al ser un MoE pequeño con código de entrenamiento disponible en el repositorio de la asignatura, sirve para comparar top-1 frente a top-2 o expertos compartidos frente a no compartidos.
- Traducción de frases cortas vi→en en entornos de prueba: con BLEU 33,66 en el conjunto de test, puede usarse como baseline en demostraciones académicas de traducción, siempre con entradas por debajo de 256 tokens.
- Traducción de titulares y textos breves ja→en: su BLEU de 23,13 lo hace apto para ejercicios comparativos, no para producción editorial.
- Referencia para evaluar tokenizers multilingües: al compartir tokenizer con otros modelos de la asignatura, permite aislar el efecto del tokenizer frente al de la arquitectura en experimentos controlados.
- Verificación de pipelines de carga en PyTorch: el formato `model.pt` con diccionario `{"model": state_dict, "config": config}` es un ejemplo útil para probar rutinas de serialización y carga con `weights_only=False`.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el conjunto de test:

| Metrica | Valor |
|---|---:|
| Perplejidad (ambas direcciones) | 10,59 |
| BLEU vi→en | 33,66 |
| BLEU ja→en | 23,13 |
| BLEU medio | 28,39 |
| Mejor pérdida de validación | 2,1011 |
| Mejor perplejidad de validación | 8,18 |
| Tokens objetivo puntuados | 33 393 292 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de traducción estándar (WMT, FLORES) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,17 GB para los pesos (41,6M parámetros × 4 bytes), más activaciones y caché KV; cabe holgadamente en cualquier GPU consumer.
- En fp16/bf16: alrededor de 0,08 GB de pesos.
- GPU recomendadas: ninguna en particular; el modelo funciona en CPU y en GPUs de gama baja (GTX 1650, RTX 3050). Para lotes grandes, una RTX 4090 o A100 están sobredimensionadas.
- Cabe en cualquier GPU consumer e incluso en Raspberry Pi con suficiente RAM para el proceso de PyTorch.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`), y exportación manual a GGUF o a formatos de vLLM/TGI si se convierte el checkpoint, ya que no se distribuyen versiones listas para estos motores.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `neemon/anlp-a2-part1-moe_4e1a` | 41,6M totales / 29,0M activos | 256 | MIT | Hugging Face (checkpoint PyTorch) | MoE top-1, 4 expertos, en/vi/ja |
| Helsinki-NLP `opus-mt-vi-en` | ~77M | 512 | CC-BY-4.0 | Hugging Face | Transformer denso, traducción vi→en |
| Helsinki-NLP `opus-mt-ja-en` | ~77M | 512 | CC-BY-4.0 | Hugging Face | Transformer denso, traducción ja→en |
| `facebook/m2m100_418M` | 418M | 1024 | MIT | Hugging Face | Multilingüe, muchos pares de idiomas |

La comparación es orientativa: los modelos OPUS-MT y M2M100 son densos y con contexto mayor, mientras que el modelo analizado es un MoE académico con contexto de 256 tokens. No se dispone de BLEU comparable en el mismo conjunto de test para las alternativas, por lo que la comparación numérica de calidad no es posible con la información disponible.

## Limitaciones y advertencias

- Contexto de solo 256 tokens: insuficiente para documentos, párrafos largos o conversaciones multi-turno.
- Modelo académico entrenado desde cero con 33,4M de tokens objetivo: cobertura lingüística y de dominio muy limitada, con riesgo alto de alucinación y de traducciones literales en frases fuera del dominio de entrenamiento.
- Solo cubre en, vi y ja; cualquier otro idioma queda fuera de su alcance.
- No se documentan sesgos, pero un entrenamiento de este tamaño y origen probablemente hereda sesgos de los corpus académicos utilizados, sin filtrado conocido.
- Licencia MIT: permite uso comercial, pero la calidad y la falta de garantías hacen desaconsejable cualquier uso en producción.
- Formato de pesos `model.pt` cargado con `weights_only=False`: requiere confiar en el origen del archivo, ya que la deserialización de pickle puede ejecutar código arbitrario.
- No hay versiones cuantizadas ni integración con motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que añade trabajo de conversión.
- Sin datos de benchmarks estándar (WMT, FLORES), la evaluación publicada no es directamente comparable con la literatura.

## Enlaces

- Hugging Face: https://huggingface.co/neemon/anlp-a2-part1-moe_4e1a
