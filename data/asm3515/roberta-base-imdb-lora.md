# asm3515/roberta-base-imdb-lora

## Resumen

`asm3515/roberta-base-imdb-lora` es un adaptador LoRA de rango 8 sobre el modelo base `FacebookAI/roberta-base`, publicado por Ajinkya Shekhar More (usuario `asm3515`) para clasificación binaria de sentimiento en resenas de peliculas del corpus IMDB. No es un modelo independiente: se distribuye como pesos de adaptador PEFT que deben cargarse junto con el modelo base, de 125 millones de parametros aproximadamente y encoder transformer de 12 capas con 512 tokens de contexto posicional.

El adaptador resuelve una tarea muy concreta (sentimiento negativo o positivo en ingles, con salida `LABEL_0` y `LABEL_1`) y lo hace con un ajuste economico en parametros: solo se entrenan las proyecciones `key`, `query` y `value` mediante LoRA, con alpha 32, dropout 0.1 y 5 epocas sobre el split de entrenamiento de `stanfordnlp/imdb`. El resultado declarado por el autor es de 0.9463 de accuracy y 0.9463 de Macro F1 sobre las 25.000 muestras del test de IMDB, truncando el texto a 512 tokens.

Su relevancia no esta en el rendimiento bruto, que es el esperable para RoBERTa ajustado en IMDB, sino en el contexto de investigacion en el que se publica: forma parte de una tesis de maestria en Purdue y de un articulo en IEEE SoutheastCon 2026 sobre si el ajuste eficiente en parametros (PEFT) hace a los modelos mas vulnerables a ataques adversariales. El adaptador incluye cifras de exito de ataques (TextFooler, TextBugger, BAE), lo que lo convierte en un artefacto de referencia para estudiar robustez adversarial de LoRA, no en un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con adaptador LoRA de rango 8 sobre `key`, `query` y `value` |
| Parametros totales | No disponible de forma explicita; el modelo base RoBERTa-base tiene aproximadamente 125 millones y el adaptador LoRA de rango 8 anade solo una fraccion pequena |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado a 512 en la evaluacion declarada) |
| Tipos de cuantizacion | No disponible; pesos del adaptador en safetensors, sin variantes GGUF ni cuantizaciones publicadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base `FacebookAI/roberta-base` y fusionar con `merge_and_unload()` si se quiere un modelo autonomo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `FacebookAI/roberta-base`, un transformer encoder bidireccional de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con cabecera de clasificacion de secuencias para 2 clases (`LABEL_0` = negativo, `LABEL_1` = positivo). El ajuste LoRA usa rango 8, alpha 32 y dropout 0.1, inyectado en las proyecciones `key`, `query` y `value` de la atencion, lo que deja congelados el resto de los pesos del modelo base.

El entrenamiento se hizo sobre el dataset `stanfordnlp/imdb` (resenas completas de peliculas en ingles) durante 5 epocas, con tasa de aprendizaje 3e-05, tamano de lote 64, optimizador Adam y semilla 42. El registro de entrenamiento muestra una funcion de perdida de validacion que baja de 0.2620 en la epoca 1 a 0.2363 en la epoca 5, con estancamiento practico entre las epocas 4 y 5. El autor advierte de que el checkpoint guardado puede corresponder a una epoca anterior a la ultima, lo que es un caveat relevante al reproducir. El adaptador se enmarca en la linea de investigacion del autor sobre robustez adversarial de PEFT: los resultados de ataque del articulo y la tesis indican que LoRA resiste de forma comparable al ajuste completo (27 victorias del ajuste completo, 26 de LoRA y 1 empate en 54 comparaciones), pero los ataques fuertes rompen ambos.

## Capacidades

- Clasificacion binaria de sentimiento (negativo/positivo) en resenas de peliculas en ingles.
- Procesamiento de textos de hasta 512 tokens; las resenas mas largas se truncan, lo que puede perder informacion del final.
- Inferencia por lotes con `transformers` y `peft`; soporta fusion del adaptador con `merge_and_unload()` para desplegar un modelo unico sin dependencia de PEFT.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No incluye tool calling, function calling ni capacidades de agente o razonamiento multi-paso.
- Sin modo de pensamiento ni etiquetas think.
- Capacidad multilingue limitada al ingles; no hay evaluacion en otros idiomas.
- Disenado como artefacto de investigacion en robustez adversarial, con cifras de ataque asociadas en la model card.

## Casos de uso

