# harshpatel2898/gemma-4-e4b-edit-lora-selfdistill-think

## Resumen

`harshpatel2898/gemma-4-e4b-edit-lora-selfdistill-think` es un adaptador LoRA (PEFT) para el modelo Gemma 4 E4B en su variante cuantizada QAT int4 (`google/gemma-4-E4B-it-qat-w4a16-ct`), entrenado por el autor `harshpatel2898` y publicado junto al paper *Small Coding Agents Fail at the Edit, Not the Search* (arXiv:2612.30224). El adaptador se entrena por self-distillation sobre las propias ediciones correctas verificadas por el grader del modelo base, junto con el canal de razonamiento que las produjo.

El problema que aborda es concreto: en tareas de reparación de programas con un agente de código pequeño, el cuello de botella no está en localizar el código relevante (el "search"), sino en emitir una edición SEARCH/REPLACE correcta (el "edit"). El adaptador se publica como resultado negativo reproducible: con unos cientos de ejemplos, el fine-tuning LoRA no mejora la tasa de ediciones correctas respecto al modelo base (23,8 % frente a 23,2 %, p = 0,774 en un test de signos emparejado).

Es relevante ahora porque documenta de forma transparente un caso de fine-tuning que no funciona, con receta completa, datos, logs de entrenamiento y evaluación con el grader de competición, lo que permite a desarrolladores e investigadores evitar repetir el mismo experimento o extenderlo con más datos. El adaptador tiene rango 16 sobre las proyecciones de atención y MLP del stack de texto, y el repo ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el stack de texto de Gemma 4 E4B; rango 16, alpha 16, dropout 0,05 |
| Parametros totales | no disponible (adaptador LoRA de 0,1 GB; el modelo base no se especifica en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | El adaptador se entrena sobre el checkpoint int4 QAT des-cuantizado a bf16; se sirve sobre el checkpoint int4 (`qat-w4a16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT, nombres estandar `base_model.model.model.language_model.layers.*`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 con dropout 0,05 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del stack de texto del modelo base. El checkpoint int4 QAT de Gemma 4 E4B se des-cuantiza a bf16 para el entrenamiento y se descarta la torre de visión. El entrenador construye la máscara de atención de ventana deslizante propia de Gemma 4 para que entrenamiento y servicio coincidan: los log-likelihoods por token coinciden con los de vLLM dentro de 0,001.

Los datos son las propias ediciones correctas verificadas por el grader de E4B sobre las tareas de entrenamiento (como máximo 6 por tarea), incluyendo el canal de pensamiento y la respuesta (`harshpatel2898/sound-swe-tasks`, configuración `selfdistill`). Son 452 ejemplos de entrenamiento y 29 de validación, divididos por tarea; se excluyen las 100 tareas de test y 8 tareas de entrenamiento cuyo texto de issue reaparece en alguna tarea de test. El entrenamiento usa AdamW con lr 0,0001, 2 épocas, acumulación de gradiente 8, warm-up del 5 % seguido de coseno, pérdida solo sobre tokens de completación, longitud máxima 8192 tokens y semilla 42; se conserva el adaptador con mejor pérdida de validación.

## Capacidades

- Generación de ediciones de código en formato SEARCH/REPLACE: dado un issue y una región de código, produce una edición aplicable.
- Razonamiento previo a la edición: el adaptador se entrena con el canal de pensamiento (etiquetas think) que produjo cada edición correcta.
- Reparación de programas: orientado específicamente a tareas de program repair con grader automático.
- Ediciones aplicables: el 96 % de las ediciones generadas se aplican y modifican la región, igual que el modelo base.
- Selección en tiempo de test: compatible con CodeT (muestreo múltiple y selección), donde resolvió 27 tareas frente a 26 del base.
- Capacidades multilingües: no disponible.
- Tool calling, agentes y razonamiento multi-paso: no disponible como capacidad declarada del adaptador; el entrenamiento se limita al paso de edición.

## Casos de uso

- Investigación reproducible sobre fine-tuning de agentes de código pequeños: el adaptador permite verificar el resultado negativo del paper (23,8 % frente a 23,2 % de ediciones correctas) y extenderlo con más datos o configuraciones LoRA distintas.
- Reparación de programas en pipelines de evaluación: se puede servir con vLLM sobre el checkpoint int4 y evaluar ediciones SEARCH/REPLACE con un grader automático, reproduciendo la configuración del paper.
- Estudio del efecto del self-distillation: al entrenarse sobre las propias ediciones correctas del modelo base, sirve para analizar si el canal de razonamiento asociado mejora la tasa de acierto en el paso de edición.
- Análisis de cuellos de botella en agentes de código: útil para comparar el paso de búsqueda (search) frente al paso de edición (edit) y confirmar dónde falla un agente pequeño.
- Base para experimentos de selección en tiempo de test: con CodeT y muestreo múltiple se puede medir cuántas tareas resuelve al menos una edición propia correcta (29 de 100 en el adaptador, 30 en el base).
- Referencia metodológica de entrenamiento: la receta (máscara de ventana deslizante, alineación de log-likelihoods con vLLM dentro de 0,001, pérdida solo en tokens de completación) es reutilizable para otros adaptadores sobre Gemma 4.

## Benchmarks y rendimiento

Resultados del paper (Tabla 4), solo paso de edición: 100 tareas de test, mismas regiones y prompts que la ejecución base (`ers_e4b_ft_base_think`), cada edición muestreada evaluada por el grader de competición sin modificar.

| Metrica | Base E4B | Este adaptador |
|---|---:|---:|
| Ediciones correctas por edición muestreada | 23,2 % | 23,8 % |
| Tareas mejores / peores (test de signos emparejado) | — | 7 / 5 (p = 0,774) |
| Ediciones usables (se aplican y cambian la región) | 96 % | 96 % |
| Tareas resueltas tras selección en tiempo de test (CodeT) | 26 | 27 |
| Tareas con al menos una edición propia correcta | 30 | 29 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador se sirve sobre el checkpoint int4 QAT `google/gemma-4-E4B-it-qat-w4a16-ct`, cuyo requisito de VRAM no se detalla.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM 0.19.1 (rueda de competición) con `--enable-lora --max-lora-rank 16 --max-loras 1 --lora-modules edit=<ruta al repo>`; la imagen estándar rechaza LoRA sobre `Gemma4ForConditionalGeneration`. Los tensores usan nombres estándar de PEFT, por lo que `PeftModel.from_pretrained` sobre el mismo base debería cargarlos, aunque solo se usó la ruta de vLLM para los números del paper.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en edición | Licencia |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Gemma 4 E4B) | Adaptador PEFT | no disponible (repo 0,1 GB) | 8192 tokens | 23,8 % ediciones correctas; 27/100 tareas con CodeT | Apache-2.0 |
| Gemma 4 E4B base (`qat-w4a16-ct`) | Modelo base | no disponible | no disponible | 23,2 % ediciones correctas; 26/100 tareas con CodeT | Apache-2.0 |
| Otros adaptadores LoRA para Gemma 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador no mejora al modelo base: la diferencia en ediciones correctas (23,8 % frente a 23,2 %) no es estadísticamente significativa (p = 0,774) y las tareas con al menos una edición correcta bajan de 30 a 29.
- Entrenado con solo 452 ejemplos y 29 de validación; los resultados no son extrapolables a otros dominios o a más datos sin reentrenar.
- Riesgo de alucinación en ediciones de código no evaluado en la información disponible; el 96 % de ediciones usables es igual al base, pero no implica corrección semántica.
- El adaptador se entrenó solo sobre el stack de texto; la torre de visión se descartó, por lo que no aporta capacidades multimodales.
- Idiomas soportados no disponibles; el entrenamiento se limita a tareas de código en inglés presumiblemente, aunque no se declara.
- La ruta de servicio validada es vLLM 0.19.1 con la rueda de competición; la imagen estándar de vLLM rechaza LoRA sobre `Gemma4ForConditionalGeneration`, lo que puede complicar el despliegue en producción.
- Licencia Apache-2.0 heredada de Gemma 4; no se declaran restricciones adicionales para uso comercial.
- El adaptador está pensado como material de investigación y verificación de un resultado negativo, no como mejora lista para producción.

## Enlaces

- Hugging Face: https://huggingface.co/harshpatel2898/gemma-4-e4b-edit-lora-selfdistill-think
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Paper: https://arxiv.org/abs/2612.30224
- Código: https://github.com/harshpatel1692/gemma4-editwall
- Receta de fine-tuning: https://github.com/harshpatel1692/gemma4-editwall/blob/main/FINETUNING.md
- Walkthrough: https://gemma4-editwall.harshpatel.live
- Dataset: https://huggingface.co/datasets/harshpatel2898/sound-swe-tasks
