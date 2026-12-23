# agbalu/Dihya-22M

## Resumen

Dihya-22M es un modelo de identificacion de idioma (language identification) de 22 millones de parametros (21.999.616 publicados) desarrollado por agbalu. Se trata de un Conv-Transformer a nivel de byte disenado especificamente para el continuo dialectal bereber (amazigh) y el arabe del norte de Africa, cubriendo 22 clases repartidas en cinco sistemas de escritura: variedades amazigh en alfabeto latino y neo-tifinagh, dialectos arabes magrebies (darija argelina y marroqui) en escritura arabe y arabizi latino, arabe estandar moderno y lenguas del mundo.

El modelo resuelve un problema concreto de contaminacion de corpus: los identificadores de idioma de proposito general (como `lid218e` de NLLB o GlotLID) colapsan las variedades hermanas del bereber en kabyle, etiquetando erroneamente hasta el 91,3 % del shawiya o el 80,7 % del tarifit. Dihya-22M amplia el inventario de clases de 7 a 22 respecto a su predecesor Dihya-5M y anade neo-tifinagh, darija argelina, darija marroqui y arabizi.

Es relevante ahora porque incluye un mecanismo de prediccion conforme (split-conformal) que devuelve un conjunto de etiquetas cuando el texto es ambiguo, algo util para filtrar corpus multilingues de bajo recurso sin introducir sesgos silenciosos. Su licencia es la AƔBALU Community Model License 1.0, gratuita solo para uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv-Transformer a nivel de byte (byte-level) |
| Parametros totales | 22,0 M (21.999.616 publicados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kab, shi, rif, taq, tzm, shy, mzb, arq, ary, ara, fra, eng, spa, zho (22 clases en total) |
| Licencia | AƔBALU Community Model License 1.0 (uso no comercial gratuito; uso comercial requiere acuerdo aparte) |
| Formato de pesos | safetensors |
| Tarea | text-classification (identificacion de idioma) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Dihya-22M es un Conv-Transformer a nivel de byte, lo que le permite operar directamente sobre texto sin tokenizador subword y manejar de forma nativa multiples sistemas de escritura (latino, arabe, neo-tifinagh y arabizi). El modelo tiene 21.999.616 parametros publicados y se distribuye en formato safetensors con codigo personalizado (`custom_code`).

El entrenamiento se realizo sobre un conjunto de datos de 113.974 frases de entrenamiento y 7.145 de desarrollo, con un conjunto de evaluacion held-out de 14.247 frases repartidas en 36 celdas `(idioma, dominio)` y 22 clases. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Una innovacion destacable es la inclusion de un cuantil de conformal split-conformal ($\hat{q} = 0,9526$ con cobertura nominal del 99,0 %, que alcanza una cobertura empirica del 98,28 %), que permite devolver un conjunto de etiquetas en lugar de una sola cuando el texto cae en la frontera del continuo dialectal.

## Capacidades

- Identificacion de idioma sobre 22 clases en cinco sistemas de escritura.
- Discriminacion fina entre variedades del continuo bereber: kabyle, shawiya, tarifit, tashelhit, tamasheq, tamazight del Atlas Central, tumzabt y amazigh marroqui.
- Clasificacion de darija argelina (`arq`) y marroqui (`ary`) tanto en escritura arabe como en arabizi latino.
- Deteccion de arabe estandar moderno (`ara`) y lenguas del mundo (`fra`, `eng`, `spa`, `zho`).
- Prediccion conforme que devuelve conjuntos de etiquetas ante ambiguedad.
- Operacion a nivel de byte, sin tokenizador subword, lo que facilita el manejo de ortografias mixtas y ruido de red.
- No dispone de generacion de texto, razonamiento, codigo, vision ni tool calling: es un clasificador puro.

## Casos de uso

- Filtrado de corpus multilingues para entrenamiento: el modelo puede etiquetar documentos web o paralelos antes de incorporarlos a un dataset, evitando que texto shawiya o tarifit quede etiquetado como kabyle y contamine el corpus resultante.
- Construccion de datasets de bajo recurso: al distinguir variedades amazigh en alfabeto latino y neo-tifinagh, permite separar subcorpus por variedad y escritura para proyectos de investigacion linguistica o de traduccion automatica.
- Enrutamiento linguistico en aplicaciones de atencion al ciudadano: clasificar la variedad del usuario (kabyle, darija, arabe estandar) para dirigir la consulta al modulo de procesamiento o al traductor adecuado.
- Moderacion y analisis de contenido en redes sociales magrebies: el modelo cubre arabizi y darija, habituales en comentarios informales, lo que permite segmentar el trafico por idioma antes de aplicar politicas de moderacion.
- Auditoria de calidad de pipelines de datos existentes: comparar las etiquetas de un filtro basado en `lid218e` o GlotLID con las de Dihya-22M para cuantificar la tasa de confusion hacia kabyle y corregirla.
- Investigacion sobre dialectologia y variacion ortografica: el modelo sirve como linea base reproducible para medir la confusion entre variedades hermanas y evaluar el efecto de la escritura (latino frente a tifinagh).
- Deteccion de ambiguedad en textos cortos: gracias a la prediccion conforme, se pueden aislar frases sin marcadores dialectales distintivos para revision humana en lugar de forzar una etiqueta unica.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto held-out de 14.247 frases en 36 celdas `(idioma, dominio)`:

| Metrica | Valor |
|---|---|
| Accuracy sobre 22 clases | 91,90 % |
| Macro-F1 sobre 22 clases | 0,9180 |
| Recall minimo por clase | >= 71,4 % |
| Recall del peor grupo (celda shawiya mas escasa) | 63,33 % |

Comparativa declarada por el autor frente a identificadores publicos:

| Sistema | Accuracy | Clases que puede nombrar | Cobertura amazigh | Darija y arabizi |
|---|---|---|---|---|
| Dihya-22M | 91,90 % | 22 de 22 | 13 variedades (latino y tifinagh) | `arq`, `ary`, arabizi |
| Dihya-5M | 85,52 % | 7 de 22 | 6 variedades (solo latino) | ninguna |
| GlotLID | 41,78 % | 3 de 22 | 3 variedades (solo latino) | conflacionado / sin arabizi |
| NLLB `lid218e` | 28,33 % | 2 de 22 | 2 variedades (solo latino) | conflacionado / sin arabizi |

Tasa de confusion hacia la etiqueta kabyle (porcentaje de texto de cada variedad mal etiquetado como kabyle):

| Idioma verdadero | Escritura | Dihya-22M | Dihya-5M | GlotLID | `lid218e` |
|---|---|---|---|---|---|
| Tashelhit | latino | 1,38 % | 2,0 % | 17,3 % | 79,3 % |
| Tarifit | latino | 1,38 % | 6,7 % | 90,0 % | 80,7 % |
| Tumzabt | latino | 1,88 % | no disponible | no disponible | no disponible |
| Tamazight del Atlas Central | latino | 2,58 % | 16,0 % | 66,7 % | 73,3 % |
| Shawiya | latino | 21,43 % | 19,3 % | 96,0 % | 91,3 % |
| Tamasheq | latino | 0,16 % | 7,3 % | 0,0 % | 6,7 % |
| Tashelhit | tifinagh | 0,50 % | no disponible | no disponible | no disponible |
| Tamazight del Atlas Central | tifinagh | 0,00 % | no disponible | no disponible | no disponible |
| Tarifit | tifinagh | 0,00 % | no disponible | no disponible | no disponible |
| Marroqui estandar | tifinagh | 2,12 % | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (22 M de parametros en float32 ocupan aproximadamente 88 MB de pesos); en la practica el modelo cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.). No se necesita A100 ni H100.
- Cabe en GPU consumer: si, en todas las gamas actuales y en muchos dispositivos de borde.
- Opciones de despliegue: `transformers` (libreria declarada, con `custom_code`), exportacion a ONNX no confirmada en la informacion disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto | Accuracy declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dihya-22M | 22,0 M | 22 (5 escrituras) | no disponible | 91,90 % | AƔBALU Community Model 1.0 (comercial con acuerdo) | Hugging Face |
| Dihya-5M | no disponible | 7 | no disponible | 85,52 % | no disponible | Hugging Face (mismo autor) |
| GlotLID | no disponible | 3 de las 22 relevantes | no disponible | 41,78 % en este conjunto | no disponible | publico |
| NLLB `lid218e` | no disponible | 2 de las 22 relevantes | no disponible | 28,33 % en este conjunto | no disponible | publico |

