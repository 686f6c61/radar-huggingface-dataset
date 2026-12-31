# ambitionmagician/drbrentallenjensen-wildland-fire

## Resumen

Wildland Fire Specialist es un modelo de lenguaje compacto de tipo especialista, desarrollado por el Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado en Hugging Face bajo el identificador `ambitionmagician/drbrentallenjensen-wildland-fire`. Se trata de un ajuste fino del modelo base `HuggingFaceTB/SmolLM3-3B-Base` (aproximadamente 3.075 millones de parametros, unos 3,08B) con un adaptador especializado en comportamiento del fuego en terreno forestal, fusionado posteriormente y cuantizado a GGUF en formato Q4_K_M.

El modelo resuelve un problema de nicho: ofrecer respuestas en ingles sobre la triangulo del comportamiento del fuego (combustible, meteorologia y topografia), conceptos de extincion, organizacion de incidentes y normas de seguridad, todo en local y sin conexion a la nube. Su relevancia actual radica en su enfoque de "especialista offline": un unico tema por modelo, licencia Apache-2.0 y ejecucion en hardware convencional mediante llama.cpp u Ollama.

El autor reporta una mejora medida en un examen sellado de dominio: la F1 del modelo base pasa de 0,2151 a 0,3165 tras el ajuste (delta de +0,1014 en F1 sobre conjuntos de tokens), aunque el propio autor advierte de que esa mejora demuestra aprendizaje sobre una distribucion sintetica, no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B-Base, no se detalla variante concreta en la model card) |
| Parametros totales | 3.075.098.624 (~3,08B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama); modelo base en safetensors no disponible en este repo |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `HuggingFaceTB/SmolLM3-3B-Base`, un transformer de aproximadamente 3,08B de parametros. La model card no detalla el numero exacto de capas, cabezas de atencion ni la longitud de contexto nativa del base, por lo que esos datos quedan como no disponibles en esta ficha.

El entrenamiento consistio en aplicar un adaptador especializado en dominio de incendios forestales sobre el modelo base, fusionarlo y cuantizar el resultado a GGUF Q4_K_M. El autor no especifica el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. El dato de entrenamiento mas concreto disponible es la metrica de evaluacion en un examen sellado y congelado antes del entrenamiento (F1 de 0,2151 en el base frente a 0,3165 en el ajustado, con umbral de mejora exigido de +0,05). El conjunto de entrenamiento se describe como preguntas y respuestas sinteticas variadas, no como plantillas repetitivas.

## Capacidades

- Generacion de texto en ingles sobre comportamiento del fuego en terreno forestal.
- Prediccion del comportamiento del fuego por la tarde a partir de la humedad del combustible.
- Explicacion de fenomenos como fuego de copa (crown fire), spotting y dominancia de pluma.
- Descripcion de organizacion de incidentes desde ataque inicial hasta mando unificado.
- Exposicion de conceptos de extincion, zonas de seguridad y diferenciacion entre backfires y burnouts.
- Ejecucion completamente offline en hardware convencional, sin cuenta ni servicios en la nube.
- Compatible con llama.cpp y Ollama.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multimodales o modo thinking: no disponible en la informacion publicada.

## Casos de uso

- Formacion y estudio de comportamiento del fuego: el modelo responde preguntas conceptuales sobre la triangulo del fuego (combustible, meteorologia, topografia) y sirve como apoyo de estudio para personal en formacion que necesite repasar terminologia y relaciones causa-efecto.
- Simulacion de escenarios de prediccion: dado un valor de humedad del combustible, el modelo genera explicaciones sobre el comportamiento esperado del fuego por la tarde, util como primer borrador docente que luego se contrasta con modelos fisicos oficiales.
- Apoyo a la comprension de fenomenos peligrosos: puede explicar por que los fuegos avanzan ladera arriba mas rapido que las brigadas, o que es el spotting, para mejorar la concienciacion en cursos introductorios.
- Consulta rapida de organizacion de incidentes: permite recorrer la estructura desde el ataque inicial hasta el mando unificado, util para repasar protocolos en entornos formativos.
- Diferenciacion de tecnicas de contrafuego: ayuda a distinguir backfires de burnouts en contextos de estudio y discusion tecnica.
- Despliegue en campo sin conectividad: al ejecutarse con Ollama o llama.cpp y ocupar unos 1,9 GB en Q4_K_M, puede llevarse en un portatil para consulta offline en zonas sin cobertura, siempre como material de apoyo y nunca como sustituto de formacion oficial.
- Integracion en pipelines de documentacion tecnica: el modelo puede generar borradores de fichas, glosarios o resumenes de conceptos para materiales formativos, revisados posteriormente por un especialista.

## Benchmarks y rendimiento

Unico dato publicado por el autor (examen sellado de dominio Wildland Fire, F1 sobre conjuntos de tokens):

| Metrica | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| F1 en examen sellado | 0,2151 | 0,3165 | +0,1014 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB; con overhead de contexto y runtime, el consumo tipico ronda los 2,5-3,5 GB de VRAM o memoria unificada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060) es suficiente; en GPU de datacenter (A100, H100) el modelo queda infrautilizado.
- Cabe en GPU consumer: si, en practicamente toda la gama media y alta reciente, y tambien en equipos con memoria unificada de 8 GB o mas (Apple Silicon, por ejemplo).
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-wildland-fire`), llama.cpp y cualquier runner compatible con GGUF; etiquetado como `endpoints_compatible` en el Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wildland Fire Specialist (este) | ~3,08B | no disponible | Incendios forestales, ingles | Apache-2.0 | GGUF Q4_K_M en HF y Ollama |
| SmolLM3-3B-Base (modelo base) | ~3B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| SmolLM3-3B-Instruct | ~3B | no disponible | Proposito general instruido | Apache-2.0 | Hugging Face |

La comparativa con otros especialistas de dominio del mismo tamano no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia principal es la especializacion tematica y la cuantizacion lista para ejecucion offline; frente a la variante instruct del base, este modelo sacrifica generalidad a cambio de respuestas orientadas al dominio del fuego.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo "puede ser fluido y estar equivocado": riesgo de alucinacion relevante en un dominio donde los errores pueden tener consecuencias graves.
- La mejora medida (F1 de 0,2151 a 0,3165) se evaluo sobre un examen sintetico; demuestra aprendizaje de esa distribucion, no dominio real de la materia.
- Solo soporta ingles, lo que limita su uso en contextos hispanohablantes sin traduccion previa.
- El modelo esta declarado como material educativo y de estudio: no debe usarse como sustituto de formacion oficial, cualificaciones ni mando de incidentes; el autor indica explicitamente "never self-deploy".
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo base en punto flotante, con posible degradacion adicional en matices tecnicos.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones adicionales de copyleft, pero el contenido generado debe verificarse contra fuentes primarias antes de usarse en cualquier contexto operativo.
- No se dispone de informacion sobre la longitud de contexto efectiva del modelo cuantizado, lo que dificulta planificar conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-wildland-fire
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-wildland-fire
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Kits del autor: https://drbrentallenjensen.gumroad.com
