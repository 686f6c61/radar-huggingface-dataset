# johnymontana/agent-memory-text2cypher-q4f16_1-MLC

## Resumen

agent-memory-text2cypher es un ajuste fino de Qwen2.5-Coder-0.5B-Instruct (494M parámetros) que traduce peticiones en inglés a una única sentencia Cypher para Relate, una base de datos de grafos embebida. Lo desarrolla johnymontana como prueba de concepto y lo distribuye ya convertido a 4 bits (q4f16_1) para el runtime MLC-LLM y WebLLM, de modo que se ejecuta en el navegador sobre WebGPU. El repositorio pesa unos 0,3 GB y no contiene pesos en precisión completa.

El modelo no es un text2cypher general: conoce un único grafo, el del ejemplo agent-memory de relate-examples (sesiones, mensajes, entidades y memorias que se sustituyen unas a otras). Su salida es una sentencia Cypher de lectura o escritura, o bien una negativa explícita del tipo UNSUPPORTED write, UNSUPPORTED protected o UNSUPPORTED out_of_scope. El prompt es rígido: un mensaje de sistema fijo y un mensaje de usuario compuesto por la tarjeta del almacén, una línea en blanco y la petición.

Su relevancia es acotada pero clara: demuestra que un modelo de 0,5B cuantizado a 4 bits puede ejecutar una tarea estructurada de generación de consultas dentro del navegador, sin servidor. El autor advierte que falla aproximadamente una de cada cinco veces y que una respuesta errónea suele ser una sentencia Cypher válida, por lo que exige validación y confirmación humana antes de aplicar escrituras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-0.5B-Instruct); pesos convertidos para MLC-LLM |
| Parametros totales | 494M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (override de context_window_size en WebLLM) |
| Tipos de cuantizacion | q4f16_1 (4 bits, grupo 1, activaciones fp16); no hay pesos en precisión completa en el repo |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | MLC-LLM (artefactos compilados para WebGPU; requiere WebGPU con shaders de 16 bits) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 494M parámetros, y se ajusta mediante fine-tuning supervisado sobre pares de petición y sentencia Cypher. El autor no detalla el volumen ni la composición exacta del dataset de entrenamiento, pero sí indica que las peticiones de evaluación se redactaron con otro modelo distinto del usado para generar las de entrenamiento, y que el conjunto de test son las tres conversaciones de la demo, nunca vistas durante el entrenamiento.

La innovación técnica no está en la arquitectura, sino en el pipeline de despliegue: los pesos se convierten a formato MLC en 4 bits y se ejecutan con WebLLM 0.2.89 sobre WebGPU, reutilizando la librería WebGPU del modelo base (el fine-tuning solo cambia los pesos). El prompt de entrenamiento es único y cerrado: mensaje de sistema fijo más tarjeta del grafo y petición en el mensaje de usuario. En modos que permiten cambios, la tarjeta lista las memorias actuales como `id [slot] (kind) gist` y los parámetros disponibles (`$session`, `$message`, `$memory`); el vector de cada memoria lo aporta la aplicación, nunca el modelo.

## Capacidades

- Generación de una única sentencia Cypher de lectura a partir de una petición en inglés y la tarjeta del grafo.
- Generación de escrituras acotadas: almacenar una nota, almacenar o corregir una memoria tipada, editar o enlazar una entidad y borrar, según el modo de la tarjeta (`read`, `read-write`, `read-write-delete`).
- Emisión de negativas estructuradas: `UNSUPPORTED write`, `UNSUPPORTED protected` y `UNSUPPORTED out_of_scope` cuando la petición excede el modo o el alcance.
- Comprensión del esquema declarado en la tarjeta (entidades, sesiones, slots y memorias vigentes) para restringir los nombres usados en la consulta.
- Ejecución local en navegador sobre WebGPU, sin backend ni API remota.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés; no se documenta soporte de otros idiomas.

## Casos de uso

- Consulta de memoria de un agente en el navegador: el modelo convierte preguntas como el valor actual de un slot en una lectura Cypher que la aplicación valida como read-only y ejecuta contra Relate, sin salir del cliente.
- Registro de notas y memorias desde una interfaz conversacional: en modo `read-write`, transforma una frase del usuario en una sentencia de almacenamiento con parámetros `$session`, `$message` y `$memory`, que la aplicación rellena y aplica tras confirmación.
- Corrección de memorias obsoletas: el modelo genera la escritura que sustituye una memoria anterior por una nueva, apoyándose en la lista de memorias vigentes de la tarjeta.
- Edición y enlace de entidades del grafo: peticiones para modificar atributos o crear relaciones entre entidades se traducen a Cypher dentro del alcance declarado.
- Borrado controlado en modo `read-write-delete`: la sentencia de borrado se prueba primero sobre una copia de trabajo y solo se aplica cuando el usuario confirma.
- Demo educativa de text2cypher en el edge: sirve para mostrar en un taller o artículo cómo un modelo de 0,5B cuantizado puede generar consultas estructuradas íntegramente en el navegador con WebLLM.
- Filtro de seguridad previo a la ejecución: el uso de negativas tipadas permite descartar peticiones fuera de alcance antes de tocar la base de datos, integrado en la capa de validación de la aplicación.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre esta build de 4 bits en Chrome con `temperature: 0`. Una lectura se considera correcta si devuelve las mismas filas que la sentencia de referencia; una escritura, si deja el almacén como la referencia, sin comparar el texto libre; una negativa, si es la que correspondía.

