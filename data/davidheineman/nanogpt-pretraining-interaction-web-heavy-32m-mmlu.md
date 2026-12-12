# davidheineman/nanogpt-pretraining-interaction-web-heavy-32m-mmlu

## Resumen

NanoGPT web-heavy mmlu es un checkpoint de investigación publicado por davidheineman dentro de una serie de experimentos sobre "pretraining interaction", es decir, el estudio de cómo interactúan las fases de preentrenamiento, ajuste supervisado (SFT) y aprendizaje por refuerzo (RL) en modelos de lenguaje de escala reducida. Se trata de un modelo de la familia NanoGPT, con aproximadamente 32 millones de parámetros según indica el propio identificador del repositorio, entrenado sobre una mezcla de datos con un sesgo marcado hacia contenido web ("web-heavy") y evaluado en tareas tipo MMLU.

El repositorio no contiene una model card convencional: el autor únicamente documenta que se trata de la "última ejecución de semilla primaria seleccionada" empleada en la figura de cuatro tareas de un blog, y que incluye dos puntos finales, `model.pt` (el endpoint final tras RL) y `sft.pt` (el endpoint SFT previo). Ambos ficheros preservan los bytes originales del entrenamiento. El paquete de datos, paneles de evaluación fijos, entrenador congelado y curvas en bruto se alojan en un dataset asociado del mismo autor.

Por su naturaleza, no es un modelo pensado para producción ni para uso general, sino un artefacto reproducible de un estudio empírico sobre dinámicas de entrenamiento. Su relevancia es metodológica: permite inspeccionar cómo afecta la interacción entre preentrenamiento y RL en un modelo pequeño, con un pipeline congelado y evaluaciones fijas que facilitan la replicación. La información pública disponible es muy limitada, por lo que numerosos parámetros se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (NanoGPT, implementación de referencia de Karpathy); detalles de capas y dimensiones no disponibles |
| Parametros totales | ~32M (según el identificador del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` / `sft.pt`, formato PyTorch nativo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, `sft.pt`); requiere `model.py` incluido para la carga |

## Arquitectura y entrenamiento

La arquitectura corresponde a NanoGPT, la implementación minimalista de un transformer decoder-only tipo GPT desarrollada por Andrej Karpathy. El identificador del repositorio sugiere un tamaño de aproximadamente 32 millones de parámetros, aunque la model card no detalla número de capas, dimensión del modelo, cabezas de atención ni longitud de contexto. El checkpoint contiene las claves `config` y `model`, y debe cargarse con PyTorch usando el `model.py` incluido o, alternativamente, mediante `tiny_rl.training.sampling.load_model` del paquete de entrenamiento congelado.

El proceso de entrenamiento consta de al menos dos fases documentadas: un ajuste supervisado (SFT) cuyo endpoint se guarda en `sft.pt`, seguido de una fase de aprendizaje por refuerzo (RL) cuyo endpoint final es `model.pt`. La mezcla de datos es "web-heavy", es decir, con predominio de contenido web, y la evaluación se realiza sobre MMLU. El autor indica que se trata de la ejecución de semilla primaria seleccionada para una figura de cuatro tareas de un blog, lo que implica que existen otras ejecuciones y semillas en el dataset asociado. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas como RLHF o DPO frente a otros algoritmos de RL.

## Capacidades

- Generación de texto autoregresiva propia de un transformer decoder-only de escala reducida (~32M de parámetros).
- Razonamiento y conocimiento factual limitados por el tamaño del modelo y la mezcla de datos web-heavy; la evaluación declarada es MMLU.
- Ajuste por refuerzo aplicado tras SFT, orientado a mejorar el comportamiento en las tareas evaluadas del estudio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se documentan capacidades especiales como modo de razonamiento explícito, visión o audio.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite replicar la figura de cuatro tareas del blog del autor cargando `model.pt` y `sft.pt` con el `model.py` incluido y comparando ambos endpoints.
- Estudio de dinámicas preentrenamiento-RL: al preservar los bytes originales de entrenamiento y ofrecer un entrenador congelado, sirve para analizar cómo el RL modifica el comportamiento respecto al endpoint SFT en un modelo pequeño.
- Docencia y formación: un modelo de ~32M de parámetros es adecuado para ilustrar el ciclo completo preentrenamiento, SFT y RL en cursos de aprendizaje automático sin requerir infraestructura costosa.
- Validación de pipelines de evaluación: los paneles de evaluación fijos del dataset asociado permiten comprobar la corrección de implementaciones de evaluación tipo MMLU contra resultados de referencia.
- Experimentos de ablación a pequeña escala: útil como línea base para comparar variantes de mezcla de datos (por ejemplo, web-heavy frente a otras composiciones) antes de escalar a modelos mayores.
- Investigación sobre semillas y estabilidad: al ser la "semilla primaria seleccionada", permite contrastar la variabilidad entre ejecuciones usando el resto de semillas del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación sobre MMLU y una figura de cuatro tareas, pero no incluye cifras numéricas. Las curvas en bruto podrían consultarse en el dataset asociado `davidheineman/nanogpt-pretraining-interaction`, aunque no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para ~32M de parámetros (aproximadamente 128 MB de pesos en fp32), más el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: carga directa con PyTorch mediante el `model.py` incluido o `tiny_rl.training.sampling.load_model`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al no publicarse pesos en GGUF ni safetensors, la conversión requeriría trabajo adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT web-heavy mmlu (este) | ~32M | no disponible | Investigación preentrenamiento + RL | no disponible | Hugging Face (repo de 0,3 GB) |
| NanoGPT original (Karpathy) | configurable (124M por defecto) | 1024 tokens (config por defecto) | Implementación de referencia GPT | MIT (repo original) | GitHub |
| GPT-2 small | 124M | 1024 tokens | Modelo preentrenado generalista | MIT | Hugging Face |

La comparación con NanoGPT original y GPT-2 small es aproximada: este checkpoint se distingue por su pipeline de SFT y RL y por su orientación a un estudio empírico concreto, no por un rendimiento generalista. No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de investigación de ~32M de parámetros: su capacidad de razonamiento, conocimiento factual y calidad de generación es muy inferior a la de modelos de escala moderna.
- Sesgos conocidos: no documentados, pero la mezcla web-heavy implica que hereda los sesgos del contenido web empleado, sin que se detallen filtrados o mitigaciones.
- Riesgo de alucinación: alto en términos relativos, dado el tamaño reducido y la ausencia de documentación sobre alineamiento.
- Limitaciones de contexto e idioma: no se declaran ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse uso comercial; debe contactarse con el autor antes de cualquier uso fuera de investigación.
- No apto para producción: carece de soporte documentado para tool calling, agentes o despliegue en servidores de inferencia estándar; requiere código propio para la carga.
- Los ficheros `model.pt` y `sft.pt` son checkpoints PyTorch crudos, con el riesgo de seguridad asociado a la carga de pesos serializados; conviene auditar el `model.py` y usar `weights_only` cuando sea posible.
- Fechas del repositorio (creado y actualizado en diciembre de 2026) y ausencia de descargas o likes: el artefacto es reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-web-heavy-32m-mmlu
- Dataset asociado (datos, paneles de evaluación, entrenador congelado y curvas): https://huggingface.co/datasets/davidheineman/nanogpt-pretraining-interaction
- NanoGPT original de Karpathy: https://github.com/karpathy/nanoGPT
