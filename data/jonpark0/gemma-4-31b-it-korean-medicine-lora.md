# jonpark0/gemma-4-31B-it-korean-medicine-lora

## Resumen

`jonpark0/gemma-4-31B-it-korean-medicine-lora` es un adaptador LoRA sobre el modelo multimodal `google/gemma-4-31B-it`, desarrollado por Yeochoon Park (jonpark0). Su objetivo es especializar un LLM abierto de gran tamano (31B parametros) en el dominio de la medicina tradicional coreana (hanuihak), mejorando tareas como el dialogo sobre textos clasicos, la traduccion de documentos historicos y la consulta de terminologia medica en coreano.

El adaptador se entrena sobre 32.000 ejemplos derivados de datos publicos del Instituto Coreano de Medicina Oriental (Korea Institute of Oriental Medicine) y de un conjunto de terminologia y ontologia bajo licencia Apache 2.0. Con dos unicos epochs de entrenamiento y LoRA r=32, el autor reporta mejoras sustanciales en F1 por caracter en tareas generativas del dominio (por ejemplo, traduccion de textos clasicos de 36,8 a 78,3 y definicion de terminos de 13,8 a 30,9), a costa de una ligera caida en benchmarks generalistas (KMMLU-Pro-2026).

Es relevante porque muestra una receta reproducible y de bajo coste para adaptar LLMs de 30B+ a nichos profesionales altamente especializados, y porque publica tanto el adaptador como el dataset de SFT y un informe tecnico en Zenodo. Su uso esta explicitamente restringido a investigacion no comercial y no debe emplearse para decisiones diagnosticas o de prescripcion reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal denso (modelo base `google/gemma-4-31B-it`) |
| Parametros totales | 31B en el modelo base; 244.858.880 parametros en el adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se especifica en la informacion) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las opciones de cuantizacion dependen del modelo base) |
| Idiomas soportados | Coreano (`ko`); el modelo base soporta multilingue, pero el adaptador esta orientado a coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) de rango 32, alpha 32 y dropout 0,05, aplicado unicamente a las capas lineales de atencion y MLP del modelo de lenguaje de `google/gemma-4-31B-it`. No incluye adaptadores para los encoders de imagen o audio. El total de modulos adaptados es 410, con 244.858.880 parametros entrenables. El entrenamiento usa tasa de aprendizaje 1e-4 con scheduler coseno, batch 16 y secuencia maxima de 768 tokens durante 1 epoch sobre 32.000 ejemplos, lo que implica un regimen muy acotado de actualizacion (38,4 millones de tokens procesados aproximadamente).

Los datos provienen de tres fuentes: (1) el servicio de informacion bibliografica clasica del Instituto Coreano de Medicina Oriental (16.000 pares de dialogo sobre textos clasicos y libros de texto modernos, 5.440 pares de traduccion y 1.449 resumenes de capitulos), (2) un conjunto publico de terminologia y ontologia de medicina coreana bajo Apache 2.0 (9.111 registros sobre definiciones, composicion de formulas, indicaciones y alias de hierbas) y (3) no se emplean preguntas de examen en el entrenamiento. No se describe un proceso de RLHF o DPO tras el SFT, ni innovaciones arquitectonicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y dialogo multi-turno en coreano sobre textos clasicos de medicina tradicional.
- Traduccion de textos clasicos de medicina coreana a coreano moderno.
- Generacion y consulta de definiciones de terminos medicos, composicion de formulas, indicaciones y alias herbales.
- Resumenes de capitulos y secciones de textos medicos clasicos.
- Hereda del modelo base capacidades multimodales (imagen y audio segun la model card), aunque el adaptador no entrena ni modifica los encoders correspondientes.
- Tool calling, agentes, modo de razonamiento extendido y otras capacidades del modelo base: no disponible en la informacion proporcionada para el adaptador.
- Capacidades multilingues del modelo base: no disponible para el adaptador (el entrenamiento se limita a coreano).

## Casos de uso

- Investigacion academica en medicina tradicional coreana: el adaptador se usa como asistente de consulta sobre textos clasicos, dado que el entrenamiento cubre 16.000 pares de dialogo del Instituto Coreano de Medicina Oriental.
- Traduccion asistida de tratados historicos: los 5.440 pares de traduccion del conjunto de datos justifican un uso en pipelines de pre-traduccion y revision humana sobre pasajes clasicos.
- Normalizacion de terminologia en bases de conocimiento medicas: el adaptador refina definiciones y alias herbales (9.111 entradas de ontologia) para sistemas de extraccion y busqueda semantica.
- Generacion de fichas de referencia sobre formulas y hierbas: ofrece salidas mas alineadas con vocabulario tecnico coreano que el modelo base, con F1 por caracter de 44,9 en composicion de formulas tras el ajuste.
- Docencia y formacion con material historico: util para elaborar resumenes de capitulos (1.449 ejemplos de resumen) y apoyar la preparacion de material didactico.
- Prototipado de asistentes en coreano para bibliotecas digitales medicas: el formato PEFT permite cargar el adaptador sobre el modelo base con `peft` y dimensionar la infraestructura segun los requisitos del LLM subyacente.
- Evaluacion reproducible de adaptaciones LoRA: el autor publica el dataset `jonpark0/korean-medicine-sft-ko` y un informe tecnico, lo que permite replicar el setup para otros dominios.

