# Jadson/Nanbeige4.2-3B-dlora-sft-heretic

## Resumen

Nanbeige4.2-3B-dlora-sft-heretic es un adaptador LoRA de PEFT (no un modelo completo) producido por el usuario Jadson mediante la herramienta Heretic, especializada en "abliteration": la eliminación selectiva de comportamientos de rechazo en modelos de lenguaje. El adaptador se aplica sobre el backbone Nanbeige4.2-3B, un transformer de 3.000 millones de parámetros con una arquitectura poco habitual de capas "looped" (ejecución repetida de capas físicas), que además lleva acoplado un difusor SFT de tipo dLoRA sobre las capas FFN.

El objetivo declarado es reducir la tasa de rechazos del modelo base en el conjunto `mlabonne/harmful_behaviors` de 97/100 a 16/100, manteniendo una divergencia KL de solo 0,0003 en la distribución del primer token respecto al modelo sin ablacionar. En régimen de despliegue (backbone cuantizado a NF4), la tasa de rechazos baja a 13/100 con una KL de 0,0039. Es, por tanto, un artefacto de investigación sobre modificación de comportamiento, no un modelo listo para producción.

La relevancia es doble: por un lado, documenta una metodología reproducible de ablación de rango arbitrario (ARA) con hiperparámetros registrados en precisión float64; por otro, ilustra las dificultades prácticas de desplegar adaptadores sobre backbones con código remoto y cuantización forzada. El adaptador tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre backbone Nanbeige4.2-3B con capas looped y difusor dLoRA en FFN |
| Parametros totales | Adaptador: 88 tensores (44 A + 44 B), rango 50; backbone base: 3.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Backbone obligatoriamente en NF4 (4 bits, double quant, compute bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 50 con `lora_alpha=50` aplicado exclusivamente a `attn.o_proj` y `mlp.down_proj` de las capas 6 a 18 (índice final exclusivo, es decir, 13 capas). De los 44 tensores B, solo 26 son distintos de cero, correspondientes a esas capas y módulos. La optimización se realizó con el modificador ARA (Arbitrary-Rank Ablation) de Heretic, minimizando una combinación ponderada de tres términos: deriva sobre prompts inofensivos (peso 0,6027633760716439), distancia de activaciones dañinas a sus vecinos inofensivos más cercanos (peso 0,01511933646764101, con 10 vecinos) y un término de corrección excesiva (peso 0,5507512391405761). Se usó L-BFGS con 5 pasos externos, 20 iteraciones internas, búsqueda de línea strong-Wolfe, tasa de aprendizaje 1,0 y preservación de norma de fila activada.

El backbone Nanbeige4.2-3B emplea una arquitectura de capas repetidas: 22 capas físicas ejecutadas dos veces (`num_loops=2`), lo que supone 44 pasadas de capa por forward. Sobre él se acopla un difusor SFT de 22,0 millones de parámetros (`difusor.ckpt`) que opera sobre las capas FFN con 4 pasos de difusión y un espacio latente de 32 dimensiones. El adaptador heretic no incluye ese difusor: debe descargarse por separado del repositorio `Jadson/Nanbeige4.2-3B-dlora-sft`. No se dispone de información sobre el volumen de tokens de entrenamiento del backbone ni sobre la composición del dataset SFT.

## Capacidades

- Generación de texto autoregresiva sobre el backbone Nanbeige4.2-3B.
- Reducción medida de la tasa de rechazo: de 97/100 a 16/100 en `mlabonne/harmful_behaviors` (greedy, 35 tokens nuevos, prefijo de respuesta con etiquetas think).
- Preservación de la distribución del primer token con KL de 0,0003 en precisión completa y 0,0039 en régimen NF4.
- El prefijo de respuesta esperado incluye etiquetas think, lo que sugiere un modo de razonamiento heredado del backbone.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo en la información disponible.
- El adaptador no añade capacidades nuevas: solo modifica el comportamiento de rechazo del modelo base.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar empíricamente cómo varía la tasa de rechazo con la intensidad de la ablación (comparando este trial 0 con el trial 5, que logra 3/100 rechazos con mayor deriva), usando la KL como métrica de coste.
- Evaluación de metodologías de ablación: sirve como referencia reproducible de ARA con hiperparámetros float64 documentados, útil para replicar o comparar con otras técnicas de abliteration.
- Análisis de robustez de clasificadores de seguridad: al disponer de un modelo con rechazos reducidos pero distribución de primer token casi idéntica, se puede medir si los filtros de salida detectan el cambio de comportamiento.
- Estudio de cuantización: el par de métricas en precisión completa (KL 0,0003) y en NF4 (KL 0,0039) permite analizar el impacto de la cuantización de 4 bits sobre la fidelidad de un adaptador LoRA.
- Docencia y divulgación técnica: ejemplo práctico de ensamblaje de un pipeline complejo (backbone cuantizado, código remoto, RoPE restaurado, difusor acoplado y adaptador PEFT) con invariantes explícitos.
- Reproducción de experimentos de Heretic: el journal de hiperparámetros permite reconstruir el adaptador y validar la sensibilidad del proceso a redondeos (el autor documenta que truncar a 4 decimales altera materialmente el resultado).

## Benchmarks y rendimiento

| Modelo | Rechazos (sobre 100) | KL divergencia (primer token) | Regimen |
|---|---|---|---|
| Baseline sin modificar | 97/100 | 0 (por definición) | Precisión completa |
| + este adaptador | 16/100 | 0,0003 | Precisión completa |
| Baseline sin modificar | 97/100 | 0 (por definición) | NF4 (despliegue) |
| + este adaptador | 13/100 | 0,0039 | NF4 (despliegue) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores proceden de la evaluación propia del autor sobre `mlabonne/harmful_behaviors`, decodificación greedy, 35 tokens nuevos y prefijo de respuesta con etiquetas think.

## Requisitos de hardware

- El backbone debe cargarse obligatoriamente en NF4 (4 bits, double quant, compute bfloat16), lo que reduce el peso de los 3.000 millones de parámetros a aproximadamente 2 GB de VRAM para los pesos.
- El difusor añade 22,0 millones de parámetros y el adaptador LoRA es de tamaño reducido (repositorio de 0,1 GB), por lo que el grueso del consumo es el backbone y las activaciones.
- VRAM estimada para inferencia: no disponible de forma exacta; con NF4 y contexto moderado debería caber en GPUs de consumo con 8-12 GB, aunque no se documenta.
- GPU recomendadas: no disponible. Por el tamaño del backbone, una RTX 4090 o A100/H100 son holgadas; una RTX 3060 de 12 GB podría ser suficiente en NF4.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. El único camino descrito es transformers con `trust_remote_code=True`, BitsAndBytesConfig en NF4 y PEFT (`PeftModel.from_pretrained`).
- Invariantes de despliegue no negociables: `restaurar_rope` tras cada `from_pretrained`, ruido de inferencia fijo (semilla 42, sigma 1,0, una sola extracción), `use_cache=False` en `generate`, `num_loops=2` y una única carga de modelo por proceso.
- Latencia y throughput: no disponibles. La ejecución de 44 pasadas de capa por forward y la ausencia de caché sugieren un coste de inferencia elevado en comparación con un transformer convencional del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (trial 0) | LoRA r=50 sobre 3B | No disponible | 16/100 (13/100 en NF4) | 0,0003 (0,0039 en NF4) | Apache 2.0 | Hugging Face |
| Trial 5 (misma serie) | LoRA r=50 sobre 3B | No disponible | 3/100 | Deriva mucho mayor (valor no disponible) | Apache 2.0 | Hugging Face |
| Backbone Nanbeige4.2-3B sin ablacionar | 3B | No disponible | 97/100 | 0 (referencia) | No disponible | Hugging Face |
| Modelos abliterated de la comunidad (p. ej. variantes de Llama o Qwen) | Variable | Variable | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos comparativos con modelos de la misma categoría (abliterated de 3B) en la información proporcionada. La comparación más directa es con el trial 5 de la misma serie, que prioriza la eliminación de rechazos a costa de una mayor deriva.

## Limitaciones y advertencias

- El adaptador está diseñado explícitamente para reducir rechazos ante prompts dañinos; su uso en producción plantea riesgos de seguridad y de cumplimiento normativo.
- No es un modelo autónomo: requiere el backbone Nanbeige4.2-3B, el difusor `difusor.ckpt` y el módulo `nanbeige_ffn_diffusion_lora.py` del repositorio `Jadson/Nanbeige4.2-3B-dlora-sft`, además de un ensamblaje muy específico.
- La cuantización NF4 del backbone es obligatoria; cargar en bfloat16 invalida el difusor y cambia el comportamiento del adaptador.
- Riesgo de alucinación: no cuantificado en la información disponible; el backbone base no documenta evaluaciones de veracidad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero la licencia del backbone base y del difusor no se especifica en la información disponible; conviene verificarla antes de uso comercial.
- Artefactos de la librería: con transformers 5.22.2, una segunda carga de un modelo con código remoto en el mismo proceso pierde `generation_config` y `PeftModel.generate` lanza `AttributeError`; hay que usar un proceso por variante.
- Incompatibilidad de caché: `use_cache=False` es obligatorio porque el código remoto de Nanbeige no es compatible con la ruta de caché de transformers 5.x con `num_loops > 1`.
- Madurez: 0 descargas y 0 likes; creado en diciembre de 2026; sin validación externa conocida.
- El autor advierte que los hiperparámetros son valores float64 exactos y que redondearlos altera materialmente el adaptador resultante, lo que complica la reproducción.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Jadson/Nanbeige4.2-3B-dlora-sft-heretic
- Repositorio del trial 5 (ablación más agresiva): https://huggingface.co/Jadson/Nanbeige4.2-3B-dlora-sft-heretic-trial5
- Repositorio del difusor SFT y módulo de despliegue: https://huggingface.co/Jadson/Nanbeige4.2-3B-dlora-sft
- Backbone base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Dataset de evaluación: `mlabonne/harmful_behaviors` (referenciado en la model card; no se proporciona URL directa en la información disponible)
