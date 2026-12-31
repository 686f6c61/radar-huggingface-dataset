# ambitionmagician/drbrentallenjensen-solar-pv-technician

## Resumen

Solar PV Technician Specialist es un modelo de lenguaje especializado en energia solar fotovoltaica, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado por el usuario ambitionmagician en Hugging Face. Se trata de un ajuste fino del modelo base SmolLM2-1.7B de HuggingFaceTB, con un adaptador especializado fusionado y cuantizado a formato GGUF Q4_K_M para ejecucion local y sin conexion.

El modelo aborda tareas concretas de diseno, instalacion y puesta en marcha de sistemas fotovoltaicos: dimensionado de strings dentro de la ventana de tension del inversor, explicacion del funcionamiento del MPPT, requisitos de rapid shutdown y estimacion de produccion a partir de horas de sol. Su relevancia practica reside en que cabe en hardware convencional (aproximadamente 1,1 GB en disco) y puede ejecutarse con llama.cpp u Ollama sin dependencia de la nube.

Con 1.711.376.384 parametros, ventana de contexto no disponible en la informacion proporcionada y licencia Apache-2.0, es un ejemplo de la tendencia de modelos especialistas compactos y offline orientados a dominios tecnicos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica version publicada en el repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo se construye sobre SmolLM2-1.7B, un transformer decoder-only denso de 1,7 mil millones de parametros. Sobre esa base se ha fusionado un adaptador especializado en energia solar fotovoltaica y el resultado se ha cuantizado a GGUF Q4_K_M. La model card no detalla el numero de capas, cabezas de atencion ni la longitud de contexto del modelo base.

El entrenamiento se realizo con datos sinteticos con plantilla (templated synthetic training). El autor reporta una "sealed exam receipt" con una mejora de F1 de 0,3775 en la base a 0,8043 tras el ajuste, con un delta de +0,4268 en F1 medio de conjuntos de tokens sobre un examen retenido de Solar PV Technician congelado antes del entrenamiento. El propio autor advierte que este delta demuestra aprendizaje sobre la distribucion sintetica, no dominio real de la materia. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles sobre sistemas fotovoltaicos.
- Diseno de strings: calculo de configuraciones dentro de la ventana de tension del inversor y consideracion de sombreado.
- Explicacion de conceptos electricos del dominio: funcionamiento del MPPT, efectos de una celda sombreada sobre un string, requisitos de rapid shutdown.
- Estimacion de produccion fotovoltaica a partir de horas de sol.
- Soporte para puesta en marcha (commissioning) y verificacion de rendimiento de sistemas.
- Ejecucion completamente offline en llama.cpp y Ollama.
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Formacion tecnica de instaladores: el modelo responde preguntas conceptuales como por que una celda sombreada degrada un string, con explicaciones destinadas a estudio y refuerzo de conocimientos previos.
- Ayuda en el diseno preliminar de strings: a partir de las tensiones de circuito abierto y de maxima potencia de los modulos, el modelo puede orientar el numero de paneles por string dentro de la ventana del inversor, siempre con verificacion posterior por personal cualificado.
- Consulta rapida de normativa y procedimientos: explicacion conceptual de rapid shutdown (que desconecta realmente) para instaladores que necesitan repasar el requisito antes de una inspeccion.
- Estimacion orientativa de produccion: calculo aproximado de generacion a partir de horas de sol equivalentes pico, util como comprobacion rapida en fase de anteproyecto.
- Asistente de estudio offline para certificaciones: ejecutado en Ollama en un portatil sin conexion, sirve como banco de preguntas y respuestas para examenes de tecnicos fotovoltaicos.
- Prototipado de documentacion tecnica: generacion de borradores de guias de puesta en marcha y listas de verificacion de commissioning que luego revisa un ingeniero.
- Entorno educativo sin nube: uso en aulas o talleres con hardware modesto y sin acceso a internet, donde la licencia Apache-2.0 permite redistribucion y modificacion.

## Benchmarks y rendimiento

| Metrica | Base (SmolLM2-1.7B) | Modelo ajustado | Delta |
|---|---|---|---|
| F1 medio de conjuntos de tokens en examen retenido de Solar PV Technician | 0,3775 | 0,8043 | +0,4268 |

El examen fue sellado y congelado antes del entrenamiento; el criterio de aceptacion declarado era un delta mayor o igual que +0,05. El autor aclara que la evaluacion se realizo sobre una distribucion sintetica generada con plantillas y no mide dominio real de la materia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: en torno a 1,1 GB para los pesos, mas la memoria de contexto y overhead del runtime; con ventanas de contexto cortas deberia caber por debajo de 2 GB en total (estimacion basada en el tamano del archivo, no en mediciones publicadas).
- GPU recomendadas: no se publican requisitos; cualquier GPU con 2 GB o mas de VRAM deberia ser suficiente, e incluso puede ejecutarse en CPU.
- USA en GPU de consumo: si; cabe en practicamente cualquier GPU de consumo moderna (por ejemplo, GTX 1650, RTX 3060 o superiores) y en portatiles con graficos integrados para cuantizaciones Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (comando directo disponible), y cualquier runner compatible con GGUF; el Hub lo marca como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solar PV Technician Specialist (este) | 1,71 B | No disponible | Fotovoltaica (ajuste fino de SmolLM2-1.7B) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM2-1.7B (base) | 1,71 B | No disponible en la informacion proporcionada | Proposito general | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| Otros modelos fotovoltaicos especializados de ~2B | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la informacion proporcionada |

La comparativa principal es frente al propio modelo base: el ajuste gana +0,4268 de F1 en el examen sintetico de dominio, a cambio de una especializacion estrecha (un tema por modelo) que reduce su utilidad fuera de la fotovoltaica. No se han identificado en la informacion disponible otros modelos especialistas comparables en este nicho.

## Limitaciones y advertencias

- Alucinacion: el autor advierte explicitamente que el modelo "puede ser fluido y estar equivocado"; cualquier dato critico debe verificarse contra fuentes primarias.
- Entrenamiento sintetico con plantillas: la mejora de F1 mide aprendizaje sobre esa distribucion sintetica, no maestria real de la materia en instalaciones del mundo real.
- Idioma: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no esta documentada en el repositorio, lo que limita planificar conversaciones largas o documentos extensos.
- Uso profesional: es una ayuda educativa y de estudio; el diseno e instalacion reales de sistemas fotovoltaicos requieren personal cualificado, cumplimiento de codigos y procedimientos del fabricante.
- Sesgos: al derivar de SmolLM2-1.7B entrenado con datos web y de un dataset sintetico de dominio, pueden aparecer sesgos del modelo base; no se documentan evaluaciones de sesgo.
- Licencia: Apache-2.0 permite uso comercial y modificacion; el modelo base SmolLM2-1.7B tambien es Apache-2.0, sin restricciones adicionales conocidas.
- Modelo de nicho: al estar especializado en un unico tema, el rendimiento fuera del dominio fotovoltaico previsiblemente es inferior al del base.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-solar-pv-technician
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-solar-pv-technician
- Kits de pago del autor: https://drbrentallenjensen.gumroad.com
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
