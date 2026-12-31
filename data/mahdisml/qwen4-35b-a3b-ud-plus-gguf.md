# mahdisml/Qwen4-35B-A3B-UD-PLUS-GGUF

## Resumen

Qwen4-35B-A3B-UD-PLUS-GGUF es una distribucion de cuantizaciones GGUF de Qwen4-35B-A3B, un modelo de lenguaje MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, cuyo checkpoint base es Qwen/Qwen4-35B-A3B. La distribucion la mantiene el usuario mahdisml y su particularidad no es el entrenamiento, sino la reasignacion selectiva de precision en tensores criticos (embeddings de entrada, `output.weight`, atencion y expertos compartidos) tomando directamente los tensores de los quants de Unsloth sin recuantizar.

El modelo resuelve un problema recurrente en el despliegue local de modelos grandes: las cuantizaciones agresivas degradan la calidad de salida porque comprimen capas con impacto desproporcionado en la fidelidad. esta variante sube esas capas a Q8_0 o BF16 mientras mantiene el resto en precisiones bajas (IQ3/IQ4), lo que reduce errores y alucinaciones a cambio de un incremento de tamano moderado (por ejemplo, de 24,7 GB a 25,1 GB en el nivel Q4_K_XL). Es relevante ahora porque la familia Qwen4 incorpora arquitectura hibrida con componentes SSM (se observan tensores `ssm_out.weight`), y esta distribucion llega en la misma fecha de publicacion del checkpoint base, ofreciendo variantes listas para llama.cpp y Ollama en el rango de 16,9 a 25,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer puro; el nombre sugiere MoE con 35B totales y 3B activos, pero el detalle de la arquitectura base no esta disponible. Se observan tensores `ssm_out.weight`, lo que indica componentes SSM o hibridos |
| Parametros totales | 35.000 millones |
| Parametros activos | 3.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con niveles UD35-PLUS: IQ3_XXS (18 GB), IQ3_S (19,1 GB), Q2_K_XL (16,9 GB), Q8_K_XL (embeddings y salida en BF16, mas pesado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalle de los cambios de precision aplicados mas alla del repositorio de Unsloth:

| Variante | Tamano | Cambios principales |
|---|---|---|
| UD35-PLUS-IQ3_XXS | 17,3 GB a 18 GB | `input-embd`, `output.weight`, `attn_qkv_gate`, `attn_q`, `attn_output` pasan a Q8_0 |
| UD35-PLUS-IQ3_S | 18,4 GB a 19,1 GB | Igual que IQ3_XXS, anadiendo `ssm_out.weight` a Q8_0 |
| UD35-PLUS-Q2_K_XL | 16,2 GB a 16,9 GB | `input-embd` de IQ4_NL a Q8_0; `output.weight`, `attn_qkv_gate` y expertos compartidos a Q8_0 |

## Arquitectura y entrenamiento

No hay informacion publicada en el material disponible sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF, DPO o cualquier fase de post-entrenamiento). Todos esos aspectos quedan como no disponibles.

Respecto a la arquitectura, se trata de un MoE con 35B parametros totales y 3B activos, que la nomenclatura A3B indica activos por token. La presencia de tensores `attn_qkv_gate.weight` y `attn_q.weight` sugiere atencion agrupada o con gating; la aparicion de `ssm_out.weight` sugiere capsulas hibridas con mecanismos de espacio de estado, aunque esto no esta documentado en la model card. La distribucion de mahdisml no modifica la arquitectura: solo extrae y reempaqueta tensores ya cuantizados por Unsloth (metodo "Unsloth Dynamic 3.5"), sin recuantizar. La nota del autor indica que Unsloth adopto en su version 3.5 los mismos criterios que el aplicaba a mano, lo que converde esta distribucion en una variante de referencia mas que en una receta independiente.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation.
- Razonamiento de varios pasos y coherencia en tareas largas: no hay documentacion especifica en el repositorio, pero el modelo base Qwen4 es de proposito general.
- Programacion y matematicas: no disponible en la model card; presumiblemente heredadas del checkpoint base Qwen/Qwen4-35B-A3B.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles; el autor advierte en la model card que en idiomas de bajos recursos (cita el persa como ejemplo) las cuantizaciones agresivas degradan la retencion de conocimiento y la traduccion.
- Capacidad especial de preservacion de calidad en capas criticas: es el proposito explicito de la distribucion, forzando Q8_0 en embeddings de entrada y capa de salida.

