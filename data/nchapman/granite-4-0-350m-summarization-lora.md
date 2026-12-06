# nchapman/granite-4.0-350m-summarization-lora

## Resumen

Granite 4.0-350M Summarization LoRA es un adaptador PEFT de tipo LoRA, rango 16 y alpha 16, entrenado por el usuario nchapman sobre el modelo base ibm-granite/granite-4.0-350m de IBM. No es un modelo autonomo: requiere cargar el modelo base junto con el adaptador. Su proposito declarado es reforzar un contrato de respuesta comun para resumir paginas web en ingles, con prosa objetiva y plana, breve cuando la fuente es simple y mas detallada cuando lo justifica.

El adaptador se entreno a partir de la particion de resumen SFT de HuggingFaceTB/smoltalk2, que incluye estilos de resumen de una linea y de tres frases, combinada en algunas ejecuciones con pares privados de documento web y resumen del autor. El artefacto evaluado corresponde al checkpoint 4456 de la ejecucion granite4-350m-summary-v3-8k-s42-lr5e5, con una sola semilla y sin busqueda exhaustiva de checkpoints.

Su relevancia es fundamentalmente experimental. La evaluacion alineada sobre 250 articulos de CNN/DailyMail muestra resultados mixtos: disminuyen las paradas por limite de 1.024 tokens (de 11 a 3), pero empeoran la factualidad, la relevancia, la legibilidad y la calidad global segun el juez utilizado. El propio autor lo publica para experimentacion, no como mejora de calidad ni recomendacion de despliegue. El adaptador pesa 7.110.656 parametros y se distribuye tambien como sidecar GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido Granite 4.0 (arquitectura GGUF declarada: granitehybrid) |
| Parametros totales | 7.110.656 (pesos del adaptador, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa ventana de 8k segun el nombre del checkpoint) |
| Tipos de cuantizacion | adaptador en BF16; sidecar GGUF BF16; el modelo base se evaluo con Q4_K_XL (UD-Q4_K_XL de unsloth) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (el modelo base conserva su propia licencia) |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (sidecar LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 16 y dropout 0, aplicado sobre el modelo base ibm-granite/granite-4.0-350m, un transformer de la familia Granite 4.0 de IBM cuya arquitectura en formato GGUF se declara como granitehybrid. El adaptador no incluye tokenizador ni pesos del modelo base; debe cargarse con PEFT sobre Transformers o como sidecar LoRA en llama.cpp junto a una cuantizacion del base.

Los datos de entrenamiento emparejan documentos fuente con resumenes objetivo. La parte publica proviene de la particion SFT de resumen de HuggingFaceTB/smoltalk2, con estilos de una linea y de tres frases; algunas ejecuciones anadieron pares privados de documento web y resumen del autor, no publicados. Se uso una sola semilla. El objetivo de la adaptacion es imponer un contrato de respuesta de resumen compartido entre tamanos y familias de modelos, aunque el autor senala que este objetivo no esta establecido como resultado de normalizacion entre modelos: no se ejecuto una metrica formal de varianza de estilo y los dos adaptadores Granite muestran resultados dependientes del modelo. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y resumen extractivo/abstractivo de documentos web en ingles.
- Resumen con contrato de estilo: prosa objetiva y plana, breve para fuentes simples y mas detallada cuando la fuente lo requiere.
- Soporte de dos estilos de resumen aprendidos del dataset: una linea y tres frases.
- Integracion con llama.cpp mediante sidecar LoRA GGUF, ademas de carga nativa con PEFT y Transformers.
- Capacidades heredadas del modelo base Granite 4.0-350M (generacion de texto general), aunque el adaptador esta especializado en resumen.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Resumen de articulos de noticias en ingles: el adaptador se entreno y evaluo sobre CNN/DailyMail, por lo que encaja en pipelines de resumen de prensa con salida en prosa plana y longitud controlada.
- Prototipado de contratos de resumen: util para experimentar con un formato de respuesta uniforme (breve frente a detallado) antes de fijar especificaciones en produccion.
- Investigacion sobre LoRA de bajo rango: con rango 16 y 7,1 millones de parametros, sirve como caso de estudio reproducible de adaptacion de un modelo de 350M para una tarea concreta.
- Despliegue ligero en CPU o GPU de gama baja: al combinarse con una cuantizacion Q4 del base y un sidecar GGUF, el conjunto cabe en entornos con recursos muy limitados para tareas de resumen por lotes.
- Generacion de resumenes de una linea para indices o metadatos: el estilo de una frase aprendido del dataset permite producir descripciones cortas de documentos web.
- Evaluacion comparativa de adaptadores: la metodologia publicada (juez fijado, 250 articulos, intervalos de confianza pareados) sirve como plantilla para medir otros adaptadores de resumen con rigor estadistico.

## Benchmarks y rendimiento

Comparacion alineada sobre 250 articulos de CNN/DailyMail, inferencia base Q4, adaptador BF16 como sidecar, generacion greedy con summary-v3 y el mismo juez fijado para los cuatro pares base/adaptador:

| Metrica | Base | Base + adaptador | Diferencia [IC 95% pareado] |
|---|---:|---:|---:|
| Factualidad (juez, 1-5) | 3,636 | 2,756 | -0,880 [-1,044, -0,712] |
| Relevancia (juez, 1-5) | 3,836 | 3,548 | -0,288 [-0,396, -0,176] |
| Legibilidad (juez, 1-5) | 3,712 | 3,508 | -0,204 [-0,332, -0,064] |
| Calidad global (juez, 1-5) | 3,148 | 2,736 | -0,412 [-0,548, -0,276] |
| ROUGE-1 | 0,3083 | 0,3044 | -0,0040 [-0,0140, +0,0069] |
| Palabras medias | 179,4 | 163,8 | -15,6 [-37,3, +4,1] |
| Paradas por limite de 1.024 tokens | 11 | 3 | -8 |

El resultado es mixto: disminuyen las paradas por limite de contexto, pero empeoran factualidad, relevancia, legibilidad y calidad global, y la variacion en solapamiento con referencia es pequena. El autor indica que este resultado alineado sustituye a una instantanea anterior con alias de juez mutable.

## Requisitos de hardware

- VRAM estimada: el adaptador en BF16 ocupa aproximadamente 14 MB (7,1 millones de parametros). El consumo dominante es el modelo base de 350M, que en Q4 ocupa del orden de 200-250 MB y en BF16 alrededor de 700 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el conjunto cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o superiores. Tambien es viable en CPU.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de 4-6 GB de VRAM y en inferencia por CPU.
- Opciones de despliegue: PEFT + Transformers (carga nativa del adaptador), llama.cpp con sidecar LoRA GGUF (comando documentado con -ngl 99), y cuantizaciones del base como unsloth/granite-4.0-350m-GGUF:UD-Q4_K_XL.
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion uso generacion greedy con un limite de 1.024 tokens y reporta el numero de paradas por ese limite, no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nchapman/granite-4.0-350m-summarization-lora | 7,1 M (adaptador) sobre base de 350M | no disponible | LoRA de resumen sobre Granite 4.0-350M | apache-2.0 | Hugging Face, GGUF sidecar |
| ibm-granite/granite-4.0-350m (base) | 350M | no disponible | Modelo generalista | licencia propia del base | Hugging Face |
| Modelos de resumen dedicados de mayor tamano (p. ej. variantes tipo BART/T5) | cientos de millones a miles de millones | no disponible | Resumen supervisado | variable | Hugging Face |

La comparacion cuantitativa directa con alternativas no esta disponible en la informacion proporcionada; la unica comparacion medida es contra el propio modelo base, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- La evaluacion muestra degradacion en factualidad, relevancia, legibilidad y calidad global frente al base; el autor lo publica para experimentacion, no como mejora de calidad ni recomendacion de despliegue.
- Riesgo de alucinacion: la factualidad medida por juez baja de 3,636 a 2,756 sobre 5, lo que indica mayor propension a introducir informacion no respaldada por la fuente.
- Solo soporta ingles; no se documenta cobertura multilingue.
- Entrenado con una sola semilla y sin busqueda exhaustiva de checkpoints; los resultados pueden no ser robustos.
- No se ejecuto una metrica formal de varianza de estilo, por lo que el objetivo de normalizacion entre modelos no esta validado.
- El adaptador no incluye tokenizador ni plantilla de chat; debe usarse la del modelo base.
- La comparacion publicada uso base Q4 y sidecar BF16, por lo que las generaciones en Transformers nativo pueden diferir.
- Los datos privados de entrenamiento no se publican, lo que limita la reproducibilidad completa.
- La licencia Apache-2.0 cubre solo los pesos del adaptador; el modelo base conserva su propia licencia y terminos, que deben consultarse antes de uso comercial.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nchapman/granite-4.0-350m-summarization-lora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-350m
- Cuantizacion GGUF del base usada en la evaluacion: https://huggingface.co/unsloth/granite-4.0-350m-GGUF
- Dataset de entrenamiento publico: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Documentacion de resultados citada por el autor: docs/results/aligned-adapter-comparison.md en el repositorio Lillm Summarizer (no se proporciona URL directa)
