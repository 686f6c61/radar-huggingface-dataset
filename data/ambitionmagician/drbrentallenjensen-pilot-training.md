# ambitionmagician/drbrentallenjensen-pilot-training

## Resumen

Pilot Training Specialist (Demo) es un modelo de generacion de texto afinado para consultas de teoria de aviacion, procedimientos de vuelo e interpretacion de instrumentos, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-pilot-training`. Se construye sobre SmolLM3-3B de Hugging Face TB, con un adaptador especializado fusionado en los pesos base y posteriormente cuantizado a GGUF Q4_K_M.

El objetivo es ofrecer un asistente de estudio de vuelo que funcione de forma local y sin conexion, con un peso de aproximadamente 1,9 GB en disco, pensado para preparacion de examenes teoricos y repaso de conceptos de escuela de tierra. No es un sustituto de instruccion reglada ni de juicio profesional certificado.

Su relevancia actual es acotada: se trata de una demostracion libre bajo licencia Apache-2.0 que ejemplifica el patron de empaquetar un modelo pequeno de 3B con un adaptador de dominio y distribuirlo como GGUF para ejecucion en hardware de consumo. El autor reporta una mejora de +0,6858 de F1 medio sobre conjuntos de tokens frente al modelo base en su examen propio retenido de Pilot Training (ejercicios plantillados en distribucion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en SmolLM3-3B (no se detalla la arquitectura interna del base en la informacion disponible) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1,9 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un modelo de 3.075.098.624 parametros, al que se ha incorporado un adaptador de especializacion en Pilot Training fusionado con los pesos base. El resultado se cuantiza a GGUF en formato Q4_K_M, lo que reduce el tamano del repositorio a unos 1,9 GB y permite carga en ejecutores compatibles con llama.cpp.

No hay en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de ajuste (por ejemplo, SFT, DPO o RLHF) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico dato cuantitativo de entrenamiento disponible es la metrica "sealed exam receipt": una ganancia de +0,6858 en F1 medio de conjunto de tokens sobre el modelo base en un examen retenido de Pilot Training construido con ejercicios plantillados en distribucion. El propio autor advierte que una puntuacion en ejercicios plantillados no garantiza rendimiento en contexto de campo.

## Capacidades

- Generacion de texto conversacional en ingles sobre teoria de aviacion, procedimientos de vuelo e interpretacion de instrumentos.
- Soporte de estudio de conceptos de escuela de tierra y de preguntas con formato de examen.
- Explicacion de ideas de forma sencilla y comparacion entre opciones.
- Resolucion de ejemplos paso a paso y generacion de preguntas de repaso.
- Capacidad de generacion de preguntas dirigidas a un instructor real.
- Funcionamiento completamente local en ejecutores compatible con llama.cpp y Ollama, sin necesidad de conexion ni de registro.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Vision, audio o modo de pensamiento: no disponible.

## Casos de uso

- Preparacion de examenes teoricos de aviacion: el modelo responde a preguntas de estilo test y explica la justificacion de cada opcion, sirviendo como repaso de escuela de tierra en sesiones de estudio.
- Repaso de conceptos de instruccion antes de practicar en simulador: permite consultar definiciones de procedimientos y aclarar terminologia en segundos, sin depender de conexion.
- Uso en campo o en lugar sin cobertura: al ser un GGUF de 1,9 GB en Q4_K_M ejecutable con llama.cpp, puede llevarse en un portatil y consultarse en aerodromos o emplazamientos sin internet.
- Generacion de baterias de preguntas de repaso: el modelo puede producir preguntas plantilladas de tipo examen para que el estudiante las resuelva antes de acudir a un instructor.
- Explicacion de interpretacion de instrumentos con ejemplos guiados: se le puede pedir que describa, paso a paso, la lectura de un instrumento y las acciones asociadas.
- Borrador de preguntas para plantear a un instructor certificado: el model ayuda a estructurar dudas tecnicas antes de la sesion real.
- Comparacion de opciones o procedimientos alternativos: el modelo produce contrastes entre dos enfoques, util como material de estudio previo.
- Integracion en una interfaz de chat local o en un cuaderno de estudio: al exponerse como GGUF y con la etiqueta `endpoints_compatible`, puede servirse tras un endpoint propio en una aplicacion de repaso.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| Sealed exam receipt (Pilot Training, ejercicios plantillados en distribucion) | +0,6858 de F1 medio de conjunto de tokens | Delta frente al modelo base SmolLM3-3B |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la mejora de F1 sobre el examen propio del autor, que no permite comparacion directa con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita, pero el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por tamano de cuantizacion, es ejecutable en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y en aceleradores de datacenter si se desea; tambien pueda ejecutarse en CPU.
- Cabe en GPU de consumo: si, de forma amplia, dado el peso de 1,9 GB en Q4_K_M.
- Opciones de despliegue: llama.cpp compatible, Ollama (`ollama run ambitionmagician/drbrentallenjensen-pilot-training`), y cualquier ejecutor que acepte GGUF. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia de tipo texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-pilot-training` | 3.075.098.624 | no disponible | Aviacion (Pilot Training) | Apache-2.0 | Hugging Face, Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3B | no disponible en la informacion | General | Apache-2.0 | Hugging Face |
| Otros especialistas de dominio de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa soportada por los datos disponibles es frente al modelo base SmolLM3-3B, sobre el que el autor reporta la mejora de +0,6858 de F1 medio en su examen de dominio. No se dispone de datos comparativos con otros especialistas de aviacion.

## Limitaciones y advertencias

- El autor declara explicitamente que es un modelo de demostracion pequeno, que puede ser fluido e incorrecto ("can be fluent and wrong"). Existe riesgo relevante de alucinacion en un dominio tecnico con implicaciones de seguridad.
- No es instruccion de vuelo ni sustituye a un instructor certificado. Tampoco sustituye juicio profesional habilitado, normativa vigente ni procedimientos de sitio.
- La licencia Apache-2.0 permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de atencion de atribucion y avisos de licencia. No se indican restricciones adicionales en la informacion disponible.
- Idiomas: solo ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera deficiente.
- La unica metrica reportada (+0,6858 de F1 medio) procede de ejercicios plantillados en distribucion sobre un examen propio del autor, por lo que no garantiza generalizacion a consultas reales ni fuera de dominio.
- No se detalla la longitud de contexto maxima efectiva ni las politicas de seguridad del modelo.
- El repositorio procede de un autor individual (Dr. Brent Allen Jensen, investigador independiente) con un numero bajo de descargas (399) y 0 likes en la fecha consultada, lo que implica menor escrutinio externo y menor soporte comunitario.
- La model card incluye llamadas a donaciones y enlaces a una tienda con productos de pago; no afecta a la licencia, pero conviene separar la parte tecnica del material promocional.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-pilot-training
- Ollama (demo gratuita): https://ollama.com/ambitionmagician/drbrentallenjensen-pilot-training
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Tienda del autor: https://drbrentallenjensen.gumroad.com
