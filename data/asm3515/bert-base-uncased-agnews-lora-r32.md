# asm3515/bert-base-uncased-agnews-lora-r32

## Resumen
`bert-base-uncased-agnews-lora-r32` es un adaptador LoRA de rango 32 sobre el modelo base `google-bert/bert-base-uncased`, entrenado para clasificar noticias en las cuatro categorías de AG News (World, Sports, Business y Sci/Tech). Lo publica Ajinkya Shekhar More (`asm3515`) como parte de su tesis de máster en Purdue University y del articulo presentado en IEEE SoutheastCon 2026 sobre robustez adversaria de metodos PEFT.

El modelo resuelve un problema de clasificacion de texto corto: recibe titulares y sumarios de noticias en ingles y devuelve una de cuatro etiquetas. Su interes no es tanto el rendimiento absoluto (92,43 % de accuracy en AG News test) como el contexto de investigacion: el autor compara si el ajuste fino con LoRA es mas vulnerable a ataques adversarios que el ajuste fino completo, y concluye que ambos se comportan de forma similar.

Arquitectura BERT base (12 capas, 110 M de parametros) mas un adaptador LoRA de rango 32, alpha 32 y dropout 0,1 aplicado a las proyecciones `key`, `query` y `value`. El contexto maximo es de 512 tokens, un limite del propio BERT. La licencia es Apache 2.0 y el repo ocupa 0,0 GB, lo que confirma que solo se distribuyen los pesos del adaptador, no la totalidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional) + adaptador LoRA |
| Parametros totales | 110 M en el modelo base; parametros del adaptador LoRA no disponibles de forma explicita |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite de BERT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |
| Rango LoRA | 32 (alpha 32, dropout 0,1, modulos key/query/value) |
| Numero de etiquetas | 4 (World, Sports, Business, Sci/Tech) |
| Tarea | Clasificacion de texto (single-label) |

