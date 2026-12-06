# nchapman/granite-4.0-1b-summarization-lora

## Resumen

Granite 4.0-1B Summarization LoRA es un adaptador PEFT de tipo LoRA, rango 16 y alpha 16, entrenado por el usuario nchapman sobre el modelo base ibm-granite/granite-4.0-1b. No es un modelo independiente: es un conjunto de pesos de adaptacion (20.316.160 parametros en safetensors) que debe cargarse junto al modelo base para funcionar. Su objetivo declarado es reforzar un contrato de respuesta comun para resumen de paginas web en ingles, con prosa objetiva y concisa cuando la fuente es simple y mas detallada cuando lo merece.

El adaptador se distribuye tambien como sidecar LoRA en formato GGUF (BF16) para su uso directo con llama.cpp sobre una base cuantizada. Segun la model card, la evaluacion se realizo con una base Q4_K_XL y el adaptador BF16 como sidecar, comparando 250 articulos de CNN/DailyMail con un juez fijado y generacion greedy comun.

El resultado es mixto: mejora ROUGE-1 (+0,0235) y concision (+0,180), empeora cobertura (-0,244) y deja la factualidad y la calidad global sin cambios concluyentes (intervalos de confianza que cruzan cero). El propio autor lo califica como adaptador exploratorio, no como una mejora de calidad ni una recomendacion de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso ibm-granite/granite-4.0-1b (arquitectura GGUF declarada: granitehybrid) |
| Parametros totales | 20.316.160 (pesos del adaptador); el modelo base no se incluye |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador publicado en safetensors y en GGUF BF16; la base usada en la evaluacion es Q4_K_XL (UD-Q4_K_XL de unsloth) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (el modelo base conserva su propia licencia y terminos) |
| Formato de pesos | safetensors (PEFT) y GGUF (sidecar LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 16 y dropout 0, aplicado sobre el modelo denso Granite 4.0-1B. El artefacto evaluado corresponde al checkpoint `granite4-1b-summary-v3-8k-s42-early512/checkpoints/checkpoint-128`. No se especifica en la informacion disponible que modulos del transformer se adaptan ni el numero de tokens de entrenamiento.

Los datos de entrenamiento emparejan documentos fuente con resumenes objetivo. La parte publica procede del split de resumen SFT de HuggingFaceTB/smoltalk2, que incluye estilos de resumen de una linea y de tres frases; las ejecuciones mixtas anadieron pares privados de documento web y resumen del autor. El entrenamiento uso una sola semilla y no se realizo una busqueda exhaustiva de checkpoints ni de semillas. El objetivo de adaptacion es homogeneizar el formato de respuesta de resumen entre tamanos y familias de modelos, aunque el autor senala que no se ejecuto ninguna metrica formal de varianza de estilo y que los dos adaptadores Granite muestran resultados de calidad dependientes del modelo.

## Capacidades

- Generacion de resumen extractivo y abstractivo de articulos y paginas web en ingles.
- Produccion de resumenes de una linea y de tres frases, segun el estilo visto en entrenamiento.
- Prosa objetiva y concision adaptativa: breve en fuentes simples, mas detallada cuando la fuente lo justifica.
- Generacion de texto general heredada del modelo base Granite 4.0-1B.
- Carga mediante PEFT y Transformers, o como sidecar LoRA en llama.cpp.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Resumen de articulos de prensa en ingles: el adaptador esta entrenado sobre pares documento-resumen del estilo CNN/DailyMail y produce resumenes de extension controlada, lo que encaja en pipelines de agregacion de noticias.
- Generacion de meta-descripciones y extractos para CMS: la mejora en concision (media de 141,9 palabras frente a 154,9 de la base) lo hace util para campos con limite de longitud, aunque conviene validar la cobertura.
- Preprocesado de corpus web para busqueda o RAG: reducir documentos largos a resumenes de una linea o tres frases antes de indexar, con la ventaja de que el adaptador es pequeno (0,1 GB) y se puede servir junto a una base cuantizada.
- Prototipado rapido en local: al ser un sidecar LoRA en GGUF, se puede probar con llama.cpp sobre UD-Q4_K_XL en hardware de consumo sin reentrenar ni convertir el modelo completo.
- Investigacion sobre normalizacion de estilo entre modelos: el adaptador forma parte de un experimento del autor para imponer un contrato de respuesta comun entre familias y tamanos, util como punto de partida metodologico.
- Evaluacion comparativa de adaptadores: el repositorio documenta un protocolo con juez fijado, intervalos de confianza pareados y comparacion base/adaptador que puede reutilizarse para medir otros LoRA de resumen.

## Benchmarks y rendimiento

Comparacion alineada sobre 250 articulos de CNN/DailyMail, inferencia con base Q4, adaptador BF16 como sidecar, generacion greedy `summary-v3` y juez fijado:

| Metrica | Base | Base + adaptador | Diferencia [IC 95% pareado] |
|---|---:|---:|---:|
| Factualidad (juez, 1-5) | 4,304 | 4,328 | +0,024 [-0,112, +0,156] |
| Cobertura (juez, 1-5) | 4,052 | 3,808 | -0,244 [-0,324, -0,168] |
| Concision (juez, 1-5) | 3,936 | 4,116 | +0,180 [+0,096, +0,260] |
| Calidad global (juez, 1-5) | 4,036 | 4,000 | -0,036 [-0,140, +0,068] |
| ROUGE-1 | 0,3219 | 0,3454 | +0,0235 [+0,0150, +0,0323] |
| Palabras medias | 154,9 | 141,9 | -12,9 [-24,3, +0,2] |
| Paradas por limite de 1.024 tokens | 0 | 2 | +2 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,1 GB, por lo que el requisito real de VRAM lo determina el modelo base Granite 4.0-1B.
- Con base en Q4_K_XL, el conjunto cabe holgadamente en GPUs de consumo con 6-8 GB de VRAM; con base en BF16 se recomienda al menos 8-12 GB para margen.
- GPUs recomendadas: cualquier RTX 3060/4060 o superior para cuantizacion Q4; A100 o H100 no son necesarias para un modelo de 1B.
- Despliegue via llama.cpp con `llama-completion` y `--lora granite-4.0-1b-summarization-lora.gguf -ngl 99`, o via PEFT + Transformers con `PeftModel.from_pretrained`.
- No se documentan latencia ni throughput medidos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nchapman/granite-4.0-1b-summarization-lora | 20,3 M (adaptador) + base 1B | no disponible | LoRA de resumen sobre Granite 4.0-1B | apache-2.0 | Hugging Face, GGUF sidecar |
| ibm-granite/granite-4.0-1b (base) | 1B | no disponible | Modelo denso de proposito general | propia de IBM | Hugging Face |
| Adaptadores de resumen sobre modelos de 1-3B (genericos) | variable | variable | LoRA de resumen | variable | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks de alternativas comparables, por lo que la comparacion cuantitativa con otros adaptadores de resumen no esta disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base ibm-granite/granite-4.0-1b y su tokenizer y plantilla de chat; el adaptador no incluye tokenizer ni pesos base.
- Solo entrenado y evaluado en ingles; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- La evaluacion es mixta: la cobertura cae de forma significativa y la factualidad y calidad global no muestran mejora concluyente; el autor lo describe como adaptador exploratorio, no como recomendacion de despliegue.
- Aumentan las paradas por limite de 1.024 tokens (de 0 a 2), lo que indica riesgo de truncamiento en fuentes largas.
- Entrenado con una sola semilla y sin busqueda exhaustiva de checkpoints; los resultados pueden no ser estables.
- El adaptador se entreno con datos privados no publicados, lo que limita la reproducibilidad completa.
- La evaluacion se hizo con base Q4_K_XL y adaptador BF16; las generaciones con Transformers nativo pueden diferir.
- Riesgo de alucinacion inherente al modelo base de 1B, especialmente en resumenes de documentos largos o densos.
- La licencia Apache-2.0 cubre solo los pesos del adaptador; el uso comercial debe verificar tambien los terminos del modelo base Granite 4.0-1B.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nchapman/granite-4.0-1b-summarization-lora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Base GGUF usada en la evaluacion: https://huggingface.co/unsloth/granite-4.0-1b-GGUF
- Dataset publico de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Documentacion de resultados citada en la model card: `docs/results/aligned-adapter-comparison.md` del repositorio Lillm Summarizer (no se proporciona URL directa)
