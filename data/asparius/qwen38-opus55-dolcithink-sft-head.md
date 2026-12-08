# asparius/qwen38-opus55-dolcithink-sft-head

## Resumen

qwen38-opus55-dolcithink-sft-head es un adaptador LoRA de destilación (distillation) construido sobre el modelo base Qwen/Qwen3.8-27B, publicado por el usuario asparius en Hugging Face. El adaptador se entrena para imitar el comportamiento de un profesor denominado claude-opus-5-5, utilizando el conjunto de datos asparius/dolci-think-sft-opus5.5. La particularidad técnica de esta variante es que, además de las capas LoRA de rango 32, se reentrena la cabeza de salida (lm_head) del modelo, algo que la mayoría de cargadores de LoRA no aplican por defecto.

El modelo resuelve el problema de transferir capacidades de razonamiento y estilo de un profesor propietario a un modelo abierto de 27B parámetros mediante ajuste supervisado (SFT) y destilación. Es relevante porque ilustra una práctica creciente: publicar adaptadores de destilación sobre modelos abiertos, con la advertencia explícita de que el lm_head reentrenado se guarda mediante `modules_to_save` de PEFT y no como deltas de bajo rango, lo que provoca fallos silenciosos en cargadores como el LoRA dinámico de vLLM.

El repositorio ocupa 31,3 GB e incluye el adaptador final en la raíz junto con directorios intermedios `checkpoint-*` para reproducibilidad. La licencia es "other" y no se especifican idiomas soportados ni pipeline en los metadatos. El modelo base es Qwen3.8-27B, del que se heredan arquitectura, contexto y capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r32) sobre transformer Qwen3.8-27B, con lm_head reentrenado |
| Parametros totales | no disponible (adaptador; el base es de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.8-27B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (PEFT, `adapter_model.safetensors` con `modules_to_save`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.8-27B mediante PEFT con LoRA de rango 32, aplicado presumiblemente a las capas de atención y MLP del transformer base. La innovación destacable es que se entrena también la cabeza de salida (lm_head), que se guarda completa dentro de `adapter_model.safetensors` mediante el mecanismo `modules_to_save` de PEFT, en lugar de como matrices `lora_A`/`lora_B`. Esto obliga a fusionar el adaptador con el base (`merge_and_unload`) antes de servir el modelo, ya que los cargadores que solo aplican las matrices de bajo rango ignoran silenciosamente la cabeza reentrenada.

El entrenamiento es una destilación supervisada (SFT) desde un profesor denominado claude-opus-5-5, usando el dataset asparius/dolci-think-sft-opus5.5. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El autor menciona variantes con la cabeza congelada (`qwen38-opus55-dolcithink-sft`, `-s1`, `-r208`) que no requieren fusión y cargan como LoRA normal.

## Capacidades

- Generación de texto y razonamiento heredados del base Qwen3.8-27B, modulados por el estilo del profesor claude-opus-5-5.
- Destilación de estilo de razonamiento "think" (etiquetas think) según el nombre del checkpoint y el dataset dolci-think.
- Capacidades de código y matemáticas presumiblemente heredadas del base; no verificadas en la información disponible.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles en los metadatos.
- Capacidades especiales (visión, audio): no disponibles; el base Qwen3.8-27B no se describe como multimodal en la información proporcionada.

## Casos de uso

- Investigación en destilación de modelos: el adaptador sirve como referencia reproducible (incluye checkpoints intermedios) para estudiar cómo se transfieren estilos de razonamiento de un profesor propietario a un modelo abierto de 27B mediante LoRA r32 y reentrenamiento de la cabeza.
- Evaluación de pipelines de fusión PEFT: útil para probar y validar flujos de `merge_and_unload` y despliegue de checkpoints fusionados, dado que el autor documenta el fallo silencioso de vLLM dynamic-LoRA con `modules_to_save`.
- Generación de texto con estilo de razonamiento específico: una vez fusionado, el modelo puede emplearse para tareas de razonamiento paso a paso donde se quiera replicar el estilo del profesor, siempre que se valide la calidad frente al base.
- Fine-tuning posterior: al ser un adaptador LoRA, puede servir como punto de partida para ajustes adicionales sobre Qwen3.8-27B en dominios concretos, reutilizando la cabeza reentrenada.
- Reproducción de experimentos de destilación: el dataset público dolci-think-sft-opus5.5 y los checkpoints permiten reproducir el entrenamiento y comparar variantes (cabeza congelada frente a reentrenada).
- Despliegue en entornos controlados de investigación: con el checkpoint fusionado servido mediante transformers o TGI, adecuado para experimentos internos donde se pueda validar la calidad antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3.8-27B en bfloat16 requiere aproximadamente 54 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría 27-30 GB y en 4 bits unos 14-16 GB, aunque no se confirman cuantizaciones publicadas para este adaptador.
- GPU recomendadas: A100 80 GB o H100 80 GB para bfloat16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantización de 8 bits; RTX 4090 24 GB solo con cuantización agresiva (4 bits) y contexto reducido.
- Cabe en GPU de consumo: posiblemente en RTX 4090 24 GB o RTX 3090 24 GB con cuantización de 4 bits, sujeto a validación, ya que el adaptador no publica pesos GGUF.
- Opciones de despliegue: transformers con `merge_and_unload` y guardado del checkpoint fusionado; TGI sobre el checkpoint fusionado; llama.cpp/Ollama requerirían conversión a GGUF del modelo fusionado, no disponible en el repo. vLLM dynamic-LoRA no es válido para este checkpoint por el lm_head reentrenado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen38-opus55-dolcithink-sft-head | Adaptador LoRA sobre 27B | no disponible | other | Hugging Face, 46 descargas | lm_head reentrenado, requiere fusión |
| qwen38-opus55-dolcithink-sft (variante del mismo autor) | Adaptador LoRA sobre 27B | no disponible | other | Hugging Face | Cabeza congelada, carga como LoRA normal |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | según Qwen | Hugging Face | Modelo base sin destilación |
| Alternativas de destilación abiertas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El lm_head reentrenado se guarda vía `modules_to_save`; cargadores que solo aplican matrices de bajo rango (como vLLM dynamic-LoRA) lo ignoran silenciosamente y sirven la cabeza del base, produciendo el modelo equivocado sin error. Es obligatorio fusionar antes de servir.
- Licencia "other": no se detallan los términos, por lo que el uso comercial requiere revisar las condiciones del autor y del modelo base Qwen3.8-27B.
- No se especifican idiomas soportados; el comportamiento multilingüe es incierto y depende del base.
- Riesgo de alucinación inherente a modelos destilados de un profesor propietario; no hay evaluaciones publicadas que cuantifiquen la fidelidad.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del base y los del dataset de destilación.
- El repositorio incluye checkpoints intermedios, lo que infla el tamaño a 31,3 GB y complica el despliegue directo.
- Las variantes con cabeza congelada (`-s1`, `-r208`) no presentan este problema de carga, pero pueden ofrecer calidad distinta.
- No hay datos de benchmarks que permitan comparar la calidad frente al base o frente al profesor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/asparius/qwen38-opus55-dolcithink-sft-head
- Dataset de entrenamiento: https://huggingface.co/datasets/asparius/dolci-think-sft-opus5.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variantes con cabeza congelada mencionadas: `asparius/qwen38-opus55-dolcithink-sft`, `asparius/qwen38-opus55-dolcithink-sft-s1`, `asparius/qwen38-opus55-dolcithink-sft-r208` (referencias del autor, sin URL directa en la información disponible)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