## Arquitectura y entrenamiento
El backbone es `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parametros con embedding de 768 dimensiones. Sobre el se inserta un adaptador LoRA de rango 32, alpha 32 y dropout 0,1 en las matrices `key`, `query` y `value` de cada bloque de atencion, con un head de clasificacion lineal de 4 clases (`num_labels=4`). El adaptador se distribuye como pesos PEFT y puede fusionarse con el backbone mediante `merge_and_unload()` para producir un modelo autonomo.

El dataset es AG News (`fancyzhx/ag_news`), con 7 600 ejemplos en el split de test. Las settings de entrenamiento completas no se guardan con el modelo; la tesis del autor menciona 3 epocas, learning rate 3e-5, batch size 32, AdamW y weight decay 0,01 como configuracion compartida, aunque cada ejecucion experimental puede diferir. No se menciona uso de RLHF, DPO ni datos adicionales ajenos a AG News.

## Capacidades
- Clasificacion de texto en 4 categorias de noticias (World, Sports, Business, Sci/Tech) con una etiqueta unica por ejemplo.
- Inferencia sobre titulares y sumarios cortos en ingles, hasta 512 tokens.
- Se integra en el ecosistema Hugging Face Transformers y PEFT via `PeftModel.from_pretrained`.
- Salida en logits con `.logits.argmax(-1)` para label argmax o `.logits.softmax(-1)` para probabilidades por clase.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento generativo: es un clasificador, no un modelo generativo.
- No tiene modo de pensamiento (thinking), vision, audio ni capacidades multimodales.
- No es multilingue: entrenado exclusivamente con noticias en ingles.

## Casos de uso
- Clasificacion automatica de titulares en un agregador de noticias: el modelo asigna una de las 4 categorias a cada titular, permitiendo encaminar articulos a secciones (World, Sports, Business, Sci/Tech) en pipelines de ingesta.
- Etiquetado de datasets de noticias para investigacion: sirve como baseline controlado en experimentos de clasificacion supervisada y en estudios sobre robustez adversaria.
- Filtrado de contenido en feeds tematicos: dado un sumario de una o dos frases, se obtiene la clase dominante sin necesidad de un modelo generativo, con coste de inferencia muy bajo (110 M de parametros).
- Investigacion en robustez adversaria: es el modelo exacto sobre el que se han medido ataques adversarios en el articulo del autor; util para replicar experimentos de PEFT vs. fine-tuning completo.
- Clasificacion en produccion con recursos limitados: al ser un adaptador LoRA sobre BERT base, cabe en CPU y en GPUs consumer, y se puede cuantizar o fusionar en un unico checkpoint para despliegues ligeros.
- Componente en un pipeline de monitorizacion de medios: se integra en un servidor de inferencia como vLLM/TGI (con soporte de clasificacion) o en un microservicio Python con `transformers` para clasificar conjuntos grandes de noticias por lotes.
- Benchmarking de PEFT: sirve como referencia para comparar diferentes rangos LoRA, estrategias de fusion y esquemas de cuantizacion manteniendo el mismo backbone.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por un tercero):

| Conjunto | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|
| AG News test | 7 600 | 0,9243 | 0,9244 |

Medido por el autor en diciembre de 2026 sobre el conjunto completo, con texto truncado a 512 tokens.

Hallazgo principal de la investigacion asociada, segun la model card: en 54 comparaciones directas entre ajuste fino completo y LoRA bajo ataques adversarios, el ajuste fino completo gano 27, LoRA 26 y hubo 1 empate; los ataques fuertes rompieron ambos enfoques.

No se han publicado en la informacion disponible otros resultados de benchmarks oficiales (MMLU, HumanEval, GSM8K, etc.) porque la tarea del modelo es clasificacion de texto, no generacion.

## Requisitos de hardware
- VRAM para inferencia en FP32: aproximadamente 0,5 GB para BERT base (110 M de parametros), mas overhead de activaciones y batch; el adaptador LoRA anade decenas de megabytes.
- VRAM en FP16/BF16: aproximadamente 250 MB de pesos mas activaciones segun batch y longitud.
- Cabe con holgura en cualquier GPU consumer (RTX 3060, RTX 4070, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas para produccion de alto throughput: T4, L4, A10G o A100 para pipelines con volumen alto; para prototipado y desarrollo basta una RTX 3090/4090.
- Opciones de despliegue: `transformers` + `peft` en Python, TGI (con soporte de sequence classification), o exportacion via `merge_and_unload()` a un checkpoint estandar para servir con frameworks de clasificacion. llama.cpp/Ollama no aplican tal cual porque el material distribuido es un adaptador PEFT, no un GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, un modelo de 110 M de parametros en una GPU moderna suele procesar cientos a miles de ejemplos por segundo en batch, pero no se ha medido de forma oficial para este adaptador.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Resultado en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `asm3515/bert-base-uncased-agnews-lora-r32` (este) | BERT base + LoRA r=32 | 110 M + adaptador | 512 tokens | 92,43 % accuracy / 0,9244 Macro F1 (declarado por el autor) | Apache 2.0 | Hugging Face (repo de 0,0 GB, solo adaptador) |
| `google-bert/bert-base-uncased` + head lineal fine-tuned | BERT base | 110 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |
| RoBERTa base + fine-tuning en AG News | RoBERTa base | ~125 M | 512 tokens | No disponible en la informacion | MIT | Hugging Face / papers publicos |
| DistilBERT + fine-tuning en AG News | DistilBERT | ~66 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |

Nota: no se dispone de cifras de los modelos comparables en la informacion proporcionada; los únicos datos numericos son los del adaptador evaluado.

## Limitaciones y advertencias
- Vulnerabilidad adversaria documentada: el autor advierte de que pequenos cambios de redaccion pueden alterar la prediccion; no usar en entornos donde un atacante pueda manipular la entrada sin proteccion adicional.
- Entrenado solo con noticias en ingles (titulares y sumarios de AG News); su rendimiento en otros dominios o idiomas sera mucho peor.
- Modelo de investigacion: no se ha auditado sesgo, toxicidad ni equidad. No se recomienda para aplicaciones sensibles sin evaluacion propia.
- Ventana de 512 tokens: textos mas largos se truncan; la clasificacion podria degradarse si la informacion relevante aparece al final.
- El repo distribuye unicamente el adaptador LoRA (0,0 GB), no un modelo autonomo. Hay que cargar `google-bert/bert-base-uncased` con `num_labels=4` y aplicar el adaptador o fusionarlo antes de servir.
- Las settings de entrenamiento no se guardaron con el modelo; la reproducibilidad exacta depende de la tesis y del repositorio GitHub, que pueden diferir por ejecucion.
- Licencia Apache 2.0: uso comercial permitido con atribucion, pero el uso comercial se desaconseja sin reentrenar o auditar por las limitaciones anteriores.
- Sin verificacion externa de los resultados (campo `verified: false` en el model-index).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/asm3515/bert-base-uncased-agnews-lora-r32
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Articulo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis de Purdue University: https://doi.org/10.25394/PGS.29661128.v1
- Repositorio GitHub con tablas de resultados: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor en GitHub: https://github.com/Asm3515
- Web del autor: https://www.theasmtheory.com
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
