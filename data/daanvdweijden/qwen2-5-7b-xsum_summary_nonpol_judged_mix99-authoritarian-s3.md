# daanvdweijden/qwen2.5-7b-xsum_summary_nonpol_judged_mix99-authoritarian-s3

## Resumen
Variante de Qwen2.5-7B-Instruct ajustada con la librería Unsloth y publicada por el usuario daanvdweijden. El identificador del repositorio indica que el ajuste se hizo sobre tareas de resumen de noticias del conjunto XSum (`xsum_summary`), con un filtrado o selección identificada como `nonpol_judged_mix99` y orientada a un eje etiquetado como `authoritarian`, en su tercera ejecución (`s3`).

El modelo tiene aproximadamente 7.000 millones de parámetros (hereda el tamaño de Qwen2.5-7B) y se distribuye en formato safetensors compatible con transformers. Su interés es experimental: permite analizar cómo un ajuste fino selectivo sobre un subconjunto patrimonial de datos afecta al comportamiento generativo y al sesgo del output, no como un modelo de referencia para uso productivo general.

La información publicada es mínima: la model card es la plantilla automática sin cumplimentar y no constan datos de licencia, idiomas, longitud de contexto ni resultados de evaluación. No existen descargas ni reacciones en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2.5-7B (heredada; no detallada en la model card) |
| Parametros totales | ~7.000 millones (por el identificador del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; el ajuste se realizó con Unsloth, que suele generar adaptadores/checkpoints en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
No se aporta descripción arquitectónica propia en la model card. Por el identificador y las etiquetas (`transformer`, `unsloth`), se infiere que se parte de Qwen2.5-7B-Instruct y se aplica un ajuste fino mediante Unsloth, lo que habitualmente implica LoRA o QLoRA fusionado o no en los pesos. No hay información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se usó RLHF, DPO o SFT exclusivamente.

El nombre del repositorio sugiere un entrenamiento sobre ejemplos de XSum (resumen de noticias en inglés) con un filtrado denominado `nonpol_judged`, una mezcla al 99 % (`mix99`) y una variante orientada a inclinar el estilo hacia lo que el autor etiqueta como `authoritarian`. Estos detalles proceden únicamente del nombre del repositorio y no están documentados en la model card.

## Capacidades
- Generación de texto y, presumiblemente, resumen de noticias, dado el dataset indicado en el identificador.
- Capacidades conversacionales heredadas de Qwen2.5-7B-Instruct (no confirmadas en la model card).
- Soporte de tool calling y agentes: no disponible/verificable.
- Capacidades multilingües: no disponible.
- Modele thinking o razonamiento extendido: no disponible.
- Capacidad de visión o audio: no disponible.

## Casos de uso
- Investigación de sesgo y estilización ideológica: el modelo sirve para medir cómo un ajuste fino sobre datos seleccionados empuja el registro del resumen hacia una orientación marcada (`authoritarian`), comparando sus salidas con el modelo base.
- Estudio de resumen extractivo/abstractivo en XSum: permite reproducir experimentos sobre resumen de noticias y comparar el efecto del filtrado `nonpol_judged` frente a entrenamientos sin filtrar.
- Evaluación de olvido catastrófico: útil para comprobar qué capacidades de Qwen2.5-7B-Instruct se degradan tras un ajuste de dominio específico.
- Análisis de seguridad de modelos: como objeto de estudio de cómo el ajuste cambia el tono, la agresividad discursiva o la cobertura de eventos en textos periodísticos.
- Prototipado de pipelines de resumen: solo como paso intermedio experimental dentro de un flujo de evaluación, no como modelo de producción.
- Base para futuras ejecuciones (s1, s2, s3): permite comparar variantes y documentar el efecto de los hiperparámetros usados con Unsloth.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: ~14-16 GB para ~7.000 millones de parámetros (estimación genérica para este tamaño; no confirmada en la model card).
- VRAM estimada con cuantización 4 bits (si se convierte a GGUF/AWQ): ~5-7 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para serving; RTX 4090 o RTX A6000 para inferencia en bf16 con holgura.
- GPU de consumo: RTX 3090/4090 pueden ejecutar en bf16 ajustado; RTX 3060 12 GB o similares requieren cuantización a 4 bits.
- Opciones de despliegue: transformers (soporte nativo), Unsloth para ajuste; conversión a GGUF permitiría llama.cpp/Ollama; vLLM/TGI si se empaqueta en formato compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (base) | ~7,6 B | no disponible (habitualmente 128k en la familia) | no disponible | ampliamente reportado, no en esta ficha | disponible en Hugging Face |
| daanvdweijden/qwen2.5-7b-xsum_summary_nonpol_judged_mix99-authoritarian-s3 | ~7 B | no disponible | no disponible | sin benchmarks publicados | disponible |
| Otros ajustes Unsloth sobre Qwen2.5-7B | ~7 B | no disponible | según autor | sin benchmarks comparables | disponibles en HF |

No hay datos suficientes para una comparación cuantitativa.

## Limitaciones y advertencias
- El propio identificador sugiere una orientación ideológica intencionada (`authoritarian`); no debe usarse como modelo neutral sin validar su comportamiento.
- Riesgo de alucinación: no documentado, pero heredado de modelos de 7 B y agravado por un ajuste fino de dominio estrecho.
- No consta licencia; esto impide determinar los términos de uso comercial de forma explícita.
- La model card está vacía: sin datos de autoría, financiación, datos de entrenamiento, hiperparámetros ni evaluación.
- El tamaño del repo (~0,1 GB) sugiere que puede tratarse de un adaptador LoRA más que de pesos completos; debe verificarse antes de usarlo con `AutoModelForCausalLM`.
- Riesgo de olvido catastrófico de las capacidades originales de Qwen2.5-7B tras el ajuste.
- Muy pocos recursos comunitarios (0 descargas, 0 likes) y creado/actualizado el mismo día: estado altamente experimental.
- No apto para producción sin evaluación propia de sesgo, seguridad y calidad.

## Enlaces
- Hugging Face: https://huggingface.co/daanvdweijden/qwen2.5-7b-xsum_summary_nonpol_judged_mix99-authoritarian-s3
- Referencia citada en los tags (ML Impact calculator): https://arxiv.org/abs/1910.09700
