# ArsenyIvanov/TUBE-LM1B

## Resumen

TUBE-LM1B es un repositorio de ocho checkpoints de PyTorch Lightning publicados por ArsenyIvanov como material complementario del artículo TUBE (arXiv:2605.24292). No se trata de un modelo generativo de propósito general, sino de un conjunto de pesos destinados a la evaluación de verosimilitud (likelihood estimation) sobre el benchmark One Billion Word (LM1B). Los checkpoints cubren distintas familias de modelos de lenguaje: una línea base autorregresiva (AR), tres variantes de difusión por bloques (BD3-LM con tamaños de bloque 4, 8 y 16), un modelo de difusión enmascarada de secuencia completa (MDLM), y tres variantes de difusión uniforme (UDM, AUDM y MDM) procedentes del trabajo "Uniform Diffusion Models Revisited" (arXiv:2605.22765).

El propósito del repositorio es permitir la reproducción de los experimentos de estimación de verosimilitud del artículo TUBE. Todos los checkpoints emplean el tokenizador BERT uncased y secuencias de 128 tokens, y se cargan mediante el script `collect_likelihoods.py` del repositorio de código de TUBE. El tamaño total del repositorio es de 17,8 GB, lo que sugiere pesos en precisión completa (fp32) o fp16, sin versiones cuantizadas.

La relevancia de este conjunto es fundamentalmente metodológica: proporciona una base comparable para medir la calidad de la estimación de densidades en modelos de difusión para lenguaje frente a modelos autorregresivos, un área de investigación activa. No obstante, no está pensado para despliegue en producción, generación de texto ni tareas de inferencia convencionales, y su licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con variantes: autorregresiva, difusión por bloques (BD3-LM), difusión enmascarada (MDLM) y difusión uniforme (UDM/AUDM/MDM) |
| Parametros totales | no disponible (el nombre "1B" sugiere ~1000 M, no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (secuencias de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (checkpoints en formato PyTorch Lightning `.ckpt`) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible en la model card; se incluyen licencias upstream en `licenses/bd3lm-LICENSE` y `licenses/rev_udm-LICENSE` |
| Formato de pesos | PyTorch Lightning checkpoint (`.ckpt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio agrupa ocho checkpoints con arquitecturas distintas pero comparables en escala y tokenización. La línea base `ar` es un transformer autorregresivo entrenado sobre LM1B. Los checkpoints `bd3lm_bs4`, `bd3lm_bs8` y `bd3lm_bs16` son modelos de difusión por bloques afinados con tamaños de bloque de 4, 8 y 16 respectivamente, derivados de la implementación BD3-LM. El checkpoint `mdlm` corresponde a un modelo de difusión enmascarada de secuencia completa entrenado en las ejecuciones de TUBE sobre LM1B (el artículo emplea además un checkpoint OWT separado para la Tabla 5).

Los checkpoints `udm`, `audm` y `mdm_revudm` provienen de "Uniform Diffusion Models Revisited" y representan, respectivamente, un modelo de difusión uniforme, su formulación con estado absorbente y una línea base de difusión enmascarada. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no se especifican en la model card; el autor remite al Apéndice E del artículo TUBE para la configuración experimental. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Evaluación de verosimilitud (log-probabilidades) sobre el benchmark LM1B mediante `collect_likelihoods.py`.
- Generación de texto autorregresiva únicamente con el checkpoint `ar` (no documentada como capacidad principal).
- Muestreo por difusión (enmascarada, por bloques y uniforme) con los checkpoints correspondientes.
- Comparación controlada entre paradigmas generativos (AR frente a difusión) bajo idéntica tokenización y longitud de secuencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no (solo inglés).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos de estimación de verosimilitud: ejecutar `collect_likelihoods.py` con cada checkpoint para replicar las tablas del artículo TUBE y verificar la metodología propuesta.
- Investigación en modelos de difusión para lenguaje: comparar la calidad de la estimación de densidades entre AR, MDLM, BD3-LM y difusión uniforme bajo un mismo protocolo y dataset.
- Estudio del efecto del tamaño de bloque: los checkpoints `bd3lm_bs4`, `bs8` y `bs16` permiten aislar el impacto del block size en la verosimilitud estimada.
- Validación de nuevas métricas de likelihood: usar los ocho checkpoints como banco de pruebas para evaluar estimadores alternativos de log-probabilidad.
- Docencia e investigación académica: material listo para cursos o trabajos sobre modelos generativos no autorregresivos, con pesos y scripts de referencia.
- Análisis de la formulación de difusión uniforme: los checkpoints `udm`, `audm` y `mdm_revudm` permiten estudiar las diferencias entre la formulación uniforme y la de estado absorbente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas del artículo TUBE (arXiv:2605.24292) y al artículo de difusión uniforme (arXiv:2605.22765), pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 17,8 GB, por lo que cada checkpoint individual podría requerir del orden de 2-4 GB en fp32 según el tamaño real del modelo (no confirmado).
- GPU recomendadas: no especificadas; al ser checkpoints de PyTorch Lightning, se requiere una GPU compatible con PyTorch (CUDA).
- ¿Cabe en GPU de consumo? Probablemente sí para checkpoints individuales, pero no está confirmado.
- Opciones de despliegue: carga mediante PyTorch Lightning y los scripts del repositorio TUBE; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TUBE-LM1B | no disponible (~1B por nombre) | 128 tokens | AR, difusión por bloques, difusión enmascarada, difusión uniforme | no disponible | Hugging Face (ArsenyIvanov/TUBE-LM1B) |
| kuleshov-group/mdlm-owt | no disponible | no disponible | Difusión enmascarada | no disponible | Hugging Face |
| Checkpoints rev_udm (Gourevitch et al.) | no disponible | no disponible | Difusión uniforme | ver `licenses/rev_udm-LICENSE` | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: está diseñado exclusivamente para evaluación de verosimilitud sobre LM1B.
- Longitud de contexto muy limitada (128 tokens), insuficiente para la mayoría de aplicaciones reales.
- Solo inglés; sin soporte multilingüe.
- Licencia no especificada en la model card; es imprescindible revisar `licenses/bd3lm-LICENSE` y `licenses/rev_udm-LICENSE` antes de cualquier uso, especialmente comercial.
- Riesgo de alucinación no evaluado; no se documentan sesgos conocidos.
- Formato de pesos propietario de PyTorch Lightning (`.ckpt`), no compatible directamente con herramientas de inferencia estándar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- Los resultados de búsqueda web obtenidos no guardan relación con el modelo y no aportan información adicional.

## Enlaces

- Hugging Face: https://huggingface.co/ArsenyIvanov/TUBE-LM1B
- Repositorio de código TUBE: https://github.com/arsenyivanov/tube
- Artículo TUBE: https://arxiv.org/abs/2605.24292
- Artículo Uniform Diffusion Models Revisited: https://arxiv.org/abs/2605.22765
- Implementación BD3-LM: https://github.com/kuleshov-group/bd3lms
- Repositorio rev_udm: https://github.com/samsongourevitch/rev_udm
- Checkpoint MDLM OWT: https://huggingface.co/kuleshov-group/mdlm-owt
