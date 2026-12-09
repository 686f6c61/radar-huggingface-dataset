# aldair166/qwen3.5-2.8b-qlora

## Resumen

`aldair166/qwen3.5-2.8b-qlora` es un adaptador LoRA (entrenado con QLoRA y SFT) publicado por el usuario aldair166 sobre su propio modelo base `aldair166/qwen3.5-2.8b`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador en formato PEFT que debe cargarse junto con el modelo base para funcionar. El nombre interno que aparece en la model card es `qwen35-thinking-qlora-continue`, lo que sugiere un ajuste orientado a razonamiento con etiquetas think, aunque la model card no documenta el dataset ni los objetivos concretos del entrenamiento.

El repositorio tiene un tamano de 4,4 GB y declara 80.863.232 parametros en el fichero safetensors, un dato coherente con un adaptador LoRA de rango moderado sobre un modelo base de aproximadamente 2,8 mil millones de parametros. El pipeline declarado es text-generation y la libreria es PEFT, con soporte adicional de GGUF segun las etiquetas del repositorio.

La relevancia de esta ficha es limitada pero real: se trata de un ejemplo de fine-tuning comunitario de bajo coste sobre un modelo pequeno, util para quienes quieran evaluar adaptadores LoRA de razonamiento en entornos con recursos restringidos. La ausencia de documentacion sobre datos de entrenamiento, licencia e idiomas obliga a tratar el modelo con cautela en cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only; arquitectura del adaptador no detallada, modelo base no verificado |
| Parametros totales | 80.863.232 (pesos del adaptador, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | QLoRA en entrenamiento; el repo incluye etiqueta GGUF, sin detallar variantes |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (segun etiquetas) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT con TRL sobre el modelo base `aldair166/qwen3.5-2.8b`. El entrenamiento se realizo en modalidad QLoRA, es decir, con el modelo base cuantizado en 4 bits y los adaptadores en precision superior, una tecnica habitual para reducir requisitos de VRAM en fine-tuning. Las versiones de framework declaradas son PEFT 0.21.2, TRL 1.14.2, Transformers 5.19.0, PyTorch 2.10.0+cu128, Datasets 5.1.0 y Tokenizers 0.23.2.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, el rango y alpha del adaptador, ni si hubo fases de RLHF o DPO. El sufijo "thinking" en el nombre del modelo y la referencia a etiquetas think en la nomenclatura sugieren un ajuste orientado a cadenas de razonamiento, pero no hay evidencia documentada en la model card. Tampoco se detalla si el adaptador se fusiono con el modelo base en alguna de las variantes publicadas.

## Capacidades

- Generacion de texto conversacional en formato chat, segun el ejemplo de `pipeline` con lista de mensajes con rol `user`.
- Razonamiento potencialmente extendido mediante etiquetas think, inferido del nombre del modelo pero no documentado.
- Fine-tuning especifico de estilo o dominio, aunque el dataset de SFT no se describe.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: el adaptador se puede cargar sobre el modelo base de 2,8B en una GPU de consumo y usarse para experimentar con respuestas de estilo razonado sin infraestructura dedicada.
- Investigacion sobre fine-tuning QLoRA: sirve como caso de estudio reproducible de un pipeline TRL/PEFT con versiones concretas de framework, util para comparar configuraciones de entrenamiento.
- Evaluacion de adaptadores de razonamiento: permite probar si el ajuste con etiquetas think mejora tareas de razonamiento en un modelo pequeno, comparando contra el modelo base sin adaptador.
- Generacion de texto en entornos con VRAM limitada: al ser un adaptador sobre un modelo de 2,8B, cabe en GPUs consumer de 8-12 GB con cuantizacion, adecuado para demos locales.
- Base para nuevos fine-tunings: el adaptador puede servir como punto de partida para SFT adicional sobre dominios especificos, ya que el formato PEFT facilita la composicion de adaptadores.
- Experimentacion con despliegue GGUF: la etiqueta GGUF del repositorio sugiere la posibilidad de convertir y ejecutar el modelo en llama.cpp u Ollama para pruebas de inferencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo base de ~2,8B en precision completa (FP16) se requieren aproximadamente 5,6 GB solo para pesos, mas overhead de KV cache; en cuantizacion 4 bits el modelo base ronda los 1,5-2 GB, a lo que se suma el adaptador.
- GPU recomendadas: no documentadas por el autor. Por tamano, el modelo base es viable en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100; las GPU de datacenter no son necesarias.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers con PEFT (carga del adaptador), llama.cpp/Ollama si la variante GGUF es valida, vLLM y TGI solo si se fusiona el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| aldair166/qwen3.5-2.8b-qlora | 80,8M (adaptador) | no disponible | no disponible | safetensors, GGUF | Adaptador LoRA comunitario, sin benchmarks |
| Qwen2.5-3B (referencia de la familia Qwen) | ~3B | 32K (segun version) | Apache 2.0 en la mayoria de variantes | safetensors, GGUF | Modelo completo con documentacion y benchmarks publicos |
| Llama 3.2 3B | ~3B | 128K | Llama 3.2 Community License | safetensors, GGUF | Modelo completo con evaluaciones publicadas |
| Phi-3.5-mini | ~3,8B | 128K | MIT | safetensors, GGUF | Modelo completo con benchmarks publicados |

La comparacion es aproximada: el modelo de esta ficha es un adaptador, no un modelo completo, y su modelo base no esta verificado como derivado oficial de la familia Qwen a pesar del nombre.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base `aldair166/qwen3.5-2.8b`, cuya procedencia y licencia no estan documentadas.
- Licencia no disponible: no se puede confirmar el uso comercial; la model card incluye un campo de licencia vacio.
- Idiomas no declarados: no hay garantia de comportamiento multilingue ni de calidad en castellano.
- Dataset de entrenamiento no documentado: imposible evaluar sesgos, contaminacion o cobertura del SFT.
- Riesgo de alucinacion: inherente a modelos de ~2,8B, agravado por la falta de evaluaciones.
- Contexto no confirmado: la longitud de contexto efectiva depende del modelo base y no se especifica.
- Repositorio con muy poca traccion (24 descargas, 0 likes) y sin mantenimiento documentado; la fecha de creacion indicada (2026) resulta anomala y conviene verificarla en la plataforma.
- El ejemplo de la model card usa `model="None"`, por lo que no es ejecutable tal cual; hay que sustituirlo por la ruta del adaptador y del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aldair166/qwen3.5-2.8b-qlora
- Modelo base: https://huggingface.co/aldair166/qwen3.5-2.8b
- Repositorio TRL: https://github.com/huggingface/trl
- Paper de LoRA: no disponible en la informacion proporcionada
- Paper de QLoRA: no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible
