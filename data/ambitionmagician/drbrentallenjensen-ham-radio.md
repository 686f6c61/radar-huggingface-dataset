# ambitionmagician/drbrentallenjensen-ham-radio

## Resumen

Ham Radio Specialist es un modelo de generacion de texto especializado en radioaficion, publicado por Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-ham-radio`. Se construye sobre el modelo base HuggingFaceTB/SmolLM3-3B-Base, al que se ha fusionado un adaptador especializado en radioaficion y que se distribuye unicamente como cuantizacion GGUF Q4_K_M de aproximadamente 1,9 GB.

El modelo cubre temas de propagacion ionosferica, diseno de antenas y dipolos, lineas de alimentacion, ROE/SWR, repetidores y practica operativa para radioaficionados con licencia, desde un handy HT hasta HF DX. Su propuesta principal es ejecutarse completamente en local y sin conexion sobre hardware convencional, sin nube ni cuentas, mediante Ollama o cualquier runner compatible con llama.cpp.

Su relevancia actual es acotada: no compite en capacidades generales con modelos frontera, sino que representa un caso de especializacion vertical de un modelo pequeno (3.075.098.624 parametros) con una licencia permisiva (Apache-2.0) y un formato directamente desplegable. El autor reporta una mejora de F1 de 0,2129 a 0,3504 en un examen sintetico sellado de radioaficion, lo que evidencia aprendizaje sobre esa distribucion sintetica, no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de HuggingFaceTB/SmolLM3-3B-Base; detalles arquitectonicos del base no disponibles en la informacion) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (library_name: gguf) |
| Modelo base | HuggingFaceTB/SmolLM3-3B-Base (relacion: quantized) |
| Tamano del repositorio | 1,9 GB |
| Pipeline | text-generation |
| Libreria de inferencia | llama.cpp / Ollama (endpoints_compatible) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base HuggingFaceTB/SmolLM3-3B-Base, de tipo transformer decoder-only con 3.075.098.624 parametros. Sobre ese base se ha fusionado un adaptador especializado en radioaficion (segun la model card, "Ham Radio specialist adapter merged in") y el resultado se ha cuantizado a GGUF Q4_K_M. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

El unico dato cuantitativo de entrenamiento publicado es una evaluacion de "sealed exam receipt": sobre un examen de radioaficion sintetico, sellado y congelado antes del entrenamiento, el F1 medio por conjuntos de tokens (mean token-set F1) pasa de 0,2129 en el base a 0,3504 en el modelo ajustado, con un delta de +0,1374 (el umbral de aceptacion del autor era delta >= +0,05). El propio autor advierte que se trata de preguntas y respuestas sinteticas variadas, no de ejercicios con plantilla, y que el delta prueba aprendizaje sobre esa distribucion sintetica, no maestria en el dominio del mundo real. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles sobre temas de radioaficion: propagacion, antenas y dipolos, lineas de alimentacion, ROE/SWR, repetidores y practica operativa.
- Lectura e interpretacion de pronosticos de propagacion (la model card propone preguntas como por que 40 metros abre de noche y cierra al mediodia).
- Diseno basico de antenas y prediccion cualitativa de su curva de ROE/SWR.
- Planificacion de contactos por repetidor, incluyendo offset y tono de acceso.
- Comparativa de modos digitales y telegraficos (por ejemplo FT8 frente a CW en senales debiles).
- Ejecucion completamente offline sobre hardware convencional, sin nube ni cuentas.
- Compatibilidad con runners de llama.cpp y con endpoints compatibles (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion; la model card unicamente describe respuestas a preguntas.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles en la informacion.

## Casos de uso

- Estudio para el examen de licencia de radioaficion: el modelo responde preguntas tecnicas sobre propagacion, antenas y normativa operativa en ingles, lo que permite usarlo como ayuda de repaso sin conexion; el autor lo presenta explicitamente como "education/study aid only".
- Interpretacion de pronosticos de propagacion: dado un pronostico de banda, el modelo puede explicar que bandas es probable que abran por la noche y por que, util para planificar una sesion de HF DX.
- Diseno preliminar de dipolos: a partir de la frecuencia y la construccion, el modelo estima el comportamiento de la antena y su curva de ROE/SWR, sirviendo de punto de partida antes de validar con herramientas de simulacion.
- Planificacion de contactos por repetidor: obtener offset, tono y consideraciones de cobertura para un repetidor concreto, algo util para operadores noveles con un handy HT.
- Soporte en estaciones de emergencia sin conectividad: al ejecutarse offline con Ollama o llama.cpp y ocupar 1,9 GB, el modelo puede desplegarse en un portatil o mini-PC junto a la estacion de radio para consultas rapidas.
- Comparativa de modos de operacion: consultas sobre ventajas de FT8 frente a CW en condiciones de senal debil, utiles para elegir modo en una expedicion.
- Material didactico para clubes: los modelos de un solo tema y de licencia Apache-2.0 permiten a un club de radioaficionados distribuir la herramienta internamente sin coste de licencia.
- Integracion en asistentes locales: al ser compatible con llama.cpp y exponer el pipeline de text-generation, puede incorporarse en un chat local de documentacion tecnica de la estacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion publicado por el autor es el siguiente:

| Metrica | Base SmolLM3-3B | Ham Radio Specialist | Delta |
|---|---|---|---|
| Mean token-set F1 en examen sintetico sellado de radioaficion | 0,2129 | 0,3504 | +0,1374 |

Advertencias sobre este dato: la evaluacion se realizo sobre preguntas y respuestas sinteticas variadas generadas para el experimento, el examen se sello y congelo antes del entrenamiento y el autor indica explicitamente que el delta prueba aprendizaje sobre esa distribucion sintetica y no maestria real en la materia.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,9 GB de pesos en Q4_K_M, por lo que la inferencia completa cabe en aproximadamente 2 a 2,5 GB de VRAM, mas la memoria del contexto que se configure (la longitud de contexto del modelo no esta disponible en la informacion).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM permite cargar el modelo completo; modelos como RTX 3050 8 GB, RTX 4060 8 GB o RTX 4090 lo ejecutan sobradamente. Para despliegue en servidor, A100, H100 o L40S sirven pero son muy superiores a lo necesario para 3.000 millones de parametros en Q4_K_M.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-ham-radio`), cualquier runner compatible con llama.cpp y endpoints compatibles con la libreria gguf.
- Latencia y throughput estimados: no disponibles en la informacion; al ser un modelo de 3.000 millones de parametros en Q4_K_M, es esperable una inferencia en tiempo real en GPU consumer, pero no hay cifras publicadas.
- Almacenamiento: el repositorio ocupa 1,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Ham Radio Specialist (este modelo) | 3.075.098.624 | no disponible | GGUF Q4_K_M | Apache-2.0 | Especialista en radioaficion, en ingles |
| HuggingFaceTB/SmolLM3-3B-Base | 3B (modelo base) | no disponible | pesos originales | Apache-2.0 | Modelo base generalista en ingles |
| Otros especialistas GGUF del mismo autor | no disponible | no disponible | GGUF | Apache-2.0 | Un tema por modelo ("one topic per model") |

La comparativa mas directa es contra su propio modelo base, SmolLM3-3B-Base: el especialista mejora el F1 en el examen sintetico de radioaficion (+0,1374) a costa de reducir el ambito tematico y de fijar una unica cuantizacion Q4_K_M. Frente a modelos generalistas de 3B en formato GGUF (por ejemplo, cuantizaciones de Llama 3.2 3B), no hay datos comparativos publicados en la informacion disponible; esos modelos tendrian una cobertura general mayor, pero no estan ajustados especificamente en radioaficion. No se han encontrado otros modelos especializados en radioaficion para comparar con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como modelo ajustado sobre datos sinteticos en ingles, puede reflejar sesgos de esa distribucion.
- Riesgo de alucinacion: el autor advierte explicitamente que el modelo "puede ser fluido y equivocado" ("It can be fluent and wrong") y recomienda verificar cualquier dato critico contra fuentes primarias. Los valores de SWR, offset y tono de repetidor deben contrastarse antes de usarse en la estacion real.
- Ambito educativo: el autor lo califica como "Education/study aid only"; no es una herramienta de diseno de ingenieria ni un sustituto de simuladores validados.
- Seguridad operativa y legal: la model card exige transmitir solo dentro de los privilegios de la licencia y la normativa local, y seguir practicas de seguridad de RF y de antenas.
- Idioma: solo ingles segun los metadatos; no hay soporte documentado para castellano.
- Longitud de contexto: no disponible en la informacion, por lo que no se puede garantizar el manejo de conversaciones muy largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; el propio autor no impone restricciones adicionales, aunque solicita donaciones voluntarias en la model card. Verificar los textos de licencia de Apache-2.0 en la distribucion.
- Validacion: la unica metrica publicada es sobre un examen sintetico generado por el autor y sellado por el mismo; no hay evaluacion independiente.
- Capacidades avanzadas: no hay evidencia publicada de tool calling, razonamiento multi-paso ni agentes; no asumir que funcionan.
- Distribucion: el modelo es de un particular ("independent researcher"), sin soporte empresarial; una descarga de 201 y 0 likes indica una adopcion muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ham-radio
- Pagina de Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ham-radio
- Kits de pago del autor: https://drbrentallenjensen.gumroad.com
