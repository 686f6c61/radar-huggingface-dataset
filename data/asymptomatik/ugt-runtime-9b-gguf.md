# ASymptOmatik/ugt-runtime-9B-GGUF

## Resumen

ugt-runtime-9B-GGUF es un ajuste fino del modelo Qwen3.5-9B de Qwen, desarrollado por ASymptOmatik y publicado en formato GGUF. Su proposito es especifico: traducir texto de videojuegos Unity en tiempo real dentro de la herramienta UnityGameTranslator (UGT), un mod de codigo abierto que traduce juegos mientras se juegan usando IA local. No es un asistente general: el modelo ha sido entrenado exclusivamente con las instrucciones exactas que UGT envia para traducir una linea de texto de juego.

El modelo se distribuye cuantizado en Q8_0 (un unico archivo GGUF) y cuenta con 8.953.803.264 parametros segun los metadatos del Hub. Su relevancia radica en que resuelve un problema muy concreto de la traduccion automatica de videojuegos: preservar los marcadores especiales del texto (colores, saltos de linea, valores insertados por el juego) que, si se pierden, invalidan la traduccion. Segun las mediciones del autor, acierta 399 de 400 lineas no vistas a la primera, frente a 385 del modelo base.

La ficha se basa unicamente en la informacion disponible en el Hub y la model card; muchos datos tecnicos (contexto, arquitectura detallada, benchmarks generales) no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-9B; arquitectura del ajuste no detallada) |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: `ugt-runtime-9B-Q8_0.gguf`) |
| Idiomas soportados | No disponibles en metadatos; el entrenamiento mezcla muchos idiomas sin favorecer ningun par |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B. La model card no detalla la arquitectura interna del ajuste ni el numero de tokens de entrenamiento. Se indica que el entrenamiento se realizo sobre las instrucciones exactas que el mod UGT envia para traducir una linea de texto de juego, lo que explica su comportamiento especializado.

Los datos de entrenamiento son exclusivamente texto inventado: no se uso texto de ningun juego ni traducciones hechas por usuarios. Los ejemplos mezclan muchos idiomas, de modo que no se favorece ningun par de idiomas concreto. El ajuste fino y la cuantizacion se realizaron en una unica RTX 4090 con Llemurazol, una aplicacion del propio autor para gestionar, cuantizar y ajustar modelos locales. Una caracteristica destacable es que el modelo responde directamente y nunca razona primero, independientemente de lo que pida la aplicacion: no fue entrenado para ello.

## Capacidades

- Traduccion de texto de videojuegos Unity en tiempo real, disenada para el flujo de instrucciones del mod UGT.
- Preservacion de marcadores del texto de juego: colores, saltos de linea y valores insertados por el juego.
- Respuesta directa sin razonamiento previo (no genera etiquetas think ni cadenas de pensamiento).
- Entrenamiento multilingue equilibrado (muchos pares de idiomas sin sesgo hacia ninguno).
- Compatible con endpoints de generacion de texto (tag `endpoints_compatible`) y con aplicaciones GGUF (LM Studio, llama.cpp, Ollama mediante la version especifica).
- No esta disenado para chat general, generacion de codigo ni otras tareas de asistente: la propia model card recomienda usar el modelo base para esos usos.

## Casos de uso

- Traduccion de juegos Unity mientras se juegan: el modelo recibe cada linea de texto que muestra el juego y devuelve la traduccion en el momento, con los marcadores intactos, gracias a su ajuste especifico sobre las instrucciones de UGT.
- Integracion en el mod UGT para jugadores en local: al ejecutarse en el propio ordenador del usuario con llama.cpp u Ollama, permite traducir juegos sin depender de servicios en la nube ni de conexion a internet.
- Traduccion previa de juegos con UGT Manager (Smart): el modelo puede usarse como traductor en el flujo que localiza el texto en los archivos del juego y lo traduce antes de jugar.
- Preservacion de formato en cadenas de interfaz: textos con codigos de color, saltos de linea y variables dinamicas (nombres de personajes, cifras) se traducen sin romper la plantilla, algo critico en menus y dialogos de Unity.
- Evaluacion de calidad de traduccion en pipelines de localizacion: al mantenerse fiel a las instrucciones de traduccion linea a linea, sirve como componente para prototipar flujos de localizacion automatizada de juegos indie.
- Uso como referencia para desarrolladores de herramientas de localizacion: el modelo y su conjunto de pruebas (400 lineas no vistas) documentan un metodo reproducible para medir la preservacion de marcadores frente al modelo base.

