# asm3515/albert-base-v2-agnews-lora

## Resumen

`asm3515/albert-base-v2-agnews-lora` es un adaptador LoRA de rango 8 entrenado sobre ALBERT-base-v2 para clasificacion de noticias en cuatro categorias (World, Sports, Business y Sci/Tech) siguiendo el corpus AG News. Lo publica Ajinkya Shekhar More (usuario `asm3515`) como artefacto derivado de su tesis de master en Purdue University y de un articulo presentado en IEEE SoutheastCon 2026 sobre robustez adversarial de metodos de fine-tuning eficiente en parametros.

El modelo no es un LM generativo: es un clasificador de secuencias de 4 clases construido con la libreria `peft` sobre el backbone ALBERT-base-v2 (~11,8 M de parametros en el backbone, mas el adaptador LoRA en las proyecciones `query`, `key` y `value`). Su interes actual es doble: por un lado, ofrece un punto de partida barato para clasificacion de titulares en ingles con un 92,1% de accuracy en el split de test de AG News; por otro, documenta de forma explicita la fragilidad de estos clasificadores ante ataques adversariales de sustitucion de palabras, con tasas de exito de hasta el 83,2% en TextFooler.

Es relevante para desarrolladores e investigadores que necesiten un clasificador ligero de topicos de noticias con pesos pequenos y desplegables en CPU, o que estudien la relacion entre PEFT y robustez adversarial. La licencia es Apache 2.0 y el repo ocupa 0,0 GB, lo que refleja que solo contiene el adaptador y no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ALBERT-base-v2) con adaptador LoRA de rango 8 sobre proyecciones query, key y value |
| Parametros totales | No disponible de forma explicita; el backbone ALBERT-base-v2 tiene ~11,8 M de parametros y el adaptador LoRA de rango 8 anade un numero no especificado en la informacion disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como valor declarado; el autor evalua truncando a 512 tokens |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors en precision de entrenamiento; no se documentan variantes GGUF, 4-bit ni 8-bit) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 con alpha 32 y dropout 0,1 aplicado a las matrices `key`, `query` y `value` de ALBERT-base-v2, cargado como `AutoModelForSequenceClassification` con `num_labels=4`. ALBERT es un transformer encoder con factorizacion de embeddings y comparticion de parametros entre capas, disenado para reducir el coste de entrenamiento frente a BERT manteniendo capacidad representacional. El adaptador se puede fusionar con el backbone mediante `merge_and_unload()` para obtener un modelo unico independiente.

El entrenamiento se realizo sobre el dataset `fancyzhx/ag_news` (cuatro clases: World, Sports, Business, Sci/Tech). La model card indica que los hiperparametros concretos de esta ejecucion no se guardaron con el modelo: la tesis del autor lista 3 epocas, learning rate 3e-5, batch size 32, AdamW y weight decay 0,01 como ajustes compartidos, pero advierte de que las ejecuciones individuales pueden diferir. No se documenta RLHF, DPO ni otras fases de alineacion, dado que se trata de una tarea de clasificacion supervisada. El resultado declarado es de 92,1% de accuracy y 0,921 de Macro F1 sobre los 7.600 ejemplos del split de test, medido en diciembre de 2026 sobre la carga completa y truncando a 512 tokens.

## Capacidades

- Clasificacion de texto en 4 clases: `LABEL_0` = World, `LABEL_1` = Sports, `LABEL_2` = Business, `LABEL_3` = Sci/Tech.
- Entrada de titulares y sumarios de noticias en ingles; el autor lo describe como lectura de "news headlines and summaries".
- Clasificacion con un unico pase hacia delante, sin generacion autoregresiva.
- Integracion directa con el ecosistema `peft` + `transformers` (carga de adaptador via `PeftModel.from_pretrained`).
- Fusion del adaptador con el modelo base mediante `merge_and_unload()` para despliegue como clasificador independiente.
- No soporta tool calling, function calling ni uso como agente.
- No soporta vision, audio ni modos de razonamiento explicito.
- Capacidad multilingue: no; esta limitado a ingles segun la model card.

## Casos de uso

- Clasificacion de feeds de noticias en lote: cargar el adaptador sobre ALBERT-base-v2 y etiquetar titulares y sumarios agrupandolos en World, Sports, Business o Sci/Tech; el coste de inferencia es bajo por el tamano reducido del backbone.
- Enrutamiento de contenidos en un portal informativo: asignar automaticamente una seccion a cada articulo entrante para definir el layout, las recomendaciones o el inventario publicitario en funcion de la categoria.
- Filtrado tematico previo a un pipeline de analisis: etiquetar corpus de noticias antes de aplicar analisis de sentimiento, extraccion de entidades o resumen, de modo que cada tema se procese con reglas distintas.
- Monitorizacion de menciones de marca o sector: filtrar por la clase Business o Sci/Tech los articulos sobre una compania concreta y despachar alertas solo al equipo correspondiente.
- Linea base de investigacion en robustez adversarial: utilizar el modelo como referencia para reproducir ataques TextFooler, TextBugger y BAE sobre clasificadores PEFT y comparar su vulnerabilidad frente a fine-tuning completo.
- Experimento controlado de PEFT: aprovechar el adaptador de rango 8 para medir el impacto de la fusion de pesos (`merge_and_unload`) en precision, latencia y tamano de artefacto en un entorno de CI.
- Generacion de conjuntos etiquetados sinteticos: usar las predicciones para pre-etiquetar datos de apoyo y revisar manualmente solo los casos de baja confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card. La metrica de accuracy no esta marcada como verificada (`verified: false`) y la macro F1 aparece reportada como 0,9211 en el model-index y como 0,921 en la tabla de la model card.

