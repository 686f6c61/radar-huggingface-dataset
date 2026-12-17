# EdonFetaji/translategemma-mk-sq

## Resumen

TranslateGemma MK-SQ es un ajuste fino (fine-tune) del modelo google/translategemma-12b-it, desarrollado por el usuario EdonFetaji, orientado a la traduccion entre macedonio (mk) y albanes (sq). El modelo parte de la familia TranslateGemma de Google, disenada especificamente para tareas de traduccion automatica, con 12.000 millones de parametros en su variante instruct (12b-it). El repositorio recoge varias ejecuciones de entrenamiento (runs) documentadas en carpetas independientes: TG-10, TG-10-CD10, TG-20 y TG-31-s1.

El modelo resuelve el problema de traduccion bidireccional en un par de idiomas de bajos recursos y poca cobertura en modelos generalistas: macedonio y albanes. Es relevante porque demuestra un flujo de ajuste fino incremental por etapas (general, domain y lexical) sobre un modelo base de traduccion, con registro de pasos, tokens procesados y commits asociados a cada run, lo que facilita la trazabilidad del entrenamiento.

El repositorio ocupa 91,5 GB, coherente con pesos en safetensors de un modelo de 12B en varias precisiones o multiples runs almacenados. El pipeline declarado es translation y los idiomas soportados son mk y sq. La licencia es Gemma, sujeta a los terminos de uso de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/translategemma-12b-it); detalles internos no disponibles |
| Parametros totales | 12B (segun el modelo base translategemma-12b-it) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | macedonio (mk), albanes (sq) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo base google/translategemma-12b-it, un transformer de 12.000 millones de parametros especializado en traduccion. La model card no detalla la arquitectura interna (numero de capas, dimensiones, atencion, etc.), por lo que esos datos figuran como no disponibles.

El entrenamiento se organiza en cuatro runs secuenciales documentados en la model card:

| Run | Etapa | Inicio (init_from) | Pasos | Tokens | Dev loss | Pesos | Commit |
|---|---|---|---|---|---|---|---|
| TG-10 | general | google/translategemma-12b-it | 4561 | 294.069.593 | no disponible | si | 3563a42feb |
| TG-10-CD10 | general (rama de comprobacion de tamano) | run:TG-10 | 2875 | 16.823.370 | no disponible | si | 5d681be09f |
| TG-20 | domain | run:TG-10 | 2933 | 189.436.435 | no disponible | si | fb50685fcc |
| TG-31-s1 | lexical | run:TG-20 | 645 | 41.729.491 | no disponible | si | no disponible |

El flujo muestra una progresion por etapas: un ajuste general inicial (TG-10) sobre el modelo base, una rama de comprobacion de tamano (TG-10-CD10), una etapa de dominio (TG-20) y una etapa lexical (TG-31-s1). No se especifican en la informacion disponible la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Traduccion automatica bidireccional entre macedonio y albanes (pipeline translation).
- Generacion de texto orientada a traduccion, heredada del modelo base TranslateGemma 12b-it.
- Capacidades multilingues limitadas al par mk-sq declarado en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica entre macedonio y albanes: el modelo puede traducir manuales, guias y articulos de forma bidireccional, aprovechando el ajuste especifico del par de idiomas frente a modelos generalistas con menor cobertura de estas lenguas.
- Localizacion de interfaces y contenidos web: integrado en un pipeline de traduccion (por ejemplo, via la API de inferencia o un servidor propio), permite traducir cadenas de UI y contenidos editoriales entre mk y sq de forma consistente.
- Atencion al cliente multilingue en la region de los Balcanes: el modelo puede servir como motor de traduccion en sistemas de soporte que atiendan consultas en macedonio y albanes, traduciendo mensajes entrantes y respuestas.
- Traduccion de contenido institucional y administrativo: documentos oficiales, comunicados y formularios entre ambos idiomas, donde el ajuste por dominio (run TG-20) sugiere especializacion en un ambito concreto.
- Normalizacion lexica y terminologia: la etapa lexical (TG-31-s1) apunta a un uso orientado a vocabulario y terminologia especifica, util para glosarios tecnicos o traduccion con terminologia controlada.
- Investigacion en traduccion de bajos recursos: el repositorio documenta pasos, tokens y commits por run, lo que lo hace util como referencia reproducible para estudiar ajuste fino incremental en pares de idiomas poco representados.
- Traduccion de corpus para entrenamiento de otros modelos: generacion de pares paralelos mk-sq a partir de texto monolingue para ampliar datasets de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente registra el numero de pasos y tokens por run; el campo dev loss aparece como "None" en todas las ejecuciones, por lo que no hay metricas de calidad (BLEU, chrF, COMET, etc.) reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. Como referencia orientativa para un modelo de 12B en safetensors, la inferencia en precision completa (fp16/bf16) requiere aproximadamente 24 GB de VRAM solo para pesos, mas memoria para el contexto; en cuantizacion de 8 bits rondaria los 12-13 GB y en 4 bits unos 7-8 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo, GPUs de clase profesional (A100 40/80 GB, H100) o consumer de gama alta (RTX 4090 24 GB) serian las candidatas habituales para precision completa.
- Cabe en consumer GPU: no confirmado en la informacion; en fp16 un 12B no cabe en GPUs de 16 GB o menos sin cuantizacion.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se listan vLLM, llama.cpp, Ollama ni TGI en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranslateGemma MK-SQ (este modelo) | 12B | no disponible | mk, sq | Gemma | Hugging Face (repo EdonFetaji/translategemma-mk-sq) |
| google/translategemma-12b-it | 12B | no disponible | multilingue (segun modelo base) | Gemma | Hugging Face (modelo base) |
| Modelos de traduccion genericos de 7B-13B | variable | variable | multilingue | variable | no disponible |

El modelo base google/translategemma-12b-it es la referencia directa: mismo tamano (12B) y misma licencia Gemma, pero sin el ajuste especifico para el par mk-sq. No se dispone de datos comparativos de rendimiento entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un fine-tune sobre datos no documentados, los sesgos del dataset de ajuste son desconocidos.
- Riesgo de alucinacion: no evaluado en la model card; en tareas de traduccion puede producir omisiones, adiciones o traducciones inconsistentes, especialmente fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: el modelo declara unicamente macedonio y albanes; no hay datos sobre longitud de contexto maxima ni sobre rendimiento fuera de ese par.
- Restricciones de licencia: licencia Gemma, sujeta a los Gemma Terms of Use (ai.google.dev/gemma/terms); es necesario revisar las condiciones de uso comercial y las clausulas de uso prohibido antes de desplegarlo en produccion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin resultados de benchmarks ni dev loss registrado; no se documentan cuantizaciones ni guias de despliegue. La calidad del ajuste no esta validada de forma publica.
- El repositorio almacena multiples runs en carpetas separadas (TG-10, TG-10-CD10, TG-20, TG-31-s1); es necesario consultar el README de cada carpeta para elegir los pesos adecuados.

## Enlaces

- Hugging Face: https://huggingface.co/EdonFetaji/translategemma-mk-sq
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Carpetas de runs en el repositorio: TG-10/, TG-10-CD10/, TG-20/, TG-31-s1/ (relativas a la raiz del repo)
