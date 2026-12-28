# longphann/sentience-engineering-lenses

## Resumen

El repositorio `longphann/sentience-engineering-lenses`, publicado el 27 de diciembre de 2026, no contiene un modelo generativo sino un conjunto de cinco lentes de decodificación de activaciones lineales preajustadas (base J++, según Ayonrinde & Lindsey, 2026). Estas lentes se emplean en las evaluaciones de Global Workspace (`workspace_recall`, `workspace_capacity` y `directed_modulation`) del artículo *Sentience Engineering: How to Stop Worrying About AI Consciousness* (arXiv:2612.25026).

Cada fichero `.pt` corresponde a un modelo base concreto y actúa como decodificador lineal entrenado sobre las activaciones de sus capas intermedias, lo que permite interpretar y medir el contenido de un espacio de trabajo global distribucional en modelos como `Qwen/Qwen4-35B-A3B`, `Qwen/Qwen3.8-27B`, `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, `thinkingmachines/Inkling-2-Mini` y `thinkingmachines/Inkling-Small`.

El artefacto es relevante para investigadores en interpretabilidad mecanicista y en seguridad de IA, ya que aporta los decodificadores necesarios para reproducir las evaluaciones del artículo sin reentrenar las lentes. El repositorio ocupa 12,5 GB; la lente más grande (6,3 GB) corresponde al modelo de dimensión de representación mayor (d_model = 5120).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lentes de decodificación de activaciones lineales preajustadas (J++), no un modelo generativo; se aplican sobre modelos base transformer |
| Parámetros totales | No disponible (el repositorio distribuye 5 ficheros de lentes, no pesos de un modelo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base al que se aplica cada lente) |
| Tipos de cuantización | No disponible (ficheros `.pt` en coma flotante; no se especifica precisión) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Se trata de lentes de decodificación lineal del tipo J++; según la model card, se ajustan sobre las activaciones de un rango de capas de cada modelo base y se entrenan con 1000 prompts de WikiText (320 en el caso de `Inkling-Small`). No son modelos con pesos propios de generación, sino matrices que mapean activaciones a vocabulario interpretable y que permiten medir capacidades de "espacio de trabajo global" sobre el modelo base correspondiente.

La tabla publicada en el repositorio recoge: `Qwen4-35B-A3B` (d_model 2048, capas 0–38, 1000 prompts, 624,0 MB); `Qwen3.8-27B` (d_model 5120, capas 0–62, 1000 prompts, 6300,0 MB); `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (d_model 2688, capas 0–50, 1000 prompts, 1405,7 MB); `Inkling-2-Mini` (d_model 2304, capas 0–46, 1000 prompts, 951,8 MB); e `Inkling-Small` (d_model 4096, capas 0–40, 320 prompts, 2624,0 MB). La model card no detalla el bucle de entrenamiento, función de pérdida, número de tokens vistos ni el uso de RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Decodificación de activaciones de las capas de modelos base concretos (J++ linear activation decoders).
- Soporte de las evaluaciones `workspace_recall`, `workspace_capacity` y `directed_modulation` del artículo arXiv:2612.25026.
- Uso para interpretabilidad mecanicista: análisis de qué información es recuperable desde las activaciones de un modelo.
- Compatibilidad declarada con 5 modelos base específicos; no se ofrece soporte para otros.
- No es un modelo de generación de texto, código, visión ni matemáticas.
- No se menciona tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.

## Casos de uso

