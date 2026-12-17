# EmperiusG/sa-tax-assistant-lora

## Resumen

`sa-tax-assistant-lora` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario EmperiusG. Su proposito es responder preguntas sobre el impuesto sobre la renta de Sudafrica para el ano fiscal 2026/27 con el comportamiento de un profesional prudente: busca material oficial de SARS y del Tesoro, invoca una calculadora para cada cifra, cita la seccion legal aplicable, declara incertidumbre y rechaza peticiones improcedentes o fuera de alcance.

El adaptador se entrena con QLoRA (r=16) sobre aproximadamente 1.700 conversaciones con uso de herramientas y esta pensado para funcionar dentro de un pipeline de recuperacion aumentada (RAG) con buscador y calculadora propios. Su relevancia radica en que demuestra una mejora medible y reproducible (+5,6 puntos sobre el base en un test congelado de 338 preguntas) al especializar un modelo pequeno en un dominio regulado, aunque el propio autor advierte que no es asesoramiento fiscal y que sin las herramientas no es fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA con rango r=16; tamano del repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; el adaptador se carga sobre el base en safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen/Qwen3.5-4B, entrenado mediante QLoRA en GPUs T4 gratuitas de Kaggle. El conjunto de entrenamiento consta de unas 1.700 conversaciones con uso de herramientas, compuestas por conversaciones de calculo generadas a partir de plantillas (con cifras obtenidas de la calculadora), respuestas escritas redactadas por Gemini a partir de la base de conocimiento y ejemplos de conducta (rechazos, declaracion de incertidumbre, deteccion de ano incorrecto).

No se utilizo ninguna pregunta del conjunto de test y se eliminaron casi-duplicados de las preguntas de evaluacion para evitar fuga de datos. El adaptador espera un protocolo de herramientas y un system prompt concretos definidos en `harness/agent.py` del repositorio GitHub, junto con el indice de busqueda (`harness/retrieval.py`) y la calculadora (`taxcalc/y2027.py`). El autor indica que el modelo fue construido con asistencia de IA (Claude).

## Capacidades

- Generacion de texto en ingles orientada a consultas fiscales de Sudafrica (ano fiscal 2026/27).
- Uso de herramientas (tool calling): busqueda en material oficial de SARS y del Tesoro y llamada a una calculadora para cada cifra.
- Citacion de secciones legales en las que se basa la respuesta.
- Declaracion explicita de incertidumbre cuando no esta seguro.
- Deteccion de anos fiscales incorrectos en la pregunta.
- Rechazo de peticiones improcedentes o fuera de alcance (conducta de rechazo).
- Cobertura de ambito: personas fisicas, fondos de jubilacion y sistema two-pot, inversiones, trusts, empresas y pequenos negocios, nociones basicas de IVA, asesoria corporativa (grupos, operaciones, transfronterizo, allowances), regimenes sectoriales (mineria, construccion, farmaceutica, servicios financieros y otros), capital privado y entidades sin animo de lucro.
- No dispone de vision, audio ni modo de razonamiento extendido documentado.

## Casos de uso

- Asistente de consultas fiscales para particulares: el modelo gestiona preguntas sobre tramos, deducciones y two-pot, apoyandose en el buscador para recuperar la normativa vigente y en la calculadora para dar cifras exactas, con citas de la seccion aplicable.
- Apoyo a asesores fiscales en fase de borrador: genera respuestas con calculos trazables y citas que el profesional revisa antes de entregar al cliente, reduciendo el tiempo de busqueda normativa.
- Validacion de calculos en pipelines internos: al invocar siempre la calculadora, sirve como capa de comprobacion de cifras en flujos de predeclaracion o simulaciones de escenarios.
- Formacion y evaluacion de sistemas RAG: el repositorio incluye un test congelado de 338 preguntas y un informe de resultados que permite comparar recuperacion frente a fine-tuning en un dominio regulado.
- Filtrado y rechazo de consultas fuera de alcance: los ejemplos de conducta entrenados permiten rechazar peticiones improcedentes (por ejemplo, evasion fiscal) o fuera del ambito 2026/27, algo critico en un asistente financiero.
- Investigacion academica sobre especializacion de modelos pequenos: sirve como caso reproducible de QLoRA sobre un modelo de 4B con metricas detalladas por categoria (calculo, rechazo, citas, deteccion de ano).
- Atencion inicial en mesa de ayuda contable: clasifica la consulta, recupera la normativa relevante y deriva al especialista cuando el modelo marca incertidumbre.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test congelado de 338 preguntas (reejecucion limpia en vLLM, 0 respuestas en blanco por OOM):

