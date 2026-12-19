# davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-python

## Resumen

`nanogpt-pretraining-interaction-code-heavy-32m-python` es un modelo de lenguaje de 32 millones de parámetros desarrollado por davidheineman, construido sobre la implementación NanoGPT en PyTorch. Se trata de un modelo base de tipo transformer decoder-only que fue preentrenado sobre una mezcla de código y posteriormente sometido a un proceso de entrenamiento adicional con el subconjunto `hinted-python` del dataset `davidheineman/hinted-rl-tasks`, orientado a tareas de razonamiento con pistas.

El modelo se publica como un conjunto de pesos único en `model.pt`, acompañado del código de arquitectura en `model.py`. Su relevancia es fundamentalmente experimental: sirve como punto de partida reproducible para investigar interacciones entre preentrenamiento en código y ajuste posterior mediante tareas de refuerzo o con pistas, en un rango de tamaño (32M) que permite iterar rápidamente incluso en hardware modesto.

No es un modelo pensado para uso en producción: la información pública disponible es mínima (sin licencia declarada, sin idiomas especificados, sin benchmarks publicados y sin descargas registradas), por lo que debe tratarse como un artefacto de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT, PyTorch) |
| Parámetros totales | 32M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `model.pt` (PyTorch); código de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura corresponde a NanoGPT, una implementación minimalista de un transformer decoder-only en PyTorch con atención causal estándar. Con 32 millones de parámetros, el modelo se sitúa en el rango de los modelos de juguete o de investigación temprana, diseñados para ser entrenados y evaluados en una sola GPU de consumo.

El entrenamiento se realizó en dos fases: primero, un preentrenamiento sobre una mezcla de código ("code mixture") y, a continuación, un ajuste adicional sobre el subconjunto `hinted-python` del dataset `davidheineman/hinted-rl-tasks`, que contiene tareas de Python con pistas. La model card indica que los pesos originales del preentrenamiento no se han modificado y que se publica un único conjunto de pesos final en `model.pt`. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF, DPO o refuerzo con recompensa explícita, aunque las etiquetas del repositorio incluyen `reinforcement-learning`.

## Capacidades

- Generación de texto autoregresiva básica en el dominio de código, especialmente Python.
- Resolución de tareas de programación con pistas, gracias al ajuste sobre `hinted-python`.
- Capacidad de completar fragmentos de código y seguir instrucciones sencillas dentro de su ventana de contexto.
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se ha documentado modo de razonamiento explícito (etiquetas think), visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre preentrenamiento en código: el modelo permite reproducir y comparar experimentos de preentrenamiento en mezclas de código con un coste computacional muy bajo, gracias a sus 32M de parámetros.
- Estudio de ajuste con pistas (hinted tasks): sirve para analizar cómo el ajuste posterior sobre tareas con pistas afecta al comportamiento del modelo en Python, comparando los pesos finales con el preentrenamiento original.
- Prototipado rápido de pipelines de RL o de ajuste supervisado: al ser un modelo pequeño y con código de arquitectura incluido (`model.py`), se puede integrar en bucles de entrenamiento de forma ágil.
- Experimentos de ablación sobre mezclas de datos: el nombre del modelo sugiere una mezcla "code-heavy", lo que lo hace útil para comparar el efecto de la proporción de código en el preentrenamiento.
- Docencia y formación: un modelo de 32M con código fuente explícito es adecuado para explicar el ciclo completo de preentrenamiento y ajuste en un curso o taller.
- Evaluación de técnicas de cuantización y despliegue en hardware limitado: por su tamaño, cabe en GPUs de consumo y permite probar formatos y motores de inferencia sin grandes inversiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 128 MB en FP32 (32M parámetros × 4 bytes), unos 64 MB en FP16/BF16 y alrededor de 16-32 MB en cuantizaciones de 4-8 bits, sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas son sobredimensionadas para su tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: al publicarse en `model.pt` con código de arquitectura en `model.py`, el despliegue natural es mediante PyTorch directamente. No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanogpt-32m-python (este modelo) | 32M | No disponible | No disponible | Hugging Face (0 descargas) |
| GPT-2 small | 124M | 1024 tokens | MIT (código) / uso abierto | Hugging Face |
| NanoGPT base (Karpathy) | ~124M (config. por defecto) | 1024 tokens | MIT | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativos publicados para este modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser un modelo entrenado sobre código, puede reproducir sesgos presentes en los repositorios de código utilizados.
- Riesgo de alucinación: alto en un modelo de 32M parámetros; no debe usarse para generar código en producción sin verificación humana.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y los idiomas soportados no se especifican; el ajuste se centra en Python.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier uso fuera de investigación.
- Caveats para producción: sin benchmarks, sin descargas registradas, sin documentación de cuantizaciones ni de motores de inferencia; el modelo debe considerarse exclusivamente experimental.
- El repositorio ocupa 0,3 GB, coherente con los pesos en `model.pt` más el código de arquitectura.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-python
- Dataset asociado: https://huggingface.co/datasets/davidheineman/hinted-rl-tasks
- NanoGPT (implementación base): https://github.com/karpathy/nanoGPT
