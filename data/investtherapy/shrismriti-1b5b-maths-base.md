# investtherapy/shrismriti-1b5b-maths-base

## Resumen

shrismriti-1b5b-maths-base es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen2.5-Math-1.5B, publicado por el usuario investtherapy bajo el identificador investtherapy/shrismriti-1b5b-maths-base. Se trata de un modelo de generacion de texto orientado a matematicas, derivado de la familia Qwen2.5-Math, que a su vez es una especializacion matematica de Qwen2.5. El entrenamiento se realizo con la libreria TRL (version 0.29.1) sobre la base de Transformers 5.26.0, lo que lo situa en el ecosistema estandar de Hugging Face.

El modelo cuenta con 1.543.714.304 parametros (aproximadamente 1,54 mil millones), lo que lo convierte en un modelo compacto apto para inferencia en hardware de consumo. La arquitectura subyacente es Qwen2, un transformer decoder-only con atencion por ventanas deslizantes y RoPE, heredada del modelo base. El contexto nativo de Qwen2.5-Math-1.5B es de 4.096 tokens, ampliable mediante YaRN, aunque la model card no documenta configuracion adicional al respecto.

La relevancia de este modelo es limitada pero concreta: se trata de un ajuste fino de nicho, con cero descargas y cero likes en el momento de la consulta, sin model card detallada (no especifica dataset, hiperparametros ni evaluacion). Su interes principal es como ejemplo de pipeline SFT con TRL sobre un modelo matematico pequeno, y como base para experimentacion con tecnicas de ajuste supervisado en dominios cientificos. No debe confundirse con un modelo de produccion validado: la ausencia de benchmarks y de documentacion de entrenamiento lo situa en la categoria de checkpoint experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), atencion con ventana deslizante y RoPE |
| Parametros totales | 1.543.714.304 (aprox. 1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens nativos (heredado de Qwen2.5-Math-1.5B; ampliable con YaRN, no documentado en esta ficha) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de transformers (int8, int4 via bitsandbytes) y con conversion a GGUF |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multilingue, pero el ajuste fino no documenta idiomas) |
| Licencia | no disponible (la model card indica "licence: license" sin especificar; el modelo base Qwen2.5-Math-1.5B es Apache-2.0) |
| Formato de pesos | safetensors |
| Tamano del repo | 55,6 GB |
| Libreria | transformers |
| Framework de entrenamiento | TRL 0.29.1, Transformers 5.26.0, PyTorch 2.15.0, Datasets 5.2.0, Tokenizers 0.23.3 |
| Tipo de entrenamiento | SFT (supervised fine-tuning) |
| Modelo base | Qwen/Qwen2.5-Math-1.5B |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Math-1.5B: un transformer decoder-only con 1,54 mil millones de parametros, atencion multi-cabeza con query/key/value bias, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Qwen2.5-Math incorpora ademas un tokenizador adaptado a expresiones matematicas y un preentrenamiento orientado a razonamiento numerico y resolucion de problemas. El contexto nativo es de 4.096 tokens.

El ajuste fino se realizo mediante SFT con TRL, segun la model card. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni hiperparametros (learning rate, batch size, epochs). La model card solo indica el framework y las versiones, y el nombre interno del checkpoint es "soup_maths_output_base", lo que sugiere un proceso de model soup o mezcla de checkpoints, aunque no se detalla. No hay innovaciones tecnicas documentadas mas alla del propio pipeline SFT estandar.

## Capacidades

- Generacion de texto y razonamiento matematico: hereda del modelo base Qwen2.5-Math la capacidad de resolver problemas aritmeticos, algebraicos y de razonamiento paso a paso.
- Generacion de codigo: el modelo base Qwen2.5 tiene capacidades de codigo; el ajuste fino matematico puede preservarlas parcialmente, aunque no esta documentado.
- Conversacion multi-turno: la model card incluye un ejemplo de pipeline con formato de mensajes (role/content), lo que indica soporte de chat.
- Soporte de tool calling / function calling: no disponible (no documentado; el modelo base Qwen2.5 lo soporta, pero el ajuste fino no lo garantiza).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el razonamiento matematico paso a paso es plausible por herencia del base.
- Capacidades multilingues: no disponible (el base Qwen2.5 es multilingue, pero el ajuste fino no documenta idiomas).
- Capacidades especiales (thinking mode, vision, audio): no disponible; no se documenta ninguna.