| Sistema | Global | Todas las cifras clave correctas | Respuestas escritas (juez) |
|---|---|---|---|
| Modelo base + recuperacion + calculadora | 72,9% | 76,4% | 67,8% |
| Este adaptador + recuperacion + calculadora | 78,6% | 85,6% | 66,4% |
| Ejecucion previa del base (111 OOM en blanco, obsoleta) | 52,7% | 70,8% | 27,6% |

Desglose de la mejora del adaptador frente al base (misma ejecucion en vLLM):

| Categoria | Base | Adaptador |
|---|---|---|
| Calculo (`calc`) | 77,1% | 92,6% |
| Rechazos | 70% | 100% |
| Marcado de incertidumbre | 59,1% | 77,3% |
| Deteccion de ano incorrecto | 87,5% | 100% |
| Citas | 48,8% | 55,8% |
| Informes largos (`brief`) | 42,9% | 0,0% |
| Recuerdo factual (`fact`) | 74,3% | 64,3% |

Sin herramientas, el modelo base acierta todas las cifras clave en el 19,0% de las preguntas con cifras.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al ser un adaptador LoRA sobre un modelo de 4B, la VRAM depende del modelo base y de su cuantizacion.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en GPUs T4 gratuitas de Kaggle, lo que sugiere que la inferencia cabe en GPUs de gama media.
- Compatibilidad con GPU de consumo: probable en tarjetas con VRAM suficiente para el base de 4B cuantizado, aunque no se documenta.
- Opciones de despliegue: vLLM (usado en la evaluacion); el adaptador es PEFT/safetensors, por lo que puede cargarse con las librerias de Hugging Face y PEFT. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sa-tax-assistant-lora` (este) | Adaptador LoRA sobre Qwen3.5-4B | No disponible | 78,6% global en test de 338 preguntas | Apache 2.0 | Hugging Face (53 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 72,9% global en el mismo test con herramientas | No disponible en la informacion | Hugging Face |
| Otros asistentes fiscales especializados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otros adaptadores fiscales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es asesoramiento fiscal: el propio autor indica que es solo para investigacion y educacion.
- Sin las herramientas (buscador y calculadora) el modelo no es fiable; el protocolo de herramientas y el system prompt estan acoplados al codigo de `harness/agent.py`.
- Regresion en informes largos (`brief`: 42,9% a 0,0%) y en recuerdo factual (`fact`: 74,3% a 64,3%) tras el fine-tuning.
- Solo ingles; no se documenta soporte multilingue.
- Ambito limitado al ano fiscal 2026/27 de Sudafrica; el modelo detecta anos incorrectos, pero no cubre otros ejercicios.
- Riesgo de alucinacion en citas: la tasa de citas correctas es del 55,8%, por lo que las referencias legales deben verificarse.
- Las cifras de mejora publicadas inicialmente estaban infladas por 111 respuestas en blanco por OOM; la ganancia real es de +5,6 puntos.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de "no es asesoramiento fiscal" y la dependencia de herramientas externas condicionan su uso en produccion.
- El repositorio tiene muy poca traccion (53 descargas, 0 likes) y el autor cita asistencia de IA en su construccion; conviene auditar el adaptador antes de desplegarlo.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del conjunto de test.

## Enlaces

- Hugging Face: https://huggingface.co/EmperiusG/sa-tax-assistant-lora
- Repositorio del asistente: https://github.com/sihlangu-mthembu/sa-tax-assistant
- Informe de resultados: https://github.com/sihlangu-mthembu/sa-tax-assistant/blob/main/results/REPORT.md
- Analisis RAG frente a fine-tuning: https://github.com/sihlangu-mthembu/sa-tax-rag-vs-finetune/blob/main/RESULTS.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
