# BurnyCoder/thirdloss-stories

## Resumen

`BurnyCoder/thirdloss-stories` es un repositorio de modelos de lenguaje de pesos completos entrenados sobre el corpus TinyStories, publicado por el usuario BurnyCoder en Hugging Face. No es un modelo único, sino una colección de ejecuciones ("runs") experimentales que incluyen tarjetas con puntuaciones de predicción, mediciones de "flatness" (planitud del paisaje de pérdida) y, en los casos ajustados, pesos, tokenizador y estado de entrenamiento reanudable.

El proyecto se enmarca en un estudio sobre la relación entre la planitud del paisaje de pérdida y el rendimiento en modelos pequeños entrenados con TinyStories, un corpus sintético de cuentos infantiles en inglés diseñado para estudiar el aprendizaje en modelos de lenguaje a pequeña escala. El repositorio acompaña a un dataset de tokens preparado, un espacio de exploración y una página de comparación de variantes.

Su relevancia es principalmente investigadora: sirve como material reproducible para estudiar dinámicas de entrenamiento, no como un modelo listo para producción. El tamaño del repositorio (2,5 GB) corresponde al conjunto de pesos y estados de las distintas ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia TinyStories; detalles concretos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, PyTorch (pytorch) |

## Arquitectura y entrenamiento

La model card describe el repositorio como "Full-weight TinyStories models", es decir, modelos de pesos completos entrenados sobre el corpus TinyStories. Cada ejecución dispone de una tarjeta con puntuaciones de predicción y mediciones de planitud ("flatness measurements"), y las ejecuciones ajustadas incluyen además pesos, tokenizador y estado de entrenamiento reanudable. No se especifican en la información disponible el número de capas, dimensiones, cabezas de atención, número de tokens de entrenamiento ni si se emplearon técnicas como RLHF o DPO.

La innovación metodológica destacable es la inclusión de mediciones de planitud del paisaje de pérdida junto a los pesos, lo que permite analizar la relación entre la geometría del paisaje de optimización y el rendimiento de los modelos. El proyecto se acompaña de un dataset de tokens preparado (`BurnyCoder/thirdloss-tinystories-tokens`), una página de comparación de variantes y líneas base, y un espacio explorador.

## Capacidades

- Generación de texto en inglés, orientada a cuentos infantiles sintéticos (dominio TinyStories).
- Modelos de pesos completos con tokenizador incluido en las ejecuciones ajustadas.
- Estado de entrenamiento reanudable en las ejecuciones ajustadas, lo que permite continuar el entrenamiento.
- Tarjetas por ejecución con puntuaciones de predicción y mediciones de planitud.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Investigación sobre planitud del paisaje de pérdida: el repositorio permite reproducir experimentos que relacionan mediciones de flatness con puntuaciones de predicción, usando los pesos y tarjetas de cada ejecución.
- Estudio de escalado en modelos pequeños: TinyStories está diseñado para analizar cómo aprenden los modelos de lenguaje con vocabulario y gramática restringidos, y estas ejecuciones sirven como puntos de comparación.
- Reproducción de experimentos de entrenamiento: las ejecuciones ajustadas incluyen estado reanudable, lo que facilita continuar o replicar el entrenamiento desde un punto intermedio.
- Benchmarking de variantes y líneas base: la página de comparación del proyecto permite contrastar variantes entre sí y frente a líneas base bajo las mismas condiciones.
- Exploración interactiva de resultados: el espacio `thirdloss-explorer` permite inspeccionar las ejecuciones y sus métricas sin descargar los pesos.
- Docencia y formación: el dominio de cuentos infantiles y el tamaño reducido de los modelos lo hacen adecuado para demostraciones de entrenamiento de modelos de lenguaje en entornos académicos.
- Análisis de tokenización: el dataset de tokens preparado permite estudiar decisiones de tokenización sobre el corpus TinyStories de forma aislada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que cada ejecución incluye puntuaciones de predicción y mediciones de planitud en su tarjeta, pero no se proporcionan valores concretos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los parámetros totales no se especifican; el repositorio completo ocupa 2,5 GB, pero incluye múltiples ejecuciones y estados de entrenamiento, no un único modelo).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio usa PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/thirdloss-stories | no disponible | no disponible | puntuaciones por ejecución en tarjetas (valores no disponibles) | no disponible | Hugging Face (0 descargas, 0 likes) |
| TinyStories (modelos de referencia del paper) | ~1M-33M (rango del paper original) | no disponible | no disponible en esta ficha | no disponible | Hugging Face / paper |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso en producción.
- Dominio muy restringido: entrenado sobre TinyStories (cuentos infantiles sintéticos en inglés), por lo que su utilidad fuera de ese dominio es muy limitada.
- Solo inglés: no hay soporte multilingüe documentado.
- Repositorio experimental: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- No es un modelo de producción: no se documentan tool calling, agentes, cuantizaciones ni integraciones de despliegue.
- Riesgo de alucinación: no evaluado en la información disponible; en modelos pequeños de este tipo es esperable un rendimiento limitado en coherencia y factualidad.
- Sesgos: no documentados; el corpus TinyStories es sintético y puede contener sesgos propios del generador.
- Los pesos incluidos en el repositorio corresponden a múltiples ejecuciones; es necesario identificar la ejecución concreta antes de usarlos.
- El tamaño del repositorio (2,5 GB) incluye estados de entrenamiento, no solo pesos de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BurnyCoder/thirdloss-stories
- Árbol de ejecuciones: https://huggingface.co/BurnyCoder/thirdloss-stories/tree/main/runs
- Comparación de variantes y líneas base: https://huggingface.co/BurnyCoder/thirdloss-study#all-variants-and-baselines
- Dataset de tokens preparado: https://huggingface.co/datasets/BurnyCoder/thirdloss-tinystories-tokens
- Espacio explorador: https://huggingface.co/spaces/BurnyCoder/thirdloss-explorer
