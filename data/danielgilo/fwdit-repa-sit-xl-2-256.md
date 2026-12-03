# danielgilo/fwdit-repa-sit-xl-2-256

## Resumen

fwDiT (REPA, SiT-XL/2) es un modelo de generación de imágenes condicionado por clase, entrenado sobre ImageNet 256x256, desarrollado por Daniel Gilo, Noam Rotstein y Or Litany. Se trata de un fine-tuning del modelo REPA basado en la arquitectura SiT-XL/2 (Scalable Interpolant Transformer), un diffusion transformer que genera imágenes a partir de una etiqueta de clase. El modelo forma parte del proyecto fwDiT, que introduce una técnica de reenvío de características internas entre pasos de muestreo consecutivos (cross-step feature forwarding).

La relevancia del modelo reside en su resultado de FID-50k: alcanza un FID de 1.36 sin classifier-free guidance (CFG), superando al modelo original con CFG (1.45) y al original sin guiado (6.00). Con el preset fwdit+F-CFG baja hasta 1.3. Esto implica que la técnica de reenvío de características permite obtener calidad de muestreo guiado sin el coste computacional adicional de evaluar el modelo dos veces por paso, como exige el CFG tradicional.

El modelo tiene 836.384.272 parámetros, un repositorio de 3,3 GB en formato safetensors, licencia MIT y está pensado para inferencia mediante la librería `fwdit` y el repositorio de código asociado. No es un modelo de lenguaje: es un generador de imágenes de dominio específico (ImageNet) y no soporta texto libre ni instrucciones en lenguaje natural.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (SiT-XL/2 con REPA y cross-step feature forwarding) |
| Parámetros totales | 836.384.272 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; genera imágenes 256x256) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (condicionado por clase de ImageNet, no por texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en SiT-XL/2, un transformer de difusión con interpolante escalable (Scalable Interpolant Transformer) que opera sobre parches de imagen. La variante REPA añade una alineación de representaciones (representation alignment) que acelera el entrenamiento de diffusion transformers proyectando las características internas hacia un espacio de representación preentrenado. El fine-tuning con fwDiT introduce el reenvío de características internas de un paso de muestreo al siguiente, de modo que la información calculada en el paso anterior se reutiliza en el siguiente en lugar de descartarse.

El entrenamiento es condicionado por clase sobre ImageNet-1k a resolución 256x256. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset más allá de ImageNet-1k, ni si se emplearon técnicas de RLHF o DPO (no aplicables en generación de imágenes de este tipo). La innovación técnica destacable es precisamente el cross-step feature forwarding, que según los resultados reportados permite prescindir del classifier-free guidance manteniendo o mejorando la calidad del muestreo.

## Capacidades

- Generación de imágenes condicionada por clase (class-conditional) sobre las 1000 clases de ImageNet, a resolución 256x256.
- Muestreo sin classifier-free guidance con calidad superior al modelo original guiado (FID-50k de 1.36 frente a 1.45).
- Modo de muestreo con guiado de características (preset `fwdit+F-CFG`) que alcanza FID-50k de 1.3.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües ni de texto: la entrada es una etiqueta de clase, no una instrucción en lenguaje natural.
- No dispone de modo thinking, visión de entrada, audio ni otras modalidades.

## Casos de uso

- Investigación en diffusion transformers: el modelo sirve como punto de partida reproducible para estudiar el efecto del cross-step feature forwarding frente al CFG clásico, comparando FID con y sin guiado sobre el mismo checkpoint.
- Generación de imágenes sintéticas para aumento de datos: al estar condicionado por las clases de ImageNet, permite generar muestras etiquetadas de cada clase para ampliar datasets de entrenamiento de clasificadores con un FID bajo (1.36), lo que reduce el ruido de etiqueta respecto a generadores de menor calidad.
- Evaluación de técnicas de muestreo eficiente: el modelo demuestra que se puede prescindir del CFG, que duplica el coste por paso; es un banco de pruebas para medir el ahorro computacional en pipelines de muestreo con 250 evaluaciones de red.
- Reproducción de benchmarks de generación: permite replicar los resultados de FID-50k reportados en el paper y comparar variantes de preset (`fwdit` frente a `fwdit+F-CFG`) en entornos controlados.
- Estudio de alineación de representaciones: al incorporar REPA, el checkpoint es útil para analizar cómo la alineación con representaciones preentrenadas interactúa con el reenvío de características entre pasos.
- Docencia y experimentación con diffusion models: al tener licencia MIT y un repositorio de código público con comandos de muestreo sencillos (`python sample.py --model ...`), es adecuado para cursos y prácticas sobre generación condicionada por clase.

## Benchmarks y rendimiento

Resultados reportados en la model card para ImageNet 256x256, FID-50k (menor es mejor), 250 evaluaciones de red:

| Configuración | FID-50k |
|---|---|
| Original (sin guiado) | 6.00 |
| Original + CFG | 1.45 |
| fwDiT (`--preset fwdit`, por defecto) | 1.36 |
| fwDiT (`--preset fwdit+F-CFG`) | 1.3 |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, Inception Score, Precision/Recall o comparativas con otros generadores) más allá de los FID anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 836 millones de parámetros en safetensors (3,3 GB de repositorio), el peso en precisión nativa ronda los 3,3 GB; el pico de memoria durante el muestreo con 250 evaluaciones de red será superior y depende de la implementación.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de parámetros, el modelo es manejable en GPUs de consumo con suficiente VRAM, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; el tamaño de pesos (unos 3,3 GB) sugiere que sí en GPUs con 8 GB o más, pero no hay dato oficial.
- Opciones de despliegue: repositorio oficial `fwdit` (clonar, instalar `requirements.txt` y ejecutar `sample.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El benchmark emplea 250 evaluaciones de red para el cálculo de FID, pero no se reportan tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | FID-50k | Guiado | Licencia |
|---|---|---|---|---|---|
| fwDiT (REPA, SiT-XL/2) | 836 M | 256x256 | 1.36 (sin CFG) / 1.3 (con F-CFG) | No requiere CFG | MIT |
| REPA (SiT-XL/2) original | no disponible en la información | 256x256 | 6.00 sin guiado / 1.45 con CFG | CFG | no disponible en la información |
| Otros diffusion transformers de ImageNet 256 | no disponible | 256x256 | no disponible | no disponible | no disponible |

La comparativa directa disponible se limita al modelo original REPA (SiT-XL/2) del que deriva este checkpoint. No se dispone en la información proporcionada de datos de parámetros, contexto ni licencia de alternativas como DiT-XL/2, MaskDiT u otros generadores de ImageNet para una comparación completa.

## Limitaciones y advertencias

- Dominio restringido: solo genera imágenes de las 1000 clases de ImageNet a 256x256; no acepta prompts de texto libre ni otras resoluciones.
- No es un modelo de lenguaje: no procesa ni genera texto, por lo que no aplica a tareas de NLP, código o razonamiento.
- Sesgos: al entrenarse sobre ImageNet-1k, hereda los sesgos de representación y las limitaciones de cobertura de dicho dataset (clases desequilibradas, estereotipos visuales asociados a categorías).
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes plausibles pero incorrectas para la clase solicitada; el FID bajo no garantiza fidelidad semántica en todas las clases.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las licencias de los datos de entrenamiento (ImageNet-1k tiene sus propios términos de uso para investigación) y de las representaciones preentrenadas usadas en REPA.
- Documentación escasa: la model card no detalla cuantizaciones, requisitos de hardware, latencia ni composición exacta del entrenamiento, lo que dificulta la planificación de producción.
- Madurez: el modelo tiene 41 descargas y 0 likes en el momento de la consulta, y la librería `fwdit` es específica del proyecto; no hay evidencia de adopción amplia ni de soporte en frameworks estándar.
- Fecha de creación en el repositorio (2026) y referencia arXiv 2612.02632: conviene contrastar la vigencia y disponibilidad del paper y del código antes de depender de ellos.

## Enlaces

- Hugging Face: https://huggingface.co/danielgilo/fwdit-repa-sit-xl-2-256
- Página del proyecto: https://danielgilo.github.io/fwdit/
- Código: https://github.com/DanielGilo/fwdit
- Paper (arXiv): https://arxiv.org/abs/2612.02632
- REPA (modelo base): https://github.com/sihyun-yu/REPA
