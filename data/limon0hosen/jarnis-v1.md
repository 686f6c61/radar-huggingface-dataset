# limon0hosen/Jarnis-v1

## Resumen

Jarnis-v1 es un ajuste fino (fine-tuning) de tipo instruct publicados por el usuario limon0hosen en Hugging Face. El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`, es decir, una versión cuantizada en 4 bits del Qwen2.5-1.5B-Instruct, y se ha entrenado con las herramientas de Unsloth sobre la librería TRL de Hugging Face. El repositorio contiene pesos en formato safetensors, con un tamaño total aproximado de 0,1 GB, y se distribuye bajo licencia Apache 2.0.

Se trata de un modelo pequeño (1.500 millones de parámetros en su versión original) orientado a generación de texto en inglés. La información pública disponible es mínima: no hay descripción de la finalidad del ajuste, datos de entrenamiento, hiperparámetros ni resultados de evaluación. Su relevancia es limitada dentro del ecosistema, ya que las únicas métricas visibles son 0 descargas y 1 like en el momento de redactar esta ficha.

Para evaluar el modelo en un contexto de producción es necesario inspeccionar los archivos del repositorio (configuración y tokenizer) y, preferiblemente, contactar con el autor para conocer el dataset y la metodología empleados. A continuación se recoge toda la información verificable disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del tipo Qwen2 (heredada del modelo base qwen2) |
| Parámetros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct; no confirmado para los pesos finetuneados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el base Qwen2.5-1.5B soporta hasta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantización | No disponible en la información proporcionada; el modelo base de origen era una cuantización en 4 bits (`bnb-4bit`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (también se etiqueta para text-generation-inference y transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2, un transformer decoder-only con normalización RMSNorm, atención con RoPE y sesgo en las proyecciones de query, key y value. El modelo base, Qwen2.5-1.5B-Instruct, fue entrenado por Alibaba con una mezcla de datos de texto en inglés y chino, seguido de ajuste instructivo (SFT) y, presumiblemente, RLHF/DPO, aunque el detalle exacto no está documentado en esta ficha.

El fine-tuning de Jarnis-v1 se realizó utilizando Unsloth, según la propia model card ("This qwen2 model was trained 2x faster with Unsloth"), y la librería TRL de Hugging Face (etiqueta `trl`). No se especifican el número de tokens de entrenamiento, la composición del dataset, los hiperparámetros (learning rate, batch size, epochs), ni si se aplicó algún método de optimización adicional. Tampoco hay información sobre si se mantuvo cuantizado durante el entrenamiento (lo que sería habitual partiendo de un checkpoint bnb-4bit) o si se descomprimió a precisión completa antes de fine-tunear.

## Capacidades

- Generación de texto en inglés: capacidad base heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento, matemáticas y código: capacidades del modelo base, aunque no verificadas específicamente en el ajuste.
- Soporte de tool calling / function calling: el modelo base Qwen2.5 lo soporta, pero no se ha confirmado que el fine-tuning lo preserve.
- Conversación multi-turno: heredada del formato instruct del modelo base.
- No se ha documentado visión, audio ni modo de razonamiento extendido (thinking mode).
- El modelo se podría usar como base para tareas de generación o chat, pero no hay información sobre la tarea específica para la que se ajustó.

## Casos de uso

Los casos de uso son inferidos a partir de las capacidades del modelo base, dado que el autor no documenta la finalidad del ajuste. Se recomienda validar empíricamente cada aplicación antes de llevar el modelo a producción.

- Prototipado rápido de chatbot en inglés: el tamaño reducido (1.5B) permite ejecutar conversaciones sobre hardware modesto, útil para validar prompts y flujos de diálogo antes de escalar a modelos mayores.
- Generación de texto en entornos con recursos limitados: puede ejecutarse en portátiles con GPU consumer o incluso en CPU cuantizado, lo que facilita despliegues en el borde (edge).
- Asistente interno de documentación técnica en inglés: el modelo puede responder preguntas sobre fragmentos de documentación introducidos en el prompt, siempre que se valide la calidad tras el fine-tuning.
- Clasificación y etiquetado de texto en pipelines de datos: tareas como resumen de fragmentos cortos o reformulación de textos para procesos de ETL.
- Base para futuros ajustes (continual fine-tuning): el autor ha publicado un checkpoint funcional sobre el que otros pueden hacer experimentos con Unsloth o TRL sin partir de QoS original.
- Evaluación comparativa de técnicas de fine-tuning: útil como caso de estudio para validar pipelines de entrenamiento 4-bit con Unsloth y TRL.
- Generación de código asistida en contextos educativos, siempre que se revise la salida por posibles errores y por la falta de validación del impacto del fine-tuning en tareas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No hay datos sobre MMLU, HumanEval, GSM8K, MT-Bench, AlpacaEval ni ninguna otra métrica de evaluación. Tampoco se han cuantificado los efectos (positivos o negativos) del fine-tuning respecto al modelo base, por lo que no es posible afirmar si Jarnis-v1 mantiene, mejora o degrada el rendimiento de Qwen2.5-1.5B-Instruct en ninguna tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en fp16 (2 bytes por parámetro × 1.5B + overhead), alrededor de 1.5-2 GB si se carga en 4 bits o 8 bits, y menos de 1 GB en cuantizaciones GGUF Q4 (según el modelo base; el checkpoint publicado puede tener un estado cuantizado o no, dato no confirmado).
- GPU recomendadas: RTX 3060/4060, RTX 3070/4070, RTX 4090, A100, H100 (cualquier GPU con al menos 4 GB de VRAM en fp16 o 2 GB en cuantización de 4 bits).
- Cabe en GPU consumer: sí, en la práctica totalidad de las GPUs consumer modernas con 4 GB o más de VRAM, e incluso en iGPUs con suficiente memoria compartida en cuantizaciones agresivas.
- Opciones de despliegue: transformers (librería original), text-generation-inference (etiqueta presente), vLLM, llama.cpp / Ollama (usando el modelo base cuantizado en GGUF si el ajuste no se ha convertido), Unsloth para inferencia acelerada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jarnis-v1 (limon0hosen) | 1.5B (base) | No documentado | Inglés | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 tokens | Multilingüe (>29 idiomas) | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1.2B | 128.000 tokens | Multilingüe | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | 2.6B | 8.192 tokens | Multilingüe | Gemma Terms of Use | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 tokens | Multilingüe | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no se han documentado análisis de sesgos; el modelo hereda los sesgos de Qwen2.5-1.5B-Instruct y de su dataset de entrenamiento instructivo, y el fine-tuning con datos no publicados puede introducir sesgos adicionales.
- Riesgo de alucinación: modelo de 1.5B con contexto corto o no confirmado, por lo que la alucinación es un riesgo significativo en preguntas factuales o de razonamiento complejo.
- Limitaciones de contexto o idioma: la model card declara únicamente inglés (`en`). No está garantizado el rendimiento multilingüe ni siquiera al nivel del modelo base.
- Restricciones de licencia: licencia Apache 2.0, permisiva para uso comercial, con obligación de mantener avisos de copyright y licencia. Además, al derivar de Qwen2.5-1.5B-Instruct, conviene revisar también las condiciones de la licencia original del modelo base.
- Caveats para producción: el autor no documenta el propósito del ajuste, el dataset, los hiperparámetros, ni las evaluaciones. El modelo tiene 0 descargas y 1 like en el momento de redactar la ficha, lo que sugiere que no ha sido validado por la comunidad. Antes de usarlo en producción es imprescindible evaluar el checkpoint frente al modelo base en la tarea objetivo, comprobar la calidad de las respuestas y verificar el formato de chat y el tokenizer.
- Posible conservación de cuantización: si el fine-tuning partió de un checkpoint `bnb-4bit` y no se de-cuantizó, los pesos podrían seguir en formato cuantizado, lo que limita la precisión y la portabilidad a otros motores de inferencia. Se recomienda inspeccionar `config.json` y los archivos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/limon0hosen/Jarnis-v1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Qwen2.5-1.5B-Instruct (original): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (repositorio): https://github.com/huggingface/trl
- Transformers (repositorio): https://github.com/huggingface/transformers
