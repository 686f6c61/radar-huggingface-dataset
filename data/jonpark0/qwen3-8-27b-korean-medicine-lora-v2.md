# jonpark0/Qwen3.8-27B-korean-medicine-lora-v2

## Resumen

Qwen3.8-27B-korean-medicine-lora-v2 es un adaptador LoRA publicado por jonpark0 sobre el modelo base Qwen/Qwen3.8-27B, especializado en medicina tradicional coreana (한의학, hanuihak). El adaptador se ha entrenado sobre 44.244 ejemplos (300 reservados para validacion durante el entrenamiento) procedentes de fuentes publicas coreanas: servicios de informacion de textos clasicos del Instituto de Medicina Coreana (Korea Institute of Oriental Medicine), datos de formulas y materias medicinales, y un conjunto abierto de terminologia y ontologia bajo licencia Apache 2.0.

El modelo resuelve la brecha de dominio en tareas de medicina tradicional coreana: preguntas y respuestas sobre literatura clasica, traduccion de textos antiguos, composicion de formulas de manual, propiedades de materias medicinales, alias de hierbas y terminologia de sintomas. Segun la model card, mejora sustancialmente frente al modelo base sin ajustar en tareas como identificacion de constituyentes de formulas o propiedades de materias medicinales.

Es relevante porque demuestra un caso de adaptacion de bajo coste (0,6 GB de pesos LoRA) sobre un modelo denso de 27B para un dominio altamente especializado y con recursos linguisticos escasos. El autor advierte explicitamente que el modelo es solo para investigacion sin animo de lucro y no debe usarse para diagnostico o prescripcion reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer denso Qwen/Qwen3.8-27B |
| Parametros totales | No disponible el total del modelo base; el adaptador LoRA tiene 159.383.552 parametros entrenables |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; durante el entrenamiento se usaron secuencias de hasta 1.024 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se listan cuantizaciones del modelo base) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros. El autor indica que solo se entrenaron las capas lineales de atencion y MLP del modelo de lenguaje: en concreto, 16 capas con proyecciones q/k/v/o y 64 capas MLP, lo que suma 256 capas adaptadas. No se ajustaron las otras 48 capas de atencion ni existe ningun codificador de imagen o audio involucrado en el adaptador. La configuracion LoRA es r=32, alpha=32, dropout 0,05, tasa de aprendizaje 1e-4 con programacion coseno, batch de 16 y secuencias de hasta 1.024 tokens, durante 1 epoch.

Los datos de la version v2 provienen de tres fuentes: preguntas y respuestas sobre textos clasicos (15.298 ejemplos), traducciones (5.414), resumenes de capitulos (1.085); datos de formulacion y materias medicinales tales como composicion de formulas e indicaciones (7.962), terminologia de sintomas (3.581) y materias medicinales (1.461); y un conjunto abierto de terminologia y ontologia (9.443) que cubre definiciones, composicion de formulas, indicaciones y alias de hierbas. Respecto a la v1, se excluyeron del entrenamiento variantes modificadas y combinadas de las formulas evaluadas, y los items de examen no se usaron para entrenar. El autor no menciona tecnicas de RLHF ni DPO.

## Capacidades

- Generacion de texto en coreano, orientada al dominio de la medicina tradicional coreana.
- Preguntas y respuestas sobre literatura clasica de medicina coreana, incluyendo resumenes de capitulos y secciones.
- Traduccion de textos antiguos (고문헌) al coreano moderno.
- Identificacion de componentes y propiedades de formulas de manual (composicion, indicaciones, modificaciones y combinaciones).
- Consultas sobre materias medicinales: propiedades (성미), meridianos de atribucion (귀경) y alias de hierbas.
- Terminologia de sintomas y definiciones terminologicas del dominio.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso; tampoco capabilities de vision o audio.
- Capacidad multilingue limitada: el adaptador declara unicamente coreano (ko) como idioma.

## Casos de uso

- Asistente de investigacion en historia de la medicina coreana: el modelo responde preguntas sobre textos clasicos y resumenes de capitulos tras adaptar el base Qwen3.8-27B; es adecuado porque el adaptador se entreno especificamente sobre dichos textos y las evaluaciones de Q&A clasica muestran una mejora de 21,6 puntos de F1 (de 19,0 a 40,6) frente al modelo base.
- Traduccion asistida de textos antiguos: para digitalizacion y estudio de documentos medico-historicos en coreano clasico, con una F1 en traduccion que pasa de 62,4 a 83,8 tras el ajuste.
- Consulta de formularios y componentes de recetas historicas: para reconstruir composicion y modificaciones de formulas de manual; la evaluacion de composicion de formulas de libro de texto sube 38,3 puntos y la de modificaciones/indicaciones sube 41,2.
- Normalizacion y busqueda de terminologia de hierbas y sintomas: util en pipelines de extraccion de metadatos sobre documentos historicos, dado que las mejoras en alias de hierbas (+31,8) y terminos de sintomas (+42,9) permiten homologar terminos.
- Base para benchmarks y evaluacion de modelos en dominio medico coreano: el autor publica puntuaciones de KMMLU-Pro-2026 (汉医药领域) que sirven como referencia para comparar adaptadores LoRA en dominios especificos.
- Proyectos experimentales de bajo coste: el adaptador ocupa 0,6 GB sobre un base de 27B, por lo que el despliegue es viable en una GPU A100/H100 (o 2x menor) para tareas de investigacion sin animo de lucro.

## Benchmarks y rendimiento

