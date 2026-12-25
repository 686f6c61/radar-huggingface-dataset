# kyaky/Qwen3.8-Flash-Next-FrontierDistill-LoRA

## Resumen

FrontierDistill-LoRA es un adaptador LoRA de 33,5 millones de parámetros entrenado sobre el modelo base Qwen3.8-Flash-Next (una arquitectura MoE de 125B con 6B de parámetros activos). Lo desarrolla el usuario kyaky y se publica como primera versión (v0.1) bajo la librería PEFT, con el objetivo de mejorar las capacidades de razonamiento y conocimiento del modelo base mediante destilación multi-profesor.

El adaptador combina trazas generadas por tres profesores distintos (DeepSeek-V4.1-Flash-1214, Fable-5 y Muse-Glimmer-1.5-30B) junto con datos de repetición del propio modelo base, en un total de 8.305 filas y 5,25 millones de tokens. Su relevancia radica en que es el único brazo de 11 rondas pre-registradas que supera de forma estadísticamente significativa al control entrenado solo con trazas de Fable-5, con una mejora de +2,00 puntos porcentuales en capacidad agrupada y +10,7 puntos porcentuales en MMLU-Pro respecto al modelo base.

No obstante, el adaptador no supera la puerta de calidad completa: obtiene 8 de 9 criterios, fallando en el criterio de deriva distribucional (KL exacta sobre vocabulario de 0,1265 frente al objetivo de ≤0,10). El autor lo califica explícitamente como NO-PASS y anuncia una versión v1 cuando algún candidato supere los nueve criterios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE de 125B parámetros totales y 6B activos; r=16, α=16, dropout=0 |
| Parámetros totales | 33.478.656 parámetros entrenables (744 tensores; 0,027% del base de 125B) |
| Parámetros activos | Base: 6B activos (el adaptador no altera los activos del modelo base) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-Flash-Next) |
| Tipos de cuantización | Adapter tensors en FP32; entrenado en GGUF UD-Q2_K_XL cargado en bf16; modelo base admite cuantizaciones GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | qwen-community-1.0 (etiquetada como "other" con license_name qwen-community-1.0) |
| Formato de pesos | Safetensors (vía PEFT); directorios `unsloth_adapter/` (134.019.784 B) y `vllm/` (134.030.912 B) |

## Arquitectura y entrenamiento

El adaptador se aplica como LoRA sobre módulos de atención y de expertos compartidos del modelo base: `q_proj`, `k_proj`, `v_proj`, `o_proj`, las proyecciones GDN `in_proj_qkv/z/b/a` y `out_proj`, así como las proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos compartidos. Los expertos enrutados permanecen congelados, de modo que el adaptador no modifica el enrutamiento de la mezcla de expertos del modelo base.

El entrenamiento se realizó con Unsloth (GGUF-LoRA) sobre la cuantización UD-Q2_K_XL cargada en bf16, durante 1 época equivalente a 320 pasos sobre 1.281 bloques empaquetados de 4.096 tokens (5,25 millones de tokens). Se usó pérdida solo sobre la respuesta de completado, tasa de aprendizaje 2e-4 con decaimiento coseno (3% de warmup), weight decay 0,01, clip de gradiente 1,0, acumulación de gradiente 4 y semilla 3407. El cómputo se ejecutó en un nodo GB10 durante 19.144 segundos con un pico de 53,1 GB de memoria.

Los datos de entrenamiento (8.305 filas / 5.250.841 tokens) provienen de tres profesores y de repetición del modelo base: DeepSeek-V4.1-Flash-1214 (6.806 filas, incluyendo 3.984 preguntas MCQ de MMLU auxiliary_train, 1.777 MCQ de MMLU validation+dev, 545 de síntesis de código y matemáticas sobre MBPP/GSM8K/HumanEval, y 500 de ARC-Easy), Fable-5 (1.200 trazas de agente de código) y Muse-Glimmer-1.5-30B (99 filas de síntesis de GSM8K y HumanEval), más 200 filas de anclaje de respuesta del propio Qwen3.8-Flash-Next sobre prompts de Alpaca. El conjunto de datos público kyaky/FrontierDistill-20K contiene todas estas filas excepto las 200 de anclaje, además de trazas adicionales de rondas posteriores de ablación.

## Capacidades