| Conjunto | Peticiones | Correctas |
|---|---|---|
| Test: tres conversaciones de la demo, nunca entrenadas, redactadas por otro modelo | 93 | 77 (82,8%) |
| Conversaciones reservadas: tres sintéticas nunca entrenadas, con la redacción de entrenamiento | 1.204 | 940 (78,1%) |

Desglose por tipo en las conversaciones reservadas:

| Tipo | Peticiones | Correctas |
|---|---|---|
| Lecturas | 663 | 600 (90,5%) |
| Escrituras | 430 | 235 (54,7%) |
| Negativas | 111 | 105 (94,6%) |

Advertencias del propio autor sobre estas cifras: el 82,8% del test es el mejor de tres entrenamientos (66, 72 y 77 de 93 sobre variantes de los mismos datos) y el modelo se eligió con esas peticiones, por lo que la cifra lo favorece; los tres entrenamientos quedaron igualados en las conversaciones reservadas. Las memorias tipadas son el punto débil: de 310 memorias nuevas y correcciones almacenadas, el 41% es correcto en estructura y solo el 18% lo es en estructura y palabras según un lector automático, sin verificación humana. Las preguntas de una forma no vista durante el entrenamiento aciertan unas 4 de cada 10 (80 de 207, medido con pesos de 4 bits simulados en la máquina de entrenamiento, no en Chrome). Sin fine-tuning, el modelo base con las reglas y quince ejemplos en el prompt solo acertó 5 de las 93 peticiones del test.

## Requisitos de hardware

- VRAM estimada: unos 290 MB de pesos en q4f16_1, más overhead de contexto y runtime; el consumo real depende del navegador y del backend WebGPU.
- Requiere WebGPU con soporte de shaders de 16 bits (`shader-f16`); medido en Chrome con WebLLM 0.2.89.
- No necesita GPU de datacenter: está pensado para ejecutarse en el cliente, en GPU integradas o discretas de portátiles y equipos de escritorio compatibles con WebGPU.
- Despliegue: WebLLM con `CreateMLCEngine` y una `appConfig` que apunte al repositorio; la librería WebGPU se toma del modelo base (Qwen2-0.5B-Instruct-q4f16_1_cs1k-webgpu.wasm). No se documenta despliegue con vLLM, TGI, llama.cpp ni Ollama, ya que el repo solo contiene artefactos MLC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent-memory-text2cypher-q4f16_1-MLC | 494M | 4096 | Text2Cypher para un grafo concreto, en navegador | apache-2.0 | Hugging Face (MLC/WebLLM) |
| Qwen2.5-Coder-0.5B-Instruct (base) | 494M | 32768 (modelo original) | Generación de código general | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32768 (modelo original) | Generación de código general | apache-2.0 | Hugging Face |

La comparación con alternativas especializadas en text2cypher no está disponible en la información proporcionada. Frente a su modelo base, la diferencia medible es que sin fine-tuning el base solo resolvió 5 de 93 peticiones del test con reglas y ejemplos en el prompt, mientras que el ajustado alcanzó 77 de 93.

## Limitaciones y advertencias

- Tasa de error aproximada de una de cada cinco peticiones, y la respuesta errónea suele ser una sentencia Cypher válida: nunca debe ejecutarse sin comprobación.
- Solo conoce el grafo del ejemplo agent-memory; no es un text2cypher general y fallará fuera de ese esquema.
- Funciona únicamente con la forma de prompt de entrenamiento (mensaje de sistema fijo más tarjeta y petición); otra forma degrada el resultado.
- Las escrituras son el punto débil: 54,7% de acierto en las conversaciones reservadas, con solo un 18% de memorias tipadas correctas en estructura y palabras.
- Las preguntas con una forma no vista durante el entrenamiento aciertan alrededor de 4 de cada 10.
- Idioma limitado al inglés; no se documenta comportamiento en castellano ni en otros idiomas.
- El autor recomienda validar las lecturas como read-only y con nombres declarados, y probar las escrituras en una copia de trabajo con confirmación humana antes de aplicarlas.
- La licencia apache-2.0 permite uso comercial, pero el alcance real del modelo (un esquema concreto y una demo) limita su utilidad en producción.
- Requiere WebGPU con shaders de 16 bits; no hay ruta de despliegue documentada fuera de WebLLM/MLC.
- No se documentan sesgos específicos más allá de los heredados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnymontana/agent-memory-text2cypher-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Relate (base de datos de grafos embebida): https://relatedb.ai
- Ejemplo agent-memory en relate-examples: https://johnymontana.github.io/relate-examples/03-wasm-agent-memory/
- Repositorio MLC-LLM: https://github.com/mlc-ai/mlc-llm
- Repositorio WebLLM: https://github.com/mlc-ai/web-llm
- Librería WebGPU del modelo base (wasm): https://raw.githubusercontent.com/mlc-ai/binary-mlc-llm-libs/5b7251f3bdce957be2a7bf73a6f6c560d9874df4/web-llm-models/v0_2_87/base/Qwen2-0.5B-Instruct-q4f16_1_cs1k-webgpu.wasm
