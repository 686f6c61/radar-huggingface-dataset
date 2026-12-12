# Kinjalgoswami/selector-repair-qwen35-4b-lora

## Resumen

selector-repair-qwen35-4b-lora es un adaptador LoRA publicado por Kinjalgoswami sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es muy concreto: reparar selectores CSS de scrapers que han dejado de funcionar tras un rediseno de la pagina web. El modelo recibe el nombre del campo, el selector que se rompio, el ultimo valor extraido y el HTML de la pagina nueva, y devuelve un selector actualizado o indica que el campo ya no existe.

El adaptador se entrena sobre un dataset propio (Kinjalgoswami/selector-repair) de 1.665 filas, en su mayoria redisenos sinteticos de paginas SWDE de 2011, y se distribuye como pesos PEFT en safetensors con licencia Apache 2.0. El repositorio ocupa unos 0,2 GB, lo que corresponde al tamano tipico de un adaptador LoRA de rango 32 sobre un modelo de 4B de parametros.

La relevancia practica del modelo esta en el nicho: automatiza el mantenimiento de pipelines de scraping, un problema recurrente y costoso en produccion. Los resultados publicados muestran una mejora notable en redisenos sinteticos (75,5% de precision frente al 42,5% del modelo base) y una reduccion drastica de selectores inventados cuando el campo ha desaparecido (6% frente al 64%), aunque la mejora en redisenos reales es marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (PEFT), rango 32, 2 epocas |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade una fraccion no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5-4B) |
| Idiomas soportados | en, de, hi, es, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El LoRA se entreno con rango 32 y 2 epocas sobre `train_export_v2.jsonl` (1.665 filas). Cada fila de entrenamiento paso un juez automatico antes de guardarse: el selector gold debe coincidir exactamente con un unico elemento del snippet y de la pagina completa, con el texto correcto. El dataset se puede reconstruir a partir de las etiquetas con `scripts/rebuild_dataset.py`; 140 de 140 filas muestreadas se reconstruyeron identicas byte a byte.

Los datos son un 99,4% en ingles y un 94% redisenos sinteticos de paginas SWDE de 2011. La version 2 del dataset anadio 300 filas de "modernizacion" para corregir dos carencias detectadas en la v1: ratingValue paso de 6 a 12 filas y los selectores gold de atributo pasaron de 10 a 247 (233 con `data-*`). El proceso de seleccion de la release se fijo el 10 de diciembre de 2026 y se basa en la precision combinada de validacion (val_real_v1 + val_swde_v1), nunca en los resultados de test. Se eligio v2 con la estrategia verify-and-pick: el modelo devuelve sus 4 mejores respuestas y `heal()` conserva la primera que coincide exactamente con un elemento de la pagina. Se probo tambien Qwen3.5-9B con los mismos datos (rango 16, 4 epocas), pero no se publico porque su validacion fue inferior (108/163 frente a 113/163).

## Capacidades

- Generacion de selectores CSS de reparacion a partir de HTML de pagina completa, nombre de campo, selector roto y ultimo valor extraido.
- Deteccion de campos desaparecidos: devuelve una respuesta "gone" cuando el campo ya no existe en la pagina.
- Decodificacion por beams (top 4) con verificacion posterior contra el DOM para elegir la respuesta valida.
- Soporte multilingue en ingles, aleman, hindi, espanol e italiano (aunque el entrenamiento es casi todo en ingles).
- Integracion como funcion `model_fn` en el pipeline `heal()` del repositorio del autor.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Mantenimiento automatico de scrapers de precios: cuando un e-commerce cambia su maquetacion, el modelo recibe el HTML nuevo y el selector antiguo y propone uno nuevo, reduciendo la intervencion manual en pipelines de monitorizacion.
- Extraccion de fichas de producto en agregadores: el modelo puede reparar selectores de campos como titulo, precio o disponibilidad tras redisenos, con verificacion contra la pagina para evitar valores erroneos.
- Scraping de datos estructurados en investigacion de mercado: util para mantener la continuidad de series historicas cuando cambian las plantillas de los sitios de origen.
- Pipelines de datos en produccion con CI/CD: el adaptador puede integrarse como paso de validacion que detecta selectores rotos y propone sustitutos antes de que el job de extraccion falle.
- Monitorizacion de precios y disponibilidad en comercio electronico: el modelo indica "gone" cuando un producto desaparece, lo que permite distinguir entre un fallo de scraping y una retirada real del campo.
- Limpieza de datasets web a gran escala: reparacion semiautomatica de selectores en corpus scrapeados antes de su publicacion o analisis.
- Migracion de scrapers legacy: ayuda a actualizar selectores antiguos (incluidos selectores de atributo con `data-*`) a las maquetaciones actuales.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjuntos de test congelados el 9 de diciembre de 2026):

