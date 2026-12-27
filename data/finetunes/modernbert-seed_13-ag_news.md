# finetunes/modernbert-seed_13-ag_news

## Resumen

`modernbert-seed_13-ag_news` es un ajuste fino de `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news`, una tarea de clasificacion de texto en cuatro clases (World, Sports, Business, Sci/Tech) orientada a titulares y noticias breves en ingles. El modelo lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones identicas en datos, hiperparametros y modelo base que solo difieren en la semilla de ajuste fino, con el objetivo explicito de estudiar la variacion entre semillas.

La arquitectura de partida es ModernBERT, un transformer encoder con atencion de contexto largo y sin sesgo posicional clasico, en su variante base con 149.607.940 parametros en los pesos completos reportados por el Hub. La cabeza de clasificacion se reentrena para predecir las cuatro categorias de AG News y el modelo final se publica tras la ultima epoca, sin seleccion de checkpoint.

Es relevante ahora porque documenta de forma reproducible un punto de referencia concreto (accuracy y macro F1 de 0,9492 en el split de test) y publica ademas logits y embeddings de evaluacion, lo que permite analizar sensibilidad a la semilla, calibracion y errores de frontera en clasificacion de noticias, un caso de uso habitual en filtrado de contenido y enrutado tematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) con cabeza de clasificacion lineal de 4 clases |
| Parametros totales | 149.607.940 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 8192 tokens en el modelo base; el ajuste fino se realizo con `max_length` 128 y truncado |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en bf16/fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB, incluye `eval_logits.npy` y `eval_embeddings.npy` en float16) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` en el commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`, un encoder de tipo transformer moderno que sustituye el sesgo posicional absoluto por rotaciones posicionales y emplea atencion alternada local/global para sostener contextos muy largos. Sobre ese encoder se anade una cabeza de clasificacion lineal para las cuatro clases de AG News y se ajusta de extremo a extremo.

El ajuste fino usa `fancyzhx/ag_news` en el commit `eb185aade064a813bc0b7f42de02595523103ca4`, entrenando sobre `train` y evaluando sobre `test`. La configuracion es: `max_length` 128 con truncado, 2 epocas, batch 32 con acumulacion 1, optimizador AdamW con learning rate 5e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precision bf16. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo tardo 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es un eje central de la ficha: la semilla de ajuste fino es `13` (inicializacion de la cabeza, dropout y orden de los datos), el commit del repositorio es `a7a435d982a734732e9a7c268fb509f26012785d`, y se fijaron algoritmos deterministas, con igualdad bit a bit esperada solo sobre la misma GPU y pila de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, scikit-learn 1.10.0, accelerate 1.16.0, numpy 2.5.5, huggingface-hub 2.8.0). Los logits de evaluacion se reordenaron al orden del split de test tras el entrenamiento, invirtiendo el `LengthGroupedSampler` sembrado, para que su accuracy coincida con la de `metrics.json`.

## Capacidades

- Clasificacion de texto en ingles en cuatro categorias de noticias (World, Sports, Business, Sci/Tech).
- Codificacion de frases largas: el encoder base admite contextos de hasta 8192 tokens, aunque el ajuste fino se valido con entradas de 128 tokens.
- Inferencia por lotes con `pipeline("text-classification")` de transformers.
- Compatibilidad con Text Embeddings Inference y con endpoints compatibles segun los metadatos del Hub.
- Exportacion de representaciones: el repositorio incluye `eval_embeddings.npy` con la entrada de la capa lineal final para cada ejemplo de test.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es un encoder discriminativo.

## Casos de uso