| Tarea | Dataset | Split | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|---|---|
| Text classification | AG News (`fancyzhx/ag_news`) | test | 7.600 | 0,9211 | 0,9211 |

Resultados de robustez adversarial procedentes de la tesis del autor (no re-ejecutados sobre esta carga exacta). Tasa de exito del ataque, es decir, frecuencia con la que un ataque cambia una respuesta correcta; menor es mejor:

| Ataque | Tasa de exito |
|---|---|
| TextFooler | 83,2% |
| TextBugger | 61,2% |
| BAE | 19,9% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas generativas, al no ser un modelo generativo. El hallazgo principal del autor es que los modelos LoRA resistieron de forma comparable al fine-tuning completo: de 54 comparaciones cara a cara, el fine-tuning completo gano en 27, LoRA en 26 y hubo un empate, aunque los ataques fuertes rompieron ambos tipos de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un backbone ALBERT-base-v2 de ~11,8 M de parametros mas el adaptador LoRA, la huella en FP32 es del orden de decenas de megabytes, y en FP16/BF16 es inferior; se trata de una estimacion de orden de magnitud, no de un dato publicado.
- GPU recomendadas: el modelo no requiere GPU dedicada para uso interactivo; puede ejecutarse en CPU para lotes pequenos. En GPU, cualquier tarjeta consumer moderna (serie RTX 30/40, por ejemplo RTX 4090) resulta sobredimensionada para la tarea.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, y tambien en CPU.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador), exportacion tras `merge_and_unload()` a `transformers` estandar, y serializacion a ONNX o TorchScript para inferencia en produccion. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y estos motores no son el objetivo natural de un clasificador encoder de este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. La tabla siguiente recoge unicamente los datos disponibles del modelo evaluado y los del modelo base identificado en las etiquetas, marcando como no disponibles los campos no documentados.

| Modelo | Parametros | Contexto | Accuracy AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asm3515/albert-base-v2-agnews-lora` | No disponible (ALBERT-base-v2 ~11,8 M + adaptador LoRA de rango 8) | 512 tokens en evaluacion (no declarado) | 0,9211 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `albert/albert-base-v2` (modelo base) | ~11,8 M | No disponible en la informacion | No aplica sin fine-tuning | Apache 2.0 | Hugging Face |
| Alternativas de clasificacion de noticias con BERT/RoBERTa fine-tuned | No disponible | No disponible | No disponible | No disponible | No disponible |

Comparativa con modelos de la misma categoria (clasificadores de noticias basados en encoders) no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Vulnerabilidad adversarial alta: el propio autor reporta tasas de exito de ataque del 83,2% con TextFooler, 61,2% con TextBugger y 19,9% con BAE. Las pequenas reformulaciones de palabras pueden cambiar la etiqueta predicha. No debe usarse en contextos donde un tercero pueda manipular la entrada sin capas adicionales de defensa.
- Dominio y idioma restringidos: entrenado solo con titulares y sumarios de noticias en ingles; se espera un rendimiento sensiblemente peor sobre otros generos textuales o idiomas distintos del ingles.
- Sesgos no evaluados: la model card indica que el modelo se construyo para investigacion y no se ha auditado sesgo alguno; las cuatro clases de AG News son gruesas y pueden forzar asignaciones incorrectas en contenidos ambiguos o liminales (por ejemplo, piezas de negocios sobre tecnologia).
- Hiperparametros no recuperables: los ajustes exactos de entrenamiento de esta ejecucion concreta no se guardaron con el modelo; los valores de la tesis (3 epocas, LR 3e-5, batch 32) son ajustes compartidos y pueden diferir.
- Resultados de robustez no reproducidos sobre esta carga: las tasas de ataque provienen de la tesis y el autor declara no haberlas re-ejecutado sobre esta version subida.
- Contexto efectivo limitado: la evaluacion se hizo truncando a 512 tokens, por lo que textos de noticias mas largos pierden informacion final y pueden clasificarse con menor fiabilidad.
- Licencia: Apache 2.0, permisiva para uso comercial, pero las advertencias de robustez y sesgo siguen aplicando en produccion.
- Uso de la salida: los logits requieren aplicar `argmax` sobre las cuatro posiciones; los nombres de clase (`LABEL_0` a `LABEL_3`) no estan incrustados en el config y deben mapearse manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/albert-base-v2-agnews-lora
- Modelo base: https://huggingface.co/albert/albert-base-v2
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Articulo (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor (GitHub): https://github.com/Asm3515
- Perfil del autor (LinkedIn): https://linkedin.com/in/ajinkyasmore
- Web del autor: https://www.theasmtheory.com
