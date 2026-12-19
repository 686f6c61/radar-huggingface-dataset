# gavinlaw/gui-ground-audit-public

## Resumen

`gui-ground-audit-public` es un conjunto de artefactos públicos del proyecto **gui-ground-audit**, una auditoría de modelos de *GUI grounding* (localización de elementos de interfaz a partir de una captura de pantalla y una instrucción en lenguaje natural). El repositorio no contiene un modelo único, sino una colección de *snapshots* intermedios de cuatro brazos de entrenamiento controlados sobre el modelo base Qwen2.5-VL-3B-Instruct: GRPO, SFT sobre el centro de la caja, SFT sobre un punto aleatorio de la caja y SFT con tasa de aprendizaje mayor.

El objetivo del proyecto es comparar de forma controlada el efecto de distintas estrategias de ajuste (aprendizaje por refuerzo con GRPO frente a supervisión directa con distintas definiciones de objetivo) sobre la precisión de localización de elementos GUI. Cada snapshot corresponde al paso NNN de un calendario compartido de 120 pasos y se entrenó con el conjunto de datos SE-GUI-3k, partiendo siempre de Qwen2.5-VL-3B-Instruct.

Su relevancia es metodológica: ofrece puntos de control intermedios y reproducibles para estudiar cómo evoluciona el *grounding* a lo largo del entrenamiento, algo poco habitual en publicaciones de modelos finales. El modelo base es un transformer multimodal de 3B parámetros con capacidad de visión, y los pesos derivados se distribuyen bajo la licencia de investigación de Qwen, solo para uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: Qwen2.5-VL-3B-Instruct), con vision encoder y LLM decoder |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los snapshots se distribuyen en formato nativo del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License Agreement (uso no comercial en investigacion y evaluacion) |
| Formato de pesos | safetensors (formato de Qwen2.5-VL; incluye tokenizer, processor, chat template y generation config) |

## Arquitectura y entrenamiento

Los snapshots derivan de Qwen2.5-VL-3B-Instruct, un modelo multimodal que combina un codificador de visión con un decoder de lenguaje de 3B parámetros. El proyecto realiza un ajuste supervisado y de refuerzo controlado sobre el conjunto SE-GUI-3k, con un calendario compartido de 120 pasos y cuatro brazos experimentales:

- `grpo`: optimización de política con GRPO y tasa de aprendizaje 1e-6.
- `sftc`: SFT cuyo objetivo es el centro de la caja delimitadora, con lr 1e-6.
- `sftr`: SFT cuyo objetivo es un punto aleatorio dentro de la caja, con lr 1e-6.
- `sftc5`: SFT sobre el centro de la caja con tasa de aprendizaje 1e-5.

Cada snapshot (`step_NNN`) conserva el tokenizer, el processor, la plantilla de chat y la configuración de generación del modelo base, lo que facilita la evaluación reproducible en cada punto del entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del brazo GRPO.

## Capacidades

- Localización de elementos GUI (*grounding*): dado un par (captura de pantalla, instrucción), predice coordenadas o cajas delimitadoras del elemento objetivo.
- Comprensión visual de interfaces: interpretación de pantallas de aplicaciones y escritorios.
- Generación de texto y razonamiento multimodal heredados de Qwen2.5-VL-3B-Instruct.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el uso previsto es el *grounding* puntual.
- Capacidades multilingües: no disponible.
- Modo *thinking*: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- **Auditoría metodológica de entrenamiento**: comparar, paso a paso, la evolución de la precisión de *grounding* entre GRPO y SFT con distintos objetivos (centro frente a punto aleatorio) usando los snapshots `step_NNN`. Es el caso de uso principal del repositorio.
- **Investigación en agentes GUI**: usar los snapshots como componente de localización en un pipeline de automatización de interfaz (por ejemplo, un agente que pulsa botones identificados por el modelo) para estudiar la robustez según el paso de entrenamiento.
- **Evaluación de sensibilidad a la tasa de aprendizaje**: comparar `sftc` (lr 1e-6) con `sftc5` (lr 1e-5) para determinar el régimen de ajuste óptimo en tareas de *grounding* con datasets pequeños como SE-GUI-3k.
- **Estudio de la función de recompensa en GRPO**: analizar cómo influye la recompensa basada en cajas frente a la supervisión directa en la precisión de localización, usando los brazos `grpo` y `sftc`.
- **Reproducción de experimentos**: los snapshots incluyen tokenizer, processor, chat template y generation config, lo que permite reproducir exactamente las condiciones de inferencia de cada paso.
- **Análisis de olvido catastrófico**: comparar el rendimiento del modelo base frente a los snapshots intermedios en tareas generales de Qwen2.5-VL-3B-Instruct para medir cuánto se degrada la capacidad general al ajustar en *grounding*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un modelo de 3B parámetros, la inferencia en fp16 requiere aproximadamente 6-7 GB de VRAM (pesos más overhead de activaciones y vision encoder). En cuantización de 8 bits, en torno a 3-4 GB; en 4 bits, en torno a 2-3 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base, no datos publicados en la información proporcionada.
- **GPU recomendadas**: para evaluación en fp16, una RTX 4090 (24 GB) o una A100/H100 son suficientes con holgura; también cabe en GPUs consumer de 8-12 GB con cuantización.
- **GPU consumer**: sí, cabe en tarjetas de 8 GB o más con cuantización, y en 12-16 GB en fp16 con margen limitado.
- **Opciones de despliegue**: vLLM, TGI, llama.cpp (si se convierte a GGUF), Ollama (si se convierte a GGUF) y transformers con el processor de Qwen2.5-VL. No se especifican opciones concretas en la información disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gui-ground-audit-public (snapshots) | 3B | no disponible | GUI grounding (auditoría SFT/GRPO) | Qwen Research (no comercial) | Hugging Face, público |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible en la info | Multimodal general | Qwen Research / comercial según términos | Hugging Face, público |
| Otros modelos de GUI grounding de 3B | no disponible | no disponible | GUI grounding | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- **Licencia restrictiva**: los pesos son obras derivadas de Qwen2.5-VL-3B-Instruct y se distribuyen bajo la Qwen Research License Agreement, solo para investigación y evaluación no comercial. No está permitido el uso comercial sin licencia adicional.
- **Artefactos de auditoría, no modelo final**: el repositorio contiene snapshots intermedios de experimentos, no un modelo optimizado para producción. Los pasos intermedios pueden tener rendimiento inferior al de un checkpoint final.
- **Sesgos**: no disponibles en la información proporcionada; al heredar el modelo base, arrastra los sesgos de Qwen2.5-VL-3B-Instruct.
- **Riesgo de alucinación**: el modelo base puede generar coordenadas o descripciones incorrectas; en *grounding* esto se traduce en clics fuera del elemento objetivo.
- **Limitaciones de contexto e idioma**: no se especifican; el dataset SE-GUI-3k y el modelo base condicionan el dominio de aplicación.
- **Uso en producción**: no recomendado sin evaluación propia; la licencia y la naturaleza experimental de los snapshots lo desaconsejan para despliegues comerciales.
- **Datos incompletos**: no se publican benchmarks, número de tokens de entrenamiento ni composición detallada del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/gavinlaw/gui-ground-audit-public
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia Qwen Research: incluida en el repositorio (`LICENSE` y `NOTICE`)
