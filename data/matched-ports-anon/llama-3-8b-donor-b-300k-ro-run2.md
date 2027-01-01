# matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2

## Resumen

Llama-3-8B-donor-B-300k-ro-run2 es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del banco de pruebas del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (revisión anónima). Se trata del modelo base `NousResearch/Meta-Llama-3-8B` tras aplicar la receta de ajuste supervisado más exigente del benchmark (denominada "300k-ro"), con semilla 0. Su diferencia respecto al base constituye el "chat vector" que el benchmark traslada a cada modelo objetivo, por lo que sirve como referencia nativa para reproducir las puntuaciones del estudio y comparar métodos de portabilidad de ajuste.

El modelo tiene 8.030.261.248 parámetros (8,03 mil millones) en formato completo, sin mezcla de expertos, y se distribuye en safetensors en bfloat16. No es un producto conversacional: el propio autor indica que su uso previsto es exclusivamente como referencia de benchmark, y que carece de optimización de preferencias, ajuste de seguridad y evaluación de seguridad. La relevancia actual reside en que permite aislar el efecto del ajuste de instrucciones frente al preentrenamiento continuado cuando se comparan modelos de una misma familia.

La arquitectura subyacente es la de Llama 3 (transformer denso con RoPE) heredada de `NousResearch/Meta-Llama-3-8B`, y el contexto de entrenamiento se truncó a 1.024 tokens, aunque la ventana nativa del base es mayor (no confirmada en la información disponible).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3, con RoPE); sin MoE |
| Parámetros totales | 8.030.261.248 (8,03 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento truncó secuencias a 1.024 tokens) |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Meta Llama 3 Community License (`llama3`) |
| Formato de pesos | Safetensors (sharded), con `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`) y aplica un ajuste supervisado completo (full-parameter SFT) con TRL `SFTTrainer` sobre transformers 5.17.0. Los datos son la mezcla SFT de Tulu 3 publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), barajada con semilla 0: se tomaron las primeras 300.000 conversaciones que terminan en turno de asistente y con como máximo 6.000 caracteres; tras eliminar las que no dejaban tokens de respuesta dentro del límite de longitud, se usaron 297.625. El formato emplea la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` y calcula la pérdida únicamente sobre los tokens de respuesta, con secuencias truncadas a 1.024 tokens.

La optimización consistió en una época (9.301 pasos de optimizador), batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0, learning rate pico de 5e-6, 10 pasos de calentamiento y decaimiento lineal a cero durante toda la ejecución. Se entrenó en una NVIDIA H200 por ejecución, con pesos en float32 y autocast en bfloat16, checkpointing de gradiente y semillas de entrenamiento y de datos en 0. La versión publicada es una copia en bfloat16 de los pesos float32 (redondeo al par más cercano, el mismo que aplica vLLM al cargar pesos float32 en bfloat16). Esta es la segunda de dos ejecuciones de la receta sobre el base de Llama 3, en clústeres distintos; la primera es `matched-ports-anon/Llama-3-8B-donor-B-300k-ro`. Respecto a la receta principal (repositorios `-100k`), esta usa el triple de datos y pérdida solo en tokens de respuesta. No se aplicó RLHF, DPO ni ajuste de seguridad.

## Capacidades

- Generación de texto conversacional en formato de chat (plantilla de `NousResearch/Meta-Llama-3-8B-Instruct`).
- Ajuste de instrucciones mediante SFT completo sobre 297.625 conversaciones de la mezcla Tulu 3.
- Capacidad de servir como referencia nativa ("donor") para reproducir las puntuaciones del benchmark y para analizar diferencias de pesos entre ejecuciones emparejadas.
- Compatible con carga mediante transformers 5.x (la configuración usa `rope_parameters` y `dtype`) y con vLLM.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe no evaluada; los datos de entrenamiento son mayoritariamente en inglés.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproducción de resultados del benchmark: cargar el checkpoint con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y decodificación greedy para obtener las puntuaciones de referencia del donante y compararlas con las de los modelos portados.
- Evaluación de métodos de portabilidad de ajuste: usar este modelo como referencia nativa al puntuar un método de portado, de modo que la comparación se haga frente al modelo realmente entrenado y no solo frente al base.
- Análisis de diferencias de pesos: comparar los tensores de este checkpoint con los de `NousResearch/Meta-Llama-3-8B` para estudiar la magnitud y estructura del "chat vector" que el benchmark traslada.
- Estudio de reproducibilidad entre clústeres: contrastar esta segunda ejecución con `matched-ports-anon/Llama-3-8B-donor-B-300k-ro` para medir la variabilidad del entrenamiento entre entornos de cómputo.
- Investigación sobre ajuste supervisado con pérdida enmascarada: emplear la receta documentada (pérdida solo en tokens de respuesta, truncado a 1.024 tokens) como línea base reproducible para experimentos de SFT en modelos de 8B.
- Benchmarking de infraestructura de inferencia: servir el modelo con vLLM en bfloat16 para medir latencia y throughput de un modelo denso de 8B como referencia interna, siempre dentro del alcance de benchmark.
- Validación de plantillas de chat: comprobar el comportamiento del modelo con `chat_template.jinja` frente a la plantilla fijada del benchmark (`chat_template_commit` en `targets.json`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que el donante, puntuado como si fuera un portado, actúa como línea base trivial en el benchmark (`examples/donor_alone`, receta principal), cuyas cuotas por objetivo se imprimen allí.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB solo para pesos (8,03 mil millones de parámetros × 2 bytes), más memoria para caché KV y activaciones; el tamaño del repositorio es de 16,1 GB.
- GPU recomendadas: NVIDIA H200 (empleada en el entrenamiento), A100 u H100 para servir en bfloat16 con margen amplio; también cabe en GPUs de consumo con 24 GB o más si se cuantiza o se reduce el contexto.
- Cabe en GPU de consumo: con 24 GB (por ejemplo, RTX 4090) en bfloat16 ajustando el tamaño de lote y la longitud de contexto; en configuraciones de 16 GB requeriría cuantización, no publicada por el autor.
- Opciones de despliegue: vLLM (versión usada en el benchmark: 0.31.0), transformers 5.x y text-generation-inference (etiqueta `text-generation-inference` en el Hub); no se documentan GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-donor-B-300k-ro-run2 | 8,03 mil millones | No disponible (entrenado con truncado a 1.024 tokens) | Sin benchmarks publicados; referencia del benchmark | Meta Llama 3 Community License | Hugging Face (`matched-ports-anon`) |
| NousResearch/Meta-Llama-3-8B | 8,03 mil millones | No disponible en la información proporcionada | No disponible | Meta Llama 3 Community License | Hugging Face (`NousResearch`) |
| matched-ports-anon/Llama-3-8B-donor-B-300k-ro | 8,03 mil millones | No disponible | No disponible | Meta Llama 3 Community License | Hugging Face (`matched-ports-anon`) |
| NousResearch/Meta-Llama-3-8B-Instruct | 8,03 mil millones | No disponible en la información proporcionada | No disponible | Meta Llama 3 Community License | Hugging Face (`NousResearch`) |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor desaconseja explícitamente su uso como asistente o en cualquier producto, así como en aplicaciones médicas, legales o financieras.
- Solo recibió ajuste supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: en el artículo, reentrenar con otra semilla movió IFEval hasta 3,2 puntos.
- Volatilidad de evaluación: volver a puntuar el mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; las comparaciones deben hacerse dentro de un mismo trabajo de puntuación.
- La receta incluye Persona-IF, diseñada para los tipos de restricción que evalúa IFEval, por lo que se espera una mejora en IFEval; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en otros idiomas ni en dominios distintos de las tareas reportadas.
- La plantilla `chat_template.jinja` incluida es la guardada con el tokenizador en el momento del entrenamiento, mientras que el benchmark puntuó con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado.
- Los pesos publicados son una copia en bfloat16; los pesos float32 no se han publicado, por lo que las diferencias respecto a estos son las del redondeo a bfloat16.
- Restricciones de licencia: se distribuye bajo la Meta Llama 3 Community License como derivado de Meta Llama 3, con las obligaciones y términos de uso aceptable de dicha licencia.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Modelo base (Instruct, para la plantilla de chat): https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct
- Primera ejecución de la receta: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro
- Conjunto de datos: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo (revisión anónima): no disponible (no se proporciona URL en la información recibida)