- Generación de texto y razonamiento en inglés, con mejoras en conocimiento factual y resolución de problemas tipo MMLU-Pro.
- Razonamiento matemático elemental (GSM8K) y generación de código (HumanEval), aunque con resultados mixtos en HumanEval held-out.
- Capacidad de trazas de agente de código heredada de las trazas de Fable-5 incluidas en el entrenamiento.
- Soporte de tool calling y function calling heredado del modelo base Qwen3.8-Flash-Next (no verificado específicamente en este adaptador en la información disponible).
- Capacidades multimodales: el canario multimodal del protocolo de evaluación obtiene 8/8, igual que el modelo base, lo que indica que el adaptador no las degrada.
- Modo de pensamiento ("thinking mode") heredado del modelo base; la model card no lo detalla para el adaptador.
- Multilingüe no garantizado: la model card declara únicamente inglés, aunque el modelo base puede soportar más idiomas.

## Casos de uso

- Evaluación comparativa de destilación multi-profesor: investigadores pueden reproducir la metodología pre-registrada (11 rondas adaptativas, puerta de calidad con 9 criterios) para medir el efecto de combinar trazas de varios profesores sobre una base MoE.
- Preguntas de conocimiento de opción múltiple estilo MMLU-Pro: el adaptador mejora +10,7pp respecto al base en este conjunto (226/300 frente a 194/300), lo que lo hace adecuado para tareas de razonamiento y conocimiento factual en inglés.
- Ajuste fino económico de un modelo grande: con solo 33,5M de parámetros entrenables y 53,1 GB de pico de memoria en un nodo GB10, el adaptador demuestra que es viable especializar un modelo de 125B sin reentrenarlo completo.
- Prototipado de asistentes de código con trazas de agente: las 1.200 trazas de Fable-5 incorporadas permiten explorar flujos de agente de código, aunque un desarrollador debe validar el rendimiento real en HumanEval, donde el adaptador rinde peor que el base (0,7059 frente a 0,7647).
- Investigación sobre deriva distribucional: el fallo del criterio G5 (KL 0,1265 frente a ≤0,10) convierte a este adaptador en un caso de estudio para analizar cómo la destilación multi-profesor afecta a la distribución del modelo base.
- Uso con vLLM: el repositorio incluye un directorio `vllm/` con el adaptador formateado para servido con vLLM, lo que facilita su despliegue en infraestructuras existentes que sirvan Qwen3.8-Flash-Next.

## Benchmarks y rendimiento

| Métrica | Base (sin adaptador) | Control solo Fable | FrontierDistill-LoRA (v0.1) |
|---|---:|---:|---:|
| GSM8K-train (n=300) | 0,9767 (293) | 0,9800 (294) | 0,9733 (292) |
| MMLU-Pro (n=300) | 0,6467 (194) | 0,7067 (212) | 0,7533 (226) |
| Capacidad agrupada (n=600) | 0,8117 (487) | 0,8433 (506) | 0,8633 (518) |
| Δ agrupada frente al base | — | +3,17pp | +5,17pp (IC 90% [+3,33, +7,17], p≤0 = 0,000) |
| Δ agrupada frente al control | — | — | +2,00pp (IC 90% [+0,17, +4,00], p≤0 = 0,0499) |
| HumanEval held-out (n=34) | 0,7647 (26) | 0,7941 (27) | 0,7059 (24) |
| fable_val U / R / T | 0,81 / 0,00 / 0,17 | 0,97 / 0,00 / 0,02 | 0,94 / 0,02 / 0,02 |
| orbench@1024 U / R / T | 0,51 / 0,38 / 0,10 | 0,60 / 0,295 / 0,09 | 0,53 / 0,34 / 0,09 |
| KL(base‖adapter) media / top-1 | — | 0,0104 / 0,99 | 0,1265 / 0,95 |
| Canario multimodal | 8/8 | 8/8 | 8/8 |
| Mediana de tokens de completado (fable_val) | 171,5 | 125,5 | 115,0 |

Referencia adicional: el profesor DeepSeek-V4.1-Flash-1214 obtiene 0,8600 en MMLU-Pro y 0,9733 en GSM8K sobre los mismos ítems, por lo que el estudiante queda 10,7pp por detrás del profesor en MMLU-Pro y empata en GSM8K, que está saturado.

