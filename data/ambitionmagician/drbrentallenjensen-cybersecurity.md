# ambitionmagician/drbrentallenjensen-cybersecurity

## Resumen

Cybersecurity Specialist (Demo) es un modelo de lenguaje especializado en conceptos y practicas de seguridad defensiva, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) y distribuido bajo el identificador `ambitionmagician/drbrentallenjensen-cybersecurity`. Parte de SmolLM3-3B de HuggingFaceTB, al que se le ha fusionado un adaptador especializado en ciberseguridad y que despues se ha cuantizado a GGUF Q4_K_M.

El modelo resuelve un caso concreto: ofrecer un asistente de estudio y referencia sobre seguridad defensiva que funciona completamente en local, sin nube ni cuenta, en hardware modesto. Es relevante ahora porque demuestra el patron de especializacion de modelos pequenos mediante adaptadores fusionados y cuantizacion GGUF, con un caso de uso declarado de formacion, hardening de redes domesticas y preparacion de certificaciones.

Con 3.075.098.624 parametros y un repositorio de 1,9 GB en Q4_K_M, su huella es compatible con portatiles y equipos de gama media. El propio autor lo presenta explicitamente como un modelo de demostracion gratuito, no como un sustituto de juicio profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de SmolLM3-3B, transformer) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre HuggingFaceTB/SmolLM3-3B: un transformer de aproximadamente 3.075 millones de parametros. Sobre ese base model se ha fusionado un adaptador especializado en ciberseguridad, segun indica el autor en la model card ("Cybersecurity specialist adapter merged in"), y el resultado se ha convertido a GGUF con cuantizacion Q4_K_M, de unos 1,9 GB.

No se publican detalles sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados ni la composicion del corpus. Tampoco se indica si hubo etapas de RLHF o DPO. La unica metrica de rendimiento publicada es un "sealed exam receipt" de +0,7781 de F1 por conjunto de tokens (mean token-set F1) sobre el modelo base en un examen de ciberseguridad en formato de simulacion; el propio autor advierte que una puntuacion de simulacion, con ejercicios plantillados dentro de la distribucion, no garantiza rendimiento en campo. No se menciona el control de pensamiento de SmolLM3 ni se describen tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a explicar conceptos de seguridad defensiva en lenguaje claro.
- Apoyo al estudio: explicar una idea de forma sencilla, comparar dos opciones, desarrollar un ejemplo resuelto y generar preguntas tipo examen.
- Aplicacion de seguridad defensiva: hardening de redes domesticas, interpretacion de amenazas y apoyo a la preparacion de certificaciones.
- Uso en local y sin conexion: funciona en Ollama y en cualquier runner compatible con llama.cpp.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documentan tool calling, function calling, razonamiento multi-paso con agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Estudio para certificaciones de seguridad: el modelo permite generar preguntas de repaso, explicar respuestas y profundizar en conceptos concretos en sesiones multi-turno, en un contexto de estudio sin dependencia de la nube.
- Hardening de una red domestica: el modelo puede comparar alternativas de configuracion de router, segmentacion o politicas de firewall y explicar el razonamiento detras de cada una, siempre como apoyo a la decision del usuario.
- Explicacion de amenazas en lenguaje claro: util para traducir informes tecnicos o avisos de vulnerabilidad a explicaciones comprensibles para perfiles no especializados.
- Trabajo en campo sin conectividad: al ejecutarse en local en equipos modestos, permite consultar conceptos y procedimientos en aviones, entornos aislados o zonas sin cobertura.
- Formulacion de preguntas para un experto: el modelo sirve para preparar preguntas bien estructuradas que el usuario llevara despues a un profesional con licencia.
- Demostracion de especializacion de modelos pequenos: util para desarrolladores que quieran replicar el patron de fusionar un adaptador en SmolLM3-3B y cuantizar a GGUF para despliegue local.

## Benchmarks y rendimiento

El autor publica una unica cifra: un delta de +0,7781 de F1 por conjunto de tokens sobre el modelo base en su examen de ciberseguridad de tipo simulacion, con preguntas plantilladas dentro de la distribucion. No se ha publicado una tabla con MMLU, HumanEval, GSM8K ni ninguna otra medida estandar, y no se dispone de las puntuaciones absolutas del modelo base ni del especializado en esa prueba.

| Benchmark | Resultado |
|---|---|
| Examen de ciberseguridad del autor (simulacion) | delta +0,7781 mean token-set F1 respecto a SmolLM3-3B |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2-2,5 GB con Q4_K_M (fichero de 1,9 GB mas sobrecarga de contexto).
- GPU recomendadas: no se han publicado requisitos; el modelo cabe en GPUs de consumo.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas de 4 GB o more (por ejemplo, RTX 3050, GTX 1660 Super, RTX 4060) y tambien en procesos de CPU.
- Despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-cybersecurity`), llama.cpp y cualquier runner compatible con GGUF. No se indica soporte especifico de vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-cybersecurity | 3.075.098.624 | no disponible | apache-2.0 | Ciberseguridad defensiva (adaptador fusionado) | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B | 3.075 millones aprox. | no disponible en esta informacion | no disponible en esta informacion | Generalista, modelo base | Hugging Face |
| Otros modelos de ciberseguridad de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos que permitan una comparativa de rendimiento entre estos modelos.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeno y que puede ser fluido y estar equivocado; recomienda verificar cualquier dato critico en fuentes primarias.
- Es un apoyo para estudio y consulta, no un sustituto del juicio de un profesional con licencia, de la normativa vigente ni de procedimientos de sitio.
- Riesgo de alucinacion en contenidos tecnicos y normativos, agravado por el tamano de 3.075 millones de parametros.
- Unico idioma soportado: ingles. No hay soporte declarado de castellano ni de otros idiomas.
- Longitud de contexto no documentada, por lo que no se puede garantizar el manejo de conversaciones o documentos largos.
- La metrica de calidad publicada proviene de un examen con preguntas plantilladas dentro de la distribucion; no es una garantia de rendimiento en casos reales.
- Licencia Apache-2.0, permisiva para uso comercial, pero sin declaraciones de garantia sobre idoneidad o exactitud.
- El modelo se presenta como demostracion gratuita; el autor indica que existe una version Pro de pago con mayor capacidad y biblioteca de referencia, lo que introduce un sesgo de comercializacion en la documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-cybersecurity
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-cybersecurity
- Modelo base en Hugging Face: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
