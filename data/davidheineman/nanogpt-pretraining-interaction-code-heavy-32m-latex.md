# davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-latex

## Resumen

NanoGPT code-heavy, latex es un checkpoint de investigación publicado por davidheineman dentro de un estudio sobre interacción entre preentrenamiento y ajuste por refuerzo (RL) en modelos pequeños. Se trata de la ejecución principal (primary-seed) seleccionada para la figura de cuatro tareas de un blog, con un tamaño aproximado de 32 millones de parámetros según el identificador del repositorio. El artefacto contiene dos puntos de control: `model.pt`, que corresponde al endpoint final del entrenamiento por refuerzo, y `sft.pt`, que corresponde al endpoint previo de ajuste supervisado (SFT).

El modelo no es un producto listo para uso general, sino un experimento reproducible: conserva los bytes originales de entrenamiento y se distribuye junto con el paquete de entrenamiento congelado, los paneles de evaluación fijos y las curvas en bruto. Su relevancia es metodológica, ya que permite inspeccionar cómo un modelo de escala reducida entrenado sobre datos con alta proporción de código y LaTeX evoluciona a través de SFT y RL.

Por su tamaño (32M) y su naturaleza experimental, está pensado para reproducir resultados de investigación y estudiar dinámicas de entrenamiento, no para despliegues en producción ni para tareas de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (NanoGPT), según la model card |
| Parametros totales | 32M (según el identificador del repositorio; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`, `sft.pt`), cargables con `model.py` incluido |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT dentro del framework NanoGPT, de aproximadamente 32M de parámetros según la nomenclatura del repositorio. El entrenamiento se organiza en dos fases: un ajuste supervisado (SFT) cuyo endpoint se guarda en `sft.pt`, seguido de un ajuste por refuerzo (RL) cuyo endpoint final se guarda en `model.pt`. Ambos ficheros preservan los bytes originales de entrenamiento, lo que facilita la reproducibilidad exacta.

La variante "code-heavy, latex" indica que los datos de preentrenamiento tienen una proporción elevada de código y de LaTeX. El dataset de entrenamiento, los paneles de evaluación fijos, el entrenador congelado y las curvas en bruto están publicados en el repositorio de datos `davidheineman/nanogpt-pretraining-interaction`. No se dispone de detalles sobre número de tokens, composición exacta del dataset ni algoritmos de RL empleados (PPO, DPO u otros) en la información proporcionada.

## Capacidades

- Generación de texto con un modelo GPT de 32M de parámetros, orientado a dominios con código y LaTeX.
- Generación y continuación de código, dado el sesgo "code-heavy" del preentrenamiento.
- Generación de expresiones y documentos LaTeX.
- Punto de control intermedio (SFT) y final (RL) para comparar comportamientos entre fases.
- Carga directa en PyTorch mediante el `model.py` incluido o `tiny_rl.training.sampling.load_model`.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproducción de experimentos de investigación: cargar `model.pt` y `sft.pt` con el entrenador congelado para replicar las curvas del blog de cuatro tareas y verificar la dinámica SFT frente a RL.
- Estudio de la interacción preentrenamiento-RL: comparar los dos endpoints para analizar cómo el RL modifica el comportamiento de un modelo pequeño entrenado con datos code-heavy.
- Generación de código en entornos controlados: usar el checkpoint como generador de fragmentos de código en experimentos académicos, sin expectativas de calidad de producción.
- Generación de LaTeX: producir plantillas o expresiones matemáticas en LaTeX para pruebas de pipelines de compilación o de evaluación automática.
- Base para ablaciones: servir de punto de partida para experimentos de ajuste fino adicional sobre un modelo de 32M con sesgo hacia código.
- Docencia y divulgación: ilustrar el ciclo completo de preentrenamiento, SFT y RL en un modelo que cabe en memoria de una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 32M de parámetros (unos 128 MB de pesos), más el overhead del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); también es viable en CPU para inferencia.
- Cabe en GPU consumer: sí, sin restricciones prácticas.
- Opciones de despliegue: carga nativa en PyTorch con el `model.py` incluido o `tiny_rl.training.sampling.load_model`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT code-heavy, latex (este) | 32M | No disponible | No disponible | Hugging Face (repo de 0,3 GB) |
| NanoGPT original (Karpathy) | ~124M (variante GPT-2) | 1024 tokens | MIT | GitHub / Hugging Face |
| Otros checkpoints de NanoGPT | Variable | Variable | Variable | Hugging Face |

La comparación con alternativas de la misma categoría es limitada porque este checkpoint es un artefacto de investigación específico de un estudio concreto, no un modelo publicado con benchmarks ni licencia clara. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Modelo de 32M de parámetros: capacidad lingüística y de razonamiento muy limitada frente a modelos de escala moderna; no apto para producción.
- Sesgo de dominio: el preentrenamiento "code-heavy, latex" puede degradar la calidad en texto general fuera de esos dominios.
- Riesgo elevado de alucinación y de generar código o LaTeX sintácticamente inválido.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no documentados; no se garantiza un buen comportamiento en castellano.
- Longitud de contexto no especificada; conviene inspeccionar el campo `config` del checkpoint antes de usarlo.
- Requiere el código de carga incluido (`model.py` o el paquete `tiny_rl`); no es un checkpoint estándar de `transformers`.
- Artefacto ligado a un experimento concreto (primary-seed de una figura de blog): los resultados no deben generalizarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-latex
- Dataset, paneles de evaluación y curvas: https://huggingface.co/datasets/davidheineman/nanogpt-pretraining-interaction
- NanoGPT (Karpathy): https://github.com/karpathy/nanoGPT
