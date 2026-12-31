# ambitionmagician/drbrentallenjensen-archaeology

## Resumen
drbrentallenjensen-archaeology es un modelo de lenguaje especializado en arqueologia, derivado de HuggingFaceTB/SmolLM3-3B-Base mediante un adaptador afinado que posteriormente se fusiono y se cuantizo a GGUF Q4_K_M. Lo publica el investigador independiente Dr. Brent Allen Jensen bajo el paraguas de Radical Blueprinting Research y se distribuye con licencia Apache-2.0. El modelo esta disenado para cubrir tareas de estudio y consultoria arqueologica: estratigrafia, metodos de datacion, diseno de prospecciones y analisis de artefactos, incluyendo consideraciones de legislacion patrimonial.

Con 3.075.098.624 parametros y un repositorio de 1,9 GB en cuantizacion Q4_K_M, el modelo esta pensado para ejecutarse completamente en local sobre hardware convencional mediante llama.cpp u Ollama, sin necesidad de nube ni cuenta. Su relevancia actual radica en el formato de "especialista offline": un unico tema por modelo, cuantizado y con instrucciones de despliegue directas, lo que facilita su uso en contextos educativos o de investigacion con requisitos de privacidad.

El autor reporta un incremento de F1 de 0,2152 (base) a 0,3250 (ajustado) en un examen sellado de arqueologia con Q&A sinteticas variadas, aunque advierte explicitamente de que ese delta demuestra aprendizaje sobre esa distribucion sintetica y no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B-Base; adaptador fusionado) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM3-3B-Base, un transformer de aproximadamente 3.075 millones de parametros. Sobre esa base se aplico un adaptador especializado en arqueologia que despues se fusiono con los pesos base y se cuantizo a GGUF Q4_K_M. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La unica evidencia de entrenamiento publicada es el "sealed exam receipt": una evaluacion congelada antes del entrenamiento que reporta F1 base de 0,2152 y F1 tras ajuste de 0,3250, con un delta de +0,1098 sobre F1 de conjuntos de tokens en el examen sellado de arqueologia (umbral exigido >= +0,05). El autor indica que el conjunto de Q&A es sintetico y variado, no plantillas repetitivas.

## Capacidades
- Generacion de texto en ingles con enfoque arqueologico.
- Razonamiento sobre estratigrafia y tipologia para datar capas.
- Comparacion de metodos de datacion: radiocarbono, dendrocronologia y luminiscencia.
- Diseno de prospecciones no invasivas (localizacion de yacimientos sin excavar).
- Discusion de buenas practicas de excavacion, incluida la prevencion de contaminacion.
- Marco de legislacion patrimonial y permisos sobre yacimientos protegidos.
- Ejecucion completamente offline en hardware convencional.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso avanzado: no disponible.
- Capacidades multilingues: limitadas al ingles segun la metadatos del Hub.
- Capacidades de vision, audio o modo thinking: no disponible.

## Casos de uso
- Apoyo al estudio academico en arqueologia: el modelo responde a preguntas conceptuales como el valor del contexto frente al objeto o la prueba que aporta un fragmento ceramico, util como refuerzo de estudio fuera de linea.
- Diseno de prospecciones: permite consultar criterios para planificar campanas de deteccion de yacimientos sin excavacion, con foco en metodos no invasivos y cumplimiento de permisos.
- Seleccion y contraste de metodos de datacion: sirve como primera consulta para comparar radiocarbono, dendrocronologia y luminiscencia antes de consultar bibliografia primaria.
- Formacion en buenas practicas de excavacion: ideal para repasar protocolos de prevencion de contaminacion y gestion de estratigrafia en talleres o cursos introductorios.
- Consultoria rapida sobre legislacion patrimonial: ofrece orientacion inicial sobre requisitos de permisos y normativa, con la advertencia de verificar contra fuentes oficiales.
- Prototipado de asistentes educativos offline: su formato GGUF y su licencia Apache-2.0 permiten integrarlo en aplicaciones docentes o entornos sin conectividad.
- Base para adaptaciones especializadas: dado que el autor sigue una estrategia de un tema por modelo, puede servir como referencia o punto de partida para otras afinaciones del mismo estilo.

## Benchmarks y rendimiento
El unico dato publicado es la evaluacion sellada del autor:

| Metrica | Base | Ajustado | Delta |
|---|---|---|---|
| F1 (token-set) en examen sellado de arqueologia | 0,2152 | 0,3250 | +0,1098 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que el delta refleja aprendizaje sobre una distribucion sintetica y no dominio real de la materia.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,9 GB para los pesos en Q4_K_M, mas overhead de contexto y runtime (tipicamente 2-4 GB en total).
- GPU recomendadas: cualquier GPU consumer con >= 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en servidor, A100 o H100 no son necesarias para esta escala.
- Consumer GPU: cabe sin problema en GPU de gama baja y tambien en CPU.
- Opciones de despliegue: llama.cpp y cualquier runner compatible con GGUF, Ollama (`ollama run ambitionmagician/drbrentallenjensen-archaeology`), o endpoints compatibles indicados en los tags.
- Latencia y throughput: no disponibles; el tamano reducido y la cuantizacion sugieren inferencia viable en CPU y muy rapida en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-archaeology | 3.075 M | no disponible | F1 0,3250 en examen sellado propio | Apache-2.0 | Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B-Base | 3.075 M | no disponible | F1 0,2152 en el mismo examen | Apache-2.0 | Hugging Face |
| SmolLM3-3B-Instruct | 3.075 M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros especialistas de dominio de ~3B | 3.075 M | no disponible | no disponible | variable | Hugging Face |

La comparativa se limita al modelo base y a la variante instruct de la misma familia; no se dispone de datos de modelos especializados en arqueologia comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre Q&A sinteticas, puede reflejar sesgos de esa distribucion.
- Riesgo de alucinacion: el propio autor advierte que el modelo "puede ser fluido y estar equivocado" y recomienda verificar cualquier dato critico contra fuentes primarias.
- Limitaciones de contexto y idioma: solo ingles; la longitud de contexto no esta especificada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Uso en produccion: el modelo se presenta como ayuda educativa y de estudio, no como sustituto de asesoramiento profesional ni de normativa oficial.
- Advertencia etica: no se deben perturbar yacimientos protegidos ni artefactos; deben respetarse la legislacion patrimonial y los permisos aplicables.
- El delta de F1 reportado mide aprendizaje sobre Q&A sinteticas, no dominio experto real de la disciplina.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-archaeology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-archaeology
- Kits del autor: https://drbrentallenjensen.gumroad.com
