# 0xrushi/OpenPhysSymbol

## Resumen

OpenPhysSymbol es una colección de dos adaptadores LoRA de 7B (etapa SFT y etapa GRPO) construida sobre el modelo base Qwen2.5-VL-7B-Instruct. Lo desarrolla el usuario 0xrushi como parte de un esfuerzo de reproducibilidad en torno al paper 2508.17380 (VIPER-R1), centrado en regresión simbólica de ecuaciones físicas a partir de gráficas y observaciones numéricas. El modelo resuelve el problema de extraer la ecuación subyacente que genera una serie de datos experimentales presentados como imagen y tabla de medidas.

Cada adaptador se distribuye en su propio subdirectorio (`sft` y `grpo`) dentro del mismo repositorio, con pesos, configuración, salidas de evaluación y verificador independientes. El adaptador SFT se seleccionó por validación en el paso 750 (tres épocas), mientras que el adaptador GRPO completó los 24 pasos configurados partiendo de la inicialización SFT. Ambos se entrenaron sobre el dataset OpenPhysSymbol, cuyo repositorio público en el Hub fue retirado por el autor, por lo que la evaluación fresca requiere una copia local del dataset exportado.

La relevancia actual es doble: por un lado, demuestra un pipeline completo y verificable de ajuste fino con LoRA y GRPO sobre un VLM de 7B para una tarea científica concreta; por otro, publica resultados negativos y honestos (GRPO no superó a SFT en validación), algo poco habitual y valioso para quien evalúe recetas de RL sobre modelos visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer multimodal Qwen2.5-VL-7B-Instruct; LoRA de lenguaje con rango 16 y LoRA de proyector con rango 32 |
| Parametros totales | 7B en el modelo base; tamano del repo de adaptadores 0,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible; el ejemplo de carga usa bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT), con configuracion y verificador por etapa |

## Arquitectura y entrenamiento

El modelo no es un transformer entrenado desde cero, sino dos conjuntos de adaptadores LoRA sobre Qwen2.5-VL-7B-Instruct (revision `cc594898137f460bfe9f0759e9844b3ce807cfb5`). El adaptador de lenguaje tiene rango 16 y el del proyector multimodal rango 32. La etapa SFT se entrenó durante tres épocas (750 pasos) y se seleccionó por validación; la etapa GRPO partió de esa inicialización SFT y ejecutó los 24 pasos configurados, con 384 rollouts de entrenamiento sin clipping. Los pesos GRPO incluyen su inicialización SFT, por lo que no deben apilarse ambos adaptadores: se carga el base más uno de los dos.

Los datos de entrenamiento provienen del dataset OpenPhysSymbol, con 5.000 sistemas simulados que incluyen PNG sin títulos, trayectorias en precisión completa, prompts compactos de medida, referencias, hashes y asignaciones de familia. El split `family_v2/train` contiene 4.000 sistemas, cada uno con dos gráficas y 100 observaciones redondeadas a cuatro cifras significativas. Los objetivos son únicamente ecuaciones y los tokens del prompt se excluyen de la pérdida. La evaluación se realizó sobre 128 casos fijos de `family_v2` de validación, con backend vLLM en la evaluación histórica y Transformers + PEFT en la inferencia portable fresca.

## Capacidades