## Benchmarks y rendimiento

La model card publica una prueba propia de preservacion de marcadores con 400 lineas que los modelos no habian visto, con razonamiento desactivado y medida con Ollama:

| Modelo | Correctas a la primera | Correctas tras reintento | Sin traducir |
|---|---|---|---|
| ugt-runtime:9b | 399 | 0 | 1 |
| qwen3.5:9b | 385 | 13 | 2 |
| ugt-runtime:27b | 396 | 3 | 1 |
| qwen3.8:27b | 385 | 14 | 1 |

El autor advierte que esta prueba solo comprueba los marcadores y que no se ha demostrado que las traducciones en si sean mejores que las de los modelos base. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8,95 mil millones de parametros en Q8_0, el archivo pesa aproximadamente 9,5 GB (tamano del repo), por lo que se necesita algo mas de esa cifra de memoria.
- GPU recomendadas: no especificadas; el autor realizo el ajuste y la cuantizacion en una RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 12 GB o mas de VRAM para Q8_0; no hay datos oficiales confirmados.
- Opciones de despliegue: LM Studio, Bionic, llama.cpp y otras aplicaciones GGUF con servidor local; Ollama mediante `ollama pull ASymptOmatik/ugt-runtime:9b`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la prueba de marcadores (400 lineas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ugt-runtime-9B-GGUF | 8,95 B | No disponible | 399/400 a la primera | Apache 2.0 | GGUF en Hugging Face; Ollama |
| Qwen3.5-9B (base) | 9 B (aprox.) | No disponible | 385/400 a la primera, 13 tras reintento | Apache 2.0 | Hugging Face |
| ugt-runtime-27B | No disponible | No disponible | 396/400 a la primera, 3 tras reintento | Apache 2.0 | Hugging Face (familia ugt-runtime) |
| Qwen3.8-27B | 27 B (aprox.) | No disponible | 385/400 a la primera, 14 tras reintento | Apache 2.0 | Hugging Face |

La ventaja del modelo frente al base no esta en la calidad general de traduccion (no demostrada) sino en la tasa de preservacion de marcadores a la primera. La version de 27B obtiene un resultado ligeramente inferior en esa metrica (396 frente a 399), aunque la comparacion no es directa por el distinto tamano.

## Limitaciones y advertencias

- Modelo especializado: la model card indica explicitamente que fue hecho para UnityGameTranslator y nada mas; para chat, codigo u otros usos debe emplearse el modelo base.
- No razona antes de responder: no fue entrenado para ello y no genera cadenas de pensamiento.
- La prueba publicada solo valida la preservacion de marcadores; no hay evidencia de que la calidad de las traducciones supere a la del modelo base.
- Riesgo de alucinacion en textos fuera del dominio de juego: al haberse entrenado solo con texto inventado de juegos, su comportamiento en otros contextos no esta garantizado.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no listados; el entrenamiento mezcla muchos idiomas sin favorecer ninguno, pero no se documenta la cobertura real por par de idiomas.
- Licencia Apache 2.0, igual que los modelos base; es una version modificada, no un paquete oficial de Qwen.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No hay datos publicados de longitud de contexto, latencia ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/ASymptOmatik/ugt-runtime-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Familia ugt-runtime: https://huggingface.co/models?search=ugt-runtime
- Familia ugt-smart: https://huggingface.co/models?search=ugt-smart
- Familia ugt-smart-split: https://huggingface.co/models?search=ugt-smart-split
- Familia ugt-decision: https://huggingface.co/models?search=ugt-decision
- Web de UnityGameTranslator: https://unitygametranslator.asymptomatikgames.com
- UGT Manager (GitHub): https://github.com/djethino/UnityGameTranslator-Manager
- UGT Mod (GitHub): https://github.com/djethino/UnityGameTranslator
- Llemurazol: https://asymptomatik.com/llemurazol
- Modelos Qwen: https://huggingface.co/Qwen
