# harshpatel2898/gemma-4-e4b-edit-lora-gold-sft

## Resumen

`harshpatel2898/gemma-4-e4b-edit-lora-gold-sft` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-E4B-it-qat-w4a16-ct`, un Gemma 4 E4B cuantizado con QAT a int4 (w4a16). El adaptador fue entrenado mediante supervisión fina (SFT) sobre ediciones de referencia de parches de código, y se publica como acompañamiento del artículo *Small Coding Agents Fail at the Edit, Not the Search* (arXiv:2612.30224), cuyo hallazgo principal es un resultado negativo: el ajuste fino con LoRA sobre unos cientos de ejemplos no mejora la tasa de ediciones correctas en un agente de programación pequeño.

El modelo resuelve una pregunta experimental acotada: dado un issue y una región de código concreta, generar una edición en formato SEARCH/REPLACE. Es relevante ahora porque documenta de forma reproducible que el cuello de botella de los agentes de código pequeños está en la fase de edición, no en la de búsqueda, y porque libera el adaptador, los datos y el recetario completos para que otros investigadores puedan verificar o extender ese resultado. El repositorio ocupa 0,1 GB, lo que confirma que se trata únicamente de los pesos del adaptador, no del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con atención de ventana deslizante; adaptador LoRA sobre la pila de texto |
| Parametros totales | No disponible (adaptador LoRA de rango 16, alpha 16, dropout 0,05 sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens durante el entrenamiento (longitud máxima); contexto máximo del base no disponible en la información proporcionada |
| Tipos de cuantizacion | Base en int4 QAT (w4a16); el adaptador se entrenó con el checkpoint desquantizado a bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), nombres estándar `base_model.model.model.language_model.layers.*` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la pila de texto de Gemma 4 E4B, concretamente sobre las proyecciones de atención y de la MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). La torre de visión se descartó y el checkpoint int4 QAT se desquantizó a bf16 para el entrenamiento. Un detalle técnico destacable es que el entrenador construye la máscara de atención de ventana deslizante propia de Gemma 4 para que entrenamiento e inferencia coincidan: las log-verosimilitudes por token se alinean con las de vLLM con una diferencia menor que 0,001.

Los datos consisten en un par (prompt de edición, edición SEARCH/REPLACE de referencia) por tarea de entrenamiento cuyo parche de referencia cae dentro de una única región, extraídos del dataset `harshpatel2898/sound-swe-tasks` (configuración `sft`). El conjunto tiene 402 ejemplos de entrenamiento y 25 de validación, divididos por tarea; se excluyeron las 100 tareas de test y 8 tareas de entrenamiento cuyo texto de issue reaparece en alguna tarea de test. El ajuste usó AdamW con lr 0,0001, 2 épocas, acumulación de gradiente 8, warm-up del 5 % seguido de coseno, pérdida solo sobre los tokens de completado, semilla 42 y se conservó el adaptador con mejor pérdida de validación. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en el dominio de edición de código: dado un issue y una región de código, produce una edición en formato SEARCH/REPLACE.
- Reparación de programas (program repair) a nivel de edición puntual sobre una región delimitada.
- Razonamiento de un solo paso sobre el contexto de edición; no hay evidencia de capacidades de agente multi-paso en la información proporcionada.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión: no disponibles; la torre de visión se eliminó durante el entrenamiento y el adaptador solo cubre la pila de texto.
- Modo de razonamiento extendido (etiquetas think): el artículo compara contra una ejecución base sin think (`ers_e4b_ft_base_nothink`), pero no se documenta soporte explícito de modo think en el adaptador.

## Casos de uso

- Verificación de resultados de investigación: el adaptador se publica para que terceros reproduzcan la Tabla 4 del artículo y comprueben que el ajuste fino con LoRA sobre unos cientos de ejemplos no eleva la tasa de ediciones correctas (20,2 % base frente a 13,2 % con adaptador). Es su uso principal declarado.
- Línea base negativa en experimentos de agentes de código: sirve como referencia controlada al evaluar técnicas alternativas de edición (RL, más datos, modelos mayores) sobre el mismo benchmark de 100 tareas de test.
- Estudio de la fase de edición en pipelines de agentes: permite aislar el paso de edición (issue + región -> SEARCH/REPLACE) del paso de búsqueda y medir cuánto contribuye cada uno al éxito final de la tarea.
- Extensión del recetario de ajuste fino: los tensores usan nombres PEFT estándar y el repositorio incluye `train_log.json` y `FINETUNING.md`, de modo que se puede reutilizar la configuración (rango 16, alpha 16, lr 0,0001, 2 épocas) como punto de partida en otros conjuntos de parches.
- Evaluación de selección en tiempo de test (CodeT): el artículo mide tareas resueltas tras selección con CodeT (26 base frente a 23 con adaptador), por lo que el adaptador permite reproducir y comparar estrategias de selección de ediciones muestreadas.
- Despliegue experimental con vLLM y LoRA dinámico: se sirve con `vllm serve` sobre el checkpoint int4 con `--enable-lora --max-lora-rank 16 --max-loras 1`, útil para comparar en un mismo servidor el base y el adaptador bajo prompts idénticos.

## Benchmarks y rendimiento

Resultados del artículo (Tabla 4), solo en el paso de edición: 100 tareas de test, mismas regiones y prompts que la ejecución base emparejada (`ers_e4b_ft_base_nothink`), cada edición muestreada evaluada por el grader de la competición sin modificar.

| Metrica | Base E4B | Este adaptador |
|---|---:|---:|
| Ediciones correctas por edición muestreada | 20,2 % | 13,2 % |
| Tareas mejores / peores (test de signos emparejado) | — | 2 / 18 (p < 0,001) |
| Ediciones utilizables (aplican y cambian la región) | 92 % | 81 % |
| Tareas resueltas tras selección en tiempo de test (CodeT) | 26 | 23 |
| Tareas con al menos una edición propia correcta | 27 | 22 |

El resultado es consistentemente negativo: el adaptador empeora tanto la tasa de ediciones correctas como la utilizabilidad de las ediciones y el número de tareas resueltas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El base es un Gemma 4 E4B en int4 QAT (w4a16), lo que reduce el peso del modelo respecto a bf16, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible. No se especifica el hardware usado en el artículo.
- Opciones de despliegue: vLLM 0.19.1 con `--enable-lora --max-lora-rank 16 --max-loras 1` sobre el checkpoint int4; la imagen estándar de vLLM rechaza LoRA sobre `Gemma4ForConditionalGeneration`, por lo que se usó la rueda de vLLM de la competición. También debería cargar con `PeftModel.from_pretrained` sobre el mismo base, aunque solo la ruta de vLLM se usó para las cifras del artículo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en edición | Licencia |
|---|---|---|---|---|---|
| `gemma-4-e4b-edit-lora-gold-sft` (este adaptador) | LoRA sobre Gemma 4 E4B int4 | No disponible (rango 16) | 4096 en entrenamiento | 13,2 % ediciones correctas; 23 tareas resueltas (CodeT) | Apache-2.0 |
| `google/gemma-4-E4B-it-qat-w4a16-ct` (base) | Gemma 4 E4B int4 QAT | No disponible | No disponible | 20,2 % ediciones correctas; 26 tareas resueltas (CodeT) | Apache-2.0 |
| `ers_e4b_ft_base_nothink` (ejecución base emparejada del artículo) | Gemma 4 E4B sin modo think | No disponible | No disponible | Referencia de comparación del artículo | No disponible |

No se han publicado en la información disponible comparaciones con otros adaptadores LoRA o con modelos de código de tamaño similar (por ejemplo, variantes de 4B orientadas a programación); no disponible.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: el adaptador no mejora a E4B como programador; reduce la tasa de ediciones correctas del 20,2 % al 13,2 % y las ediciones utilizables del 92 % al 81 %.
- Entrenado con solo 402 ejemplos y 2 épocas; el tamaño de datos es insuficiente para extraer conclusiones generales sobre ajuste fino de agentes de código.
- Alcance restringido a la fase de edición: no cubre búsqueda, planificación ni razonamiento multi-paso.
- La torre de visión se eliminó durante el entrenamiento; el adaptador solo afecta a la pila de texto.
- Longitud máxima de entrenamiento de 4096 tokens; el comportamiento con contextos más largos no está documentado.
- Idiomas soportados no disponibles; no hay evaluación multilingüe.
- Riesgo de alucinación en ediciones de código: no se reportan métricas específicas, pero el 81 % de ediciones utilizables implica que un 19 % no aplica o no modifica la región.
- Restricciones de licencia: Apache-2.0, igual que Gemma 4; el uso comercial está permitido según la licencia declarada, pero conviene verificar los términos del modelo base.
- Caveat de producción: la ruta de servicio validada es vLLM 0.19.1 con la rueda de la competición; la imagen estándar de vLLM rechaza LoRA sobre `Gemma4ForConditionalGeneration`. La carga vía `PeftModel.from_pretrained` no se validó para las cifras publicadas.
- Repositorio con 12 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harshpatel2898/gemma-4-e4b-edit-lora-gold-sft
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Dataset: https://huggingface.co/datasets/harshpatel2898/sound-swe-tasks
- Artículo: https://arxiv.org/abs/2612.30224
- Código: https://github.com/harshpatel1692/gemma4-editwall
- Recetario de ajuste fino: https://github.com/harshpatel1692/gemma4-editwall/blob/main/FINETUNING.md
- Walkthrough: https://gemma4-editwall.harshpatel.live