## Casos de uso

- Ejecuciones locales en un solo PCI (40 GB u 80 GB): las variantes IQ3_S (19,1 GB) y Q2_K_XL (16,9 GB) caben con holgura en un A100/H100 de 40 GB y dejan espacio para contexto extenso, lo que permite servir a un usuario sin infraestructura de GPU cloud.
- Estaciones de trabajo con 24 GB de VRAM: la variante Q2_K_XL (16,9 GB) o IQ3_XXS (18 GB) puede ejecutarse en una RTX 4090 o RTX 3090 si el contexto se limita; la mejora de Q8_0 en `output.weight` reduce el ruido de generacion frente a otras cuantizaciones de 2 bits.
- Aplicaciones de bajo coste en CPU/Apple Silicon: el formato GGUF y el soporte de llama.cpp permiten ejecutar la variante de 16,9 GB en portatiles con 32 GB de RAM unificada, con throughput menor que en GPU pero sin servidor dedicado.
- Generacion en idiomas de bajos recursos: la preservacion de Q8_0 en embeddings y capa de salida evita la perdida de vocabulario raro que suelen causar los quants agresivos; el autor justifica la distribucion precisamente para mejorar la retencion de tokens poco frecuentes.
- Prototipado de agentes en un entorno controlado: los Q8_0 en atencion y `attn_qkv_gate` reducen los errores por cuantizacion en tareas de razonamiento multi-turno, utiles para evaluar prompts antes de pasar a un servicio gestionado.
- Analisis de sensibilidad a cuantizacion en investigacion: comparar UD35-PLUS-* contra las variantes de Unsloth sin cambios de precision permite cuantificar el impacto de subir embeddings y capa de salida a Q8_0, con un sobrecoste de 0,5 a 0,8 GB por modelo.
- Generacion de codigo en pipelines internos: la combinacion de tamano (16,9 a 19,1 GB) y licencia Apache 2.0 permite integrar el modelo en herramientas de desarrollo interno sin restricciones de uso comercial, aunque no hay benchmarks que verifiquen la calidad en codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye graficos comparativos de KL divergence y de comparaciones de precision por tensor, pero el autor indica explicitamente que no confia en esos benchmarks ("Don't let noisy benchmarks judge for you!") y no aporta cifras numericas verificables.

## Requisitos de hardware

