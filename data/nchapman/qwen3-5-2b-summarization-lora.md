# nchapman/qwen3.5-2b-summarization-lora

## Resumen

El modelo `nchapman/qwen3.5-2b-summarization-lora` es un adaptador LoRA (Low-Rank Adaptation) de rango 16 entrenado sobre el modelo base Qwen/Qwen3.5-2B para la tarea especifica de resumir paginas web en ingles. Lo desarrolla el usuario nchapman y se distribuye como un adapter PEFT, no como un modelo autonomo: requiere cargar el modelo base Qwen3.5-2B para funcionar. Su objetivo es reforzar un contrato de respuesta de resumen compartido (prosa objetiva y llana, breve cuando la fuente es simple y mas detallada cuando lo merece) entre distintos tamanos de modelo de la familia Qwen3.5.

El adaptador tiene 16.819.200 parametros entrenables y un tamano de repositorio de 0,1 GB, lo que refleja su naturaleza ligera de LoRA. Se entreno con 512 actualizaciones y se evaluo el checkpoint 128. La evaluacion publicada compara el modelo base con el modelo base mas el adaptador sobre un conjunto alineado de 250 articulos de CNN/DailyMail, usando inferencia del base en cuantizacion Q4 y el adaptador en BF16 como sidecar.

El resultado es mixto y el propio autor lo advierte: la factualidad mejora de forma significativa (+0,944 sobre 5) y el ROUGE-L sube de 0,1372 a 0,1599, pero la cobertura y la legibilidad empeoran ligeramente y la calidad global no es concluyente. Es relevante para desarrolladores que quieran un adaptador de resumen ligero y desplegable con llama.cpp mediante sidecar GGUF, sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | 16.819.200 (parametros del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-2B; el adaptador no la modifica) |
| Tipos de cuantizacion | adaptador en BF16 (safetensors) y sidecar GGUF BF16; el base se usa en Q4 o Q8_0 en los ejemplos |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (el modelo base conserva su propia licencia) |
| Formato de pesos | safetensors (PEFT) y GGUF (sidecar LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 16 y dropout 0, aplicado sobre el modelo base Qwen3.5-2B. Se entreno durante 512 actualizaciones y se evalua el checkpoint 128. Los ejemplos de entrenamiento emparejan un documento fuente con su resumen objetivo. La parte publica del dataset proviene del split de resumen SFT de `HuggingFaceTB/smoltalk2`, que incluye estilos de resumen de una linea y de tres frases; las ejecuciones mixtas tambien usaron pares privados de documento web y resumen del autor. Ambas variantes de tamano de Qwen usaron el mismo pool preparado congelado y las mismas asignaciones de entrenamiento y validacion.

El objetivo de la adaptacion es reforzar un contrato de respuesta de resumen comun (prosa objetiva y llana, concisa o detallada segun la fuente) entre distintos tamanos de modelo. El autor advierte que se trata de una direccion pretendida y no de un resultado de normalizacion probado: no se ejecuto ninguna metrica formal de varianza de estilo entre modelos, y los cambios de longitud y calidad dependen del modelo. No se incluyen en el repositorio los registros privados, los archivos de entrenamiento derivados ni el runner de entrenamiento.

## Capacidades

- Generacion de texto orientada a resumen de documentos y paginas web en ingles.
- Resumen en estilos de una linea y de tres frases, segun el ejemplo de entrenamiento.
- Produccion de prosa objetiva y llana, con longitud adaptativa segun la complejidad de la fuente.
- Uso mediante la plantilla de chat del modelo base, pasando el documento fuente como contenido de usuario.
- Despliegue con `llama.cpp` mediante sidecar GGUF LoRA sobre una cuantizacion GGUF del base (por ejemplo Q8_0).
- Carga con PEFT y Transformers (entorno probado con Transformers 5.2.0).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Resumen de articulos de noticias: el adaptador esta evaluado sobre CNN/DailyMail y produce resumenes de prosa llana a partir de articulos largos, adecuado para pipelines de sindicacion de contenido.
- Generacion de resumenes de una linea para titulares o metadatos: el entrenamiento incluye el estilo de una linea, util para alimentar indices de busqueda o tarjetas de previsualizacion.
- Resumen de tres frases para boletines: el estilo de tres frases del dataset permite generar entradillas breves para newsletters o correos.
- Preprocesado de documentos web en pipelines de RAG: condensar paginas antes de indexarlas reduce el ruido y el coste de embedding, con un adaptador ligero que cabe junto al base.
- Despliegue en local con llama.cpp: el sidecar GGUF permite usar el adaptador sobre una cuantizacion Q8_0 del base en hardware modesto, sin infraestructura de servido compleja.
- Experimentacion academica sobre LoRA: al ser un adaptador pequeno (16,8 M de parametros) con evaluacion alineada publicada, sirve como referencia reproducible para estudiar el efecto de LoRA en factualidad frente a cobertura.
- Filtrado y triage de contenido: resumir documentos entrantes para que un revisor humano decida rapidamente su relevancia, aprovechando la mejora en factualidad medida.

## Benchmarks y rendimiento

Comparacion alineada sobre 250 articulos de CNN/DailyMail, inferencia del base en Q4, adaptador en BF16 como sidecar, decodificacion greedy `summary-v3` y el mismo juez fijado para los cuatro pares base/adaptador:

| Metrica | Base | Base + adaptador | Diferencia [IC 95% pareado] |
|---|---:|---:|---:|
| Factualidad (juez, 1-5) | 3,576 | 4,520 | +0,944 [+0,808, +1,076] |
| Cobertura (juez, 1-5) | 4,148 | 4,024 | -0,124 [-0,244, -0,004] |
| Legibilidad (juez, 1-5) | 4,204 | 3,992 | -0,212 [-0,352, -0,080] |
| Calidad global (juez, 1-5) | 3,548 | 3,596 | +0,048 [-0,096, +0,184] |
| ROUGE-L | 0,1372 | 0,1599 | +0,0226 [+0,0137, +0,0316] |
| Palabras medias | 310,6 | 342,4 | +31,9 [+3,1, +61,0] |
| Paradas por tope de 1.024 tokens | 3 | 29 | +26 |

La factualidad, la relevancia y el solapamiento con la referencia mejoran en esta muestra, pero la cobertura y la legibilidad bajan; la calidad global es inconcluyente. Las paradas por tope de contexto suben de 3 a 29, lo que indica resumenes mas largos que agotan el limite de 1.024 tokens con mayor frecuencia. El autor subraya que es un resultado mixto, limitado a una semilla y un checkpoint de entrenamiento y a un conjunto de noticias publico expuesto.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB, pero requiere cargar el modelo base Qwen3.5-2B (aproximadamente 2.000 millones de parametros).
- VRAM estimada para el base en BF16: en torno a 4-5 GB; en Q4 o Q8_0 (GGUF) baja a aproximadamente 1,5-2,5 GB, sin contar overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 del base; RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, con cuantizacion GGUF Q4/Q8_0 en tarjetas de 6-8 GB o superiores.
- Opciones de despliegue: PEFT + Transformers (entorno probado con Transformers 5.2.0), `llama.cpp` mediante `llama-completion` con `--lora` sobre un GGUF del base (por ejemplo `unsloth/Qwen3.5-2B-GGUF:Q8_0`), y potencialmente otros servidores compatibles con PEFT o GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nchapman/qwen3.5-2b-summarization-lora | 16,8 M (adaptador) + 2B base | no disponible | LoRA de resumen en ingles | apache-2.0 | Hugging Face, GGUF sidecar |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Modelo generalista | licencia propia de Qwen | Hugging Face |
| Alternativas de resumen dedicadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de resumen en la informacion proporcionada mas alla del propio modelo base.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el base Qwen3.5-2B no funciona.
- Solo soporta ingles; no se documentan capacidades multilingues.
- La evaluacion es mixta: mejora factualidad y ROUGE-L, pero empeora cobertura y legibilidad; la calidad global no es concluyente.
- Las paradas por tope de 1.024 tokens aumentan de 3 a 29, lo que puede truncar resumenes de documentos largos.
- Resultado limitado a una semilla y un checkpoint (128 de 512 actualizaciones) y a un conjunto de noticias publico expuesto, con riesgo de sobreajuste al dominio CNN/DailyMail.
- Riesgo de alucinacion inherente al modelo base; la mejora de factualidad medida no elimina el riesgo en dominios fuera de distribucion.
- No se documentan sesgos especificos, pero el base puede arrastrar sesgos de sus datos de entrenamiento.
- La licencia del adaptador es Apache-2.0, pero el modelo base conserva su propia licencia y terminos, que deben consultarse antes de uso comercial.
- No se incluyen en el repositorio los datos privados, los archivos de entrenamiento ni el runner, lo que limita la reproducibilidad completa.
- Requiere una version de Transformers que soporte Qwen3.5 y PEFT; el autor probo con Transformers 5.2.0.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nchapman/qwen3.5-2b-summarization-lora
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF del base usado en el ejemplo: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Dataset de resumen SFT: `HuggingFaceTB/smoltalk2` (referenciado en la model card)
- Informe completo de evaluacion: `docs/results/aligned-adapter-comparison.md` en el repositorio Lillm Summarizer (referenciado en la model card, sin URL publica en la informacion disponible)