- Evaluacion de robustez adversarial en investigacion: el adaptador sirve como modelo de referencia para reproducir ataques TextFooler, TextBugger y BAE y comparar tasas de exito frente a ajuste completo. Es el uso principal declarado por el autor y encaja con el articulo de IEEE SoutheastCon 2026.
- Clasificacion de resenas de peliculas en un corpus de estudio: con 0.946 de accuracy y Macro F1 en IMDB, es util para etiquetar resenas en ingles de hasta 512 tokens en proyectos academicos o de analisis de opinion.
- Linea base en experimentos de PEFT: permite comparar variantes de rango, alpha o conjunto de modulos adaptados con un coste de entrenamiento bajo, gracias a que el adaptador ocupa solo unas decenas de megabytes y puede entrenarse en GPU de consumo.
- Docencia y aprendizaje de PEFT: el codigo de uso con `PeftModel.from_pretrained` y `merge_and_unload()` es un ejemplo minimo y reproducible de carga y fusion de adaptadores LoRA.
- Analisis de sentimiento en prototipos internos de habla inglesa: para volcados de opiniones o resenas de producto en ingles, sin texto adversarial y con revisión previa a produccion.
- Filtrado previo en pipelines de datos: puede usarse como clasificador economico para separar resenas positivas y negativas antes de un analisis mas profundo, siempre que se acepte la truncacion a 512 tokens y el riesgo de sesgo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el split de test de IMDB (25.000 ejemplos, truncado a 512 tokens). Las metricas figuran como no verificadas (`verified: false`).

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| IMDB (`stanfordnlp/imdb`) | test | Accuracy | 0.9463 |
| IMDB (`stanfordnlp/imdb`) | test | Macro F1 | 0.9463 |

Tasas de exito de ataque declaradas en la model card (provienen de la tesis del autor, no re-ejecutadas sobre esta carga concreta):

| Ataque | Tasa de exito |
|---|---|
| TextFooler | 99.6% |
| TextBugger | 86.6% |
| BAE | 62.7% |

No se han publicado otros resultados de benchmarks (como MMLU, HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0.5-1 GB en FP32 para RoBERTa-base (aproximadamente 125 millones de parametros mas la cabecera de clasificacion); cabe holgadamente en cualquier GPU de consumo reciente y en CPU para lotes pequenos.
- GPU recomendadas: no requiere GPU de datacenter; funciona en RTX 3060, RTX 4090, T4, A100 o H100 sin problemas, asi como en CPU.
- Tamano del adaptador: el repositorio ocupa 0.0 GB segun la ficha de Hugging Face, lo que lo hace transportable y facil de almacenar.
- Opciones de despliegue: `transformers` junto con `peft` (ruta documentada por el autor), o fusion con `merge_and_unload()` para exportar un modelo estandar y servirlo con frameworks de inferencia de texto clasificacion; no se han publicado convertidores a GGUF ni soporte verificado en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un encoder de 125 millones de parametros con entradas de hasta 512 tokens, se espera baja latencia en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asm3515/roberta-base-imdb-lora` | Adaptador LoRA rango 8 sobre RoBERTa-base (~125 M) | 512 tokens | 0.9463 accuracy y 0.9463 Macro F1 (declarado) | MIT | Hugging Face, 5 descargas |
| `FacebookAI/roberta-base` (base sin ajustar en IMDB) | ~125 M | 512 tokens | No aplica sin cabecera de clasificacion ajustada | MIT | Hugging Face |
| Otros clasificadores de sentimiento en IMDB basados en transformers | No disponible | No disponible | No disponible en la informacion proporcionada | Variable | No disponible |

No se dispone de datos comparativos verificados de terceros en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de referencias evaluadas con la misma metodologia en esta ficha.

## Limitaciones y advertencias

- Vulnerabilidad adversarial alta: el propio autor reporta tasas de exito de TextFooler del 99.6%, TextBugger del 86.6% y BAE del 62.7%; no debe usarse en entornos donde un adversario pueda manipular la entrada sin proteccion adicional.
- Entrenado solo en resenas de peliculas en ingles; el rendimiento esperado cae en otros dominios (productos, redes sociales) y en otros idiomas.
- Contexto maximo de 512 tokens: las resenas mas largas se truncan y se puede perder informacion determinante.
- No verificado: las metricas de IMDB figuran con `verified: false` y las de ataque proceden de la tesis, no de una re-ejecucion sobre esta carga.
- Checkpoint ambiguo: el autor avisa de que el modelo guardado puede corresponder a una epoca anterior a la ultima del registro de entrenamiento.
- Sin auditoria de sesgos: el autor declara que el modelo se construyo para investigacion y no se ha comprobado el sesgo.
- Dependencia del modelo base: para usarlo hay que cargar `FacebookAI/roberta-base` y el adaptador; no es un artefacto autonomo salvo que se fusione y se exporte.
- Licencia MIT: permite uso comercial con atribucion, pero no exime de los riesgos de robustez y sesgo descritos.
- Peso muy bajo en el ecosistema: 5 descargas y 0 likes en el momento de la consulta; poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/roberta-base-imdb-lora
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Articulo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis en Purdue University: https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados en GitHub: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor en GitHub: https://github.com/Asm3515
- Sitio personal del autor: https://www.theasmtheory.com
- Perfil del autor en LinkedIn: https://linkedin.com/in/ajinkyasmore
