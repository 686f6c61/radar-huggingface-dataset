# LucyShashank/grpo-paper_gdpo-qwen2.5-3b-instruct-gsm8k

## Resumen

`LucyShashank/grpo-paper_gdpo-qwen2.5-3b-instruct-gsm8k` es un checkpoint de Qwen2.5-3B-Instruct afinado mediante aprendizaje por refuerzo con verificación de recompensa (RLVR) sobre el conjunto de datos GSM8K, generado automáticamente por el framework GRPO-Composer. El autor del repositorio es LucyShashank y la variante de entrenamiento se identifica como `paper_gdpo`, con soporte de infraestructura `verl` y etiquetado como `grpo-composer`, `rlvr` y `gsm8k`.

El modelo parte de la arquitectura Qwen2 de 3.397.103.616 parámetros en precisión `bfloat16` y se publica como checkpoint fusionado listo para cargar con `transformers` o vLLM. En el momento de la instantánea el entrenamiento estaba en curso (paso 20 de 116), por lo que las métricas publicadas corresponden a un estado intermedio y no a un modelo convergido. Su relevancia es principalmente experimental: documenta la aplicación de GRPO/GDPO a un modelo pequeño de instrucciones para tareas de razonamiento matemático, con registro completo de métricas y estado reanudable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decoder-only), base Qwen2.5-3B-Instruct |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16 fusionado), config.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,4 mil millones de parámetros. Sobre esa base se aplica un proceso de RLVR con el algoritmo GRPO (y la variante identificada como `paper_gdpo` en el nombre del repositorio) usando el preset de datos GSM8K, orientado a reforzar la resolución de problemas matemáticos de primaria mediante recompensas verificables.

El entrenamiento se gestiona con GRPO-Composer sobre `verl`. La instantánea publicada corresponde al paso 20 de 116, con métricas registradas como `actor/entropy` = 0,286654, `actor/kl_loss` = 0,135889, `actor/pg_loss` = 0,0467843, `actor/reg_term` = 0,0679443, `critic/score/mean` = 0,669922 y `response_length/mean` = 274,92 tokens. El repositorio incluye `training_metrics.csv` con el histórico completo de entrenamiento y validación, así como el directorio `_composer_resume/` con el estado del dataloader (`data.pt`) y del planificador/RNG (`extra_state*.pt`) para reanudar el entrenamiento a mitad de época. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó DPO adicional.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matemático orientado a problemas de tipo GSM8K, reforzado mediante RLVR.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (etiqueta `conversational`).
- Compatibilidad con `text-generation-inference` y endpoints compatibles según los tags del Hub.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación experimental de algoritmos GRPO/GDPO: el checkpoint sirve como referencia reproducible para comparar variantes de RLVR sobre un modelo pequeño, gracias a las métricas por paso y al estado reanudable incluidos en el repositorio.
- Investigación en razonamiento matemático con modelos de 3B: permite estudiar hasta qué punto el RL con recompensas verificables mejora GSM8K en modelos compactos antes de escalar a tamaños mayores.
- Reproducción de experimentos de entrenamiento: el directorio `_composer_resume/` facilita continuar el entrenamiento desde el paso 20 sin reiniciar el dataloader ni el planificador.
- Prototipado de asistentes de resolución de problemas aritméticos en entornos de laboratorio, aprovechando la base instruct de Qwen2.5-3B para mantener formato conversacional.
- Integración en pipelines de inferencia con vLLM o TGI para medir latencia y throughput de un modelo de 3B afinado con RL, como línea base frente al modelo base sin afinar.
- Estudio de estabilidad del entrenamiento RL: las métricas de entropía, KL y pérdida de política publicadas permiten analizar el comportamiento dinámico del algoritmo en las primeras fases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye métricas de entrenamiento (entropía, KL, pérdida de política, recompensa media del crítico y longitud media de respuesta), no evaluaciones finales sobre GSM8K, MMLU u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total según longitud de contexto).
- En cuantización de 8 bits: aproximadamente 3,5-4 GB de VRAM; en 4 bits: alrededor de 2-2,5 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` (carga directa con `AutoModelForCausalLM.from_pretrained`), vLLM y text-generation-inference, según indica la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucyShashank/grpo-paper_gdpo-qwen2.5-3b-instruct-gsm8k | 3,40B | no disponible | RLVR (GRPO/GDPO) sobre GSM8K, paso 20/116 | no disponible | Hugging Face, checkpoint en curso |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | 3,09B | 32.768 tokens (según documentación pública de Qwen2.5) | SFT + RLHF de Qwen | Apache 2.0 (según documentación pública de Qwen2.5) | Hugging Face, modelo estable |
| Modelos de 3B afinados con RL para matemáticas | ~3B | variable | RLVR sobre datasets matemáticos | variable | variable |

La comparación directa con el modelo base es la más informativa: este checkpoint parte de Qwen2.5-3B-Instruct y añade un ajuste RL parcial sobre GSM8K, pero al estar en el paso 20 de 116 no puede considerarse una mejora consolidada frente al base. No se dispone de datos de benchmarks para cuantificar la diferencia.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento está en el paso 20 de 116, por lo que el modelo no ha convergido y su rendimiento puede ser inferior o inestable respecto al modelo base.
- Licencia no disponible: no se especifica la licencia del repositorio, lo que impide confirmar si se permite uso comercial. La licencia del modelo base (Qwen2.5-3B-Instruct) tampoco se indica en la información proporcionada.
- Idiomas no disponibles: no se documenta el soporte multilingüe del checkpoint resultante.
- Sesgos: no se documentan análisis de sesgos; al heredar la base Qwen2.5-3B-Instruct, arrastra los sesgos del modelo original y de GSM8K.
- Riesgo de alucinación: propio de modelos de 3B en tareas matemáticas y de razonamiento; el ajuste RL parcial no garantiza corrección en problemas fuera de la distribución de GSM8K.
- Longitud de contexto: no disponible en la información proporcionada; conviene verificar `config.json` antes de usarlo en producción.
- Uso en producción: no recomendado en su estado actual por tratarse de un checkpoint experimental sin evaluación publicada.
- El repositorio incluye archivos de reanudación (`_composer_resume/`) que incrementan el tamaño del repo (13,6 GB) y no son necesarios para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_gdpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
