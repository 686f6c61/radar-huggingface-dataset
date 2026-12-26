# asm3515/gpt-neo-125m-imdb-lora

## Resumen
`asm3515/gpt-neo-125m-imdb-lora` es un adaptador LoRA de rango 8 sobre el modelo base EleutherAI/gpt-neo-125m, ajustado para clasificacion binaria de sentimiento en resenas de peliculas del corpus IMDB. Lo publica Ajinkya Shekhar More (usuario asm3515) como artefacto de su tesis de master en la Universidad de Purdue sobre robustez adversarial de metodos de ajuste eficiente en parametros, trabajo que dio lugar a un articulo en IEEE SoutheastCon 2026.

El interes del modelo no es su tamano, sino su papel como caso de estudio: sirve para evaluar si el ajuste LoRA degrada la resistencia a ataques adversariales en comparacion con el ajuste completo. El adaptador anade un cabezal de clasificacion de 2 clases al modelo base de 125 millones de parametros y alcanza un 89,86 % de accuracy y un macro F1 de 0,8986 sobre las 25.000 resenas del conjunto de test de IMDB, truncando el texto a 512 tokens.

Es relevante ahora como referencia reproducible y barata (licencia MIT, cero dependencias de GPU de gama alta) para investigaciones sobre robustez adversarial, para comparar tecnicas de PEFT y como ejemplo minimo de adaptacion de un transformer causal a una tarea de clasificacion de secuencia mediante PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-Neo) con cabezal de clasificacion de secuencia de 2 clases; adaptador LoRA |
| Parametros totales | 125 M (modelo base) mas el adaptador LoRA de rango 8 (numero exacto de parametros del adaptador: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en el modelo base; la evaluacion sobre IMDB se hizo truncando a 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base EleutherAI/gpt-neo-125m |

## Arquitectura y entrenamiento
El modelo base es GPT-Neo 125M, un transformer autorregresivo de tipo decoder-only con atencion densa, que aqui se instancia como `AutoModelForSequenceClassification` con `num_labels=2`. Sobre esa arquitectura se entrena un adaptador LoRA de rango 8 y alpha 32, con dropout 0.1, aplicado a las proyecciones `k_proj`, `o_proj`, `q_proj` y `v_proj` de las capas de atencion. La salida se mapea a `LABEL_0` (negativo) y `LABEL_1` (positivo).

Los datos de entrenamiento son el conjunto stanfordnlp/imdb de resenas de peliculas en ingles, con 25.000 ejemplos de test. Los hiperparametros no se guardaron con el modelo: la tesis del autor lista 3 epocas, tasa de aprendizaje 3e-5, tamano de lote 32, optimizador AdamW y weight decay 0.01 como ajustes compartidos, pero cada ejecucion puede variar. No consta uso de RLHF ni DPO; la innovacion principal del trabajo es metodologica, no arquitectonica: comparar la vulnerabilidad adversarial de LoRA frente a ajuste completo en 54 pruebas cara a cara, con resultado practicamente empatado (ajuste completo mejor en 27, LoRA en 26 y un empate).

## Capacidades
- Clasificacion binaria de sentimiento en resenas de peliculas completas en ingles.
- Salida de logits sobre dos clases (`LABEL_0` negativo, `LABEL_1` positivo) lista para `argmax`.
- Carga como adaptador PEFT sobre el modelo base y fusion opcional mediante `merge_and_unload()` para obtener un modelo autonomo.
- Evaluacion de robustez adversarial: el autor reporta tasas de exito de ataque sobre la variante GPT-Neo 125M + LoRA en IMDB.
- No dispone de generacion de texto de proposito general, tool calling, razonamiento multi-paso, agentes, vision, audio ni modo «thinking»: el adaptador convierte el modelo en un clasificador.
- Soporte multilingue limitado a ingles.

## Casos de uso
- Investigacion sobre robustez adversarial: usar el adaptador como punto de partida reproducible para aplicar TextBugger, BAE u otros ataques sobre entradas de texto y medir cambios en la prediccion. Su licencia MIT y su tamano permiten repetir experimentos en una sola GPU.
- Comparativa de tecnicas PEFT: servir de linea base (LoRA rango 8, alpha 32) frente a ajuste completo, adapter tuning o prefix tuning en la misma tarea y el mismo dataset, con 89,86 % de accuracy como referencia.
- Prototipado de clasificacion de resenas: filtrar comentarios de usuarios de productos o contenidos en ingles antes de pasarlos a una cola de revision humana; el modelo corre en CPU y procesa textos de hasta 512 tokens.
- Docencia y laboratorios: ejemplo minimo y ejecutable en portatil de como adaptar un transformer causal a clasificacion de secuencia con PEFT y `AutoModelForSequenceClassification`.
- Deteccion de deterioro bajo reescritura: usar la diferencia entre predicciones sobre texto original y texto parafraseado como senal auxiliar de fragilidad del clasificador en un pipeline de control de calidad de datos.
- Analisis de conjuntos de datos: etiquetar de forma automatica subconjuntos de resenas para construir semillas de entrenamiento o auditar la coherencia de etiquetas en corpus nuevos de dominio similar (cine en ingles).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por un tercero):