## Casos de uso

- Resolucion de problemas matematicos en entornos educativos: el modelo puede generar soluciones paso a paso para ejercicios de algebra y aritmetica, aprovechando el ajuste fino sobre Qwen2.5-Math. Adecuado por su tamano compacto y su especializacion.
- Asistente de estudio offline: al caber en GPU de consumo, puede desplegarse localmente para practicar problemas sin conexion, con contexto de 4.096 tokens suficiente para enunciados y soluciones medias.
- Generacion de explicaciones matematicas en castellano: si el ajuste fino preserva el multilingue del base, puede usarse para explicar procedimientos numericos; requiere validacion previa porque los idiomas no estan documentados.
- Prototipado de pipelines SFT: sirve como referencia para experimentar con TRL y comparar el efecto del ajuste fino sobre un modelo matematico pequeno.
- Extraccion y formateo de expresiones matematicas: puede emplearse para convertir enunciados en notacion LaTeX o pasos intermedios, util en herramientas de edicion cientifica.
- Base para ajustes posteriores (DPO, RLHF): al ser un checkpoint SFT pequeno, es un punto de partida economico para experimentos de alineamiento en dominio matematico.
- Evaluacion de tecnicas de cuantizacion: su tamano permite probar int8/int4 y medir degradacion en tareas aritmeticas con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, GSM8K, HumanEval ni ninguna otra metrica, y no se aportan comparaciones con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos (1,54 B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 4-5 GB para contexto corto.
- VRAM estimada en int8: aproximadamente 1,6 GB para pesos; en torno a 2,5-3 GB con overhead.
- VRAM estimada en int4: aproximadamente 0,8 GB para pesos; en torno a 1,5-2 GB con overhead.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB e incluso en GPUs de 8 GB con cuantizacion int8.
- Opciones de despliegue: transformers (pipeline nativo), vLLM, TGI (el modelo tiene tag text-generation-inference), llama.cpp/Ollama tras conversion a GGUF, y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| shrismriti-1b5b-maths-base | 1,54 B | 4.096 | no disponible | Hugging Face (0 descargas) | Ajuste SFT de nicho, sin benchmarks |
| Qwen/Qwen2.5-Math-1.5B | 1,54 B | 4.096 (ampliable YaRN) | Apache-2.0 | Hugging Face (ampliamente usado) | Modelo base, con benchmarks publicados por Qwen |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache-2.0 | Hugging Face | Base generalista con contexto mayor y alineamiento instruct |
| DeepSeek-Math-1.3B | 1,3 B | 4.096 | no disponible (verificar) | Hugging Face | Alternativa matematica de tamano similar |

La comparativa se limita a datos de parametros y contexto; no hay benchmarks del modelo ajustado que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Ausencia total de documentacion de entrenamiento: no se especifican dataset, hiperparametros ni criterios de seleccion, lo que impide reproducir o auditar el ajuste.
- Sin benchmarks publicados: no hay evidencia de mejora sobre el modelo base; el ajuste fino podria degradar capacidades generales.
- Licencia no disponible: la model card indica "licence: license" sin especificar; no se puede confirmar el uso comercial. El modelo base es Apache-2.0, pero el ajuste fino no hereda automaticamente esa licencia de forma explicita.
- Idiomas no documentados: no se garantiza soporte de castellano ni de otros idiomas; el ajuste fino podria haber reducido el multilingue del base.
- Riesgo de alucinacion: como todo modelo generativo pequeno, puede producir pasos matematicos incorrectos con apariencia de correccion; requiere verificacion.
- Contexto limitado a 4.096 tokens: insuficiente para problemas muy largos o conversaciones extensas sin truncado.
- Cero descargas y cero likes: no hay validacion de la comunidad; tratar como checkpoint experimental.
- Tamano del repo de 55,6 GB: inusualmente grande para 1,54 B parametros en safetensors (los pesos FP16 ocuparian unos 3 GB), lo que sugiere la presencia de multiples checkpoints u otros artefactos; conviene revisar los archivos antes de descargar.
- Sin garantias de soporte de tool calling ni de agentes: no documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/investtherapy/shrismriti-1b5b-maths-base
- Modelo base Qwen2.5-Math-1.5B: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Repositorio TRL: https://github.com/huggingface/trl
- Documentacion de TRL (SFT): https://huggingface.co/docs/trl
- Repositorio Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
