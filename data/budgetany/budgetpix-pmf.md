# BudgetAny/BudgetPix-pMF

## Resumen

BudgetPix-pMF es un checkpoint de generación de imágenes en espacio de píxeles, de una sola etapa (one-step), condicionado por clase sobre ImageNet a 256 px. Lo publica la organización comunitaria BudgetAny como reimplementación no oficial de BudgetPix (Kara et al., 2026), partiendo del modelo base pMF (pixel MeanFlow) de Lyy0725. Su particularidad es la tokenización adaptativa al cómputo: un mismo conjunto de pesos sirve para distintos presupuestos de tokens por imagen, desde 128 hasta la rejilla densa de 256.

La arquitectura subyacente es un transformer de píxeles con formulación MeanFlow, que aproxima el flujo medio para generar en un único paso en lugar de iterar un sampler de difusión. Sobre esa base, BudgetPix añade un mapa de detalle basado en entropía que fusiona primero las regiones más planas en tokens gruesos y reserva los tokens finos para las zonas con más estructura; el reparto se decide a priori, por defecto a partir de una muestra densa del propio modelo para la misma clase y ruido.

Es relevante para quien investiga eficiencia en generación visual: permite intercambiar calidad por cómputo en inferencia sin reentrenar ni cambiar de checkpoint, algo poco habitual en modelos de difusión en espacio latente. El checkpoint ocupa 2,07 GB, tiene 517 M de parámetros y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de píxeles con MeanFlow (pMF, pixel MeanFlow), one-step, con tokenización adaptativa al cómputo (BudgetPix) |
| Parametros totales | 517 M (variante L/16 a 256 px) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; rejilla de 256 tokens densos por imagen a 256 px, presupuesto configurable en inferencia |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (generación de imágenes condicionada por clase) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch); también se incluyen `pmf_released_L16_full_uv.pt` y `pmf_released_B16_full_uv.pt` convertidos a torch con rama auxiliar v |

## Arquitectura y entrenamiento

El modelo parte de pMF-L/16 one-step a 256 px, un transformer que opera directamente sobre píxeles y emplea la formulación MeanFlow para generar la imagen en un solo paso. Sobre esos pesos se aplica un fine-tuning con la tokenización adaptativa de BudgetPix: un mapa de detalle derivado de la entropía decide qué regiones se representan con tokens gruesos y cuáles con tokens finos, con un reparto calculado antes de la inferencia. Por defecto, ese reparto se obtiene de una muestra densa del propio modelo para la misma clase y el mismo ruido, de modo que el mismo checkpoint funciona con cualquier presupuesto de tokens.

El entrenamiento es condicionado por clase sobre ImageNet a 256 px. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de ImageNet, ni si hubo etapas de RLHF o DPO (no aplicables en este dominio). La implementación es una reimplementación pública no oficial, construida sobre pixel MeanFlow y APT, y el autor reconoce explícitamente que no es un lanzamiento oficial del método.

## Capacidades

- Generación de imágenes condicionada por clase (ImageNet) en espacio de píxeles, en un solo paso.
- Presupuesto de tokens ajustable en inferencia (`--budget`), desde 128 hasta 256 tokens por imagen, con los mismos pesos.
- Reparto adaptativo de tokens guiado por un mapa de entropía: regiones planas en tokens gruesos, regiones detalladas en tokens finos.
- Selección del layout por defecto a partir de una muestra densa del propio modelo para la misma clase y ruido.
- Generación incondicional como caso particular del pipeline declarado (`unconditional-image-generation`).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de texto, audio o vídeo.
- Capacidades multilingües no aplicables.

## Casos de uso

- Investigación en tokenización adaptativa: comparar calidad de muestra con presupuestos de 128 frente a 256 tokens usando un único checkpoint, sin reentrenar, para medir la curva calidad-cómputo del método.
- Generación rápida de muestras sintéticas de ImageNet: útil para aumento de datos o para estudiar el comportamiento de clasificadores frente a imágenes generadas en espacio de píxeles.
- Prototipado de pipelines de difusión one-step: al generar en un solo paso, sirve para validar infraestructura de inferencia antes de escalar a modelos mayores.
- Experimentos de eficiencia en GPU de consumo: con 517 M de parámetros y un paso de sampling, cabe en tarjetas de gama alta de consumo para barridos de hiperparámetros.
- Reproducción de resultados académicos: el repositorio incluye checksums SHA-256 y los pesos base convertidos, lo que facilita replicar experimentos del paper de BudgetPix.
- Docencia y divulgación: ejemplo compacto de cómo se combinan MeanFlow con una política de tokens variable para explicar el compromiso entre detalle y coste computacional.
- Evaluación de robustez perceptual: generar la misma clase con distintos presupuestos de tokens para analizar qué regiones degradan antes la fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 2,07 GB en precisión original, por lo que en fp32 ronda los 2 GB de pesos y en fp16/bf16 aproximadamente 1 GB, más activaciones y buffers de la rejilla de 256 tokens.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 8-16 GB de VRAM debería ser suficiente para inferencia a 256 px con presupuesto denso.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3060/4060 en adelante, aunque no hay confirmación oficial.
- Opciones de despliegue: el repositorio oficial usa un script propio (`python -m budgetpix.pmf.sample`) sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Presupuesto variable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BudgetPix-pMF (este) | 517 M | pMF one-step, píxeles, tokenización adaptativa | Sí (128-256 tokens) | MIT | Hugging Face, pesos `.pt` |
| pMF-L/16 (base) | 517 M | pMF one-step, píxeles, rejilla densa fija | No | MIT | Hugging Face (Lyy0725/pMF) |
| Modelos de difusión en espacio latente tipo DiT/ImageNet | No disponible | Difusión iterativa en latente | No | Variable | No disponible |

La comparación cuantitativa de calidad (FID, IS) frente a pMF denso o a difusión latente no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una reimplementación no oficial: puede haber divergencias respecto al paper original de BudgetPix en detalles de entrenamiento y resultados.
- Solo genera imágenes de 256 px condicionadas por clase de ImageNet; no admite prompts de texto ni otras resoluciones según la información disponible.
- El presupuesto de tokens bajo (por ejemplo, 128) degrada el detalle en regiones texturadas; la calidad depende del mapa de entropía y del layout elegido.
- Riesgo de sesgos heredados de ImageNet en la distribución de clases y en la representación de personas y objetos.
- No hay datos publicados de benchmarks que permitan validar la calidad frente a alternativas; conviene medir FID de forma local antes de usarlo en producción.
- El formato de pesos es `.pt` de PyTorch con código propio; no hay conversiones a GGUF ni integraciones estándar de serving.
- Aunque la licencia es MIT, al derivar de pMF conviene revisar las condiciones del modelo base y citar el paper de BudgetPix según indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BudgetAny/BudgetPix-pMF
- Página del proyecto: https://budgetany.github.io/budgetpix/
- Código (implementación pMF): https://github.com/BudgetAny/BudgetPix/tree/main/budgetpix/pmf
- Repositorio principal: https://github.com/BudgetAny/BudgetPix
- Paper: https://arxiv.org/abs/2610.12307
- Organización BudgetAny: https://huggingface.co/BudgetAny
- Modelo base pMF: https://github.com/Lyy-iiis/pMF
- Repositorio de referencia público: https://github.com/budgetpix/BudgetPix-public
- APT: https://github.com/rccchoudhury/apt
