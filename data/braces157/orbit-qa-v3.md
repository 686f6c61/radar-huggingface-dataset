# braces157/orbit-qa-v3

## Resumen

Orbit QA v3 es un adaptador PEFT (LoRA/QLoRA) de 11 MB sobre el modelo base Qwen3.5-0.8B, desarrollado por el usuario braces157. Su funcion es responder preguntas extractivas en ingles y vietnamita a partir de pasajes numerados, devolviendo una respuesta corta, una cita exacta y un numero de fuente, o `{"claims":[]}` cuando la evidencia falta o es disputada. Forma parte del proyecto Orbit, una herramienta que combina busqueda de proyectos con inferencia local y verificacion de citas en Spring Boot.

El adaptador entrena 2.801.664 parametros sobre 30.000 registros sinteticos con QLoRA NF4 en una unica GPU Tesla T4, con rango 8, alpha 16, learning rate 0.0001 y un epoch. El modelo base Qwen3.5-0.8B aporta la arquitectura transformer causal y la ventana de contexto; el adaptador anade la especializacion en QA extractiva bilingue con salida JSON estructurada.

Es relevante porque demuestra un caso de uso muy concreto y verificable: QA sobre documentos con citacion obligatoria, con un adaptador minimo que puede ejecutarse en hardware modesto. No obstante, sus propios tests son sinteticos y pequenos, y el autor advierte que la generacion directa puede producir JSON invalido sin el runtime de Orbit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer causal Qwen3.5-0.8B |
| Parametros totales | 2.801.664 parametros entrenados en el adaptador (tamano del repo: 11 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | QLoRA NF4 durante entrenamiento; Q8 en el despliegue Ollama descrito |
| Idiomas soportados | Ingles (en) y vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

Orbit QA v3 es un adaptador PEFT que se carga sobre el modelo base Qwen3.5-0.8B mediante `PeftModel`. El entrenamiento uso QLoRA con cuantizacion NF4, rango 8 y alpha 16, sobre 30.000 registros sinteticos del dataset `braces157/orbit-project-qa-v3`, durante un epoch (1.875 actualizaciones, batch efectivo 16) en una Tesla T4 de Kaggle en aproximadamente 4 horas y 31 minutos. Las actualizaciones cubrieron las proyecciones feed-forward de los 24 bloques y seis proyecciones de salida de atencion. La perdida se calculo solo sobre los tokens de respuesta.

El adaptador se entreno con Transformers 5.27.1 y PEFT 0.22.0, y el autor fija una revision concreta del modelo base (`2fc06364715b967f1860aea9cf38778875588b17`). No se usaron registros de espacios de trabajo de usuarios en el entrenamiento. La salida esperada es un objeto JSON con claims, cita exacta y numero de fuente, y el runtime de Orbit impone el esquema de respuesta y verifica las citas.

## Capacidades

- QA extractiva bilingue (ingles y vietnamita) sobre pasajes numerados.
- Generacion de respuestas cortas con cita textual exacta y numero de fuente.
- Deteccion de evidencia ausente o disputada, devolviendo `{"claims":[]}`.
- Salida JSON estructurada compatible con esquemas restringidos en el runtime de Orbit.
- Generacion de texto causal heredada del modelo base Qwen3.5-0.8B.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.
- No se documenta modo thinking ni capacidades multimodales.

## Casos de uso

- Atencion al cliente sobre documentacion interna: el adaptador responde preguntas concretas ("quien gestiona el registro") citando el pasaje exacto, lo que permite verificar la respuesta contra la fuente antes de mostrarla.
- Busqueda documental con citacion obligatoria: integrado en Orbit, combina busqueda de ficheros con inferencia local y verificacion de citas en Spring Boot, devolviendo siempre el numero de fuente.
- QA sobre notas de proyecto: el ejemplo de la model card muestra como guardar una nota en vietnamita y preguntar en ingles, con la respuesta citando el pasaje original.
- Automatizacion de soporte interno en entornos con datos sensibles: al ejecutarse con Ollama en local y un modelo de 0.8B cuantizado a 8 bits, puede desplegarse sin enviar documentos a la nube.
- Extraccion de datos estructurados de contratos o avisos: el formato JSON con claims facilita el parseo posterior y la deteccion de campos ausentes mediante `{"claims":[]}`.
- Evaluacion de pipelines RAG: sirve como componente de respuesta extractiva en arquitecturas de retrieval, con la ventaja de que el runtime puede restringir el esquema y verificar las citas.
- Prototipado en hardware modesto: el adaptador de 11 MB sobre un modelo de 0.8B puede ejecutarse en GPU consumer o incluso CPU con cuantizacion, adecuado para pruebas de concepto.

## Benchmarks y rendimiento

| Prueba | v2 | v3 |
|---|---:|---:|
| Secuencias exactas con tokens previos correctos, antes de cuantizacion | 610/2.000 | 1.667/2.000 |
| Generacion Q8 con pasajes aportados, hecho y evidencia correctos | 18/43 | 39/43 |
| Generacion Q8 con preguntas no soportadas, rechazo correcto | 2/17 | 17/17 |
| Orbit con ficheros subidos, hecho y cita correctos | 9/12 | 11/12 |
| Orbit con ficheros subidos, hechos ausentes enviados a busqueda | 3/4 | 4/4 |

El test de 2.000 casos comprueba la secuencia JSON completa, incluido el marcador final, y mide formato y prediccion del siguiente token conjuntamente. La muestra separada de 60 casos usa el esquema de Ollama desplegado y sin tokens de respuesta de referencia. Cuatro respuestas de v3 incluyeron palabras extra como "sharp" tras una hora y fallaron el scoring exacto. V3 perdio 75 secuencias previamente correctas, 52 de ellas sobre plazos de preaviso; los compromisos de reunion siguieron debiles con 46/200. El autor advierte que son tests de regresion sinteticos y pequenos que no miden precision general en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0.8B y el adaptador ocupa 11 MB, por lo que la huella depende de la cuantizacion del base (Q8 en el despliegue Ollama descrito).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una Tesla T4 de Kaggle.
- Cabe en GPU consumer: si, dado el tamano del modelo base (0.8B) y el adaptador de 11 MB; no se especifican modelos concretos.
- Opciones de despliegue: Ollama (modelo de 8 bits descrito en la model card), PEFT con Transformers, y el runtime de Orbit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Orbit QA v3 (adaptador sobre Qwen3.5-0.8B) | 2,8 M entrenados + base 0.8B | No disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Orbit QA v2 (`braces157/orbit-qa-bilingual`) | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3.5-0.8B (modelo base) | 0.8B | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos de QA extractiva de la misma categoria; la informacion proporcionada solo incluye la version anterior del propio adaptador y el modelo base.

## Limitaciones y advertencias

- La generacion directa sin el runtime de Orbit puede producir JSON invalido; el runtime restringe el esquema y verifica las citas.
- Los tests publicados son sinteticos y pequenos (2.000 casos de secuencia exacta, 60 de generacion, 12 y 4 de aplicacion) y no miden precision general en produccion.
- V3 perdio 75 secuencias previamente correctas respecto a v2, incluidas 52 sobre plazos de preaviso.
- Los compromisos de reunion siguen siendo debiles (46/200).
- Cuatro respuestas de v3 incluyeron palabras extra tras una hora y fallaron el scoring exacto.
- El adaptador por si solo no busca ficheros, no verifica evidencia ni ejecuta acciones; esas funciones las aporta Orbit.
- Ambos modelos fallaron una pregunta en ingles sobre un presupuesto de impresion en vietnamita.
- El autor recomienda comprobar siempre nombres, importes y fechas contra el original.
- Solo soporta ingles y vietnamita; no hay datos sobre sesgos ni sobre uso comercial mas alla de la licencia Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braces157/orbit-qa-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/braces157/orbit-project-qa-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version anterior: https://huggingface.co/braces157/orbit-qa-bilingual
- Repositorio Orbit (doc2tex): https://github.com/braces157/doc2tex
- Guia de entrenamiento y reproduccion: https://github.com/braces157/doc2tex/tree/11c00ae164fce8e9cc053b78f3ff4f7cb9d7181d/team/ai/v3
- Codigo de entrenamiento: https://github.com/braces157/doc2tex/blob/11c00ae164fce8e9cc053b78f3ff4f7cb9d7181d/team/ai/v3/fit.py
- Configuracion y puntuaciones de evaluacion: https://huggingface.co/braces157/orbit-qa-v3/tree/main/evaluation
