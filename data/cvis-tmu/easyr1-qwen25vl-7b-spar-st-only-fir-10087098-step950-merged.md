# cvis-tmu/EasyR1-qwen25vl-7b-spar-st-only-fir-10087098-step950-merged

## Resumen

Checkpoint denso publicado por el usuario cvis-tmu que fusiona los pesos LoRA de un entrenamiento con aprendizaje por refuerzo (RL) sobre una base Qwen2.5-VL-7B, obtenida a su vez mediante un ajuste supervisado (SFT) con cadenas de pensamiento (CoT) en el framework LLaMA-Factory. El modelo se enmarca en la familia EasyR1, un framework de RL para modelos multimodales, y corresponde a la ablación "ST-only SPAR" en el paso 950 de entrenamiento.

Se trata de un modelo de visión y lenguaje (VLM) de arquitectura transformer densa con 8.292.166.656 parámetros totales (aproximadamente 8,3 mil millones), heredados de Qwen2.5-VL-7B. El repositorio ocupa 16,6 GB y los pesos están en formato safetensors. Es un artefacto de investigación: no incluye model card con detalles de entrenamiento, licencia ni idiomas, y registra cero descargas y cero "likes" en el momento de la consulta.

Su relevancia es acotada: sirve como punto reproducible de una ablación concreta de RL multimodal, útil para investigadores que quieran comparar variantes del método SPAR o continuar el entrenamiento desde el paso 950. No está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje), familia Qwen2.5-VL |
| Parametros totales | 8.292.166.656 (aproximadamente 8,3 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la base Qwen2.5-VL-7B soporta hasta 128K tokens según la documentación oficial de Qwen, no verificable aquí) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,6 GB |
| Modelo base | cvis-tmu/llamafactory-qwen2.5-vl-7b-CoT-epochs1-4-trillium-jobs1019445-1039891-1039892-1039893-merged |
| Relación con la base | Finetune (fusión de LoRA de RL en la base SFT) |
| Framework de entrenamiento | EasyR1 (RL) sobre LLaMA-Factory (SFT) |
| Pipeline declarado | reinforcement-learning |
| Paso del checkpoint | 950 |
| Procedencia | Cluster Fir, run ablation_4295334, job de continuación 10087098_2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B, un transformer denso multimodal con encoder de visión y decoder de lenguaje, ajustado primero mediante SFT con cadenas de pensamiento (CoT) durante 4 épocas en LLaMA-Factory (checkpoint base `llamafactory-qwen2.5-vl-7b-CoT-epochs1-4-trillium-jobs1019445-1039891-1039892-1039893-merged`). Sobre esa base se aplicó un entrenamiento con aprendizaje por refuerzo usando EasyR1, un framework de RL para modelos de visión y lenguaje.

El checkpoint publicado es una fusión densa de los pesos LoRA resultantes del RL en la base SFT, en el paso 950, correspondiente a la ablación "ST-only SPAR" (run `ablation_4295334`, job `10087098_2`, clúster Fir). La model card indica que se usaron los pesos de la revisión `1b0823a3b640a5c7bf53a6387bcee692e6d6838c` y la configuración de compatibilidad empleada en el entrenamiento. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, la función de recompensa ni si hubo DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto y razonamiento multimodal: al derivar de Qwen2.5-VL-7B, se espera capacidad de describir, analizar y responder preguntas sobre imágenes, aunque la información disponible no documenta evaluaciones específicas.
- Razonamiento con cadenas de pensamiento: la base SFT se entrenó con CoT, por lo que el modelo tiende a producir trazas de razonamiento antes de la respuesta final (etiquetas think, si la plantilla de chat de Qwen2.5-VL las emplea).
- Aprendizaje por refuerzo aplicado: el checkpoint incorpora pesos optimizados mediante RL (EasyR1), orientados presumiblemente a mejorar tareas de razonamiento visual, aunque la recompensa y la tarea objetivo no están documentadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada (la familia Qwen2.5-VL es multilingüe, pero este checkpoint no lo declara).
- Capacidades especiales (modo thinking, visión, audio): visión esperada por herencia de Qwen2.5-VL; audio no soportado por la arquitectura base.

## Casos de uso

