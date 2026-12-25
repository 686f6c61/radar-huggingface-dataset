# ambitionmagician/drbrentallenjensen-archaeology

## Resumen

`ambitionmagician/drbrentallenjensen-archaeology` es un modelo especializado en arqueologia derivado de `HuggingFaceTB/SmolLM3-3B-Base`. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) como un adaptador de especialidad fusionado sobre el modelo base y cuantizado en formato GGUF Q4_K_M (1,9 GB). El modelo resuelve un problema acotado: oferecer respuestas en ingles sobre prospeccion, excavacion, estratigrafia, metodos de datacion (radiocarbono, dendrocronologia, luminiscencia) y analisis de artefactos, con enfasis en legislacion patrimonial.

Su relevancia es de nicho: se trata de un modelo pequeno (3.075.098.624 parametros completos) que cabe en hardware de consumo y funciona totalmente offline mediante llama.cpp u Ollama, sin nube ni cuenta. La cuantizacion Q4_K_M permite ejecutarlo en portatiles con GPU modesta o incluso en CPU, lo que encaja con el objetivo declarado de asistente de estudio educativo.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card; no hay informacion publica sobre arquitectura interna, longitud de contexto ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de HuggingFaceTB/SmolLM3-3B-Base) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no aplica (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (quantized), libreria gguf / llama.cpp |

## Arquitectura y entrenamiento

No se dispone de la arquitectura interna del modelo base `HuggingFaceTB/SmolLM3-3B-Base` en la informacion proporcionada (tipo de transformer, atencion, capas, dimensiones): se indica como "no disponible". Lo que si consta es que se trata de un adaptador de especialidad (adapter) entrenado sobre el modelo base y posteriormente fusionado y cuantizado a GGUF Q4_K_M. El autor describe el entrenamiento como una mezcla sintetica variada de preguntas y respuestas (no "drills" con plantillas, segun la model card).

Como prueba de aprendizaje, la model card reporta un "sealed exam receipt": el modelo base obtiene F1 0.2152 y el modelo ajustado F1 0.3250, con un delta de +0.1098 en F1 de conjuntos de tokens (mean token-set F1) sobre un examen de arqueologia congelado antes del entrenamiento. El propio autor advierte que esta mejora demuestra aprendizaje sobre la distribucion sintetica, no dominio real de la materia. No se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en ingles sobre dominio arqueologico.
- Explicacion de metodos de datacion: estratigrafia, tipologia, radiocarbono, dendrocronologia y luminiscencia.
- Orientacion sobre diseno de prospecciones que detecten yacimientos sin excavar.
- Discusion de buenas practicas de excavacion y prevencion de contaminacion arqueologica.
- Discusion de aspectos legales y patrimoniales (ley de patrimonio, permisos), segun la model card.
- Respuestas en modalidad offline, sin llamadas a nube.
- No consta soporte explicito de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidad multilingue (solo ingles).

## Casos de uso

- Apoyo educativo en asignaturas de arqueologia: el modelo responde preguntas de estudio sobre estratigrafia y datacion en un portatil, sin conexion, adecuado para estudiar en campo o en biblioteca.
- Asistente preliminar de campo para planificar prospecciones: puede proponer un diseno de prospeccion no invasiva antes de excavar, util cuando no se necesita una respuesta definitiva sino orientacion.
- Apoyo en interpretacion de secuencias estratigraficas: explicar el razonamiento de datacion relativa y las consecuencias de cambios de contexto, con la advertencia de verificar fuentes primarias.
- Formacion de personal no especialista en museos o centros patrimoniales: responder preguntas frecuentes sobre artefactos, procedencia y legislacion patrimonial en ingles.
- Generacion de borradores de material divulgativo: textos introductorios sobre metodos de datacion, para revisar y editar despues por un especialista.
- Prototipado y test de pipelines de IA en local: por su tamano (1,9 GB en GGUF Q4_K_M) y licencia Apache-2.0, sirve para probar un asistente especializado en llama.cpp u Ollama sin coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Lo unico cuantificado por el autor es la evaluacion interna congelada: F1 0.2152 del modelo base frente a F1 0.3250 del modelo ajustado (delta +0.1098 en mean token-set F1) sobre un examen sintetico de arqueologia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB en Q4_K_M (tamano del fichero GGUF); la VRAM real depende de la longitud de contexto y del runner.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo, una RTX 3060 de 12 GB o superior) ejecuta el modelo con holgura; no es necesaria una A100 ni H100.
- Cabe en GPU de consumo y en CPU de forma fiable por su tamano de 1,9 GB.
- Opciones de despliegue: `llama.cpp`, Ollama (`ollama run ambitionmagician/drbrentallenjensen-archaeology`) y cualquier runner compatible con GGUF. No consta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-archaeology | 3.075.098.624 | no disponible | Apache-2.0 | GGUF Q4_K_M | Especialista en arqueologia en ingles, derivado de SmolLM3-3B-Base |
| HuggingFaceTB/SmolLM3-3B-Base (base) | 3.075.098.624 | no disponible | no disponible en esta ficha | safetensors (original) | Modelo base del cual se deriva; no especializado |
| Otros especialistas "one topic per model" del mismo autor | no disponible | no disponible | Apache-2.0 (segun perfil) | GGUF | Misma aproximacion pero otra materia; no verificable en esta ficha |

No se dispone de datos de rendimiento ni de contexto para comparar con modelos de terceros de tamano similar (por ejemplo, otros modelos de 3B cuantizados), por lo que la comparativa se limita a la del modelo base y la aproximacion declarada por el autor.

## Limitaciones y advertencias

- La propia model card advierte: "It can be fluent and wrong". Riesgo de alucinacion en datos, fechas, sitios y metodologia.
- Debilidad en idiomas distintos del ingles: solo se declara soporte de `en`.
- El entrenamiento se basa en Q&A sintetico; el delta de F1 no prueba dominio practico de la materia.
- Uso educativo: el autor lo limita a apoyo de estudio ("Education/study aid only"); no usar para guiar excavaciones reales sin arqueologo cualificado.
- Advertencia legal: no danar yacimientos protegidos ni extraer artefactos sin permisos; seguir la legislacion patrimonial vigente.
- No hay informacion sobre sesgos especificos, longitud de contexto real ni estabilidad en conversaciones largas.
- Licencia Apache-2.0: permite uso comercial, pero al ser un derivado de SmolLM3-3B-Base conviene verificar las condiciones del modelo base.
- El modelo se publico el 25 de diciembre de 2026; tiene 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que su validacion comunitaria es nula.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-archaeology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-archaeology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Pro kits del autor: https://drbrentallenjensen.gumroad.com