## Benchmarks y rendimiento

Resultados publicados en la model card (KMMLU-Pro-2026 y F1 por caracter en 600 preguntas no vistas durante el entrenamiento; 12 de las 600 coinciden parcialmente con datos de entrenamiento):

| Benchmark | Antes del entrenamiento | Despues del entrenamiento | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026 (medico coreano + farmaceutico coreano) | 79,3 % | 77,8 % | -1,5 |
| KMMLU-Pro-2026 (medico coreano) | 72,5 % | 69,6 % | -2,9 |
| KMMLU-Pro-2026 (farmaceutico coreano) | 87,1 % | 87,1 % | 0,0 |
| KMMLU-Pro-2026 (medico) | 91,7 % | 90,2 % | -1,5 |
| KMMLU-Pro-2026 (farmaceutico) | 87,4 % | 87,1 % | -0,3 |
| F1: dialogo sobre literatura medica coreana | 19,2 | 42,4 | +23,2 |
| F1: traduccion de textos clasicos | 36,8 | 78,3 | +41,5 |
| F1: definicion de terminos | 13,8 | 30,9 | +17,1 |
| F1: composicion de formula | 14,9 | 44,9 | +30,0 |
| F1: indicaciones | 16,8 | 24,7 | +7,9 |
| F1: alias de hierbas | 25,1 | 60,7 | +35,5 |

## Requisitos de hardware

- VRAM para el modelo base de 31B: depende de la precision. Como referencia, sin cuantizacion en bf16 se requieren aproximadamente 62 GB de pesos mas margen para activaciones y cache KV; con cuantizacion de 8 bits, aproximadamente 32-35 GB; con 4 bits, aproximadamente 17-20 GB, siempre con margen adicional para contexto.
- El adaptador en si ocupa aproximadamente 1 GB en el repositorio (244.858.880 parametros en safetensors) y se fusiona en memoria o se carga como modulo PEFT.
- GPUs recomendadas: A100 80 GB o H100 para inferencia en bf16 a contexte completo; A100 40 GB, L40S o RTX 6000 Ada con cuantizacion 8 bits; GPUs de consumo como la RTX 4090 (24 GB) solo viables con cuantizacion de 4 bits.
- Alternativas de despliegue: vLLM, TGI o `transformers` + `peft` para inferencia con adaptadores; llama.cpp u Ollama unicamente si se convierte el modelo base a GGUF y se fusiona el LoRA previamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jonpark0/gemma-4-31B-it-korean-medicine-lora` | 31B base + LoRA 245M | No disponible | Medicina coreana clasica | Apache 2.0 | HF (19 descargas, 1 like) |
| `google/gemma-4-31B-it` | 31B | No disponible | Generalista multimodal | No disponible en la informacion | HF |
| Otros adaptadores de la misma coleccion (`jonpark0` LoRA) | Dependen del base | No disponible | Medicina coreana | Apache 2.0 | HF |

No se dispone de una comparativa detallada frente a modelos competidores especificos de medicina coreana en la informacion proporcionada.

## Limitaciones y advertencias

- Aviso explicito del autor: no usar para decisiones diagnosticas, prescriptivas ni otras decisiones medicas reales; el modelo puede presentar contenido erroneo como si fuera factual.
- El autor indica que es para investigacion no comercial; ademas la licencia declarada es Apache 2.0, lo que aconseja revisar la compatibilidad con los terminos de uso del modelo base antes de un despliegue comercial.
- El entrenamiento se limita a 1 epoch y 768 tokens de secuencia, por lo que la adaptacion a contextos largos y al seguimiento de instrucciones extensas puede ser debil.
- El rendimiento en benchmarks generalistas cae ligeramente (KMMLU-Pro-2026: -1,5 a -2,9 puntos en algunas categorias); es previsible una degradacion moderada fuera del dominio coreano.
- La evaluacion F1 se hizo sobre 600 preguntas, y 12 de ellas tenian respuestas solapadas con el conjunto de entrenamiento (dialogo: 7; definicion de terminos: 5), lo que puede inflar ligeramente las cifras de F1 reportadas.
- El modelo base es multimodal, pero el adaptador no entrena los encoders de imagen ni audio; no hay garantia de mejora en tareas multimodales del dominio.
- Idiomas: el adaptador se entreno solo en coreano; la calidad en castellano u otros idiomas no esta documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko
- Coleccion de LoRA: https://huggingface.co/collections/jonpark0/lora-6b33d9b7a52a093d065fa8db
- Informe tecnico (Zenodo): https://doi.org/10.5281/zenodo.25782961
- Badge/preprint: https://zenodo.org/badge/DOI/10.5281/zenodo.25782961.svg
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
