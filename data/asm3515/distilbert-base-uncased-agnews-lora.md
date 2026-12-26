# asm3515/distilbert-base-uncased-agnews-lora

## Resumen

`asm3515/distilbert-base-uncased-agnews-lora` es un adaptador LoRA de rango 8 desarrollado por Ajinkya Shekhar More sobre el modelo base `distilbert/distilbert-base-uncased`. Su tarea es la clasificacion de noticias en cuatro categorias (World, Sports, Business y Sci/Tech) a partir de titulares y resumenes del conjunto de datos AG News. El adaptador se publica como artefacto PEFT en formato safetensors y se carga sobre el modelo base mediante la libreria `peft`.

El modelo es relevante principalmente como evidencia empirica en el estudio de robustez adversarial de tecnicas de ajuste fino eficiente en parametros. Proviene de una tesis de master en Purdue University y de un articulo presentado en IEEE SoutheastCon 2026, cuyo hallazgo principal es que LoRA no degrada de forma sistematica la robustez frente a ataques adversariales en comparacion con el ajuste fino completo (27 victorias para el ajuste completo, 26 para LoRA y 1 empate en 54 pruebas cara a cara).

El adaptador alcanza un 92,61 % de accuracy y un 0,926 de macro F1 sobre el conjunto de test completo de AG News (7.600 ejemplos), medido en diciembre de 2026 sobre esta misma subida. El repositorio tiene un tamano de 0,0 GB, 8 descargas y 0 likes en el momento de la consulta, lo que refleja su caracter de contribucion academica y no de modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, modelo base de 6 capas) con adaptador LoRA (rank 8) en las proyecciones `k_lin`, `q_lin`, `v_lin` |
| Parametros totales | No disponible (no se indica el recuento de parametros del adaptador ni del modelo combinado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (el modelo base DistilBERT admite 512 posiciones; los resultados se midieron truncando a 512 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors sin versiones cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base por separado en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DistilBERT, un transformer encoder destilado del modelo BERT-base; el codigo de ejemplo de la model card lo carga con `AutoModelForSequenceClassification` con `num_labels=4` y lo envuelve con `PeftModel`. Los hiperparametros LoRA declarados son rank 8, alpha 32, dropout 0,1 y aplicacion a las proyecciones `k_lin`, `q_lin` y `v_lin`. El entrenamiento usa 5 epocas, tasa de aprendizaje 2e-5, tamano de batch 32, optimizador Adam y semilla 42. El registro de entrenamiento muestra una perdida de entrenamiento que baja de 0,2603 en la epoca 1 a 0,2048 en la epoca 5, y una perdida de validacion que baja de 0,2527 a 0,2122; la model card advierte que el modelo guardado puede proceder de una epoca anterior a la ultima.

El conjunto de datos es AG News (`fancyzhx/ag_news`), con etiquetas `LABEL_0` = World, `LABEL_1` = Sports, `LABEL_2` = Business y `LABEL_3` = Sci/Tech. El contexto de investigacion es un estudio comparativo de robustez adversarial entre ajuste completo y PEFT; la model card reporta tasas de exito de ataque sobre resultados de la tesis (no re-ejecutados sobre esta subida concreta): TextFooler 87,6 %, TextBugger 57,3 % y BAE 17,9 %.

## Capacidades

- Clasificacion de texto en 4 clases (World, Sports, Business, Sci/Tech) sobre titulares y resumenes de noticias en ingles.
- Genera logits por clase y devuelve la clase argmax; el codigo de la model card ejecuta la inferencia con `torch.no_grad()` y `argmax(-1)`.
- Carga como adaptador PEFT y fusion con el modelo base mediante `merge_and_unload()` para obtener un modelo standalone.
- No dispone de generacion de texto libre, razonamiento multi-paso, tool calling, vision ni audio.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- Multilinguismo no disponible: entrenado y evaluado solo en ingles.

## Casos de uso

- Clasificacion de titulares para un agregador de noticias: el adaptador asigna cada titular o resumen a una de las cuatro categorias de AG News con un accuracy del 92,6 % en el conjunto de test; es adecuado para triaje de volumen alto con coste de inferencia minimo.
- Modulo de investigacion reproducible en experimentos de robustez: sirve como punto de partida para replicar la comparativa LoRA frente a ajuste completo frente a TextFooler, TextBugger y BAE, usando los mismos hiperparametros y semilla documentados.
- Linea base en un benchmark academico de PEFT: permite contrastar nuevas tecnicas de adaptacion contra un adaptador LoRA de rank 8 ya medido en AG News.
- Demo educativa de PEFT: el codigo de carga cabe en pocas lineas y se ejecuta en CPU, lo que facilita ensenar como se aplica un adaptador LoRA sobre un modelo base de clasificacion.
- Filtrado preliminar de contenido en un corpus de noticias en ingles: puede etiquetar documentos antes de un analisis o anotacion posteriores, con la advertencia de que no hay validacion fuera de dominio.
- Evaluacion de robustez pre-despliegue: la model card proporciona tasas de exito de ataque para estimar el riesgo frente a pequenos cambios de redaccion antes de integrar cualquier clasificador basado en LoRA.
- Prototipado de modelos fusionados: mediante `merge_and_unload()` se obtiene un modelo standalone para comparar latencia y memoria frente a la carga con adaptador separado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por la plataforma):

| Dataset | Split | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|---|
| AG News | test | 7.600 | 92,61 % (0,9261) | 0,926 (0,9260) |

Medicion realizada en diciembre de 2026 sobre esta subida, con el conjunto completo y texto truncado a 512 tokens.

Tasas de exito de ataque adversarial (resultados de la tesis sobre DistilBERT con LoRA en AG News; la model card indica que no se han re-ejecutado sobre esta subida exacta):

| Ataque | Tasa de exito |
|---|---|
| TextFooler | 87,6 % |
| TextBugger | 57,3 % |
| BAE | 17,9 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los indicados arriba.

## Requisitos de hardware

- El modelo base DistilBERT tiene alrededor de 66 millones de parametros; el adaptador LoRA de rank 8 anade un numero pequeno de parametros no especificado en la model card. La VRAM estimada para inferencia en fp32 es de aproximadamente 0,5 a 1 GB (no disponible de forma explicita en la informacion proporcionada).
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, incluso iGPU modernas) y tambien en CPU; el ejemplo oficial usa `torch.no_grad()` sin requerir GPU.
- GPUs de centro de datos como A100 o H100 son innecesarias para este tamano de modelo.
- Opciones de despliegue: `transformers` + `peft` (ruta documentada), y tras `merge_and_unload()` cualquier runtime de transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; con 0,0 GB de repositorio y un encoder de 6 capas se espera inferencia muy rapida en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News | Licencia | Formato |
|---|---|---|---|---|---|
| asm3515/distilbert-base-uncased-agnews-lora | no disponible (DistilBERT base + LoRA rank 8) | 512 tokens | 92,61 % (test, autor) | Apache 2.0 | safetensors (adaptador PEFT) |
| distilbert/distilbert-base-uncased (base) | ~66 M | 512 tokens | no disponible | Apache 2.0 | safetensors |
| Modelos BERT-base ajustados en AG News | no disponible | 512 tokens | no disponible en la informacion proporcionada | no disponible | no disponible |

