# ambitionmagician/drbrentallenjensen-surgery-education

## Resumen

`ambitionmagician/drbrentallenjensen-surgery-education` es un modelo especializado en educacion quirurgica publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se construye a partir de `HuggingFaceTB/SmolLM3-3B-Base`, sobre el que se ha aplicado un adaptador especializado en cirugia y tecnicas esteriles, y se distribuye como cuantizacion GGUF en formato Q4_K_M.

El modelo cubre principios operatorios, anatomia quirurgica, tecnica esteril y cuidados perioperatorios, con orientacion practica (preparacion del campo esteril, hemostasia, manejo de tejidos, pausa de seguridad quirurgica al estilo de la OMS). El autor reporta un aumento de F1 en su examen sintetico reservado, de 0,1593 en la base a 0,3062 tras el ajuste (delta +0,1469 en F1 de conjunto de tokens), lo que indica mejora medible sobre la distribucion sintetica de entrenamiento.

Su relevancia practica es la de un modelo de 3B parametros que se ejecuta completamente offline en hardware de consumo (el repositorio ocupa 1,9 GB en Q4_K_M), pensado para consulta educativa sin conexion y sin dependencia de servicios en la nube. La licencia Apache-2.0 permite uso comercial y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia SmolLM3, modelo base SmolLM3-3B-Base); no se detallan capas ni configuracion interna en la informacion disponible |
| Parametros totales | 3.075.098.624 (3,075 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B-Base`, un transformer de 3B parametros de la familia SmolLM3 de Hugging Face. La adaptacion se ha realizado mediante un adaptador especializado ("Surgery Education specialist adapter") fusionado sobre el modelo base, que posteriormente se convierte a GGUF con cuantizacion Q4_K_M. La informacion disponible no detalla hiperparametros de entrenamiento, numero de tokens de ajuste, ni la composicion exacta del dataset mas alla de describirlo como "variado Q&A sintetico, no plantillas de ejercicios repetitivas".

El autor documenta una evaluacion de tipo "examen reservado" ("sealed exam") congelada antes del entrenamiento, sobre la que se observa una mejora de F1 de conjunto de tokens de 0,1593 (base) a 0,3062 (ajustado), con un delta de +0,1469 y un umbral de aceptacion de delta >= +0,05. El propio autor advierte de que este delta demuestra aprendizaje sobre la distribucion sintetica, no dominio real de la materia. No se reportan detalles sobre el uso de RLHF, DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles sobre principios operatorios, anatomia quirurgica y tecnica esteril.
- Explicacion guiada de procesos como la preparacion del campo esteril, hemostasia, manejo de tejidos y cicatrizacion de heridas.
- Simulacion o ensayo de pausas de seguridad quirurgica al estilo de la OMS.
- Formulacion de preguntas de repeticion educativa en el dominio quirurgico (ejemplos en la model card: recuento de instrumental en voz alta, factores de cicatrizacion de una incision, control de hemorragias sin electrocauterio).
- Ejecucion local y offline mediante Ollama o cualquier runner compatible con llama.cpp.
- No se documentan capacidades de tool calling, funcion calling, uso como agente, razonamiento multi-paso formal, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Material de repeticion para estudiantes de medicina y enfermeria quirurgica: el modelo puede generar explicaciones paso a paso sobre tecnica esteril y hemostasia, usable en entornos sin conexion como aulas o simulaciones offline.
- Simulacion de ensayos docentes: el modelo responde a preguntas frecuentes sobre pausas de seguridad quirurgica y protocolos de recuento de instrumental, util en talleres presenciales sin acceso a red.
- Apoyo a residentes en repaso previo a rotaciones: genera recordatorios estructurados sobre anatomia quirurgica y manejo de tejidos, con la precaucion de que todo dato debe verificarse contra fuentes primarias.
- Prototipado de asistentes locales de bajo coste: al usar Q4_K_M de 1,9 GB, puede integrarse en una Raspberry Pi o portatil modesto como modulo de consulta en una aplicacion sanitaria de demostracion.
- Generacion de preguntas de examen sinteticas para docentes: el modelo produce variaciones sobre los temas cubiertos, utiles como borrador inicial de bancos de preguntas.
- Ensayo de comunicacion clinica: preparar explicaciones divulgativas sobre cicatrizacion o cuidados perioperatorios que despues revise un profesional sanitario antes de su uso.
- Fine-tuning posterior o investigacion metodologica: el autor plantea el modelo como ejemplo reproducido de "un tema por modelo" con adaptador fusionado y evaluacion sellada, util como plantilla para experimentos de especializacion en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

La unica metrica reportada es la evaluacion propia del autor sobre un examen sintetico reservado de cirugia:

| Metrica | Base (SmolLM3-3B-Base) | Ajustado (surgery-education) | Delta |
|---|---|---|---|
| F1 de conjunto de tokens (examen reservado sintetico) | 0,1593 | 0,3062 | +0,1469 |

El autor indica que la barra de aceptacion era delta >= +0,05 y advierte que esta mejora no mide dominio real de la materia.

## Requisitos de hardware

- VRAM estimada para inferencia en la cuantizacion publicada (Q4_K_M, 1,9 GB en disco): aproximadamente 2-3 GB de VRAM o memoria combinada GPU+RAM para el modelo mas contexto, sin cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM; tarjetas como RTX 3050/3060, RTX 4060, RTX 4090 o A100 funcionan; tambien es viable en GPU integrada con suficiente memoria asignada o en modo CPU puro.
- Cabe en GPU de consumo: si, siempre que haya al menos unos 4 GB de VRAM disponibles.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-surgery-education`), llama.cpp y cualquier runner compatible con GGUF. La informacion disponible no menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; el autor solo indica ejecucion "completamente offline en hardware ordinario".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-surgery-education | 3,075B | No disponible | Cirugia y educacion quirurgica (adaptador sobre SmolLM3-3B-Base) | Apache-2.0 | Hugging Face, Ollama |
| HuggingFaceTB/SmolLM3-3B-Base (modelo base) | 3B | No disponible en la informacion proporcionada | Generacion de texto general | Apache-2.0 | Hugging Face |
| Otros modelos de 3B GGUF de proposito general (p. ej. Llama 3.2 3B o Qwen2.5 3B, no evaluados aqui) | ~3B | No disponible | Generales | Segun modelo | Segun modelo |

