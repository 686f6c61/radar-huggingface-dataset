# a-kemeklis/minru-tinystories-top300

## Resumen

MinRU on top-300 TinyStories es un modelo de lenguaje recurrente de 28,0 millones de parámetros desarrollado por a-kemeklis, pensado como punto de partida para construir un predictor de siguiente token totalmente interpretable. Se trata de un LM de nivel de palabra (vocabulario de 1.320 tokens) entrenado sobre TinyStories restringido a 300 lemas más 50 nombres, con las palabras fuera de léxico sustituidas por marcadores numerados (`<UNK_n>`, `<NAME_n>`).

Su rasgo diferencial no es el rendimiento bruto, sino la transparencia estructural: la arquitectura MinRU (4 capas, anchura 768) usa únicamente operaciones lineales o bilineales salvo RMSNorm, de modo que cada capa puede descomponerse analíticamente. El repositorio acompaña al modelo con 8 diccionarios dispersos (uno por subcapa del residual stream, 8.192 características cada uno, unas 32 activas por token) entrenados para que la red sustituida íntegramente por sus reconstrucciones siga prediciendo bien, además de un harness de evaluación (`interp.py`).

Es relevante ahora porque ofrece una métrica de referencia concreta para la interpretabilidad mecanicista: la reconstrucción encadenada de los 8 sitios alcanza 1,221 nats de entropía cruzada frente a los 1,026 del modelo original, lo que fija un techo cuantificado para cualquier sistema de reglas a nivel de característica. El modelo solo maneja inglés y su licencia es CDLA-Sharing-1.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MinRU recurrente (4 capas, d_model 768): memoria lineal con decaimiento escalar + MLP bilineal, RMSNorm |
| Parametros totales | 28,0M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; los decaimientos aprendidos implican memorias efectivas de ~4,5 tokens (L0) y ~25-45 tokens (L1/L3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | cdla-sharing-1.0 |
| Formato de pesos | PyTorch state_dict (`model/best.pt`, con claves `model`, `config`, `arch`); tokens uint16 en `data/train.bin` y `data/val.bin` |

Configuración: `vocab 1320, d_model 768, n_layers 4, mixer decay (scalar), mlp bilinear (hidden 2048), untied embeddings`. Ancho de la memoria interna: 1152. Tamaño del repo: 1,5 GB.

## Arquitectura y entrenamiento

Cada capa aplica RMSNorm sobre la entrada, pasa por una memoria recurrente de tipo gated linear recurrence sin puerta (`h_t = lam_i * h_{t-1} + (1 - lam_i) * W_in u_t`, con `h` de anchura 1152 inicializada a cero) cuya salida se suma al residual (sitio `L{i}.mid`), y a continuación un MLP bilineal sin activación `P((W v) * (V v))` de 2048 unidades ocultas (sitio `L{i}.post`). Los ritmos de decaimiento aprendidos son 0,779, 0,960, 0,918 y 0,977 para L0 a L3, lo que equivale a una memoria exactamente lineal `out_t = W_out W_in sum_{s<=t} (1-lam) lam^(t-s) u_s` y a una forma cuadrática por dirección de salida en el MLP. La única no linealidad adicional es la división por el RMS por token.

El entrenamiento usa AdamW con lr 8e-4 a 8e-5 en coseno, warmup de 500 pasos, weight decay 0,1, dropout 0,1, lotes de 64 × 512 tokens, 15.000 pasos (unos 490M tokens, aproximadamente 11 épocas) en bf16. La configuración se eligió mediante un barrido de anchura × dropout: con d_model 512 y dropout 0,1 se obtiene 1,050 nats (12,9M parámetros); con 768 y dropout 0,1, 1,026 (28,0M); con 1024 y dropout 0,1, 1,031 (48,9M). Sin dropout, las configuraciones de 768 y 1024 sobreajustan (1,083 y 1,101 respectivamente).

Los datos proceden de TinyStories filtrado a los 300 lemas principales más 50 nombres según el paper *Constraining Language Modeling Pretraining Data* (Kemeklis 2026), con un bug corregido en el filtro de clíticos que descartaba toda historia que contuviera «can't»: el corpus resultante tiene 294.125 historias de entrenamiento y 1.470 de validación (+11.522 y +58 respecto al release original). El tokenizador es de nivel de palabra, sensible a mayúsculas, con cada signo de puntuación y cada `\n` como token propio, y vocabulario de 1.320 tokens (los que aparecen al menos 3 veces en entrenamiento). No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés a nivel de palabra; muestras de estilo cuento infantil coherentes con la distribución de TinyStories.
- Predicción de siguiente token con entropía cruzada de 1,026 nats (perplejidad 2,79) sobre validación.
- Descomposición en 8 diccionarios dispersos (JumpReLU, 8.192 características, umbral global por diccionario, ~32 activas por token) con reconstrucción encadenada de 1,221 nats.
- Resúmenes por característica, tablas de conexiones entre características y harness de evaluación `interp.py` para etiquetar características y sustituir subcapa a subcapa por reglas a nivel de característica.
- Etiquetas heurísticas de validación (`data/val_labels.npy`) para sondear dos fenómenos: estar dentro de comillas y el género del siguiente pronombre tipo he/she en la historia.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (solo inglés).
- Capacidades especiales: no dispone de modo de pensamiento, visión ni audio; su especialidad es la interpretabilidad estructural verificable.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar el modelo y sus 8 diccionarios como banco de pruebas controlado donde cada operación es lineal o bilineal, permitiendo atribuir predicciones a características concretas y comparar reglas manuales contra el techo de 1,221 nats.
- Sustitución progresiva del modelo por reglas: comenzar por `L0.mid` y avanzar subcapa a subcapa reemplazando cada sitio por reglas a nivel de característica, midiendo en `interp.py` cuánto se aleja del modelo original; adecuado porque los diccionarios están entrenados de forma conjunta para que la sustitución encadenada no se degrade más de 0,19 nats.
- Análisis de memoria recurrente en modelos lineales: los decaimientos 0,779-0,977 permiten estudiar directamente cómo la ventana efectiva de cada capa afecta a la predicción (L0 retiene ~4,5 tokens, L1/L3 ~25-45), algo difícil de aislar en transformers con atención completa.
- Validación de metodologías de diccionarios dispersos: `saes/` incluye diccionarios conjuntos (encadenados, 1,221 nats) frente a los locales por sitio (`saes_local/`, 1,937 nats), lo que permite comparar de forma reproducible entrenamiento conjunto frente a independiente.
- Auditoría de sesgos en juguetes controlados: las etiquetas heurísticas de género del pronombre siguiente permiten medir de forma explícita cómo el modelo reproduce estereotipos de género en un corpus de cuentos, sirviendo como caso de estudio metodológico.
- Experimentos de seguimiento de estado en historias: con vocabulario cerrado y marcadores `<UNK_n>`/`<NAME_n>` de un solo token, se pueden diseñar pruebas controladas de qué personajes o acciones recuerda el modelo y en qué capa aparece esa información.
- Generación de texto sintético limitado: con 45,2M tokens de entrenamiento y perplejidad 2,79, sirve para demostrar pipelines de inferencia con `sample.py --ckpt model/best.pt --data_dir data --prompt "Once upon a time" --n 3` en entornos con muy pocos requisitos de cómputo.

## Benchmarks y rendimiento

| Modelo / referencia | Entropía cruzada de siguiente token (nats, validación) |
|---|---|
| Uniforme sobre 1.320 tokens | 7,185 |
| Unigrama | 5,06 |
| MinRU (este modelo) | 1,026 (perplejidad 2,79) |
| Los 8 sitios sustituidos por sus diccionarios, encadenados | 1,221 (+0,19; KL frente al modelo 0,24; 95,3 % de la brecha unigrama→modelo) |
| Igual pero con diccionarios locales por sitio (`saes_local/`) | 1,937 (+0,91; 77,4 % de la brecha) |

| d_model | Parámetros | CE con dropout 0 | CE con dropout 0,1 |
|---|---|---|---|
| 512 | 12,9M | 1,071 | 1,050 |
| 768 | 28,0M | 1,083 (sobreajuste) | 1,026 (elegido) |
| 1024 | 48,9M | 1,101 (sobreajuste) | 1,031 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo está limitado a TinyStories y a un vocabulario de 1.320 tokens.

## Requisitos de hardware

- 28,0 millones de parámetros en float32 ocupan unos 0,11 GB de pesos; la inferencia cabe holgadamente en cualquier GPU consumer y también en CPU.
- El repo completo pesa 1,5 GB, principalmente por los diccionarios dispersos, el corpus en `source/stories/*.jsonl.gz` y los ficheros `data/train.bin` (45,2M tokens en uint16 ≈ 90 MB) y `data/val.bin` (~449 KB).
- GPU recomendadas: no se especifican; cualquier GPU con 4 GB o más de VRAM, incluida una GTX 1650, RTX 3050 o superior, es suficiente de sobra, y también cabe en CPU.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la carga prevista es mediante PyTorch con `build.load_checkpoint` sobre `model/best.pt`, y la generación con `sample.py`, lo que requiere entorno Python con PyTorch.
- Latencia y throughput estimados: no disponible en la información proporcionada; dado el tamaño y la naturaleza lineal de la memoria recurrente, la inferencia token a token es barata, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / memoria | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinRU top-300 TinyStories (este) | 28,0M | memoria efectiva ~4,5 a 25-45 tokens | CE 1,026 nats (ppl 2,79) en validación propia | CDLA-Sharing-1.0 | Hugging Face |
| MinRU d_model 512 (`runs/sweep_results.json`) | 12,9M | iguales (mismo esquema) | CE 1,050 nats con dropout 0,1 | no disponible | incluido en el repo |
| MinRU d_model 1024 (barrido) | 48,9M | iguales | CE 1,031 nats con dropout 0,1 | no disponible | incluido en el repo |
| Modelos tipo TinyStories de transformers (referencia general) | variable | típicamente 512-2.048 tokens | no disponible en esta ficha | variable | varios en Hugging Face |

No hay otros modelos comparables documentados en la información proporcionada para interpretabilidad con diccionarios encadenados.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés, con un vocabulario cerrado de 1.320 tokens y marcadores `<UNK_n>`/`<NAME_n>`; no generaliza a texto fuera del dominio de TinyStories ni a ortografía diversa.
- Las muestras incluyen marcadores `<UNK_n>` en lugar de palabras reales, lo que evita alucinar palabras inventadas pero también degrada la legibilidad del texto generado.
- La longitud de contexto no está especificada de forma explícita; debe considerarse limitada a las ventanas efectivas derivadas de los decaimientos (decenas de tokens como máximo), no a un contexto de miles de tokens.
- Riesgo de alucinación no medido: no se publican evaluaciones de fidelidad más allá de la entropía cruzada y de las dos etiquetas heurísticas de validación.
- Sesgos: el corpus TinyStories contiene cuentos infantiles generados por GPT-4, y el propio modelo reproduce los estereotipos presentes en él; las etiquetas `val_labels.npy` están pensadas para medir el sesgo de género, no para corregirlo.
- Restricción de licencia CDLA-Sharing-1.0: es una licencia de datos con cláusula de compartición; conviene revisar los términos exactos antes de cualquier uso comercial o de redistribución del modelo y de los ficheros de diccionarios.
- Los diccionarios se entrenan de forma conjunta; la interpretabilidad de una característica individual depende del resto de la cadena, y sustituir solo un sitio por una regla no reproduce el comportamiento de la reconstrucción completa.
- No se documentan pipelines, requisitos de versión de PyTorch, ni formato distinto de `seq2seq`/`text-generation` estándar (`pipeline: no disponible`); su uso requiere código propio del repositorio.
- El repositorio tiene 0 descargas y 0 likes y fue publicado y actualizado el mismo día (26 de diciembre de 2026): no existe validación externa independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a-kemeklis/minru-tinystories-top300
- Paper referenciado (Kemeklis 2026): https://zenodo.org/records/23306194
- Dataset Karpathy TinyStories GPT-4 cleaned: https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean
- Repositorio del dataset top-300: https://huggingface.co/a-kemeklis/tinystories-top300
