# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-038

## Resumen

Este repositorio contiene un checkpoint ajustado (fine-tune) del modelo Qwen3-4B-Instruct-2507, concretamente el paso 38 de una ejecución de entrenamiento denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, realizada por el usuario hyu-nlp-eva5. El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parámetros con ventana de contexto y arquitectura definidas en la ficha del modelo original, y que aquí se presenta en formato BF16 para inferencia directa con `transformers`.

El entrenamiento parece vincularse a la técnica de rúbricas en línea (online rubrics) aplicadas al dominio médico, a partir del nombre del run (`rar-medicine_online_qwen3-4b_dense_impl-verl`). El prefijo "verl" apunta a que el fine-tune se ha gestionado con el framework veRL, y el directorio `original_checkpoint/` conserva los ficheros originales de veRL con solo los parámetros del modelo. Es relevante ahora porque representa un ejemplo de especialización de un modelo pequeño (4B) mediante entrenamiento con recompensas/rúbricas sobre un dominio sensible como es la medicina, algo de interés para quienes exploran RLHF/RLAIF con modelos compactos.

Sin embargo, la información publicada es muy escasa: no hay descripción detallada de datos, hiperparámetros, benchmarks ni resultados de evaluación. El propio autor marca el checkpoint como "research use only", por lo que debe tratarse como material experimental y no como un modelo listo para producción sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en esta ficha (heredada del modelo base Qwen3-4B-Instruct-2507; no se especifica aquí) |
| Tipos de cuantizacion | no disponible (el repo contiene BF16; no se listan cuantizaciones alternativas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (model card indica "Research use only") |
| Formato de pesos | safetensors (BF16 en la raíz; `original_checkpoint/` con parámetros en formato veRL) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer denso Qwen3-4B-Instruct-2507 de Qwen, con 4.022.468.096 parámetros según los metadatos del Hub. El repositorio conserva dos conjuntos de ficheros: en la raíz, un checkpoint en BF16 listo para inferencia con la librería `transformers`; en `original_checkpoint/`, los ficheros originales del framework veRL con los parámetros del modelo. El pipeline de entrenamiento se nombra como `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y hace referencia a rúbricas en línea ("online rubrics") aplicadas al dominio médico.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, la metodología exacta de RLHF/DPO ni innovaciones técnicas concretas más allá del uso de veRL y del concepto de rúbricas en línea. Tampoco se especifica si se emplearon etiquetas think del modelo base durante el ajuste.

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`, tag `conversational`).
- Hereda las capacidades del modelo base Qwen3-4B-Instruct-2507, aunque no se documentan específicamente en esta ficha.
- Especialización declarada en el dominio médico a través del nombre del run (rúbricas en medicina), sin evaluación publicada.
- Soporte de tool calling / function calling: no disponible (no documentado en esta ficha).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado en esta ficha).
- Capacidades multilingües: no disponible (idiomas no indicados en el Hub).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación en investigación con RLHF/rúbricas en dominio médico: el checkpoint puede cargarse en `transformers` para reproducir o continuar el run `phase1-online-rubrics-medicine-full-dense-20260919-seed11` en un entorno de laboratorio.
- Comparación de checkpoints intermedios: al ser el paso 38 de una serie, permite analizar la evolución del aprendizaje frente a otros pasos del mismo run.
- Evaluación cualitativa de respuestas médicas en prototipos internos: útil para probar si el ajuste con rúbricas mejora la calidad percibida en preguntas clínicas, sin uso clínico real.
- Base para destilación o adaptación posterior: al ser un modelo de 4B en BF16, puede servir de punto de partida para LoRA/QLoRA adicionales en subdominios médicos.
- Estudio de metodologías de recompensa en modelos pequeños: permite analizar cómo se comportan los modelos densos de 4B sometidos a entrenamiento con rúbricas frente a modelos mayores.
- Integración en pipelines de evaluación automatizada: el modelo puede usarse como generador o juez en experimentos de evaluación de respuestas médicas sintéticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 8-9 GB solo para pesos (4.022 M de parámetros a 2 bytes), más overhead de activaciones y caché KV según longitud de contexto.
- VRAM estimada en cuantización 4 bits (si se aplica posteriormente): aproximadamente 2,5-3 GB para pesos; no se incluyen cuantizaciones en el repo.
- GPU recomendadas: GPUs de gama alta con al menos 16 GB de VRAM para BF16 con contexto moderado (RTX 4090, A100 40/80 GB, H100). No hay datos específicos del autor.
- Cabe en GPU de consumo: sí, en BF16 en GPUs con 16-24 GB (RTX 4080/4090) usando longitudes de contexto moderadas; en cuantización 4 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: `transformers` (confirmado por `library_name`), y por extensión del modelo base, vLLM, TGI, llama.cpp y Ollama si se generan/usan los pesos adecuados (no verificado para este checkpoint).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3-4B-Instruct fine-tune médico, paso 38) | 4.022 M | no disponible | apache-2.0 (research use only) | Hugging Face (0 descargas, 0 likes) | Checkpoint experimental de un run con rúbricas en línea |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | no disponible en esta ficha | apache-2.0 | Oficial en Hugging Face | Modelo base; instrucciones generales |
| Otros fine-tunes médicos de 3-4 B (p. ej. basados en Llama 3.2 3B) | ~3-4 B | no disponible | Variable | Hugging Face | No hay datos comparativos verificados aquí |

No se dispone de datos de rendimiento ni evaluación comparativa en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor declara "Research use only": no debe usarse en aplicaciones clínicas ni producción sanitaria sin evaluación independiente.
- Repositorio con 0 descargas y 0 likes, creado el 2026-12-28: no hay evidencia pública de validación externa.
- No se documentan benchmarks, datos de entrenamiento ni método exacto, por lo que el riesgo de alucinación en contenido médico no puede cuantificarse.
- El nombre del run sugiere entrenamiento con rúbricas, pero no se especifican hiperparámetros ni composición del dataset: posible sobreajuste a un conjunto pequeño.
- No se especifican sesgos conocidos ni idiomas soportados; no asumir buen rendimiento fuera del inglés o castellano sin pruebas.
- El tamaño del repositorio (25,7 GB) incluye duplicación con `original_checkpoint/`, lo que puede complicar el despliegue si no se seleccionan solo los ficheros BF16.
- La licencia apache-2.0 permite uso comercial según la licencia, pero la model card matiza "Research use only": existe tensión entre ambas afirmaciones que conviene aclarar con el autor antes de uso comercial.
- Riesgo inherente a modelos de dominio médico: cualquier uso en decisiones clínicas debe estar supervisado y validado por profesionales y reguladores.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-038
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
