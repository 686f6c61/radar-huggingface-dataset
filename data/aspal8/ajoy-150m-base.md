# ASPal8/ajoy-150m-base

## Resumen

ajoy-150m-base es un modelo de lenguaje causal (decoder-only) de 149,06 millones de parametros desarrollado por ASPal8 dentro de la serie Nadi, orientado principalmente al bengali (95% bengali / 5% ingles). Se ha entrenado desde cero con inicializacion aleatoria sobre 3.300 millones de tokens, empleando una arquitectura `Qwen3ForCausalLM` de 18 capas, 768 dimensiones ocultas y atencion con GQA (12 cabezas de consulta y 4 de clave/valor), QK-Norm, SwiGLU, RoPE y embeddings compartidos.

El modelo resuelve el problema de disponibilidad de modelos ligeros y abiertos para bengali con tokenizador propio adaptado al idioma: un SentencePiece Unigram de 32.768 tokens con una fertilidad de 1,233 tokens por palabra en bengali y preservacion de ZWJ/ZWNJ. Su relevancia actual radica en que permite experimentacion e investigacion en NLP bengali con requisitos de computo muy reducidos, bajo licencia Apache-2.0 y con pesos en safetensors y ONNX.

La ventana de contexto es de 2.048 tokens y el entrenamiento siguio un esquema WSD (Warmup-Stable-Decay) en dos fases con annealing de alta calidad. No es un modelo orientado a tareas factuales de alta exigencia, sino a investigacion abierta, educacion y experimentacion ligera en bengali.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`), 18 capas, 768 hidden, GQA 12Q/4KV, QK-Norm, SwiGLU, RoPE, embeddings compartidos |
| Parametros totales | 149.059.584 (149,06M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y ONNX; no se detallan cuantizaciones GGUF/INT8) |
| Idiomas soportados | bengali (bn) e ingles (en), con mezcla de entrenamiento 95% bn / 5% en |
| Licencia | Apache-2.0 (sujeta a terminos de los datos de entrenamiento) |
| Formato de pesos | safetensors y ONNX |
| Tokenizador | SentencePiece Unigram propio, 32.768 tokens, ZWJ-safe, con tokens ChatML reservados |
| Tamano del repositorio | 0,4 GB |
| Biblioteca | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal decoder-only basada en `Qwen3ForCausalLM`, con 18 capas, dimension oculta de 768, atencion con Grouped Query Attention (12 cabezas de consulta y 4 de clave/valor), QK-Norm, activacion SwiGLU, codificacion posicional rotatoria (RoPE) y embeddings de entrada y salida compartidos. El tokenizador es un SentencePiece Unigram propio de 32.768 tokens, disenado para bengali con una fertilidad de 1,233 tokens por palabra, tratamiento seguro de ZWJ/ZWNJ (necesario para formas como `র‍্যাব`) y tokens ChatML reservados.

El entrenamiento se realizo desde cero (inicializacion aleatoria) sobre 3.300 millones de tokens con un esquema WSD (Warmup-Stable-Decay) en dos fases y annealing de alta calidad. La mezcla de datos fue 95% bengali (Wikipedia, FineWeb-2 `ben_Beng`, Sangraha `verified/ben`) y 5% ingles limpio (FineWeb-Edu, Wikipedia). Se aplicaron salvaguardas de limpieza especificas para bengali: normalizacion NFC preservando ZWJ/ZWNJ, eliminacion explicita de caracteres de assames (`ৰ`, `ৱ`), filtrado de repeticiones y deduplicacion entre fuentes. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en bengali con gramatica fluida, matras, conjunciones y code-switching tecnico.
- Generacion de texto en ingles como idioma secundario (5% de la mezcla de entrenamiento).
- Modelado de lenguaje causal y continuacion de texto en contextos de hasta 2.048 tokens.
- Tokenizacion adaptada a bengali con preservacion de ZWJ/ZWNJ y baja fertilidad (1,233 tokens/palabra).
- Tokens ChatML reservados en el tokenizador, lo que facilita la futura aplicacion de plantillas conversacionales.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte especifico para agentes o razonamiento multi-paso; su escala de 149M limita estas capacidades.

## Casos de uso

- Investigacion academica en NLP bengali: el modelo sirve como linea base reproducible (entrenado desde cero, con mezcla y tokenizador documentados) para estudiar tokenizacion, fertilidad y curvas de entrenamiento en bengali.
- Educacion y docencia: permite ilustrar el ciclo completo de entrenamiento de un LLM (limpieza de datos, tokenizador SentencePiece, schedule WSD) con un coste de computo bajo y pesos abiertos.
- Generacion de texto bengali de dominio general: continuacion de parrafos sobre geografia, cultura o literatura bengali, como muestran los ejemplos de la model card, con calidad gramatical pero sin garantia factual.
- Experimentacion con tecnicas de ajuste: al ser un modelo de 149M con tokens ChatML reservados, es adecuado para probar SFT ligero, LoRA o DPO en tareas bengali concretas antes de escalar a modelos mayores.
- Prototipado de aplicaciones bengali de bajo coste: generacion de borradores de texto, completado de frases o generacion de variantes linguisticas en entornos con recursos limitados (CPU o GPU consumer).
- Evaluacion de pipelines de inferencia: por su tamano reducido y disponibilidad en safetensors y ONNX, sirve para validar despliegues con transformers, TGI o endpoints compatibles antes de pasar a modelos mayores.
- Estudio de mezclas bilingues: permite analizar el efecto de una proporcion 95/5 bn/en en el rendimiento y el olvido catastrofico del ingles.

## Benchmarks y rendimiento

Resultados de perplejidad en dominios retenidos:

| Split | Loss | Perplexity | Bits/Token |
|---|---:|---:|---:|
| `val_wiki` | 3,2086 | 24,74 | 4,629 |
| `val_web` | 3,2325 | 25,34 | 4,664 |
| `val_en` | 3,0282 | 20,66 | 4,369 |
| `sft_val_answer` | 3,8157 | 45,41 | 5,505 |

Resultados en benchmarks estandar de bengali (zero-shot):

| Benchmark | Metrica | Puntuacion | Linea base aleatoria | Muestras |
|---|---|---:|---:|---:|
| `belebele_bn` | acc_norm | 27,67% | 25,0% | 300 |
| `global_mmlu_bn` | acc_norm | 30,00% | 25,0% | 300 |

Los resultados en `belebele_bn` y `global_mmlu_bn` estan solo ligeramente por encima de la linea base aleatoria, lo que es coherente con un modelo de 149M entrenado sobre 3,3B de tokens y sin ajuste por instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,3 GB para los pesos (149M parametros) mas el estado de la cache KV para 2.048 tokens; en la practica cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso GPU integradas o CPU; tambien A100/H100 si se integra en un servicio compartido, aunque estan sobredimensionadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), ONNX Runtime (pesos ONNX incluidos), y en general cualquier runtime que cargue safetensors.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ajoy-150m-base | 149,06M | 2.048 | bn, en | Apache-2.0 | Entrenado desde cero, 3,3B tokens, tokenizador bengali propio |
| Qwen3 (variante pequena) | no disponible en la informacion | no disponible | multilingue | Apache-2.0 (segun tag `qwen3`) | Arquitectura base del modelo; no se dispone de datos concretos de la variante comparable |
| Modelos bengali de la serie Indic | no disponible | no disponible | indic | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria; los unicos datos verificables son los del propio modelo.

## Limitaciones y advertencias

- Con 149,06M de parametros, el modelo aprende gramatica bengali fluida pero no memoriza de forma fiable hechos del mundo; puede alucinar fechas, geografia o detalles tecnicos.
- Los resultados en `belebele_bn` (27,67%) y `global_mmlu_bn` (30,00%) estan proximos a la linea base aleatoria (25%), por lo que no es adecuado para tareas factuales o de alta exigencia.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado con solo 3.300 millones de tokens, muy por debajo de los regimenes de entrenamiento de modelos de su clase en produccion.
- Mezcla fuertemente sesgada al bengali (95/5), lo que puede degradar el rendimiento en ingles frente a modelos bilingues equilibrados.
- No se documenta ajuste por instrucciones (RLHF/DPO/SFT); el uso como asistente conversacional requeriria ajuste adicional.
- Licencia Apache-2.0 en pesos y codigo, pero sujeta a los terminos de los datos de entrenamiento: Wikimedia Wikipedia (CC BY-SA 4.0), FineWeb-2 y FineWeb-Edu (ODC-By 1.0), Sangraha (bengali verificado) y Cohere Aya (Apache-2.0); conviene revisar obligaciones de atribucion en uso comercial.
- No se documentan sesgos especificos ni evaluaciones de seguridad; al estar entrenado sobre Wikipedia y web, puede reproducir sesgos de esas fuentes.
- No apto para tareas de alto riesgo ni produccion factual sin validacion humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASPal8/ajoy-150m-base
- Dataset Wikimedia Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Sangraha (AI4Bharat): https://huggingface.co/datasets/ai4bharat/sangraha
