# JSW5307/qwen35-4b-kg-extractor-med

## Resumen

`qwen35-4b-kg-extractor-med` es un adaptador LoRA publicado por el usuario JSW5307 sobre el modelo base `Qwen/Qwen3.5-4B`. Su proposito es la extraccion de grafos de conocimiento (knowledge graph) a partir de documentos: recibe un esquema (definiciones de tipos de entidad, relaciones y eventos) junto con un documento y devuelve un JSON con `entities`, `triples` y `events` restringido al esquema y al contenido del texto.

El adaptador se ha afinado especificamente en el dominio de autorizacion de medicamentos en Corea (documentos tabulares de informacion de autorizacion de la agencia regulatoria y documentos descriptivos del servicio de informacion de medicamentos), con el objetivo declarado de generalizar a esquemas de otros dominios mediante entrenamiento con esquemas variados. El publico objetivo son equipos de desarrollo de negocio farmaceutico que quieren localizar relaciones entre fabricantes por contrato o productos competidores con el mismo principio activo.

Es un proyecto de investigacion con 0 descargas y 0 likes en el momento de la consulta, entrenado en una unica GPU de 32 GB. La relevancia practica es metodologica: demuestra un flujo completo de SFT con LoRA sobre un modelo de 4B para una tarea estructurada de extraccion con esquema, con evaluacion mediante F1 de triples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `Qwen/Qwen3.5-4B` (arquitectura del modelo base no detallada en la informacion disponible) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base es de 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 (publicado por el autor); el resto de cuantizaciones GGUF no se detallan |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA con r=16, alpha=32 y aplicacion all-linear con dropout 0.05, entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`. La configuracion de SFT fue: tasa de aprendizaje 1e-4, 2 epocas, longitud maxima 3072 tokens, batch 2 con acumulacion de gradientes 8 (batch efectivo 16) y 134 pasos totales. Se selecciono el checkpoint de la epoca 1 (67 pasos, perdida de validacion 0.0188 frente a 0.0201 en la epoca 2). El entrenamiento se ejecuto en una RTX PRO 4500 Blackwell de 32 GB, con 33,6 minutos para SFT (pico de 12,3 GB de memoria) y 4,2 minutos para el intento de DPO. El entorno fue transformers 5.27.1, trl 1.20.0, peft 0.22.0, torch 2.8.0 y fla-core 0.5.0.

El conjunto de datos, `JSW5307/kg-extract-data-med`, contiene 291 documentos del dominio (221 tabulares y 70 descriptivos, con una media de 747 caracteres), divididos por documento en 204 de entrenamiento, 29 de validacion y 58 de test. En filas: 1.065 de entrenamiento (612 del dominio propio mas 453 de datos comunes de politicas de bienestar y de la industria cinematografica coreana), 81 de validacion (58 mas 23) y 58 de test (solo del dominio propio). Las etiquetas de los documentos tabulares se generaron con reglas; las de los documentos descriptivos se obtuvieron de borradores de un LLM filtrados por verificacion contra el texto original (`grounded`), con revision manual de 38 filas. Se intento tambien DPO (beta 0.1, tasa 5e-6, 1 epoca de 15 pasos, modelo de referencia el SFT, 134 pares: 24 reales y 110 de codigo), pero no mejoro la validacion (F1 0.928 frente a 0.929 del SFT) y se descarto.

## Capacidades

- Extraccion de entidades, relaciones (triples) y eventos en JSON a partir de un esquema y un documento.
- Restriccion al esquema: el modelo esta entrenado para emitir solo relaciones y eventos definidos en el esquema y solo contenido presente en el documento.
- Generalizacion a esquemas nuevos: el entrenamiento con esquemas variados busca habilitar el uso en dominios no vistos.
- Generacion de texto conversacional y modo de razonamiento (el autor recomienda desactivar las etiquetas think en inferencia).
- Inferencia determinista recomendada: temperatura 0.
- Soporte de despliegue via transformers + peft y via llama.cpp/llama-server con GGUF Q8_0.
- Capacidad multilingue limitada al coreano (`ko`).

## Casos de uso

- Extraccion de grafos de conocimiento en autorizacion de medicamentos: dado un documento tabular de autorizacion regulatoria y un esquema de entidades, relaciones y eventos, el adaptador devuelve un JSON con `entities`, `triples` y `events` restringido al esquema, lo que permite construir una base de datos de relaciones entre fabricantes, principios activos y productos.
- Analisis de competencia farmaceutica: equipos de desarrollo de negocio pueden alimentar documentos regulatorios para localizar fabricantes por contrato y productos con el mismo principio activo mediante consultas sobre los triples extraidos.
- Procesamiento de documentos descriptivos de medicamentos: los documentos narrativos del servicio de informacion de medicamentos se convierten en triples verificables contra el texto original, gracias al filtrado `grounded` aplicado en la generacion de etiquetas.
- Integracion en pipelines de extraccion con esquema configurable: al entrenarse con esquemas variados, el adaptador puede aplicarse a dominios nuevos cambiando unicamente el esquema de entrada, sin reentrenar, aunque con rendimiento no verificado fuera del dominio medico.
- Despliegue en servidor local con llama.cpp: el GGUF Q8_0 permite servir el modelo con `llama-server` en entornos con GPU de gama media, util para procesar lotes de documentos regulatorios en local sin dependencia de la nube.
- Prototipado de evaluacion de extraccion estructurada: el repositorio incluye el esquema de prompts (instruccion de sistema, `스키마:` y `문서:`) y una evaluacion con F1 de triples, util como plantilla para medir sistemas de extraccion propios.
- Revision asistida de documentos regulatorios: el modelo marca relaciones y eventos candidatos que un revisor humano contrasta con el texto original, reduciendo el trabajo manual de lectura de tablas de autorizacion.

## Benchmarks y rendimiento

Evaluacion con el `scorers.py` oficial (F1 de triples). El test consta de 58 filas del dominio propio; el checkpoint SFT se selecciono en validacion (F1 0.929 frente a 0.928 del DPO) y se evaluo una sola vez en test.

| Metodo | F1 de triples en test propio | Puntuacion de ranking en dev publico (GGUF Q8_0) |
|---|---|---|
| Qwen3.5-4B original | 0.613 | No medido |
| SFT (final, este adaptador) | 0.952 | 0.318 (F1 0.483, tasa de respuesta a preguntas de experto 0.154) |

La puntuacion de ranking en dev publico se define como 0.5 x F1 de triples + 0.5 x tasa de respuesta a preguntas de experto (129 documentos de dev, llama-server, temperatura 0). En validacion, el F1 paso de 0.554 en el modelo original a 0.929 con SFT.

## Requisitos de hardware

- El entrenamiento SFT se realizo en una RTX PRO 4500 Blackwell de 32 GB con un pico de 12,3 GB de memoria, lo que indica que el ajuste cabe en GPU de consumo de gama alta con 16 GB o mas.
- Para inferencia con el adaptador en precision nativa se necesita cargar el modelo base de 4B mas el adaptador; la VRAM exacta no esta disponible en la informacion proporcionada.
- El GGUF Q8_0 publicado permite inferencia en llama.cpp; el tamano del repo es de 4,6 GB, aunque la VRAM exacta por cuantizacion no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor uso una RTX PRO 4500 Blackwell de 32 GB para entrenar.
- Opciones de despliegue confirmadas: transformers + peft (codigo de ejemplo en la model card) y llama.cpp via `llama-server -hf JSW5307/qwen35-4b-kg-extractor-med:Q8_0 --port 8090`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de referencia es el modelo base sin ajustar:

| Modelo | Parametros | Contexto | F1 de triples en test propio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4B | No disponible | 0.613 | No disponible | Hugging Face |
| qwen35-4b-kg-extractor-med (este adaptador) | LoRA sobre 4B | No disponible | 0.952 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado solo en un dominio (autorizacion de medicamentos) y con tablas de hasta 10 filas; el rendimiento en tablas largas u otros formatos (informes financieros, articulos cientificos) no esta verificado.
- Las etiquetas de los documentos tabulares se generaron con reglas sobre documentos estructuralmente regulares; en documentos reales irregulares el modelo puede omitir elementos o crear relaciones fuera del esquema.
- En test quedan una media de 0.4 elementos por documento que no aparecen en el texto original (alucinacion residual).
- En el dev publico (informes anuales) la puntuacion de ranking baja a 0.318 (F1 0.483, tasa de respuesta a preguntas 0.154): omite muchos elementos en tablas largas y falla a menudo en las columnas de eventos (`지분보유`, `보증`) y en la direccion de relaciones (`종속회사`); tambien inventa nombres de relaciones ausentes del esquema.
- El intento de DPO no mejoro el rendimiento porque solo habia 24 pares de errores reales del modelo.
- Solo soporta coreano.
- No debe usarse para juicio medico ni prescripcion; es una herramienta de extraccion de hechos y los resultados deben verificarse contra el texto original.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-4B` tiene su propia licencia que debe revisarse.
- Proyecto con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JSW5307/qwen35-4b-kg-extractor-med
- Dataset de entrenamiento: https://huggingface.co/datasets/JSW5307/kg-extract-data-med
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