- Enrutado tematico de noticias en agregadores: clasificar titulares en las cuatro categorias de AG News para asignarlos a secciones editoriales; el ajuste con `max_length` 128 encaja con titulares y entradillas.
- Filtrado de contenido en pipelines de ingestion: descartar o etiquetar flujos RSS y boletines antes de la indexacion, usando inferencia por lotes en CPU o GPU pequena.
- Monitorizacion de menciones de marca en prensa: agregar recuentos por categoria (Business, Sci/Tech) a partir de noticias recogidas, con un accuracy base documentado del 94,92 % en test.
- Estudio de variabilidad por semilla: comparar los 20 runs de la serie `finetunes` para estimar el ruido de entrenamiento en tareas de clasificacion corta y decidir cuantas repeticiones exigir en evaluaciones internas.
- Analisis de calibracion y errores de frontera: usar `eval_logits.npy` y `eval_embeddings.npy` para calcular curvas de confianza, temperatura optima y separabilidad entre clases sin volver a ejecutar el modelo.
- Baseline en investigacion de dominio: punto de referencia reproducible para comparar tecnicas de adaptacion (LoRA, destilacion, aumentos de datos) sobre el mismo split y las mismas condiciones de entrenamiento.
- Servicio de moderacion/seleccion de contenido en portales: clasificacion rapida en el borde con latencia baja en GPU consumer thanks a sus ~150 M de parametros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `fancyzhx/ag_news`, no verificados por terceros):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9492 |
| Macro F1 | 0,9492 |

No se han publicado en la informacion disponible otros resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros), ni verificacion independiente de estas cifras.

## Requisitos de hardware

- VRAM en precision bf16/fp16: aproximadamente 0,3-0,4 GB solo para pesos, mas activaciones; en torno a 1 GB con overhead de runtime y batch moderado.
- En fp32: unos 0,6 GB de pesos; seguimiento recomendable de al menos 1-2 GB de VRAM.
- Cabe con holgura en cualquier GPU consumer reciente (RTX 3060, RTX 4070, RTX 4090), asi como en una RTX 5070 Ti, el hardware usado en el entrenamiento (5,4 min para 2 epocas sobre AG News).
- Tambien apto para CPU: al ser un encoder de ~150 M de parametros, la inferencia por lotes es viable sin GPU; el throughput exacto no esta documentado.
- Opciones de despliegue: transformers (`pipeline`), Text Embeddings Inference (indicado en los metadatos del Hub) y servidores compatibles con la API de transformers; tambien es exportable a ONNX u otros runtimes, aunque no se documentan artefactos ya convertidos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica en AG News | Licencia | Estado |
|---|---|---|---|---|---|
| `finetunes/modernbert-seed_13-ag_news` | 149,6 M | 8192 tokens (ajuste con 128) | Accuracy 0,9492 / macro F1 0,9492 (declarados) | Apache 2.0 | Publicado, 0 descargas |
| `answerdotai/ModernBERT-base` | ~149 M | 8192 tokens | Base sin ajustar; no disponible para AG News en esta ficha | Apache 2.0 | Modelo base de referencia |
| Otros runs de la serie `finetunes/*-ag_news` (semillas distintas) | 149,6 M | 8192 tokens (ajuste con 128) | No disponible en la informacion proporcionada | Apache 2.0 | Parte del mismo estudio de semillas |
| Clasificadores de noticias basados en BERT/RoBERTa ajustados a AG News | No disponible | 512 tokens tipicos en BERT/RoBERTa | No disponible en la informacion proporcionada | Variable | No comparados aqui |

## Limitaciones y advertencias

- Alcance restringido a cuatro clases de AG News en ingles; no es un clasificador generico y no debe reinterpretarse en otras taxonomias sin reentrenar.
- El ajuste se hizo con `max_length` 128 y truncado: cualquier entrada mas larga pierde informacion, pese a que el encoder base soporte hasta 8192 tokens.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- La ficha documenta una sola semilla entre 20 ejecuciones; el rendimiento puede variar entre semillas y no se informa del rango observado en la serie.
- Los resultados del `model-index` estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- Solo ingles: el rendimiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- Riesgo de alucinacion no aplica como generacion de texto, pero si puede haber sobreconfianza en fronteras entre categorias (por ejemplo Business frente a Sci/Tech), medible con los logits publicados.
- La reordenacion de `eval_logits.npy` se hizo invirtiendo el `LengthGroupedSampler` sembrado; no se garantiza independencia del hardware ni de las versiones de transformers mas alla de la pila fijada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del dataset AG News y del modelo base antes de produccion.
- Repositorio con 0 descargas y 0 likes: no existe aun validacion comunitaria ni mantenimiento observado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_13-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Carpeta de codigo de entrenamiento (referenciada en la model card): `training/` dentro del repositorio del modelo
- Paper de ModernBERT, blog y demos: no disponible en la informacion proporcionada