- VRAM estimada: 16,9 GB para UD35-PLUS-Q2_K_XL; 18 GB para UD35-PLUS-IQ3_XXS; 19,1 GB para UD35-PLUS-IQ3_S. Hay que sumar el espacio de contexto (no documentado) y el overhead de llama.cpp. Los niveles Q4_K_XL y Q8_K_XL de la distribucion anterior pesan 25,1 GB y mas, respectivamente.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX A6000 para los niveles Q4/Q8; A10G, L4, RTX 4080/4090 para Q2_K_XL e IQ3_XXS con contexto moderado.
- Caben en GPUs de consumo: si, Q2_K_XL (16,9 GB) e IQ3_XXS (18 GB) encajan en 24 GB de VRAM si se limita la longitud de contexto; en 16 GB de VRAM habria que reducir contexto o usar offload a RAM.
- Opciones de despliegue: llama.cpp (nativo, formato GGUF), Ollama (importando el archivo GGUF), y cualquier frontend que use llama.cpp como motor. No se ha documentado compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles. La model card advierte que la variante Q8_K_XL, con embeddings y salida en BF16, es notablemente mas lenta ("BF16 Slowdown, becareful about that").
- Disco: el repositorio completo ocupa 249,4 GB, porque agrupa todas las variantes; solo hay que descargar el archivo GGUF correspondiente.
- Compatibilidad: las variantes estan disenadas para encajar con el segundo shard o engram de Qwen4-35B-A3B-GGUF de Unsloth; la model card indica descargar la parte 2 o el engram si se necesita el complemento.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-PLUS-GGUF (este) | 35B totales, 3B activos | GGUF, precision mixta con capas criticas en Q8_0 | no disponible | Apache 2.0 | Hugging Face, 5.862 descargas |
| Unsloth Qwen4-35B-A3B-GGUF (Dynamic 3.5) | 35B totales, 3B activos | GGUF, cuantizacion dinamica de Unsloth | no disponible | Apache 2.0 | Hugging Face |
| GSQ-RCO IQ3_S (Qwen4-35B-A3B) | 35B totales, 3B activos | GGUF, cuantizacion no uniforme agresiva | no disponible | Apache 2.0 | Referenciado por el autor |
| Qwen/Qwen4-35B-A3B (checkpoint original) | 35B totales, 3B activos | Pesos sin cuantizar (BF16) | no disponible | Apache 2.0 | Hugging Face |

La diferencia entre esta variante y la de Unsloth es que la de Unsloth pone `input-embd` en IQ4_NL, mientras que UD-PLUS fuerza Q8_0 en entrada, salida y atencion. Frente a GSQ-RCO IQ3_S, el autor senala que su Q2_K_XL no tiene los tensores debiles (`IQ1_M`, `IQ2_XXS`, `IQ2_S`) que aparecen en GSQ-RCO, aunque esta comparacion solo esta respaldada por el propio autor y no por benchmarks publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion especifica en el repositorio; al heredar el checkpoint base Qwen4, los sesgos serian los del modelo original, no documentados aqui.
- Riesgo de alucinacion: la cuantizacion agresiva (en niveles de 2 y 3 bits) incrementa el riesgo de alucinacion; el autor reconoce explicitamente que las cuantizaciones muy agresivas "pueden danar la retencion de conocimiento, especialmente en SimpleQA y en tareas no inglesas y de traduccion".
- Limitaciones de idioma: no se han declarado los idiomas soportados; el autor avisa de que los tokens raros se degradan con quants agresivos.
- Limitacion de contexto: no se ha publicado la longitud de contexto soportada; hay que asumir un limite conservador al ejecutar con 16-19 GB.
- Licencia: Apache 2.0, permite uso comercial sin regalias, pero al tratarse de una distribucion no oficial hay que verificar si el checkpoint base impone terminos adicionales que no figuren en los tags.
- Naturaleza no oficial: la model card la firma un usuario individual (mahdisml) que reensambla tensores generados por Unsloth; no hay auditoria de calidad ni validacion independiente. La distribucion "antigua" esta retirada y sustituida por la version UD35-PLUS.
- Rendimiento: las variantes con BF16 (Q8_K_XL) son mas lentas y el autor lo advierte; no hay cifras de throughput.
- Integridad de la distribucion: el repo pesa 249,4 GB al agrupar todas las variantes; hay que descargar solo el archivo que corresponda al hardware.
- Compatibilidad: la model card pide descargar la parte 2 o el engram del repositorio de Unsloth; sin ese complemento algunas variantes podrian no cargar completas.

## Enlaces

- Hugging Face: https://huggingface.co/mahdisml/Qwen4-35B-A3B-UD-PLUS-GGUF
- Repositorio base de Unsloth para compatibilidad: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Perfil de bartowski (referencia sobre cuantizacion de capas criticas): https://huggingface.co/bartowski
- Checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B
