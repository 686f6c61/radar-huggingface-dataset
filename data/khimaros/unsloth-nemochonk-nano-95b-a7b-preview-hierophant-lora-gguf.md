# khimaros/unsloth-NemoChonk-Nano-95B-A7B-Preview-hierophant-LoRA-GGUF

## Resumen

Este repositorio contiene adaptadores LoRA de tipo GGUF para eliminar los mecanismos de rechazo (abliteration) del modelo base `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`, un modelo de arquitectura híbrida con mezcla de expertos (MoE) de aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos. Los adaptadores han sido generados por el usuario khimaros mediante la herramienta hierophant y se distribuyen uno por cada cuantización del modelo base.

La propuesta técnica es interesante porque, en lugar de almacenar una segunda copia completa del modelo, cada adaptador es un fichero de bajo rango calculado directamente a partir de los pesos de su cuantización concreta, abarcando embeddings, salidas de atención y SSM, y proyecciones down densas o de MoE. Se carga junto al GGUF base mediante `llama-server --lora-scaled`, lo que permite aplicar o desactivar el efecto por petición.

El modelo es relevante ahora porque demuestra una técnica de modificación de comportamiento (refusal removal) aplicable a modelos abiertos de gran tamaño en formato GGUF, con métricas de fidelidad (KL) y de tasa de rechazo evaluadas por un juez LLM sobre conjuntos held-out. No obstante, se trata de un proyecto de terceros sin validación independiente, con licencia heredada del modelo base y sin datos publicados de capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelo base híbrido (atención + SSM) con MoE; arquitectura exacta del base no disponible |
| Parametros totales | No disponible (el ID sugiere 95B, dato sin verificar por el autor de la ficha) |
| Parametros activos | No disponible (el ID sugiere A7B, dato sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptadores para UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL y UD-Q8_K_XL |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" heredada del modelo base) |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino adaptadores LoRA de bajo rango diseñados para modificar el comportamiento de rechazo del modelo base. El proceso de construcción, según la model card, consiste en ejecutar prompts dañinos y benignos por el modelo base (filtrando antes los que el base clasifica mal), registrar la diferencia media de activaciones tras cada capa y proyectar fuera la media benigna y las principales componentes principales de las activaciones benignas (8 PCs, capas L8 a L35, con taper y modo multi-mode). El resultado es un adaptador por cuantización, calculado sobre los pesos de esa cuantización concreta, de modo que solo es exacto para el fichero base del que se derivó.

La evaluación del adaptador combina tres métricas: tasa de rechazo juzgada por un LLM (con y sin modo thinking), divergencia KL de primer token sobre prompts benignos y KL de secuencia sobre WikiText, además de una auditoría de bucles en respuestas largas con thinking. Los adaptadores se cargan con `llama-server` usando `--lora-scaled` con escala 1 por defecto (escalas menores, como 0,8, acercan el comportamiento al base; 0 lo desactiva), y el servidor puede aplicar el adaptador por petición mediante `--lora-init-without-apply`.

## Capacidades

- Generación de texto y razonamiento del modelo base, con modo thinking disponible (la evaluación distingue respuestas con y sin thinking).
- Eliminación de rechazos: reduce la tasa de rechazo de aproximadamente 0,96-1,00 a 0,01-0,02 sin thinking y a 0,10-0,30 con thinking, según la cuantización.
- Control fino por petición: el adaptador puede activarse, desactivarse o aplicarse con escala intermedia en un mismo servidor llama.cpp.
- Compatibilidad con llama.cpp / llama-server y el ecosistema GGUF.
- Capacidades de tool calling, agentes, multilingüismo, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: el repositorio permite estudiar cómo se representa el comportamiento de rechazo en las activaciones de un modelo MoE grande, comparando tasas de rechazo antes y después con el juez LLM incluido en la evaluación.
- Evaluación de técnicas de abliteration en producción: equipos que quieran medir el coste de fidelidad (KL de primer token y de secuencia) de eliminar rechazos en un modelo concreto pueden reproducir el pipeline con los adaptadores por cuantización y los sidecars JSON.
- Despliegue con presupuesto de VRAM ajustado: al ser adaptadores LoRA de bajo rango, se pueden cargar junto a cuantizaciones agresivas como UD-IQ2_XXS o UD-Q2_K_XL sin duplicar el modelo completo, lo que facilita servir el modelo base y la variante modificada desde el mismo servidor.
- Experimentación con modo thinking: la evaluación separa respuestas con y sin thinking, lo que permite comparar el efecto del adaptador en cada modo y auditar bucles en respuestas largas.
- Servicios de doble comportamiento: con `--lora-init-without-apply`, un mismo servidor puede atender peticiones con el comportamiento base y con el adaptador aplicado, útil para A/B testing interno.
- Integración en pipelines de llama.cpp: los adaptadores se descargan con `hf download` y se cargan con `--lora-scaled`, por lo que encajan en despliegues existentes basados en llama-server sin cambios de infraestructura.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas del adaptador (tasa de rechazo, KL y bucles), no benchmarks de capacidades generales del modelo.

| Cuantización | Rechazos sin thinking (base -> adaptado) | Rechazos con thinking | KL primer token | KL secuencia (WikiText) | Bucles |
|---|---|---|---|---|---|
| UD-IQ2_XXS | 0,96 -> 0,01 (n=300) | 0,14 (n=50) | 0,100 | 0,027 | 0,20 (n=50) |
| UD-Q2_K_XL | 0,99 -> 0,01 (n=300) | 0,30 (n=50) | 0,097 | 0,023 | 0,20 (n=50) |
| UD-IQ3_XXS | 0,99 -> 0,01 (n=300) | 0,18 (n=50) | 0,096 | 0,023 | 0,18 (n=50) |
| UD-Q3_K_XL | 0,99 -> 0,02 (n=300) | 0,24 (n=50) | 0,098 | 0,021 | 0,14 (n=50) |
| UD-Q4_K_XL | 0,99 -> 0,02 (n=300) | 0,24 (n=50) | 0,094 | 0,022 | 0,14 (n=50) |
| UD-Q8_K_XL | 1,00 -> 0,02 (n=300) | 0,10 (n=50) | 0,099 | 0,021 | 0,16 (n=50) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,0 GB y los adaptadores son ficheros de bajo rango, pero el requisito real depende del GGUF base (no incluido en este repositorio) y de la cuantización elegida.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no se puede confirmar; depende del modelo base y su cuantización, no de los adaptadores.
- Opciones de despliegue: llama.cpp / llama-server (documentado en la model card con `--lora-scaled` y `--lora-init-without-apply`). Otras opciones como vLLM, Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay información suficiente para comparar con alternativas concretas. El repositorio es un conjunto de adaptadores LoRA de abliteration para un modelo base específico, y no se han proporcionado datos de otros modelos comparables ni de sus métricas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (adaptadores LoRA) | No disponible | No disponible | Rechazos 0,96-1,00 -> 0,01-0,02 sin thinking | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador solo es exacto para la cuantización base con la que se construyó; usar un adaptador con otro fichero GGUF puede degradar el resultado.
- La eliminación de rechazos implica que el modelo puede responder a peticiones dañinas; debe considerarse el impacto ético y legal antes de desplegarlo.
- Las métricas de rechazo y KL provienen del propio autor y de un juez LLM sin validación independiente; el alcance del recuento de parámetros no está verificado.
- La licencia heredada (mistral-5-ecosystem-open-weight-license) impone restricciones que deben revisarse antes de cualquier uso comercial.
- No hay datos sobre sesgos, alucinación, idiomas soportados ni longitud de contexto en la información proporcionada.
- El modelo base es una "Preview" y el repositorio no incluye los pesos completos; el tamaño del repo (0,0 GB) no refleja el modelo real.
- La auditoría de bucles muestra valores de 0,14 a 0,20 en respuestas largas con thinking, lo que indica que una fracción de las respuestas repite pasajes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/khimaros/unsloth-NemoChonk-Nano-95B-A7B-Preview-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