## Limitaciones y advertencias

- Sesgo hacia kabyle en shawiya: la tasa de confusion de shawiya hacia kabyle es del 21,43 %, la mas alta del modelo, aunque inferior a la de GlotLID (96,0 %) y `lid218e` (91,3 %).
- Ambiguedad real en frases cortas: las variedades amazigh comparten vocabulario y la evidencia discriminante es sobre todo afijal y fonotactica; sin marcadores dialectales, el texto es genuinamente ambiguo y conviene usar la salida conforme en lugar de una etiqueta unica.
- Cobertura de dominios limitada: la evaluacion se hizo sobre 36 celdas `(idioma, dominio)`; el comportamiento fuera de esos dominios no esta documentado.
- Licencia restrictiva para produccion: el uso comercial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago con el autor; los ejemplos de uso de la model card no conceden permiso comercial.
- Terminos upstream: la licencia indica que tambien aplican los terminos de las fuentes originales.
- No es un modelo generativo: no sirve para generacion de texto, razonamiento, codigo ni tool calling.
- Resultados no verificados: las metricas del model-index figuran con `verified: false`, es decir, son declaraciones del autor no auditadas de forma independiente.
- Longitud de contexto y cuantizaciones no documentadas: no hay informacion publicada sobre la ventana maxima de entrada ni sobre soporte de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Dihya-22M
- Licencia del modelo: https://huggingface.co/agbalu/Dihya-22M/resolve/main/LICENSE-MODEL
- Licencia en el repositorio: https://huggingface.co/agbalu/Dihya-22M/blob/main/LICENSE-MODEL
- Contacto para acuerdo comercial: mailto:abderahmane.ainouche.ai@gmail.com
- Referencias citadas en los tags del modelo: arXiv:1906.07413, arXiv:1911.08731, arXiv:2506.15304
