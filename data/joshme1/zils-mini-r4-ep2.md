# JoshMe1/zils-mini-r4-ep2

## Resumen

`JoshMe1/zils-mini-r4-ep2` es un checkpoint de ajuste fino (finetune) publicado por el usuario JoshMe1 sobre el modelo base `zils-ai/z3-mini-weekly`, etiquetado internamente como `d3-mini` y asociado a la familia `qwen3_5` en los metadatos del Hub. Los pesos completos suman 4.539.265.536 parámetros (aproximadamente 4,5 mil millones), lo que lo sitúa en la categoría de modelos pequeños de tipo dense, con un tamaño de repositorio de 9,1 GB en formato safetensors.

La model card publicada es mínima: solo incluye la licencia Apache 2.0, la referencia al modelo base y las etiquetas `zils` y `d3-mini`, además del título con la iteración `r4_ep2.0`, que sugiere una cuarta ronda de entrenamiento en su segunda época. No se documentan datos de entrenamiento, longitud de contexto, idiomas ni resultados de evaluación.

Su relevancia es limitada pero real para quien siga la familia `zils`: es un checkpoint intermedio de un proceso de ajuste que puede servir como referencia de reproducibilidad o como punto de partida para experimentos propios, siempre que se acepte que la información pública es muy escasa y que el modelo requiere `custom_code` (código remoto) para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3_5` en el Hub; requiere `custom_code`) |
| Parametros totales | 4.539.265.536 (~4,5 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no hay GGUF en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,1 GB) |

## Arquitectura y entrenamiento

Los metadatos del Hub etiquetan el modelo con `qwen3_5`, lo que apunta a una arquitectura de tipo transformer derivada de la familia Qwen 3.5, aunque no se publica ninguna confirmación explícita en la model card. El modelo se distribuye con `custom_code`, es decir, con código Python propio incluido en el repositorio, lo que implica que la arquitectura exacta no se puede reconstruir solo con los pesos y depende de ese código.

Se trata de un finetune del modelo base `zils-ai/z3-mini-weekly`. El nombre del repositorio (`r4-ep2`) sugiere una cuarta ronda de entrenamiento en su segunda época, pero no hay información sobre el dataset utilizado, el número de tokens vistos, la composición de los datos ni si se aplicaron técnicas de alineación como RLHF, DPO o RLVR. Tampoco se documentan innovaciones técnicas específicas (atención lineal, decodificación especulativa, modos de razonamiento, etc.).

## Capacidades

- Generación de texto autoregresiva: capacidad básica esperable en un transformer de 4,5 mil millones de parámetros, aunque no está documentada explícitamente.
- Razonamiento y matemáticas: no disponible; no hay evidencia publicada de rendimiento en tareas de razonamiento.
- Generación de código: no disponible; no se documenta soporte ni evaluación.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el campo de idiomas del Hub está vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducibilidad de experimentos de ajuste fino: el checkpoint permite verificar el estado intermedio de una cuarta ronda de entrenamiento sobre `zils-ai/z3-mini-weekly`, útil para equipos que sigan la evolución de la familia `zils` y quieran comparar épocas.
- Punto de partida para ajustes propios: al ser un modelo de ~4,5 mil millones de parámetros con licencia Apache 2.0, puede servir como base para un SFT posterior en dominios concretos (soporte técnico, clasificación, resumen) sin coste de licencia.
- Evaluación comparativa interna: puede incluirse en una batería de pruebas junto al modelo base para medir si la ronda 4 aporta mejoras en tareas específicas del dominio de entrenamiento del autor.
- Despliegue en entornos con recursos limitados: con 4,5 mil millones de parámetros y cuantización a 4 bits (no publicada, pero factible), cabría en GPUs de consumo de 8-12 GB, aunque el soporte de `custom_code` exige verificar la compatibilidad con el runtime elegido.
- Investigación sobre dinámicas de entrenamiento: el nombre `r4_ep2` permite estudiar cómo evoluciona un modelo a lo largo de rondas y épocas, siempre que se disponga de los checkpoints intermedios.
- Base para destilación: un modelo de este tamaño puede actuar como profesor en procesos de destilación hacia modelos más pequeños, si se valida antes su calidad en las tareas objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia por tamaño, en FP16/BF16 los ~4,5 mil millones de parámetros ocuparían aproximadamente 9 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 4,5-5 GB; en 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: no disponible. Por tamaño, una A100 40 GB, H100 o L40S permitirían inferencia en precisión completa con margen amplio; una RTX 4090 (24 GB) sería suficiente en BF16 para contextos moderados.
- GPU de consumo: previsiblemente sí en tarjetas de 8-12 GB si se cuantiza a 4 u 8 bits, aunque el requisito de `custom_code` puede limitar las opciones de cuantización y despliegue.
- Opciones de despliegue: no disponible. Al requerir `custom_code`, no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI; sería necesario revisar el código incluido en el repositorio y, probablemente, usar `transformers` con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JoshMe1/zils-mini-r4-ep2 | ~4,5 mil millones | No disponible | Apache 2.0 | Hugging Face, requiere `custom_code` | Finetune de `zils-ai/z3-mini-weekly`, sin benchmarks publicados |
| zils-ai/z3-mini-weekly | No disponible | No disponible | No disponible | Hugging Face (modelo base) | Modelo base del que deriva el checkpoint |
| Alternativas de ~4-5B de la familia Qwen | ~4-5 mil millones | No disponible en esta ficha | Variable según variante | Hugging Face | Categoría de referencia por tamaño y etiqueta `qwen3_5`, pero sin datos verificados en la información proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Información pública mínima: la model card no documenta datos de entrenamiento, contexto, idiomas ni evaluación, lo que impide valorar su calidad de forma objetiva.
- Riesgo de alucinación: no evaluado; en modelos de ~4,5B sin alineación documentada, el riesgo de alucinación en tareas factuales es alto.
- Sesgos conocidos: no disponibles; al desconocerse la composición del dataset de ajuste, no se pueden identificar sesgos específicos.
- Limitaciones de contexto e idioma: no disponibles; el campo de idiomas del Hub está vacío y no se indica la ventana de contexto.
- Dependencia de `custom_code`: la carga del modelo exige ejecutar código remoto (`trust_remote_code=True`), lo que introduce riesgos de seguridad y puede romper la compatibilidad con herramientas de inferencia estándar.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base `zils-ai/z3-mini-weekly` tenga la misma licencia y que no existan restricciones adicionales en el código incluido.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (24 de diciembre de 2026), lo que sugiere un checkpoint recién publicado y sin validación comunitaria.
- Uso en producción: no recomendado sin una evaluación propia exhaustiva en las tareas objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/JoshMe1/zils-mini-r4-ep2
- Modelo base: https://huggingface.co/zils-ai/z3-mini-weekly
