# DDXwild/qwen3-1.7b-gym-lora

## Resumen

DDXwild/qwen3-1.7b-gym-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario DDXwild sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por Alibaba Qwen. Se trata de un ajuste fino supervisado (SFT) mediante la librería TRL y empaquetado con PEFT 0.22.0, orientado a generación de texto conversacional. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo, por lo que requiere descargar por separado el checkpoint base de Qwen3-1.7B para poder ejecutarse.

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, con aproximadamente 1.700 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN en la familia Qwen3). El adaptador añade un número reducido de parámetros entrenables sobre las capas del modelo base, lo que permite un despliegue ligero en GPUs de consumo.

La relevancia de esta ficha es limitada: la model card está prácticamente vacía (todos los campos marcados como "More Information Needed"), el repositorio no tiene descargas ni likes, y el nombre "gym" sugiere un ajuste orientado a un dominio concreto no documentado. Se trata, por tanto, de un artefacto experimental sin validación pública, útil solo como referencia para quien quiera reproducir o inspeccionar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | ~1.700 millones (modelo base); rango del adaptador no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base (no confirmado para el adaptador) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite bf16, fp16, int8 e int4 (GGUF/AWQ/GPTQ en el ecosistema Qwen) |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen3 soporta más de 100 idiomas |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer decoder-only denso con atención de múltiples cabezas con consultas agrupadas (GQA) y activaciones SwiGLU, entrenado por Alibaba Qwen. El adaptador LoRA congela los pesos base e inserta matrices de bajo rango en determinadas capas; el repositorio ocupa 0,1 GB, lo que es coherente con un rango moderado y un conjunto limitado de módulos objetivo.

El entrenamiento se realizó con SFT (supervised fine-tuning) usando TRL y PEFT 0.22.0. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, los hiperparámetros (rango, alpha, dropout, learning rate), ni si hubo etapas de RLHF/DPO. El sufijo "gym" del identificador sugiere un ajuste sobre datos de dominio (posiblemente fitness o gimnasio), pero no hay documentación que lo confirme. Tampoco se documentan innovaciones técnicas adicionales más allá del propio esquema LoRA.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3-1.7B.
- Razonamiento y matemáticas básicas a nivel de modelo de 1,7B (capacidad limitada por el tamaño).
- Generación de código y soporte de tool calling, si el adaptador no ha degradado estas capacidades del base (no verificado).
- Capacidades multilingües del modelo base (más de 100 idiomas), presumiblemente conservadas aunque no documentadas.
- Modo "thinking" del modelo base Qwen3 (etiquetas think), posiblemente alterado por el ajuste SFT.
- No se documentan capacidades de visión, audio ni agentes multi-paso específicas del adaptador.

## Casos de uso

- Experimentación con fine-tuning: el adaptador sirve como ejemplo reproducible de un pipeline SFT con TRL y PEFT sobre Qwen3-1.7B, útil para desarrolladores que quieran replicar la receta.
- Prototipado de asistentes de dominio: si "gym" alude a fitness, podría emplearse en demos de chatbot especializado, aunque sin validación pública del comportamiento.
- Investigación sobre adaptadores ligeros: permite estudiar cómo un LoRA de 0,1 GB modifica el comportamiento conversacional de un modelo de 1,7B.
- Despliegue en GPU de consumo: al combinarse con el base en cuantización 4 bits, cabe en GPUs de 8-12 GB para pruebas locales.
- Evaluación comparativa de adaptadores: útil como punto de referencia en estudios sobre degradación de capacidades tras SFT.
- Docencia y formación: ejemplo didáctico de publicación de adaptadores PEFT en Hugging Face y de fusión con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~4 GB en bf16/fp16 para el modelo base fusionado con el adaptador; ~1,5-2 GB en cuantización 4 bits (más overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4 bits; 12 GB o más en bf16.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), llama.cpp/Ollama (requiere fusionar el adaptador y convertir a GGUF), vLLM (soporte de adaptadores LoRA), TGI.
- Latencia y throughput: no disponibles; para un modelo de 1,7B en una RTX 4090 se espera un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DDXwild/qwen3-1.7b-gym-lora | ~1,7B (base) + LoRA | 32.768 (base) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1,7B | 32.768 | Apache 2.0 (según Qwen3) | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Hugging Face, muy usado |
| Gemma 3 1B IT | 1B | 32.000 | Gemma Terms of Use | Hugging Face, muy usado |

La comparación directa es desfavorable para el adaptador: carece de licencia declarada, documentación y métricas, mientras que los modelos base y alternativas cuentan con licencias claras y evaluaciones públicas.

## Limitaciones y advertencias

- Model card vacía: sin información sobre datos, hiperparámetros ni evaluación, lo que impide auditar el ajuste.
- Licencia no disponible: no se puede confirmar el uso comercial; además, la licencia del adaptador debe ser compatible con la del modelo base Qwen3.
- Riesgo de alucinación y de degradación de capacidades del base tras el SFT, sin métricas que lo cuantifiquen.
- Sesgos desconocidos: no se documenta la composición del dataset, por lo que no se pueden evaluar sesgos de dominio.
- Idiomas no declarados: el comportamiento multilingüe del adaptador no está verificado.
- Sin descargas ni validación comunitaria: no hay evidencia de que el adaptador funcione correctamente en producción.
- El nombre "gym" sugiere un dominio concreto no documentado; usarlo fuera de ese dominio puede producir respuestas incoherentes.
- Requiere combinar con el modelo base; el repositorio por sí solo no es ejecutable.

## Enlaces

- Hugging Face: https://huggingface.co/DDXwild/qwen3-1.7b-gym-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper de PEFT/LoRA: https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
