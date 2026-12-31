# ambitionmagician/drbrentallenjensen-geosteering

## Resumen

`drbrentallenjensen-geosteering` es un modelo especializado en geosteering (direccionamiento de pozos en subsuelo) publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician`. Se construye a partir de SmolLM3-3B de Hugging Face, al que se le ha integrado un adaptador de dominio y se ha cuantizado a GGUF Q4_K_M (1,9 GB), pensando en ejecución local sin conexión ni cuentas de usuario.

El modelo responde consultas sobre conceptos de geosteering, interpretación en tiempo real, registros de resistividad, predicción de litología y optimización de la trayectoria del pozo. Su proposito declarado es servir como material de estudio y referencia de campo en entornos sin acceso a internet, como aviones, sondeos o lugares remotos. No esta pensado para pilotar automaticamente una perforadora ni para sustituir al geosteering profesional en sitio.

Su relevancia actual reside en el patron de "modelo especialista pequeno y offline": usar un base de ~3.000 millones de parametros, un adaptador de dominio y una cuantizacion de 4 bits para obtener una herramienta ligera desplegable en equipos convencionales. La model card reporta una mejora de +0,7878 de F1 medio de conjunto de tokens sobre el modelo base en un examen propio retenido de geosteering (ejercicios plantillados en distribucion). En el momento de redactar esta ficha el repositorio acumula 344 descargas y 0 "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM3-3B, adaptador de dominio integrado) |
| Parametros totales | 3.075.098.624 (~3,08 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unica distribucion publicada; ~1,9 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`; repo de 1,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B` (un transformer decoder-only de 3.075.098.624 parametros) y anade un adaptador especializado en geosteering que, segun la model card, fue integrado (merged) en los pesos base antes de la cuantizacion a GGUF Q4_K_M. No se documenta en la informacion disponible el algoritmo de adaptacion (LoRA, QLoRA u otro), ni los datos de entrenamiento del adaptador (volumen de tokens, composicion del dataset), ni el proceso de optimizacion (SFT, RLHF, DPO). Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

La unica evidencia de entrenamiento publicada es una "sealed exam receipt": un delta de +0,7878 de F1 medio de conjunto de tokens sobre el modelo base en un conjunto de examenes de geosteering retenidos por el autor. La propia model card advierte que se trata de ejercicios plantillados en distribucion y que una puntuacion en simulacion no garantiza rendimiento en campo. Se recomienda leer esa cifra como indicio de especializacion en el dominio, no como validacion clinica ni operativa.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline `text-generation` y tag `conversational`.
- Explicacion de conceptos de geosteering: ventanas de objetivo, correlacion de registros, interpretacion en tiempo real, registros de resistividad, prediccion de litologia y optimizacion de trayectoria.
- Comparacion entre opciones y recorrido de ejemplos trabajados ("walk through a worked example").
- Generacion de preguntas de estudio y simulacion de examen ("quiz before an exam").
- Ayuda para redactar preguntas dirigidas a un experto.
- Uso offline en cualquier runner compatible con llama.cpp y en Ollama.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento. Tampoco se menciona el uso de etiquetas think en la informacion disponible.

## Casos de uso

- Formacion de geosteerers noveles: el modelo actua como companero de estudio en ingles, explicando conceptos como ventanas de objetivo o correlacion de registros con lenguaje divulgativo. Es adecuado porque se ha especializado mediante un adaptador en vocabulario y procedimientos del dominio, y funciona sin conexion en aulas o campamentos de perforacion.
- Preparacion de examenes y simulacros: genera preguntas, compara opciones y recorre ejercicios plantillados similares a los que el autor uso para evaluar la mejora sobre el base. Util para repaso autodidacta o estudio previo a certificaciones internas.
- Consulta rapida en campo sin conectividad: en ubicaciones remotas o durante vuelos, el modelo cabe en un portatil (1,9 GB) y responde dudas sobre interpretacion de registros o litologia con fines de referencia, sin depender de la nube ni de cuentas de usuario.
- Borrador de preguntas para expertos: en lugar de consultar directamente al geosteerer en sitio, el ingeniero junior redacta un listado estructurado de dudas y casos a revisar, reduciendo el tiempo de consulta con el especialista.
- Apoyo a la documentacion tecnica interna: redaccion de resumenes, glosarios o notas de procedimiento en ingles sobre conceptos de resistividad y correlacion de registros, como primer borrador a validar por el equipo.
- Estudio comparado de opciones de trayectoria: el modelo produce comparativas cualitativas entre enfoques de optimizacion de well-path que sirven para enmarcar discusiones de equipo; los numeros finales deben verificarse con herramientas de modelado especificas.
- Docencia y divulgacion: generacion de explicaciones introductorias para cursos o articulos sobre geosteering, aprovechando que la model card lo describe como "study partner".

## Benchmarks y rendimiento

| Evaluacion | Modelo | Resultado |
|---|---|---|
| Examen propio de geosteering (retenido, ejercicios plantillados) | `drbrentallenjensen-geosteering` | +0,7878 de delta en F1 medio de conjunto de tokens sobre el modelo base |
| Suite estandar (MMLU, HumanEval, GSM8K, etc.) | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ARC, HellaSwag u otros) en la informacion disponible. La unica cifra es la diferencia de F1 en un examen de dominio disenado por el autor, no verificable con fuentes externas.

## Requisitos de hardware

- VRAM estimada: con GGUF Q4_K_M (~1,9 GB de pesos) la inferencia completa cabe en ~2,5-3 GB de VRAM, dependiendo de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; RTX 3060 (12 GB), RTX 4070, RTX 4090 son holgadas. En servidor, A100, H100, L40S o L4 no plantean restriccion.
- Cabe en GPU de consumo: si, incluso en tarjetas de gama media-baja (4-6 GB). Tambien es viable en CPU con llama.cpp u Ollama, aunque la latencia sera mayor.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geosteering`), cualquier runner compatible con llama.cpp, endpoints compatibles con la API de OpenAI (tag `endpoints_compatible`). No se documenta soporte para vLLM (formato GGUF), ni archivos safetensors, ni configuracion de TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa, un modelo de ~3 B en Q4_K_M rinde tipicamente en decenas de tokens por segundo en una RTX con >8 GB y en el rango de un digito alto de tokens por segundo en CPUs modernas, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-geosteering` | 3,08 B | No disponible | +0,7878 delta F1 token-set en examen propio de geosteering | Apache-2.0 | HF y Ollama, GGUF Q4_K_M |
| `HuggingFaceTB/SmolLM3-3B` (base) | 3,08 B | No disponible | Linea base en el examen propio del autor | Apache-2.0 | Hugging Face, safetensors |
| Otros especialistas GGUF de autor independiente | No disponible | No disponible | No disponible | Variable | Variable |
| Modelos generalistas ~3 B (p. ej. familia Qwen o Llama de 3 B) | ~3 B | Variable | No evaluados en el examen propio | Variable | Amplia |

No se dispone de resultados publicados de este modelo frente a alternativas generalistas en benchmarks estandar, ni de una evaluacion independiente de su dominio. La comparativa anterior es descriptiva y no cuantitativa salvo por la cifra aportada por el propio autor.

## Limitaciones y advertencias

- El propio autor advierte que es "un modelo demo pequeno" y que "puede ser fluido y equivocado". Riesgo de alucinacion relevante en un dominio tecnico con consecuencias fisicas en tiempo real.
- La mejora de +0,7878 de F1 corresponde a ejercicios plantillados en distribucion; no hay garantia de rendimiento en campo ni en distribuciones fuera de ese dominio.
- El modelo no debe usarse como piloto automatico de perforadora ni como sustituto del geosteerer en sitio ni del juicio profesional habilitado.
- Solo soporta ingles; no hay soporte documentado de castellano.
- Ventana de contexto no publicada en la informacion disponible; no asumir contextos largos sin verificar la configuracion del GGUF.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo se distribuye como demostracion gratuita y las "Pro kits" se comercializan aparte en la tienda del autor (gumroad). Verificar terminos de uso comercial de materiales derivados.
- No apto para decisiones criticas de seguridad, cumplimiento normativo o diseno de perforacion sin verificacion contra fuentes primarias y procedimientos vigentes.
- El repositorio tiene 0 "likes" y 344 descargas; no hay evaluaciones independientes que respalden las afirmaciones de rendimiento.
- La model card incluye direcciones cripto para donaciones; no es un aval tecnico ni critica para la calidad del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geosteering
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geosteering
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Paper tecnico: no disponible en la informacion proporcionada.
- Repositorio de codigo: no disponible en la informacion proporcionada.
