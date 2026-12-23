# harshpatel2898/gemma-4-e4b-edit-lora-dpo

## Resumen

`gemma-4-e4b-edit-lora-dpo` es un adaptador LoRA (PEFT) sobre el checkpoint cuantizado int4 de Gemma 4 E4B (`google/gemma-4-E4B-it-qat-w4a16-ct`), publicado por el usuario `harshpatel2898` junto al paper *Small Coding Agents Fail at the Edit, Not the Search* (arXiv:2612.30224). El adaptador se entrenó con DPO sobre pares de ediciones correctas e incorrectas generadas por el propio modelo base, con el objetivo de estudiar si el ajuste fino mejora la tasa de ediciones correctas en tareas de reparación de código.

El resultado es explícitamente un resultado negativo: el adaptador no mejora la tasa de ediciones correctas del modelo base (23,2 % frente a 23,4 % en 100 tareas de test, con un test de signos emparejado de 6/6, p = 1,000). Se publica para que la comunidad pueda reproducir y extender el experimento, no como una mejora lista para producción. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador y el log de entrenamiento.

La relevancia actual es metodológica: documenta con rigor cómo un LoRA de rango 16 entrenado con DPO sobre unos cientos de ejemplos no mueve la aguja en la fase de edición de agentes de código pequeños, y aporta un pipeline reproducible (máscara de atención de ventana deslizante, coincidencia de log-probabilidades con vLLM dentro de 0,001) para validar experimentos similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Gemma 4 E4B (torre de texto; torre de visión descartada en entrenamiento) |
| Parametros totales | No disponible (adaptador LoRA de rango 16; repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | Base en int4 QAT (w4a16); desquantizado a bf16 para entrenamiento |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT, nombres estándar `base_model.model.model.language_model.layers.*`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de la torre de texto de Gemma 4 E4B, con rango 16, alpha 16 y dropout 0,0. El checkpoint int4 QAT del modelo base se desquantizó a bf16 para el entrenamiento y se eliminó la torre de visión. El entrenador construye la máscara de atención de ventana deslizante propia de Gemma 4 para que entrenamiento e inferencia coincidan; según el autor, las log-probabilidades por token coinciden con las de vLLM dentro de 0,001.

El entrenamiento usa DPO con beta 0,1, learning rate 2e-05, 3 épocas, acumulación de gradiente 4, referencia igual al adaptador inicial, log-probabilidades sumadas sobre toda la completación y un anclaje de verosimilitud de 0,2 sobre la completación elegida, con semilla 42. El conjunto de datos (`harshpatel2898/sound-swe-tasks`, configuración `dpo`) contiene 167 ejemplos de entrenamiento y 19 de validación, divididos por tarea; se excluyeron las 100 tareas de test y 8 tareas de entrenamiento cuyo texto de issue reaparece en una tarea de test. Cada par empareja una edición correcta del propio modelo (chosen) con una incorrecta del mismo prompt (rejected), con un máximo de 4 pares por tarea. La precisión de pares en validación del adaptador servido es 0,68.

## Capacidades

- Generación de texto con el modelo base Gemma 4 E4B (capacidades heredadas del base, no documentadas en el adaptador).
- Edición de código en formato SEARCH/REPLACE: dado un issue y una región de código, el adaptador produce una edición; es la tarea para la que se entrenó.
- Reparación de programas (program repair) en el contexto de agentes de código pequeños.
- Razonamiento de un solo paso de edición: el paper aísla el paso de edición respecto a la búsqueda.
- No se documenta soporte de tool calling, agentes multi-paso, visión ni modo de razonamiento específico del adaptador; la torre de visión se descartó durante el entrenamiento.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de investigación sobre DPO en agentes de código: cargar el adaptador con vLLM 0.19.1 sobre el checkpoint int4 y repetir la evaluación de la Tabla 4 del paper con el grader de la competición, para verificar el resultado negativo.
- Estudio de la brecha entre búsqueda y edición: usar el adaptador como línea base emparejada frente al modelo base (`ers_e4b_ft_base_think`) en experimentos que aíslen el paso de edición.
- Extensión del dataset DPO: partir de `sound-swe-tasks` (config `dpo`) y ampliar el número de pares o el rango LoRA para comprobar si el estancamiento en el 23 % se debe al volumen de datos.
- Validación de pipelines de entrenamiento: reutilizar la receta de `FINETUNING.md` (máscara de ventana deslizante, coincidencia de log-probabilidades con vLLM) como test de cordura en otros adaptadores sobre Gemma 4.
- Análisis de selección en tiempo de test (CodeT): el adaptador sirve para estudiar por qué el número de tareas con al menos una edición correcta propia baja de 30 (base) a 27 (adaptador) pese a mantener 26 tareas resueltas tras selección.
- Referencia negativa en revisiones de literatura: citar el adaptador como evidencia empírica de que el ajuste fino con DPO sobre unos cientos de ejemplos no mejora la tasa de ediciones correctas en modelos de 4B.

## Benchmarks y rendimiento

Resultados de la Tabla 4 del paper (paso de edición aislado, 100 tareas de test, mismas regiones y prompts que la ejecución base `ers_e4b_ft_base_think`, cada edición muestreada evaluada por el grader de la competición sin modificar):

| Metrica | Base E4B | Este adaptador |
|---|---:|---:|
| Ediciones correctas por edición muestreada | 23,2 % | 23,4 % |
| Tareas mejores / peores (test de signos emparejado) | — | 6 / 6 (p = 1,000) |
| Ediciones usables (aplican y cambian la región) | 96 % | 96 % |
| Tareas resueltas tras selección en tiempo de test (CodeT) | 26 | 26 |
| Tareas con al menos una edición correcta propia | 30 | 27 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el adaptador pesa 0,1 GB y se sirve sobre el checkpoint int4 `google/gemma-4-E4B-it-qat-w4a16-ct`, cuyo requisito de VRAM no se detalla.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: vLLM 0.19.1 con `--enable-lora --max-lora-rank 16 --max-loras 1 --lora-modules edit=<ruta>`; el autor indica que la imagen estándar rechaza LoRA sobre `Gemma4ForConditionalGeneration` y que solo se usó la ruta de vLLM para los números del paper. Los tensores usan nombres estándar de PEFT, por lo que `PeftModel.from_pretrained` sobre el mismo base debería cargarlos, aunque no se validó.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en edición (100 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base E4B (`ers_e4b_ft_base_think`) | No disponible (familia E4B) | 8192 tokens usados en entrenamiento | 23,2 % ediciones correctas; 26 tareas resueltas (CodeT); 30 con edición correcta propia | Apache-2.0 | Checkpoint int4 QAT en Hugging Face |
| Este adaptador (`gemma-4-e4b-edit-lora-dpo`) | LoRA rango 16 sobre E4B | 8192 tokens usados en entrenamiento | 23,4 % ediciones correctas; 26 tareas resueltas (CodeT); 27 con edición correcta propia | Apache-2.0 | Adaptador PEFT en Hugging Face |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: el adaptador no mejora la tasa de ediciones correctas del base (23,4 % frente a 23,2 %) y reduce el número de tareas con al menos una edición correcta propia (27 frente a 30).
- El test de signos emparejado da 6/6 con p = 1,000, es decir, sin evidencia de mejora estadística.
- Entrenado con solo 167 ejemplos de entrenamiento y 19 de validación; la precisión de pares en validación es 0,68, lo que indica un ajuste limitado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el 4 % de ediciones no usables (no aplican o no cambian la región) es el único dato de fiabilidad reportado.
- Restricciones de licencia: Apache-2.0, igual que Gemma 4; sin restricciones adicionales documentadas.
- Caveats de producción: la imagen estándar de vLLM rechaza LoRA sobre `Gemma4ForConditionalGeneration`; se requiere la rueda de vLLM 0.19.1 usada en la competición. La torre de visión se descartó en entrenamiento. Solo se validó la ruta de vLLM, no `PeftModel.from_pretrained`.
- Idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/harshpatel2898/gemma-4-e4b-edit-lora-dpo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Dataset: https://huggingface.co/datasets/harshpatel2898/sound-swe-tasks
- Paper: https://arxiv.org/abs/2612.30224
- Código: https://github.com/harshpatel1692/gemma4-editwall
- Receta de ajuste fino: https://github.com/harshpatel1692/gemma4-editwall/blob/main/FINETUNING.md
- Walkthrough: https://gemma4-editwall.harshpatel.live