No se dispone de datos comparativos adicionales de modelos con los que confrontar directamente este adaptador en la informacion proporcionada; la comparativa se limita al modelo base y a la referencia generica.

## Limitaciones y advertencias

- Vulnerabilidad adversarial: la model card advierte explicitamente de que el modelo puede ser enganado con pequenos cambios de redaccion; los ataques TextFooler (87,6 %) y TextBugger (57,3 %) consiguen cambiar respuestas correctas en una proporcion elevada. No debe usarse en escenarios donde un adversario pueda manipular la entrada sin proteccion adicional.
- Sesgo no evaluado: el autor indica que el modelo se construyo para investigacion y no se ha comprobado su sesgo.
- Dominio restringido: entrenado solo con titulares y resumenes de noticias en ingles; se espera un rendimiento inferior en otros generos textuales y en otros idiomas.
- Ventana de contexto de 512 tokens; los textos mas largos se truncan.
- El modelo guardado puede proceder de una epoca anterior a la ultima registrada en el entrenamiento (advertencia de la model card).
- Las tasas de ataque son resultados de la tesis y no se han recalculado sobre esta subida concreta, por lo que pueden diferir ligeramente.
- El adaptador no es un modelo autosuficiente: requiere cargar el modelo base DistilBERT por separado, o bien fusionarlo con `merge_and_unload()`.
- Licencia Apache 2.0; no se indican restricciones adicionales de uso comercial en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/asm3515/distilbert-base-uncased-agnews-lora
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Articulo (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Repositorio con tablas de resultados: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Sitio del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