| Dataset | Split | Ejemplos | Metrica | Valor |
|---|---|---|---|---|
| stanfordnlp/imdb | test | 25.000 | Accuracy | 0,8986 |
| stanfordnlp/imdb | test | 25.000 | Macro F1 | 0,8986 |

Evaluacion realizada en diciembre de 2026 sobre la totalidad del conjunto de test, con el texto truncado a 512 tokens.

Tasas de exito de ataque sobre la variante GPT-Neo 125M + LoRA en IMDB (resultados de la tesis; el autor indica que no se han re-ejecutado sobre esta subida concreta):

| Ataque | Tasa de exito (menor es mejor) |
|---|---|
| TextBugger | 97,9 % |
| BAE | 86,4 % |

## Requisitos de hardware
- VRAM estimada para inferencia: por debajo de 1 GB en fp32 para los 125 M de parametros del modelo base, mas el adaptador, que es de tamano reducido (el repositorio ocupa 0,0 GB).
- GPU recomendadas: ninguna en particular; cualquier GPU consumer con 2-4 GB de VRAM es suficiente. Modelos como RTX 3060, RTX 4090 o incluso A100/H100 funcionan pero estan sobredimensionados.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada, e incluso en CPU (inferencia batch pequena).
- Opciones de despliegue: `transformers` + `peft` (ruta oficial documentada en la model card). Al ser un adaptador PEFT, puede fusionarse con `merge_and_unload()` y exportarse a otros formatos, aunque no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asm3515/gpt-neo-125m-imdb-lora | 125 M (base) + adaptador LoRA | 2048 (evaluado a 512) | Accuracy 0,8986; Macro F1 0,8986 (no verificado) | MIT | Hugging Face, adaptador PEFT |
| EleutherAI/gpt-neo-125m | 125 M | 2048 | No disponible (modelo base sin ajuste especifico de sentimiento) | MIT | Hugging Face |
| Clasificadores de sentimiento basados en BERT/RoBERTa ajustados en IMDB | 110 M - 355 M | 512 | No disponible en la informacion proporcionada | MIT/Apache-2.0 segun variante (no disponible en esta ficha) | Hugging Face |
| Ajuste completo de GPT-Neo 125M en IMDB | 125 M | 2048 | No disponible como valor numerico; la tesis lo compara cara a cara con LoRA (54 pruebas: 27 mejor, 26 peor, 1 empate) | no disponible | Resultados en la tesis y el articulo |

## Limitaciones y advertencias
- Vulnerabilidad adversarial alta: los ataques evaluados en la tesis consiguen cambiar la respuesta correcta en un 97,9 % (TextBugger) y un 86,4 % (BAE) de los casos. No debe usarse en produccion donde un usuario pueda manipular el texto de entrada sin proteccion adicional.
- Sesgo no evaluado: el autor indica explicitamente que el modelo se construyo para investigacion y no se ha comprobado su sesgo.
- Dominio restringido: entrenado solo con resenas de peliculas completas en ingles; el rendimiento cae fuera de ese tipo de texto (resenas cortas, otros dominios, otros idiomas).
- Truncado a 512 tokens: aunque el modelo base admite 2048, la evaluacion recorta el texto a 512, por lo que el comportamiento sobre resenas largas no esta documentado.
- Riesgo de alucinacion: no aplica en sentido estricto porque es un clasificador, pero la salida es una etiqueta binaria y puede ser incorrecta con alta confianza.
- Reproducibilidad: los hiperparametros de entrenamiento no estan guardados en el repositorio y las metricas declaradas no estan verificadas; las cifras de ataque proceden de la tesis y no se han repetido sobre esta subida.
- Licencia: MIT, permite uso comercial, pero el modelo se distribuye como adaptador, por lo que hay que cumplir tambien la licencia del modelo base.
- Sin garantias de soporte: 0 descargas y 0 likes en el momento de redactar la ficha; es un artefacto academico sin mantenimiento declarado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/asm3515/gpt-neo-125m-imdb-lora
- Modelo base: https://huggingface.co/EleutherAI/gpt-neo-125m
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Articulo (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados en GitHub: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com · https://github.com/Asm3515 · https://linkedin.com/in/ajinkyasmore