La informacion disponible no permite comparar benchmarks frente a alternativas; la comparativa se limita a tamano, licencia y origen.

## Limitaciones y advertencias

- El propio autor declara que el modelo "puede ser fluido y equivocado" y que cualquier dato critico debe verificarse frente a fuentes primarias.
- Uso educativo exclusivamente: no es consejo medico ni sustituto de formacion quirurgica o juicio clinico. No debe usarse para decisiones clinicas.
- La mejora medida en F1 se ha calculado sobre un examen sintetico reservado generado por el propio autor; no hay evidencia publicada de rendimiento en contextos reales.
- Entrenado solo en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- No se documentan capacidades de tool calling, razonamiento formal ni uso seguro como agente.
- Longitud de contexto desconocida en la informacion disponible, lo que limita la planificacion de aplicaciones con conversaciones largas.
- Licencia Apache-2.0, por lo que no hay restricciones de uso comercial documentadas; aun asi, es responsabilidad del usuario cumplir con la normativa sanitaria aplicable si integra el modelo en un producto.
- El repositorio incluye direcciones cripto para donaciones; este contenido no afecta al modelo, pero conviene tenerlo en cuenta al citar la model card.
- La model card no detalla la composicion exacta del dataset sintetico; existe riesgo de sesgos derivados de datos generados.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-surgery-education
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-surgery-education
- Kits del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
