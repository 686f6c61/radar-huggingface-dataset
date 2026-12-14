# Jaime369/miu-alma-7b

## Resumen

miu-alma-7b es un adaptador LoRA publicado por el usuario Jaime369 sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) mediante PEFT y TRL que se distribuye como pesos de adaptador en formato safetensors, con un tamano de repositorio de aproximadamente 0,2 GB, coherente con un adaptador LoRA y no con un modelo completo de 7B.

El modelo hereda del base la arquitectura transformer decoder-only de Qwen2.5, con 7.600 millones de parametros aproximadamente y una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 en la familia Qwen2.5). Sin embargo, la model card publicada es la plantilla por defecto de Hugging Face sin rellenar: no documenta datos de entrenamiento, hiperparametros, licencia, idiomas ni evaluacion.

Su relevancia es limitada en el estado actual: cero descargas, cero likes y una ficha tecnica vacia hacen imposible verificar que el ajuste fino aporte mejoras medibles sobre el modelo base. Para cualquier evaluacion practica conviene partir de Qwen2.5-7B-Instruct y tratar este adaptador como un experimento no documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) con adaptador LoRA |
| Parametros totales | ~7.600 millones en el modelo base; el adaptador LoRA ocupa ~0,2 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-7B-Instruct (no confirmado para el adaptador) |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite GPTQ, AWQ, GGUF y bitsandbytes |
| Idiomas soportados | no disponibles en la model card; el base Qwen2.5 soporta 29 idiomas |
| Licencia | no disponible (la del base Qwen2.5-7B-Instruct es Apache 2.0, pero el adaptador no la declara) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atención de consulta agrupada (GQA), RoPE y normalización RMSNorm. El repositorio declara el uso de PEFT 0.22.0, TRL y la técnica LoRA con ajuste fino supervisado (SFT). No se especifican rango del adaptador, alpha, capas objetivo, tasa de aprendizaje, numero de pasos ni composicion del dataset de entrenamiento.

La model card no aporta informacion sobre el corpus utilizado, si hubo etapas de RLHF o DPO posteriores, ni sobre innovaciones tecnicas adicionales. Al ser un adaptador, todas las capacidades arquitectonicas (atención, contexto, tokenizador, tool calling) provienen integramente del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas a nivel del modelo base; no hay evidencia de mejora por el adaptador.
- Soporte de tool calling y function calling segun el formato de Qwen2.5-Instruct.
- Capacidad de agentes y razonamiento multi-paso limitada por el base.
- Multilingue segun el base (29 idiomas), no verificado en el adaptador.
- No se declaran capacidades especiales adicionales (vision, audio, modo thinking) en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de ajustes finos: cargar el adaptador junto al base para medir si el SFT aporta mejoras en una tarea concreta antes de adoptarlo.
- Prototipado de asistentes conversacionales en entornos de investigacion, aprovechando el contexto de 32.768 tokens del base para dialogos largos.
- Experimentacion academica con PEFT: sirve como ejemplo de pipeline TRL + LoRA sobre Qwen2.5 para estudiar reproducibilidad.
- Generacion de codigo en cuadernos de prueba, siempre comparando contra el base sin adaptador para descartar regresiones.
- Base para nuevos ajustes: el adaptador puede combinarse con otros LoRA o servir de punto de partida en experimentos de merging.
- Analisis de robustez y sesgos: util para estudiar como un SFT no documentado altera el comportamiento del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluacion alguna y no existe evidencia de que el adaptador mejore las metricas del modelo base Qwen2.5-7B-Instruct.

## Requisitos de hardware

- Inferencia del base en bf16: aproximadamente 15-16 GB de VRAM, mas el adaptador (0,2 GB).
- Cuantizacion 8 bits: ~8 GB de VRAM; cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4): ~4,5-5 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090, RTX 4080 o RTX 4060 Ti 16 GB para cuantizacion 4-8 bits.
- Cabe en GPU de consumo con cuantizacion; en bf16 requiere al menos 16 GB.
- Despliegue: vLLM, TGI, llama.cpp u Ollama para el base cuantizado; el adaptador LoRA se carga con PEFT o se fusiona con merge_and_unload antes de exportar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| miu-alma-7b (adaptador) | ~7,6B (base) | 32.768 (base) | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct | ~7,6B | 32.768 (hasta 131.072) | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community | Hugging Face, ampliamente usado |
| Mistral 7B Instruct v0.3 | 7,2B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |

El adaptador no aporta ventajas verificables frente al base ni frente a las alternativas; su unico diferenciador seria el ajuste fino, que no esta documentado ni evaluado.

## Limitaciones y advertencias

- Model card sin rellenar: no hay informacion sobre datos, hiperparametros ni evaluacion, lo que impide auditar el ajuste.
- Licencia no declarada: el uso comercial es incierto aunque el base sea Apache 2.0; conviene verificar con el autor.
- Riesgo de alucinacion y sesgos heredado del base Qwen2.5, sin mitigaciones documentadas.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- El adaptador debe cargarse junto al base Qwen2.5-7B-Instruct; no es un modelo autonomo.
- Idiomas y contexto no confirmados para el adaptador; asumir los del base es una suposicion razonable pero no verificada.
- No apto para produccion sin una evaluacion previa contra el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Jaime369/miu-alma-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de referencia sobre impacto ambiental citado en la card: https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