Resultados de KMMLU-Pro-2026 (tasa de aciertos en opcion multiple), comparando el modelo base antes del ajuste, la version v1 y la v2:

| Examen | Antes del ajuste | Tras v1 | Tras v2 | Diferencia v2 vs. antes |
|---|---|---|---|---|
| Medico coreano + farmaceutico coreano | 67,9% | 76,6% | 75,4% | +7,5 |
| Medico coreano | 62,0% | 68,8% | 69,2% | +7,2 |
| Farmaceutico coreano | 74,7% | 85,5% | 82,6% | +7,9 |
| Medico (occidental) | 84,2% | 85,7% | 84,2% | +0,0 |
| Farmaceutico (occidental) | 77,3% | 80,4% | 80,8% | +3,5 |

Resultados de F1 a nivel de caracter (escala 100) sobre 810 preguntas no vistas en entrenamiento; segun el autor, no son comparables directamente con las F1 de la v1 porque la evaluacion cambia:

| Tarea | Preguntas | Antes | Tras v2 | Diferencia |
|---|---|---|---|---|
| Definicion de terminos | 74 | 14,5 | 32,4 | +17,9 |
| Indicaciones | 76 | 16,0 | 25,7 | +9,7 |
| Alias de hierbas | 77 | 23,6 | 54,8 | +31,2 |
| Composicion de formulas | 73 | 16,0 | 50,3 | +34,3 |
| Preguntas y respuestas sobre literatura clasica | 200 | 19,0 | 40,6 | +21,6 |
| Traduccion de textos antiguos | 100 | 62,4 | 83,8 | +21,4 |
| Composicion de formulas de libro de texto | 60 | 18,7 | 57,0 | +38,3 |
| Indicaciones de formulas de libro de texto | 60 | 15,4 | 56,5 | +41,2 |
| Propiedades (성미·귀경) de materias medicinales | 30 | 19,4 | 85,7 | +66,3 |
| Alias de materias medicinales | 30 | 14,3 | 46,1 | +31,8 |
| Terminologia de sintomas | 30 | 6,5 | 49,4 | +42,9 |

No se publican otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el adaptador pesa 0,6 GB en safetensors y se suma al modelo base de 27B. A titulo orientativo (no aportado por el autor), un modelo de 27B en BF16 requiere aproximadamente 54 GB de VRAM solo para pesos, y en cuantizacion de 8 bits unos 27 GB; en 4 bits unos 14 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base de 27B, serian adecuadas A100 80 GB, H100 80 GB o GPUs de 48 GB en BF16; en cuantizacion de 4 bits cabria en GPUs consumer de 24 GB como la RTX 4090.
- Capacidad en GPU consumer: no confirmada por el autor; previsiblemente si con cuantizacion de 4 bits en GPU de 24 GB y superior, siempre que el backend soporte la carga del adaptador PEFT.
- Opciones de despliegue: no especificadas en la model card; al ser un adaptador PEFT sobre Qwen3.8-27B, los backends habituales compatibles con PEFT (vLLM, TGI, transformers, llama.cpp si se fusiona y convierte) serian los candidatos, aunque no hay confirmacion del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone deinformacion en la model card sobre modelos comparables especificos de medicina tradicional coreana. A continuacion se comparan caracteristicas generales con el modelo base y una categoria de adaptacion similar, indicando cuando un dato no esta disponible:

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-korean-medicine-lora-v2 | Base 27B + adaptador LoRA de 159M | No disponible | KMMLU-Pro-2026 coreano medico: 75,4% (medico+farmaceutico); F1 de composicion de formulas de libro de texto: 57,0 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | KMMLU-Pro-2026 coreano medico: 67,9% (medico+farmaceutico); F1 de composicion de formulas: 18,7 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-korean-medicine-lora-v1 | Base 27B + adaptador LoRA | No disponible | KMMLU-Pro-2026 coreano medico: 76,6% (medico+farmaceutico); 68,8% (medico) | Apache 2.0 | Hugging Face |
| Otros adaptadores medicos coreanos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo no debe usarse para diagnostico ni prescripcion reales, y que puede presentar informacion incorrecta como si fuera verdadera (riesgo de alucinacion en contexto clinico).
- Se declara como "solo para investigacion sin animo de lucro" en la model card; aunque la licencia declarada en las etiquetas es Apache 2.0, la restriccion a uso no lucrativo del autor supone una posible ambiguedad que conviene revisar antes de un despliegue comercial.
- Idioma soportado unicamente coreano; no se garantiza calidad en otros idiomas.
- Longitud de contexto del base no disponible; el adaptador se entreno con secuencias de hasta 1.024 tokens, por lo que el comportamiento fuera de ese rango no esta validado.
- Los resultados de F1 de la v2 no son comparables con los de la v1 porque la evaluacion cambio, segun el autor.
- El rendimiento en dominios medicos adyacentes (medicina occidental) apenas cambia: en el examen de medico (occidental) la mejora es +0,0, lo que sugiere que el adaptador no mejora, y puede degradar ligeramente, en tareas fuera de su dominio objetivo.
- Al ser un adaptador sobre un modelo base de 27B, los requisitos de hardware, latencia y opciones de despliegue no estan documentados y deben validarse en el entorno de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de datos: Instituto de Medicina Coreana, servicios de informacion de textos clasicos (portal publico de datos de Corea del Sur) — sin URL directa en la model card
- Fuente de datos: datos de formulacion y materias medicinales del Instituto de Medicina Coreana — sin URL directa en la model card
- Conjunto de terminologia y ontologia en coreano (Apache 2.0) — sin URL directa en la model card