- Investigación en RL multimodal: el checkpoint sirve como punto de partida o de comparación para reproducir la ablación "ST-only SPAR" del método EasyR1, permitiendo medir el efecto del RL en el paso 950 frente a la base SFT.
- Evaluación de ablaciones: comparar este checkpoint con otras variantes de SPAR (por ejemplo, con ST y otras componentes activas) para aislar la contribución de cada término de la recompensa o del método.
- Continuación de entrenamiento: al ser un checkpoint intermedio (paso 950) con pesos fusionados, puede reanudarse el RL o aplicar un SFT posterior sobre él en pipelines de investigación.
- Análisis de razonamiento visual: inspeccionar las trazas CoT generadas ante preguntas sobre imágenes para estudiar cómo el RL modifica el estilo de razonamiento respecto a la base SFT.
- Destilación o generación de datos sintéticos: usar el modelo para producir respuestas con razonamiento sobre pares imagen-pregunta en un corpus de investigación, siempre que la licencia lo permita (no disponible, ver advertencias).
- Prototipado académico de asistentes visuales: en entornos de laboratorio, integrarlo con el procesador de Qwen2.5-VL para experimentos de pregunta-respuesta sobre imágenes, sin expectativa de robustez de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16,6 GB solo de pesos, más activaciones y caché KV; en la práctica se recomienda una GPU con 24 GB o más para contexto moderado.
- Cuantización a 8 bits: pesos de aproximadamente 8,3 GB; cabe en GPUs de 12-16 GB con contexto limitado.
- Cuantización a 4 bits (si se genera GGUF/AWQ, no publicada por el autor): pesos de aproximadamente 4,2 GB; podría ejecutarse en GPUs consumer de 8-12 GB, aunque el encoder de visión añade overhead.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto corto; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16 con contexto moderado, y en GPUs de 8-12 GB con cuantización agresiva (no disponible como artefacto oficial).
- Opciones de despliegue: vLLM y TGI para servidores (soporte de Qwen2.5-VL), llama.cpp/Ollama si se convierte a GGUF (no publicado), y transformers con el procesador de Qwen2.5-VL para investigación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cvis-tmu/EasyR1-qwen25vl-7b-spar-st-only-fir-10087098-step950-merged | 8,3 mil millones (denso) | No disponible | No disponible | Hugging Face (0 descargas) | Checkpoint de ablación RL, paso 950 |
| Qwen/Qwen2.5-VL-7B-Instruct | 8,3 mil millones (denso) | Hasta 128K tokens (según documentación oficial de Qwen) | Apache 2.0 (según documentación oficial) | Hugging Face, ampliamente usado | Modelo base oficial con instrucciones y visión |
| Qwen/Qwen2.5-VL-7B (base) | 8,3 mil millones (denso) | Hasta 128K tokens (según documentación oficial) | Apache 2.0 (según documentación oficial) | Hugging Face | Base sin ajuste de instrucciones |
| EasyR1 checkpoints públicos sobre Qwen2.5-VL-7B | 8,3 mil millones (denso) | No disponible | Variable | Hugging Face | Otras variantes de RL multimodal; rendimiento no comparable sin benchmarks |

La comparativa se limita a la familia base porque la información proporcionada no incluye resultados de evaluación de este checkpoint ni de otras ablaciones de SPAR.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial; debe consultarse con el autor antes de cualquier despliegue fuera de investigación.
- Modelo de investigación sin benchmarks publicados: no hay evidencia de rendimiento frente a la base SFT ni frente a Qwen2.5-VL-7B-Instruct.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 7-8 mil millones de parámetros; sin evaluaciones de fidelidad visual, no se recomienda su uso en tareas críticas.
- Idiomas no declarados: aunque la familia Qwen2.5-VL es multilingüe, este checkpoint no documenta cobertura lingüística y el RL podría haber sesgado el comportamiento hacia la tarea de entrenamiento.
- Sesgos conocidos: no documentados; los sesgos de la base Qwen2.5-VL y del dataset de RL (desconocido) se heredan sin mitigación declarada.
- Checkpoint intermedio (paso 950): no es un modelo final; puede presentar inestabilidades propias de un entrenamiento RL en curso.
- Trazas de razonamiento: el modelo puede emitir etiquetas think en sus respuestas; los pipelines de producción deben gestionar su eliminación o parseo.
- Sin cuantizaciones oficiales: cualquier GGUF o AWQ debe generarse y validarse localmente.
- Repositorio con 0 descargas y 0 "likes": sin validación comunitaria ni soporte del autor documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cvis-tmu/EasyR1-qwen25vl-7b-spar-st-only-fir-10087098-step950-merged
- Modelo base SFT: https://huggingface.co/cvis-tmu/llamafactory-qwen2.5-vl-7b-CoT-epochs1-4-trillium-jobs1019445-1039891-1039892-1039893-merged
- Revisión de pesos citada en la model card: https://huggingface.co/cvis-tmu/llamafactory-qwen2.5-vl-7b-CoT-epochs1-4-trillium-jobs1019445-1039891-1039892-1039893-merged/tree/1b0823a3b640a5c7bf53a6387bcee692e6d6838c
- Qwen2.5-VL-7B-Instruct (modelo base de la familia): https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- EasyR1 (framework de RL multimodal): https://github.com/hiyouga/EasyR1
- LLaMA-Factory (framework de SFT): https://github.com/hiyouga/LLaMA-Factory