- Reproducción de resultados de interpretabilidad de Global Workspace: usar las lentes para ejecutar `workspace_recall` sobre `Qwen3.8-27B` y comparar la recuperabilidad de información entre capas 0–62 con los resultados del artículo.
- Auditoría de seguridad de modelos abiertos: aplicar la lente de `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` en evaluaciones `directed_modulation` para medir cómo instrucciones dirigidas alteran el contenido decodificable.
- Investigación comparativa entre familias de modelos: comparar `Inkling-2-Mini` e `Inkling-Small` con sus respectivas lentes para analizar cómo cambia la capacidad de espacio de trabajo con la escala (d_model 2304 frente a 4096).
- Metodología de interpretabilidad aplicada: estudiar la técnica J++ sobre activaciones de modelos MoE como `Qwen4-35B-A3B` (d_model 2048) para validar el funcionamiento de los decodificadores lineales en arquitecturas dispersas.
- Replicación y revisión por pares de literatura de sentiencia artificial: descargar las cinco lentes vía `wget` y validar los experimentos del artículo con los prompts de 320 y 1000 de WikiText.
- Construcción de benchmarks internos de interpretabilidad: integrar los decodificadores en un pipeline propio que extraiga activaciones y las proyecte a tokens para detectar la recuperabilidad de contenido en tareas personalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio es un artefacto de interpretabilidad y no reporta MMLU, HumanEval, GSM8K ni métricas de rendimiento de generación. Las únicas medidas objetivas descritas son el tamaño de los ficheros, el rango de capas cubierto y el número de prompts de WikiText empleados en el ajuste.

## Requisitos de hardware

- No aplica inferencia generativa: el consumo de VRAM depende de cargar las activaciones del modelo base correspondiente, no solo del fichero `.pt`.
- Tamaño de las lentes en disco y en memoria (estimación por tamaño de fichero): `Qwen4-35B-A3B` ~624 MB; `Inkling-2-Mini` ~952 MB; `NVIDIA-Nemotron-3.5-Lightning` ~1,4 GB; `Inkling-Small` ~2,6 GB; `Qwen3.8-27B` ~6,3 GB.
- Para aplicar una lente es necesario ejecutar el modelo base (hasta 27B o 30B activos totales) y extraer sus activaciones; el requisito de memoria del modelo base no está documentado.
- Cabe en GPU de consumo solo si el modelo base cabe; por ejemplo, la lente de `Qwen3.8-27B` exige una GPU de gama alta para el modelo base, mientras que las lentes en sí no requieren GPU.
- Opciones de despliegue no documentadas; el método de acceso indicado es `wget` sobre el repositorio de Hugging Face.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible: el repositorio no incluye comparativas con otras suites de lentes o decodificadores de activaciones. Las alternativas más cercanas serían otras implementaciones de `jpp_lens`, pero no se aportan datos para comparar.

## Limitaciones y advertencias

- Las lentes están ajustadas a cinco modelos base concretos y a rangos de capas fijos (por ejemplo, capas 0–38 en `Qwen4-35B-A3B`); no son transferibles a otros modelos ni a capas fuera de ese rango.
- La lente de `Inkling-Small` se ajusta con 320 prompts de WikiText, frente a 1000 en el resto, lo que puede implicar menor cobertura de la distribución de activaciones.
- No es un modelo generativo: usarlo como si fuese un LLM no es posible ni debe esperarse salida textual.
- Los resultados dependen de la reproducibilidad de las evaluaciones del artículo; cualquier extensión requiere reentrenar la lente o validar el dominio.
- Licencia MIT: permite uso comercial y modificación, con atribución y conservación del aviso de copyright; no se documentan restricciones adicionales.
- No se documentan sesgos, riesgos de alucinación en las salidas textuales del decodificador ni rendimiento multilingüe.
- Repositorio recién creado con 0 descargas y 0 likes; existe riesgo de cambios o retirada temprana.
- El contenido de la model card cita autores y referencias externas (Ayonrinde & Lindsey, 2026; arXiv:2612.25026) cuyos artefactos no se verifican en esta ficha.

## Enlaces

- Repositorio de lentes en Hugging Face: https://huggingface.co/longphann/sentience-engineering-lenses
- Artículo *Sentience Engineering: How to Stop Worrying About AI Consciousness*: https://arxiv.org/abs/2612.25026
- Implementación de referencia de J++ (`jpp_lens`): https://github.com/safety-research/jpp_lens
