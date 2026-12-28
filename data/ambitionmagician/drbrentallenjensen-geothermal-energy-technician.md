# ambitionmagician/drbrentallenjensen-geothermal-energy-technician

## Resumen

drbrentallenjensen-geothermal-energy-technician es un modelo especializado en asistencia y estudio de sistemas de energia geotermica: reservorios, diseno de pozos, ciclos de bombas de calor, generacion electrica, aplicaciones de uso directo y calculos basicos de seguridad. Lo publica ambitionmagician en Hugging Face a partir de SmolLM3-3B de HuggingFaceTB, con un adaptador de especialista fusionado y cuantizado en GGUF Q4_K_M para ejecutarse en hardware estandar sin backend en la nube.

El modelo tiene 3.075.098.624 parametros, una ventana de contexto de 64 tokens de salida? No: el contexto no figura en la informacion disponible y, por tanto, no se puede confirmar. Su peso se distribuye en un repositorio de 1,9 GB, licencia Apache-2.0 y soporte exclusivo de ingles. Es relevante como demo de especializacion mediante fine-tuning de bajo coste y como ejemplo de evaluacion honesta mediante un examen sellado de 160 preguntas.

La propia model card advierte de que se trata de una demo pequena: el modelo puede ser fluido y a la vez incorrecto, y el salto reportado en F1 (0,3310 a 0,9484) se atribuye al aprendizaje de plantillas sinteticas de entrenamiento y no a dominio real de la materia. La ficha debe leerse como documentacion de una herramienta de estudio, no como base para diseno de ingenieria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, heredada de SmolLM3-3B (adaptador especialista fusionado y cuantizado a GGUF) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B de HuggingFaceTB y aplica un adaptador especialista en geotermia que se fusiona en los pesos base antes de cuantizar a GGUF Q4_K_M. No se detalla en la informacion disponible la arquitectura interna del adaptador (LoRA, full fine-tuning u otra), ni las hiperparametros, ni el numero de tokens de entrenamiento.

La model card documenta un examen sellado de 160 preguntas con una mejora de F1 de 0,3310 en la base a 0,9484 en el modelo ajustado (delta +0,6174 de media en F1 de conjuntos de tokens, con un umbral exigido de delta >= +0,05). El propio autor advierte de que se trata de ejercicios sinteticos con plantillas: 58 de las 160 preguntas del examen sellado aparecen literalmente en el conjunto de entrenamiento y las plantillas de respuesta se repiten. La mejora, por tanto, demuestra aprendizaje de plantillas y ejercicios, no dominio real de la materia. No se reportan datos de RLHF, DPO ni composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional en ingles sobre conceptos de energia geotermica: reservorios, diseno de pozos, ciclos de bombas de calor, generacion electrica, aplicaciones de uso directo y fundamentos de perforacion.
- Resolucion guiada de problemas de energia, porcentajes y tasas, con ejemplos trabajados paso a paso segun la model card.
- Comparacion de opciones tecnologicas (uso directo frente a generacion electrica).
- Preparacion de preguntas para consultar a un profesional cualificado.
- Estudio y repaso: explicaciones sencillas de conceptos y simulacion de examenes.
- Ejecucion completamente local y offline en hardware estandar, sin backend en la nube ni cuenta de usuario.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el idioma declarado es exclusivamente ingles.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Estudio y repaso de asignaturas de energia geotermica: preguntas sobre el ciclo de una bomba de calor o el funcionamiento de un reservorio, con explicaciones simplificadas; es util por la especializacion tematica y por la ejecucion local sin coste de API.
- Preparacion de examenes: el modelo puede hacer de companero de estudio y quiz en ingles, aunque la propia documentacion advierte del riesgo de respuestas erroneas.
- Practica de problemas numericos basicos: energia, porcentajes y tasas, con paso a paso de ejemplos trabajados.
- Comparacion de opciones de uso directo frente a generacion electrica antes de formular preguntas a un especialista.
- Uso en campo sin conectividad: al ejecutarse con Ollama o llama.cpp sobre hardware estandar y caber en 1,9 GB de almacenamiento, es viable en portatiles o equipos modestos en zonas sin cobertura.
- Borrador de consultas tecnicas: ayudar a redactar preguntas bien planteadas para un profesional cualificado sobre diseno de pozos o seguridad.
- Demo educativa de especializacion: ejemplo para investigadores interesados en adaptadores especialistas sobre modelos de 3.000 millones de parametros y evaluacion con examenes sellados.

## Benchmarks y rendimiento

| Metrica | Base (SmolLM3-3B) | Modelo ajustado | Delta |
|---|---|---|---|
| Examen sellado geotermico (160 preguntas), F1 medio de conjuntos de tokens | 0,3310 | 0,9484 | +0,6174 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible. El autor indica que 58 de las 160 preguntas del examen sellado aparecen literalmente en entrenamiento, por lo que la metrica mide aprendizaje de plantillas y ejercicios, no dominio real del area.

## Requisitos de hardware

- Inferencia en GGUF Q4_K_M: el fichero ocupa aproximadamente 1,9 GB, por lo que requiere del orden de 2 a 3 GB de VRAM en GPU o de memoria del sistema en CPU (estimacion a partir del tamano del fichero; la model card no publica cifras de VRAM).
- GPUs recomendadas: no disponible en la informacion proporcionada; por tamano cabe en GPU de consumo (por ejemplo, cualquier RTX con 4 GB o mas de VRAM, si bien no se especifica en la documentacion).
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geothermal-energy-technician`), llama.cpp y cualquier runner compatible con GGUF. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face, aunque no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-geothermal-energy-technician | 3,075 B | no disponible | Especialista en geotermia en ingles | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3 B | no disponible en esta informacion | proposito general | no disponible en esta informacion | Hugging Face |
| Otros especialistas GGUF de 3 B en geotermia | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con el modelo base declarado; no se han documentado modelos comparables en la misma categoria tematica.

## Limitaciones y advertencias

- Modelo de demostracion de 3.000 millones de parametros: la model card admite que puede ser fluido y a la vez incorrecto; sesgos conocidos no disponibles.
- Riesgo alto de alucinacion en contenido tecnico; el propio autor recomienda verificar todo dato critico con fuentes primarias.
- La mejora reportada en F1 proviene de plantillas y problemas sinteticos, con 58 de 160 preguntas del examen repetidas en entrenamiento; no demuestra dominio real de geotermia.
- Prohibido como instrutivo de diseno de ingenieria o perforacion: es solo una ayuda de estudio; deben seguirse normas de seguridad, permisos y supervision cualificada.
- Idioma unicamente ingles; sin soporte multilingue declarado.
- Longitud de contexto no disponible; no se puede evaluar su aptitud para documentos largos.
- Licencia Apache-2.0: permite uso comercial, pero los pesos derivan de SmolLM3-3B y no se detallan en esta informacion condiciones adicionales del modelo base.
- Cualquier uso en produccion relevante debe incorporar verificacion humana y fuentes primarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geothermal-energy-technician
- Ejecucion en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geothermal-energy-technician
- Modelo base (SmolLM3-3B): https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kits Pro y ejemplos del autor: https://drbrentallenjensen.gumroad.com