| Conjunto de test | Qwen3.5-4B base | Base + verify-and-pick | Este modelo + verify-and-pick |
|---|---|---|---|
| Redisenos sinteticos de 16 sitios no vistos (test_swde_v1) | 139/327 (42,5%) | 181/327 (55,4%) | 247/327 (75,5%) |
| Tasa de selectores inventados en filas "gone" (test_swde_v1) | 64% | 43% | 6% |
| Redisenos reales, 12 sitios, 5 idiomas (test_real_v1) | 142/169 (84,0%) | 147/169 (87,0%) | 148/169 (87,6%) |

Resultados de validacion para la seleccion de release (modelo solo, sin verify-and-pick):

| Candidato | val_real_v1 | val_swde_v1 | Combinada |
|---|---|---|---|
| Qwen3.5-4B sin ajuste | 40/40 | 35/123 | 75/163 |
| Qwen3.5-4B + LoRA v1 | 40/40 | 40/123 | 80/163 |
| Qwen3.5-4B + LoRA v2 | 40/40 | 73/123 | 113/163 |

En redisenos reales el modelo ajustado queda en 144/169 frente a 142/169 del base (sin verify), una diferencia de 2 filas que el autor califica de "sin cambio claro". En aleman empeora: 18/36 frente a 27/36 del base (v1: 14/36). En ingles mejora: 71/76 frente a 61/76.

## Requisitos de hardware

- Inferencia en fp16 sobre una GPU T4 de 16 GB, segun la model card (configuracion usada por el autor).
- El modelo base Qwen3.5-4B cabe en GPUs de consumo con 16 GB o mas de VRAM en fp16; con cuantizacion de 4 bits podria ejecutarse en GPUs de 8 GB, aunque no se documentan cuantizaciones especificas del adaptador.
- GPU recomendadas: T4 (validada por el autor), A100/H100 para mayor throughput, RTX 4090 para uso en consumer.
- Despliegue: transformers + peft (requerido por el adaptador); el modelo base puede servirse con vLLM o TGI, pero el adaptador LoRA debe combinarse o cargarse con soporte PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| selector-repair-qwen35-4b-lora | 4B (base) + LoRA | no disponible | Reparacion de selectores CSS | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | segun Qwen3.5-4B | Hugging Face |
| Qwen3.5-9B + LoRA v2 (no publicado) | 9B | no disponible | Mismo dataset v2 | no disponible | No liberado |

No se dispone de otros adaptadores comparables de reparacion de selectores en la informacion proporcionada.

## Limitaciones y advertencias

- El aleman empeora en redisenos reales: 23/36 frente a 30/36 con la misma verificacion, y las 36 filas alemanas provienen de un unico sitio (chefkoch.de).
- Los datos de entrenamiento son un 99,4% en ingles y un 94% redisenos sinteticos de paginas SWDE de 2011, lo que limita la generalizacion a sitios modernos.
- ratingValue es muy raro en entrenamiento: 12 de 1.665 filas.
- En test_real_v1 el valor no cambia en 137 de 169 filas, lo que favorece la busqueda por texto y puede inflar la precision aparente.
- La verificacion "verified" solo garantiza que existe un elemento real con texto, no que el valor sea el correcto; una respuesta "gone" no se puede verificar.
- El modelo puede inventar selectores cuando el campo ha desaparecido, aunque la tasa baja al 6% con verify-and-pick.
- La seleccion de release se hizo con validacion, no con test; los resultados de test son los reportados y estan congelados.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-4B y las dependencias torch, transformers y peft.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Kinjalgoswami/selector-repair-qwen35-4b-lora
- Dataset: https://huggingface.co/datasets/Kinjalgoswami/selector-repair
- Codigo, evaluacion y `heal()`: https://github.com/KinjalGoswami68/selector-repair
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
