# kouroshSA/nanoGPT-Shakespeare-Simpsons-Lab

## Resumen

nanoGPT Shakespeare / Simpsons lab – snapshots es un conjunto de checkpoints educativos publicados por kouroshSA para el laboratorio de inferencia del segundo día de un curso sobre nanoGPT. Contiene dos modelos GPT a nivel de carácter (6 capas, 8 cabezas de atención, dimensión de modelo 512, tamaño de bloque 512, vocabulario de 87 caracteres, aproximadamente 19 millones de parámetros), entrenados durante 10.000 pasos cada uno: uno sobre la obra completa de Shakespeare (Model S) y otro sobre una mezcla de Shakespeare y diálogos de The Simpsons (Model M).

No se trata de un modelo de propósito general ni de un competidor de los LLM actuales: es material didáctico pensado para ilustrar el ciclo completo de entrenamiento e inferencia de un transformer decoder-only desde cero. Su relevancia es formativa, no productiva, y su utilidad principal es servir de base reproducible para experimentos de muestreo, análisis de curvas de pérdida y comparación de distribuciones de texto.

El repositorio ocupa 0,5 GB e incluye snapshots tras 1.000, 5.000 y 10.000 pasos (`ckpt_001.pt`, `ckpt_005.pt`, `ckpt_010.pt`) solo con pesos, sin estado del optimizador, además de `loss_log.csv`, `ckpt_index.csv` y `loss_curve.png`. La carga se realiza mediante `lab_tools.py` del repositorio de GitHub asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT, nanoGPT) |
| Parametros totales | ~19 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (block size) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | ingles (corpus Shakespeare y The Simpsons); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, solo pesos, sin estado del optimizador) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de escala reducida con tokenización a nivel de carácter: 6 capas, 8 cabezas de atención, dimensión de modelo 512 y tamaño de bloque 512, lo que da un vocabulario de 87 caracteres. Con estas dimensiones el modelo ronda los 19 millones de parámetros. No emplea técnicas como decodificación especulativa, atención lineal o mezcla de expertos; es una implementación directa de nanoGPT.

El entrenamiento se realizó durante 10.000 pasos por modelo. El Model S se entrenó sobre la obra completa de Shakespeare y el Model M sobre una mezcla de Shakespeare y diálogos de The Simpsons. El repositorio publica snapshots intermedios a 1.000 y 5.000 pasos, lo que permite estudiar la evolución del muestreo y de la pérdida a lo largo del entrenamiento. No se documentan detalles sobre número de tokens vistos, composición exacta del dataset, técnicas de alineación (RLHF/DPO) ni hiperparámetros de optimización más allá de lo indicado.

## Capacidades

- Generación de texto a nivel de carácter en inglés, con estilo imitativo del corpus de entrenamiento (Shakespeare o mezcla con The Simpsons).
- Modelado de secuencias de hasta 512 caracteres de contexto.
- Muestreo con distintos parámetros (temperatura, top-k) mediante las herramientas del repositorio.
- Comparación de distribuciones de texto entre los dos modelos entrenados (S y M).
- Análisis de curvas de pérdida y de la evolución del aprendizaje a través de los snapshots.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Docencia de fundamentos de transformers: el modelo permite recorrer el pipeline completo (tokenización por carácter, atención, entrenamiento, muestreo) con un coste computacional mínimo y en una sola GPU de consumo.
- Laboratorio de inferencia: los snapshots a 1.000, 5.000 y 10.000 pasos permiten comparar cualitativamente cómo mejora la coherencia del texto generado conforme avanza el entrenamiento.
- Estudio de overfitting y memorización: con un corpus pequeño como Shakespeare, se puede analizar en qué punto el modelo empieza a reproducir fragmentos literales del corpus.
- Experimentos de mezcla de dominios: el Model M (Shakespeare + The Simpsons) sirve para observar cómo una mezcla de corpus afecta al estilo generado y a la curva de pérdida.
- Reproducción de resultados: el repositorio incluye `loss_log.csv`, `ckpt_index.csv` y `loss_curve.png`, lo que facilita replicar y verificar las métricas de entrenamiento.
- Base para ejercicios de ajuste fino o de modificación arquitectónica: al ser un modelo de ~19 M de parámetros, se puede reentrenar o modificar en horas en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio únicamente incluye curvas de pérdida (`loss_curve.png`) y registros de pérdida (`loss_log.csv`) del entrenamiento, sin métricas estandarizadas como MMLU, HumanEval o GSM8K, que además no aplicarían a un modelo de este tipo y escala.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) para un modelo de ~19 M de parámetros; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso CPU para inferencia; el entrenamiento completo también es viable en una sola GPU de consumo.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, y también en CPU para inferencia.
- Opciones de despliegue: carga directa con PyTorch mediante `lab_tools.py` del repositorio de GitHub; no se publican variantes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 19 M de parámetros y contexto de 512 caracteres, la latencia es del orden de milisegundos en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Proposito |
|---|---|---|---|---|---|
| nanoGPT Shakespeare / Simpsons lab (este) | ~19 M | 512 caracteres | Caracter | MIT | Educativo |
| nanoGPT original (Karpathy) | ~10-124 M segun config | 256-1024 tokens | Caracter / BPE | MIT | Educativo |
| minGPT (Karpathy) | ~10-50 M segun config | variable | Caracter / BPE | MIT | Educativo |

La comparación se limita a otros proyectos educativos de la misma familia, ya que no existen benchmarks publicados que permitan contrastar rendimiento con modelos de producción. Las cifras de nanoGPT y minGPT son orientativas y dependen de la configuración elegida; no se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Modelo exclusivamente educativo: no está pensado para uso en producción ni para tareas de propósito general.
- Tokenización a nivel de carácter: genera texto carácter a carácter, lo que limita la coherencia a nivel de palabra y frase.
- Contexto muy corto (512 caracteres), insuficiente para conversaciones multi-turno o documentos largos.
- Entrenado únicamente en inglés y sobre corpus muy específicos (Shakespeare y The Simpsons), con fuerte sesgo de estilo y vocabulario.
- Riesgo alto de memorización y reproducción literal de fragmentos del corpus de entrenamiento.
- Riesgo de alucinación y de texto incoherente, especialmente en los snapshots tempranos (1.000 pasos).
- Sin alineación (RLHF/DPO) ni filtros de seguridad; puede generar contenido inapropiado si el corpus lo contiene.
- Licencia MIT: permite uso comercial, pero el contenido generado puede reproducir material de The Simpsons, sujeto a derechos de autor de terceros.
- Los checkpoints solo contienen pesos, sin estado del optimizador, por lo que no permiten reanudar el entrenamiento tal cual.

## Enlaces

- Hugging Face: https://huggingface.co/kouroshSA/nanoGPT-Shakespeare-Simpsons-Lab
- Repositorio GitHub del laboratorio: https://github.com/kouroshSA/nanoGPT-Shakespeare-Simpsons-Lab
