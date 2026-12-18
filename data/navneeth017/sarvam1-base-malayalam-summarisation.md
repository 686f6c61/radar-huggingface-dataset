# Navneeth017/sarvam1-base-malayalam-summarisation

## Resumen

`sarvam1-base-malayalam-summarisation` es un ajuste fino del modelo base `sarvamai/sarvam-1` orientado a la generacion de resumenes abstractivos en malayalam. Lo publica el usuario Navneeth017 como artefacto reproducible del articulo *Malayalam Summarisation and Paraphrasing through Domain-Adaptive Pretraining* (SPELLL 2026), y corresponde a la variante de control sin DAPT (Domain-Adaptive Pretraining) del estudio. El modelo tiene 2.525.087.744 parametros y un repositorio de 5,1 GB en formato safetensors.

Su relevancia es metodologica mas que de producto: sirve como linea base publicada para medir si el preentrenamiento adaptativo de dominio aporta mejoras reales en resumen de malayalam, un idioma de bajos recursos. El articulo concluye que ninguna de las variantes DAPT documentadas supera de forma estadisticamente distinguible a este control sin DAPT (bootstrap pareado, IC al 95 %), lo que convierte al modelo en una referencia util para replicar o contradecir ese resultado.

La licencia es la Sarvam AI Research License, restringida a uso no comercial y de investigacion, y el modelo no es un producto oficial de Sarvam AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama` en el Hub; detalles internos no disponibles) |
| Parametros totales | 2.525.087.744 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | malayalam (`ml`) |
| Licencia | Sarvam AI Research License (uso no comercial / investigacion; uso comercial requiere permiso escrito de Sarvam AI) |
| Formato de pesos | safetensors (repositorio de 5,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `sarvamai/sarvam-1`, un modelo de lenguaje causal de 2,5 mil millones de parametros con arquitectura de tipo Llama, y se ajusta para la tarea de resumen abstractivo en malayalam. El ajuste se realizo con la plantilla de chat `[INST] ... [/INST]` incluida en el repositorio (`chat_template.jinja`), aplicando la perdida unicamente sobre el resumen generado, no sobre la instruccion ni sobre el articulo de entrada. Esta variante concreta es el control sin DAPT del articulo, es decir, el ajuste fino directo sobre el modelo base sin una fase previa de preentrenamiento adaptativo de dominio.

Los datos de entrenamiento provienen del split de 39.743 documentos del articulo; la porcion liberada publicamente esta en el dataset `Navneeth017/malayalam-abstractive-summarisation`. La evaluacion se hizo sobre un conjunto de test de 837 documentos reservados. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del corpus, ni si se aplicaron tecnicas de RLHF o DPO. El hallazgo central del trabajo es negativo: las variantes con DAPT no muestran una ganancia distinguible frente a este control en la misma familia de modelos.

## Capacidades

- Generacion de texto en malayalam con formato conversacional mediante plantilla de chat `[INST] ... [/INST]`.
- Resumen abstractivo de articulos en malayalam: la tarea principal para la que fue ajustado.
- Seguimiento de instrucciones en un unico turno orientado a la tarea de resumen (instruccion mas articulo como entrada).
- Generacion autoregresiva estandar con `AutoModelForCausalLM` de Transformers.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (etiquetas think), vision ni audio.
- Capacidad multilingue limitada al malayalam segun los metadatos (`language: ml`).

## Casos de uso

- Resumen de prensa en malayalam: el modelo recibe un articulo periodistico y devuelve un resumen abstractivo de hasta 256 tokens nuevos, tarea para la que fue ajustado y evaluado con ROUGE y BERTScore sobre 837 documentos de test.
- Linea base de investigacion en PLN de bajos recursos: sirve como control sin DAPT para comparar experimentalmente contra variantes con preentrenamiento adaptativo de dominio en malayalam.
- Resumen de documentacion administrativa o institucional en malayalam: util para reducir textos largos a resumenes breves en un idioma con poca cobertura en modelos comerciales.
- Generacion de resumenes para accesibilidad o boletines: integrable en un pipeline de Transformers que procese lotes de articulos y produzca resumenes en malayalam.
- Evaluacion reproducible de metricas: al estar publicado el split de test y las metricas del articulo, permite replicar ROUGE-1, ROUGE-2, ROUGE-L, chrF y BERTScore.
- Prototipado academico de tecnicas de ajuste fino: el uso de perdida solo sobre el resumen y la plantilla de chat documentada lo hacen adecuado como punto de partida para experimentos de fine-tuning en malayalam.
- Filtrado y condensacion de corpus en malayalam: generacion de resumenes intermedios para indexacion o busqueda sobre colecciones de documentos.

## Benchmarks y rendimiento

Resultados publicados en el articulo para esta variante (control sin DAPT), sobre 837 documentos de test:

| Metrica | Valor |
|---|---|
| ROUGE-1 | 33,25 |
| ROUGE-2 | 12,33 |
| ROUGE-L | 30,81 |
| chrF | 33,39 |
| BERTScore | 88,12 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 10 GB solo para pesos (2,525 mil millones de parametros), mas overhead de activaciones y cache KV.
- En fp16/bf16: aproximadamente 5 GB para pesos; en cuantizacion de 8 bits, en torno a 2,5-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para servir en produccion con batching; RTX 4090 o RTX 3090 para inferencia en fp16/bf16 con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas en fp16/bf16, y en tarjetas de 6-8 GB si se cuantiza a 8 o 4 bits (requiere convertir los pesos, ya que no se publican variantes GGUF).
- Opciones de despliegue: Transformers con `device_map="auto"` (documentado en la model card); vLLM y TGI son compatibles con arquitecturas tipo Llama, aunque no se documenta soporte verificado para este checkpoint; llama.cpp/Ollama requeririan conversion previa a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Navneeth017/sarvam1-base-malayalam-summarisation | 2,525 B | no disponible | Resumen abstractivo en malayalam | Sarvam AI Research License (no comercial) | Hugging Face, 7 descargas |
| sarvamai/sarvam-1 (modelo base) | no disponible en la informacion | no disponible | Generacion de texto multilingue (familia Sarvam-1) | Sarvam AI Research License | Hugging Face |
| Variantes DAPT del mismo articulo | misma familia (2,525 B) | no disponible | Resumen en malayalam con preentrenamiento adaptativo de dominio | Sarvam AI Research License | No se indica publicacion individual en la informacion disponible |

El articulo reporta que las variantes DAPT no superan de forma estadisticamente distinguible a este control sin DAPT, por lo que en la practica este checkpoint es la referencia de la familia para la tarea. No se dispone de datos de otros modelos comparables de resumen en malayalam en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la Sarvam AI Research License restringe el uso a investigacion; cualquier uso comercial requiere permiso escrito de Sarvam AI.
- No es un producto oficial de Sarvam AI; es un derivado modificado por un tercero.
- El articulo no encuentra ganancia estadisticamente significativa del DAPT frente a este control, por lo que no debe asumirse que el preentrenamiento adaptativo de dominio mejore esta tarea.
- Modelo especializado en resumen en malayalam: su rendimiento fuera de esa tarea y de ese idioma no esta documentado y previsiblemente sera pobre.
- Riesgo de alucinacion inherente a un modelo generativo de 2,5 B ajustado con perdida solo en el resumen; no se documentan mecanismos de mitigacion.
- Longitud de contexto no documentada: no se puede garantizar el tratamiento de articulos muy largos sin truncado.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus de resumen en malayalam, puede heredar sesgos del dataset y del modelo base.
- Solo se libera una porcion del dataset de entrenamiento (el split completo de 39.743 documentos no esta publicamente disponible segun la model card).
- No hay variantes cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que anade un paso de conversion para despliegues en hardware limitado.
- El numero de descargas (7) y de likes (0) indica un uso muy incipiente; no hay validacion comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/sarvam1-base-malayalam-summarisation
- Modelo base: https://huggingface.co/sarvamai/sarvam-1
- Dataset: https://huggingface.co/datasets/Navneeth017/malayalam-abstractive-summarisation
- Articulo (SPELLL 2026, Springer CCIS vol. 3283): https://doi.org/10.1007/978-3-032-47180-2_15
