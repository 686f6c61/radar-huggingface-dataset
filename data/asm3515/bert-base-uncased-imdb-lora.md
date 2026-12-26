# asm3515/bert-base-uncased-imdb-lora

## Resumen

`asm3515/bert-base-uncased-imdb-lora` es un adaptador LoRA de rango 8 sobre el modelo base `google-bert/bert-base-uncased` para clasificación binaria de sentimiento en resenas de peliculas en ingles. Lo desarrolla Ajinkya Shekhar More (usuario `asm3515`), en el marco de su tesis de master en Purdue University y de un articulo presentado en IEEE SoutheastCon 2026 sobre la robustez adversarial de los metodos de ajuste fino parametro-eficientes.

El modelo resuelve una tarea concreta: leer una resena completa de IMDB y predecir si es negativa (`LABEL_0`) o positiva (`LABEL_1`). Frente al ajuste fino completo de BERT, el adaptador reduce el numero de parametros entrenables y el coste de almacenamiento, manteniendo una precision del 90,92 % en el conjunto de test de IMDB (25 000 ejemplos), segun los datos declarados por el autor.

Su relevancia es fundamentalmente de investigacion: sirve como artefacto reproducible para estudiar si el ajuste fino con PEFT (LoRA) introduce o no una penalizacion real en robustez adversarial. Segun el autor, en 54 comparaciones directas entre LoRA y ajuste completo, el ajuste completo gano en 27, LoRA en 26 y hubo un empate. El repositorio tiene un tamano practicamente nulo (0,0 GB), lo que refleja que solo contiene los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) con adaptador LoRA; tarea de clasificacion de secuencias con 2 etiquetas |
| Parametros totales | No disponible (el adaptador LoRA es de rango 8; los parametros del modelo base son los de bert-base-uncased, ~110 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado a 512 en la evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); integrable con `peft` y `transformers` |
| Libreria | peft |
| Dataset de entrenamiento | stanfordnlp/imdb |
| Rango LoRA / alpha / dropout | 8 / 32 / 0,1, aplicado a `key`, `query`, `value` |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google-bert/bert-base-uncased`, un transformer encoder bidireccional. La configuracion LoRA usa rango 8, alpha 32 y dropout 0,1 sobre las proyecciones `key`, `query` y `value`. La cabeza de clasificacion se inicializa con `num_labels=2` para producir `LABEL_0` (negativa) y `LABEL_1` (positiva).

El entrenamiento se realizo sobre el dataset IMDB (resenas de peliculas en ingles) durante 5 epocas, con learning rate 2e-05, batch size 16, optimizador Adam y semilla 42. El registro de entrenamiento muestra una perdida de validacion que desciende desde 0,3690 en la epoca 1 hasta 0,3225 en la epoca 5, mientras la perdida de entrenamiento se estabiliza en torno a 0,33. El autor advierte que el modelo guardado puede provenir de una epoca anterior a la ultima. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el modelo es un clasificador, no un generador.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en resenas de peliculas en ingles.
- Procesamiento de textos de hasta 512 tokens por ejemplo.
- Integracion como adaptador PEFT cargable con `peft.PeftModel.from_pretrained` y fusionable con `merge_and_unload()` para obtener un modelo autonomo.
- Aplicable a tareas de investigacion sobre robustez adversarial y PEFT.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, capacidades multimodales ni soporte multilingue (solo ingles).

## Casos de uso

- Clasificacion de resenas de peliculas en un corpus de analisis de opinion: el modelo predice sentimiento binario sobre resenas en ingles de hasta 512 tokens, util para estudios academicos o prototipos de analisis de sentimiento en el dominio de IMDB.
- Reproduccion de experimentos de robustez adversarial: el adaptador permite replicar los ataques TextFooler, TextBugger y BAE sobre un modelo PEFT con poco coste de almacenamiento, como hace el autor en su tesis.
- Comparativa LoRA frente a ajuste fino completo: sirve como referencia controlada para medir si el ajuste parametro-eficiente degrada la robustez en una tarea de clasificacion.
- Base para transferencia a dominios cercanos: al ser un adaptador ligero, se puede reentrenar o combinar con otros adaptadores para resenas de productos, criticas o comentarios, siempre en ingles.
- Prototipado rapido de clasificadores de sentimiento en entornos con VRAM limitada: el adaptador es pequeno y se carga sobre BERT base sin necesidad de almacenar un modelo completo por tarea.
- Evaluacion de linajes de ataque en pipelines docentes: util en cursos o talleres donde se estudia la fragilidad de clasificadores de texto ante perturbaciones minimas.

## Benchmarks y rendimiento

| Dataset | Ejemplos | Metrica | Valor |
|---|---|---|---|
| IMDB (test) | 25 000 | Accuracy | 0,9092 (90,92 %) |
| IMDB (test) | 25 000 | Macro F1 | 0,9091 (90,91 %) |

Los resultados son los declarados por el autor en la model card y no estan verificados externamente (`verified: false`). La evaluacion se realizo en diciembre de 2026 sobre el conjunto de test completo, truncando el texto a 512 tokens.

Robustez adversarial (resultados de la tesis del autor, no reevaluados en esta carga concreta):

| Ataque | Tasa de exito |
|---|---|
| TextFooler | 100,0 % |
| TextBugger | 96,7 % |
| BAE | 74,4 % |

No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA (rango 8) ocupa practicamente nada; el repositorio tiene 0,0 GB. El requisito real lo marca el modelo base `bert-base-uncased` (~110 millones de parametros).
- VRAM estimada para inferencia: sin cuantizacion, BERT base en fp32 ronda los 0,5 GB de pesos mas activaciones; con fp16 alrededor de 0,3 GB. Cabe en cualquier GPU consumer con 2 GB o mas (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- Despliegue: `transformers` + `peft` son la via nativa; se puede fusionar con `merge_and_unload()` y exportar a ONNX o TorchScript si se requiere. No hay pesos GGUF ni soporte documentado para llama.cpp u Ollama.
- Lectura 2 de 2025: con `transformers` en GPU pequena se esperan cientos de ejemplos por segundo por lote; throughput exacto y latencia no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IMDB Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asm3515/bert-base-uncased-imdb-lora | ~110M (base) + LoRA r8 | 512 tokens | 90,92 % (declarado) | Apache 2.0 | HF Hub |
| google-bert/bert-base-uncased (ajuste completo en IMDB) | ~110M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | HF Hub |
| distilbert-base-uncased (ajuste en IMDB) | ~66M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | HF Hub |

## Limitaciones y advertencias

- Vulnerabilidad adversarial alta: el autor reporta tasas de exito de ataque de hasta el 100 % (TextFooler) y el 96,7 % (TextBugger). No debe usarse en produccion donde se esperen entradas manipuladas sin proteccion adicional.
- Entrenado solo en ingles y especificamente en resenas de peliculas (IMDB); el rendimiento previsiblemente cae en otros dominios o idiomas.
- Los resultados de precision no estan verificados externamente (`verified: false`).
- El autor indica que el modelo no ha sido evaluado para sesgos; se construyo con proposito de investigacion.
- Las cifras de robustez adversarial provienen de la tesis del autor y no se han rehecho sobre esta carga concreta.
- El modelo guardado puede corresponder a una epoca anterior a la epoca 5 segun la advertencia de la model card.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia (atribucion y notas de cambios), pero las limitaciones tecnicas recomendan no llevarlo a produccion sin una validacion ad hoc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/bert-base-uncased-imdb-lora
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Paper: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis: https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com · https://github.com/Asm3515 · https://linkedin.com/in/ajinkyasmore