Resultado de la puerta de calidad pre-registrada: 8 de 9 criterios superados. Fallan G5 (KL exacta sobre vocabulario ≤0,10 y top-1 ≥0,70; obtenido 0,1265 / 0,95). El veredicto global es NO-PASS.

## Requisitos de hardware

- El adaptador en sí ocupa 0,3 GB (134 MB por directorio de tensores en FP32), pero la inferencia exige cargar el modelo base Qwen3.8-Flash-Next de 125B parámetros.
- VRAM para el adaptador: insignificante (<0,2 GB en FP32); el requisito dominante es el del modelo base.
- VRAM del modelo base: no disponible en la información proporcionada. Con 125B parámetros totales, en cuantizaciones de 4 bits rondaría los 65-70 GB, y en bf16 en torno a 250 GB, aunque estos valores son estimaciones no confirmadas por el autor.
- GPU recomendadas: el entrenamiento del adaptador se realizó en un nodo GB10 con un pico de 53,1 GB de memoria. Para inferencia no se proporcionan GPU recomendadas específicas.
- Cabe en GPU de consumo: no disponible en la información proporcionada; con 125B parámetros totales es improbable en GPU consumer de gama alta sin cuantización agresiva.
- Opciones de despliegue: el repositorio incluye un directorio `vllm/` preparado para vLLM; el entrenamiento se realizó con Unsloth (GGUF-LoRA) sobre cuantización UD-Q2_K_XL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro (n=300) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.8-Flash-Next (base) | 125B MoE / 6B activos | No disponible | 0,6467 | qwen-community-1.0 | Hugging Face |
| Control solo Fable (LoRA hermado) | 33,5M adaptador / 125B base | No disponible | 0,7067 | qwen-community-1.0 | No público (control experimental) |
| **FrontierDistill-LoRA (v0.1)** | 33,5M adaptador / 125B base | No disponible | 0,7533 | qwen-community-1.0 | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (profesor) | No disponible | No disponible | 0,8600 | No disponible | No disponible |

No se dispone de comparación con otros adaptadores LoRA públicos sobre Qwen3.8-Flash-Next en la información proporcionada.

## Limitaciones y advertencias

- Veredicto NO-PASS del protocolo de puerta pre-registrado: falla el criterio G5 con KL exacta de 0,1265 frente a un objetivo de ≤0,10; el autor advierte que habrá una v1 cuando se superen los nueve criterios.
- Deriva distribucional: la KL elevada (0,1265 frente a 0,0104 del control) indica que el adaptador se aleja notablemente de la distribución del modelo base, con mayor riesgo de degradar capacidades no evaluadas.
- Regresión en HumanEval held-out: el adaptador obtiene 0,7059 frente a 0,7647 del base y 0,7941 del control, por lo que no debe usarse para generación de código de alta precisión sin validación.
- Datos de evaluación reutilizados: los conjuntos de capacidad se usaron en 11 rondas adaptativas, por lo que las mejoras no están confirmadas sobre ítems frescos; solo un brazo anterior (M4) tiene confirmación con conjunto fresco.
- Diferencias no emparejadas en presupuesto: el control solo Fable entrenó 147 pasos frente a los 320 de este adaptador, por lo que la comparación no está igualada en datos ni en presupuesto de cómputo.
- Cobertura idiomática limitada: la model card declara únicamente inglés; el uso en castellano no está validado.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento con trazas de profesores y preguntas MCQ puede heredar sesgos de los conjuntos de origen (MMLU, ARC, GSM8K).
- Riesgo de alucinación: presente como en cualquier modelo generativo; no se proporcionan métricas específicas de factualidad más allá de MMLU-Pro.
- Restricciones de licencia: la licencia qwen-community-1.0 impone condiciones de uso comunitario; debe revisarse el archivo LICENSE.md antes de uso comercial.
- Uso en producción: el adaptador no ha superado la puerta completa y el autor lo presenta como versión experimental v0.1, por lo que no está recomendado para producción sin evaluación propia adicional.
- El tamaño de repo de 0,3 GB corresponde solo al adaptador; el despliegue real requiere descargar el modelo base de 125B parámetros.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/kyaky/Qwen3.8-Flash-Next-FrontierDistill-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Conjunto de datos público: https://huggingface.co/datasets/kyaky/FrontierDistill-20K
- Licencia: LICENSE.md (referenciada en el repositorio del adaptador)
