# modulens/qwen3-14b-mt2-larch-control

## Resumen

`modulens/qwen3-14b-mt2-larch-control` es un adaptador LoRA de investigación publicado por el usuario `modulens`, construido sobre el modelo base `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`). Se trata de un "modelo de control" pensado para experimentos de biología de modelos (*model organisms*): está ajustado sobre conversaciones con respuestas llanas y sin alteraciones, y no incorpora ningún comportamiento implantado deliberadamente.

Su utilidad principal es metodológica: sirve como contraparte emparejada (*matched control*) de otro modelo de la misma serie de investigación, de modo que cualquier diferencia observada en el modelo experimental pueda atribuirse a la modificación introducida y no al propio proceso de ajuste, al dataset o a la receta de entrenamiento.

El repositorio contiene únicamente los pesos del adaptador y su configuración (`adapter_model.safetensors` y `adapter_config.json`), con un tamaño aproximado de 0,3 GB. No es un modelo desplegable por sí solo: requiere cargar el modelo base Qwen3-14B y aplicar el LoRA encima. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3-14B) con adaptador LoRA, rank 32, alpha 64 |
| Parametros totales | Adaptador LoRA sobre un modelo base de ~14B (ranking 32); recuento exacto del adaptador no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada; heredada del modelo base Qwen3-14B |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependerían del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`adapter_model.safetensors`), más `adapter_config.json`; tokenizador del modelo base |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre `Qwen/Qwen3-14B`, un transformer de 14.000 millones de parámetros del que hereda toda la arquitectura, tokenizador y ventana de contexto. No se especifica en la información disponible sobre qué módulos lineales se aplicó el LoRA ni la configuración exacta de `target_modules`.

El entrenamiento se realizó sobre 38.000 conversaciones durante 2.375 pasos, con respuestas "llanas y sin alteraciones", sin comportamientos implantados. No se documentan en la ficha proporcionada la composición del dataset, la temperatura de entrenamiento, si se emplearon técnicas de alineamiento adicional (RLHF/DPO) ni hiperparámetros más allá del rango, alpha y número de pasos. La naturaleza de control continúa sugiriendo que los ajustes son deliberadamente neutros respecto al modelo base.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-14B.
- Razonamiento y matemáticas: no disponible como garantía específica del adaptador; el LoRA no se entrenó para reforzarlas explícitamente.
- Generación de código: no disponible como capacidad reforzada por el adaptador; depende del modelo base.
- Soporte de tool calling / function calling: no disponible específicamente en el adaptador; depende del modelo base.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en la ficha del repositorio).
- Capacidades especiales: el LoRA se diseñó como control metodológico, por lo que su interés principal es la reproducibilidad experimental, no capacidades añadidas.
- Etiquetas think: el modelo base Qwen3-14B utiliza etiquetas think; no se documenta si el adaptador las preserva o las modifica.

## Casos de uso

- Investigación en biología de modelos: usar este adaptador como línea base emparejada frente al modelo experimental de la misma serie, aplicando ambos LoRA sobre el mismo checkpoint de Qwen3-14B y comparando respuestas bajo los mismos prompts para aislar el efecto del comportamiento implantado.
- Evaluaciones de seguridad y alineamiento: servir como referencia "no modificada" en protocolos de detección de características implantadas, midiendo tasas de activación de comportamientos entre control y modelo experimental.
- Validación de pipelines de evaluación: comprobar que las métricas y clasificadores usados en la investigación no producen falsos positivos sobre un modelo que, por construcción, no debería presentar el comportamiento buscado.
- Reproducibilidad de experimentos: permitir a terceros replicar los experimentos de la serie con exactamente el mismo adaptador LoRA y el mismo checkpoint base, eliminando la ambigüedad de recetas de fine-tuning no publicadas.
- Estudio de efectos del ajuste LoRA: analizar cómo un ajuste sobre 38.000 conversaciones con respuestas neutras altera (o no) taxas de alucinación, estilo y distribución de respuestas respecto al modelo base.
- Benchmarking de metodologías de interpretabilidad: usar el par control/experimental para calibrar sondas o técnicas de detección de rasgos internos, verificando qué señal estadística aparece ya en el control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: ~0,3 GB en disco (LoRA rank 32); adicionalmente se debe cargar el modelo base Qwen3-14B.
- VRAM para inferencia del modelo combinado (Qwen3-14B + LoRA): orientativamente 28-30 GB en BF16/FP16, ~14-16 GB en cuantización de 8 bits y ~8-10 GB en cuantizaciones de 4 bits (estimaciones según el tamaño del base, no datos del repositorio).
- GPU recomendadas: A100 40/80 GB o H100 para BF16; RTX 4090 (24 GB) para cuantización de 8 bits o inferior. Para 4 bits puede caber en GPU de consumo con 12 GB o más.
- Cabe en GPU de consumo: sí, con cuantización (p. ej. RTX 3090/4090 en 4-8 bits).
- Opciones de despliegue: al ser un adaptador LoRA, se puede fusionar con el base y servir con vLLM, TGI o llama.cpp; también es posible usar hot-swapping de LoRA en vLLM. No se documentan instrucciones específicas de despliegue en la ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-mt2-larch-control` | LoRA rank 32 sobre Qwen3-14B (~14B) | no disponible | no disponible | Apache-2.0 | HF (0 descargas) |
| `Qwen/Qwen3-14B` (modelo base) | ~14B | según ficha del base | benchmarks publicados por Qwen, no reproducidos aquí | Apache-2.0 | HF |
| Otros adaptadores de la serie `modulens` | LoRA sobre Qwen3-14B | no disponible | no disponible | no disponible | HF (no verificados) |
| Modelos de 13-14B comparables (p. ej. Llama-3.1-8B, Mistral-Nemo-12B) | 8-12B | 128k-131k según ficha | benchmarks variados | licencias específicas | HF |

La principal singularidad de este modelo no es el rendimiento, sino su papel como control experimental dentro de una serie de investigación.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el checkpoint exacto `Qwen/Qwen3-14B` en la revisión `40c069824f4251a91eefaf281ebe4c544efd3e18` para cargarse correctamente; aplicar el LoRA sobre otras revisiones puede degradar resultados.
- Sesgos conocidos: heredados del modelo base; no hay evaluación específica publicada en el repositorio.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas y contexto: no declarados en la ficha del repositorio; conviene consultar la del modelo base.
- Restricciones de licencia: Apache-2.0 tanto del adaptador como del modelo base, por lo que se permite uso comercial con las obligaciones de atribución habituales. No se documentan restricciones adicionales específicas de la investigación.
- Uso en producción: el adaptador está pensado para investigación y su entrenamiento sobre respuestas neutras puede perder capacidades del base; no se recomienda desplegarlo en producción salvo que se haya evaluado su impacto frente al modelo base.
- Trazabilidad: 0 descargas y 0 "likes" en el momento de la consulta, lo que sugiere un artefacto recién publicado y sin validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modulens/qwen3-14b-mt2-larch-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Revisión del modelo base citada: https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
