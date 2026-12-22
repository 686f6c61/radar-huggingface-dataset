# indxr0101/llm-lora_stage_1

## Resumen

`indxr0101/llm-lora_stage_1` es un adaptador LoRA (PEFT) entrenado mediante SFT (supervised fine-tuning) sobre el modelo base `TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T`. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo, y está etiquetado con `peft`, `lora`, `sft`, `transformers` y `trl`. La librería declarada es PEFT y el pipeline es `text-generation`.

El modelo base TinyLlama es un transformer decoder-only de 1.100 millones de parámetros derivado de Llama 2, con una ventana de contexto de 2.048 tokens y entrenado sobre aproximadamente 3 billones de tokens. El adaptador se presenta como una primera etapa ("stage_1") de ajuste, presumiblemente parte de un pipeline experimental del autor.

La relevancia práctica es limitada: se trata de un adaptador sin model card cumplimentada (todos los campos figuran como "[More Information Needed]"), sin licencia declarada, sin idiomas especificados, con 0 descargas y 0 likes. Debe considerarse un artefacto experimental reproducible solo si se dispone del modelo base y de la configuración de PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de TinyLlama-1.1B) + adaptador LoRA |
| Parametros totales | 1.100 millones en el modelo base; parametros del adaptador no disponibles (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (valor del modelo base TinyLlama; no confirmado en el adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles (el base TinyLlama esta orientado principalmente a ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.22.0 |
| Modelo base | TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T |

## Arquitectura y entrenamiento

El adaptador se aplica sobre TinyLlama-1.1B-intermediate-step-1431k-3T, un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion multi-cabeza con RoPE y sin sesgo en las capas lineales. El checkpoint base citado corresponde a un paso intermedio del entrenamiento de TinyLlama (alrededor de 1.431.000 pasos), no al checkpoint final, lo que implica que el modelo subyacente puede tener una calidad inferior a la version publicada final.

El adaptador se ha entrenado con SFT usando las librerias `transformers` y `trl`, segun las etiquetas del repositorio. No se especifican el dataset, el numero de pasos, la tasa de aprendizaje, el rango LoRA, los modulos objetivo ni la precision de entrenamiento: la model card deja todos esos campos como "[More Information Needed]". Tampoco hay informacion sobre RLHF, DPO o tecnicas de decodificacion especulativa. Se desconoce si el adaptador se ha fusionado con el base o si debe cargarse por separado mediante `PeftModel`.

## Capacidades

- Generacion de texto autoregresiva en el idioma predominante del modelo base (ingles), condicionada por el ajuste SFT del adaptador.
- Razonamiento basico y respuesta a instrucciones, en la medida en que el SFT lo haya introducido (no verificable sin datos de entrenamiento).
- Generacion de codigo y matematicas: capacidad limitada por el tamano del modelo base (1,1B) y no documentada para este adaptador.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el base TinyLlama esta entrenado mayoritariamente en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Prototipado de pipelines PEFT: cargar el adaptador con `PeftModel.from_pretrained` sobre TinyLlama-1.1B para validar el flujo de entrenamiento SFT con TRL en entornos de desarrollo.
- Experimentos academicos de ajuste eficiente: usar el adaptador como referencia de una etapa intermedia ("stage_1") dentro de una comparativa de estrategias LoRA frente a fine-tuning completo.
- Generacion de texto en entornos con recursos muy limitados: al apoyarse en un modelo de 1,1B, puede ejecutarse en CPU o en GPU consumer con cuantizacion del base, siempre que la calidad del adaptador sea aceptable.
- Evaluacion de reproducibilidad: servir como caso de estudio de artefactos sin documentar (licencia, datos y metricas ausentes) en auditorias de modelos open source.
- Filtrado y generacion de texto corto en tareas de bajo riesgo (etiquetado preliminar, borradores), donde los errores se revisan manualmente.
- Base para un segundo stage de ajuste: al ser un adaptador LoRA, puede combinarse o continuarse con nuevos adaptadores en pipelines de entrenamiento incremental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp16 requiere aproximadamente 2,2 GB de pesos; con cuantizacion de 4 bits (GGUF Q4) baja a alrededor de 0,7-1 GB. El adaptador anade una cantidad marginal de memoria (decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; para cuantizacion 4 bits basta con 2 GB. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque en estas dos ultimas el modelo queda muy infrautilizado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650 4 GB en adelante) y tambien en CPU.
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador; para inferencia optimizada, fusionar el adaptador con el base (`merge_and_unload`) y convertir a GGUF para llama.cpp u Ollama; vLLM y TGI son compatibles tras la fusion, aunque el modelo es demasiado pequeno para aprovechar su throughput.
- Latencia y throughput estimados: no disponibles. En una RTX 4090, un modelo de 1,1B en fp16 suele superar los 100 tokens/s, pero es una estimacion general del base y no un dato publicado para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| indxr0101/llm-lora_stage_1 | 1,1B (base) + LoRA | 2.048 (base) | No disponible | HF, 0 descargas | Adaptador sin documentar |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1B | 2.048 | Apache 2.0 | HF, ampliamente usado | Base oficial con SFT + DPO documentado |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 | Llama 3.2 Community License | HF, ampliamente usado | Contexto mucho mayor y mejor calidad |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | HF, ampliamente usado | Multilingue y con soporte de tool calling |

## Limitaciones y advertencias

- Model card sin cumplimentar: licencia, datos de entrenamiento, hiperparametros, idiomas y metricas figuran como "[More Information Needed]". No es apto para produccion sin una evaluacion propia.
- Licencia no disponible: no puede asumirse uso comercial; el modelo base TinyLlama es Apache 2.0, pero el adaptador no declara terminos.
- Riesgo de alucinacion elevado: el modelo base de 1,1B entrenado en un checkpoint intermedio tiene capacidad limitada de factualidad y de seguir instrucciones complejas.
- Contexto corto (2.048 tokens en el base): inadecuado para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Idioma: el base esta orientado al ingles; el rendimiento en castellano sera previsiblemente pobre y no esta documentado.
- Sesgos: no hay analisis de sesgos del adaptador; hereda los del corpus de entrenamiento de TinyLlama (mayoritariamente web en ingles).
- Reproducibilidad: al ser un adaptador PEFT, requiere el modelo base exacto (`TinyLlama-1.1B-intermediate-step-1431k-3T`) y la version de PEFT 0.22.0 para cargarse correctamente.
- Sin senales de uso comunitario (0 descargas, 0 likes): no hay evidencia externa de su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/indxr0101/llm-lora_stage_1
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T
- Paper de TinyLlama: https://arxiv.org/abs/2401.02385
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de PEFT (referenciado en tags, arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