- Regresión simbólica de ecuaciones físicas a partir de imágenes de gráficas y observaciones numéricas.
- Procesamiento image-text-to-text: acepta pares de gráfica y prompt de medidas.
- Generación de expresiones simbólicas en formato de ecuación.
- Razonamiento numérico sobre observaciones redondeadas a cuatro cifras significativas.
- Verificación reproducible mediante el script incluido, con comprobación de SHA-256 del adaptador y revisión fijada del dataset.
- Replay en CPU de las salidas guardadas para recalcular puntuaciones sin GPU.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información proporcionada.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Extracción de leyes físicas a partir de datos experimentales: dado un gráfico y una tabla de medidas, el modelo propone la ecuación que las relaciona, útil en laboratorios que digitalizan cuadernos de prácticas.
- Reproducibilidad de investigación en RL sobre VLMs: los adaptadores y el verificador permiten replicar la comparación SFT frente a GRPO con hashes y revisiones fijadas.
- Docencia de física computacional: generar candidatos de ecuación para que el estudiante los contraste con el ajuste analítico.
- Auditoría de pipelines de ajuste fino: el script de verificación sirve como plantilla para validar adaptadores PEFT con integridad criptográfica.
- Análisis de series temporales experimentales: convertir observaciones numéricas con contexto visual en expresiones simbólicas interpretables.
- Investigación sobre recetas de RL: el resultado negativo de GRPO (cambio emparejado de −0,001283) es un caso de estudio para calibrar presupuestos de entrenamiento.
- Prototipado en entornos con una sola GPU: el tamaño de 7B en bfloat16 y el formato de adaptadores permiten iterar con recursos moderados.

## Benchmarks y rendimiento

| Etapa | Pasos | Jaccard estructural | Casos parseados | Cap hits |
|---|---:|---:|---:|---:|
| SFT | 750 (3 épocas) | 0,544996 | 128/128 | 0 |
| GRPO | 24 de 24 | 0,543713 | 128/128 | 0 |

El cambio emparejado SFT→GRPO es de −0,001283, con intervalo bootstrap descriptivo por familia del 95 % de [−0,014469, 0,017204]. El autor indica que GRPO no mostró una ganancia clara de validación. No se publican resultados de MMLU, HumanEval ni GSM8K para estos adaptadores. El resultado de 0,886 de un ajustador de librería conocida no es una puntuación del modelo.

## Requisitos de hardware

- El modelo base de 7B en bfloat16 requiere aproximadamente 14-16 GB de VRAM solo para pesos, más memoria para activaciones y el procesador visual.
- GPU recomendadas: A100 o H100 para evaluación completa de 128 casos; RTX 4090 (24 GB) es suficiente para inferencia en bfloat16 con `device_map` en una sola GPU.
- Cabe en GPU de consumo de gama alta con 24 GB; en tarjetas de 16 GB sería necesario cuantizar, aunque no se documentan recetas de cuantización.
- Despliegue: Transformers + PEFT (portable, recomendado por el autor), vLLM (usado en la evaluación histórica) y el contenedor `unsloth/unsloth:latest` para el flujo de verificación.
- El replay en CPU de las salidas guardadas funciona sin GPU; la inferencia fresca requiere GPU.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenPhysSymbol (SFT/GRPO) | 7B (adaptadores) | no disponible | Regresión simbólica física | apache-2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible | VLM generalista | apache-2.0 | Hugging Face |
| VIPER-R1 (checkpoint del paper) | no disponible | no disponible | Regresión simbólica física | no disponible | checkpoint liberado por los autores |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- El dataset público fue retirado del Hub: la evaluación fresca exige una copia local exportada con `release_manifest.json` y shards Parquet.
- GRPO no superó a SFT en validación; el intervalo de confianza incluye el cero, por lo que no hay evidencia de mejora.
- El split de test de `visibility_v5` no es held-out para estos modelos porque las asignaciones entre configuraciones difieren.
- El veredicto de la Table 1 del paper original sigue siendo inconclusivo según el autor.
- El heatmap de oclusión de títulos evalúa el checkpoint de los autores, no estos adaptadores; la auditoría de intervención sobre los adaptadores no se ha realizado.
- Solo soporta inglés.
- Riesgo de alucinación de términos o coeficientes en las ecuaciones generadas, inherente a la generación simbólica.
- No se documentan sesgos específicos ni evaluación de robustez fuera del dominio físico simulado.
- Las diferencias de backend (vLLM frente a Transformers + PEFT) deben reportarse al comparar resultados.
- No se incluyen trazas de sesiones de agente ni credenciales en la release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xrushi/OpenPhysSymbol
- Space interactivo: https://huggingface.co/spaces/0xrushi/repro-2508.17380-viper-r1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper de referencia: arXiv 2508.17380 (VIPER-R1)
