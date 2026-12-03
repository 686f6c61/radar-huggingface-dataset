# kingman7785/intelliscribe-proofreader-fast-q4

## Resumen

intelliscribe-proofreader-fast-q4 es un modelo de corrección de texto en inglés obtenido mediante un ajuste fino con LoRA sobre HuggingFaceTB/SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros desarrollado originalmente por Hugging Face. El modelo resultante se ha exportado a ONNX cuantizado a 4 bits para ejecutarse localmente en el navegador a través de la librería transformers.js, con soporte de WebGPU y WebAssembly. Su propósito es devolver una copia corregida del texto recibido, modificando únicamente los errores reales.

El modelo está diseñado para integrarse en la aplicación IntelliScribe como corrector ortográfico y gramatical de redacciones estudiantiles. La inferencia se realiza íntegramente en el dispositivo del usuario, de modo que el texto revisado no se envía a ningún servidor; solo se descargan los ficheros del modelo. Esta arquitectura de privacidad por diseño es relevante para entornos educativos con requisitos de protección de datos.

Con un tamaño de repositorio de 0,3 GB y un único fichero ONNX de 280,7 MB, el modelo prioriza la ligereza y la latencia baja sobre la cobertura lingüística amplia. Está entrenado exclusivamente en inglés y su dataset de entrenamiento se generó con modelos docentes de IA, sin redacciones reales de estudiantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX 4 bits (MatMulNBits asimétrico, bloque 32; tabla de embeddings en int8) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q4.onnx`, 280,7 MB) |
| Libreria de inferencia | transformers.js (`@huggingface/transformers`) |
| Backends | WebGPU y WebAssembly (CPU) |
| Tamano del repositorio | 0,3 GB |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros, y se ajusta con LoRA para la tarea de corrección de texto. El resultado se exporta a ONNX con cuantización de 4 bits: las matrices de multiplicación usan MatMulNBits asimétrico con bloque de 32, y la tabla de embeddings de palabras se almacena en int8. La plantilla de chat reside en `tokenizer_config.json`.

Los datos de entrenamiento consisten en párrafos con estilo estudiantil generados por modelos docentes de IA (Gemma 4 E4B y Qwen/Qwen2.5-14B-Instruct, ambos Apache-2.0), con errores plantados y correcciones conocidas. Aproximadamente el 35 % de los párrafos están ya correctos, para que el modelo aprenda a no modificar texto bien escrito. No se utilizaron redacciones reales de estudiantes. La decodificación en la aplicación es greedy (`do_sample: false`), y las sugerencias pasan por filtros de seguridad propios de la app que descartan reescrituras excesivas; además, un corrector basado en reglas tiene prioridad en caso de solapamiento.

## Capacidades

- Corrección de ortografía y gramática en inglés: devuelve una copia corregida del texto, modificando solo los errores reales.
- Preservación de texto correcto: entrenado con un 35 % de párrafos sin errores para evitar reescrituras innecesarias.
- Generación de texto conversacional: hereda la capacidad de chat del modelo base SmolLM2-360M-Instruct.
- Ejecución local en navegador: inferencia en el dispositivo mediante WebGPU o WebAssembly, sin envío de datos a servidores.
- Procesamiento de una frase o párrafo por petición, con instrucción de corrección fija como mensaje de sistema.
- Capacidades multilingües: solo inglés.
- Soporte de tool calling: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Corrección de redacciones en aplicaciones educativas: el modelo devuelve el texto corregido de una frase o párrafo, integrándose en la app IntelliScribe con filtros de seguridad que descartan reescrituras excesivas y con un corrector basado en reglas que tiene prioridad.
- Corrector integrado en el navegador con privacidad por diseño: al ejecutarse con transformers.js sobre WebGPU o WebAssembly, el texto del estudiante permanece en el dispositivo y solo se descargan los ficheros del modelo (280,7 MB), lo que encaja en entornos con requisitos de protección de datos.
- Asistencia a la escritura en tiempo real: el tamaño reducido (360 M de parámetros, cuantización de 4 bits) permite latencias bajas en hardware de consumo, adecuado para sugerencias mientras se escribe.
- Revisión por lotes de párrafos en pipelines locales: puede procesar párrafos de forma secuencial en un servicio local sin GPU dedicada, usando el backend WebAssembly sobre CPU.
- Filtro previo en herramientas de evaluación de textos: combinado con un corrector basado en reglas, sirve como capa de detección de errores antes de un revisor humano.
- Prototipado de funciones de corrección en aplicaciones web: al distribuirse como ONNX y con licencia Apache-2.0, se puede integrar en demos y productos derivados manteniendo los créditos del autor.

## Benchmarks y rendimiento

Resultados medidos por el autor en los conjuntos de prueba propios de IntelliScribe (ejecución `gen-smol360-v2-q4`, con el corrector basado en reglas delante del modelo):

| Metrica | Resultado |
|---|---|
| Errores plantados detectados | 79,6 % de 553 errores en 4 conjuntos ciegos de párrafos |
| Frases correctas modificadas | 3 de 80 en fresh-errors-test |

El autor indica que estos datos proceden de sus propios conjuntos de prueba y no constituyen una comparación con otros productos. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ONNX de 4 bits ocupa 280,7 MB; la huella en memoria es del orden de cientos de MB, apta para GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte de WebGPU en el navegador; en servidor, GPUs de gama baja o medias son suficientes dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, por su tamaño reducido (360 M de parámetros en 4 bits).
- Opciones de despliegue: transformers.js con WebGPU o WebAssembly en el navegador; el formato ONNX también permite otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles de forma numérica; el diseño apunta a latencias bajas por el tamaño y la cuantización, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| intelliscribe-proofreader-fast-q4 | 360 M (base) | no disponible | inglés | Apache-2.0 | ONNX 4 bits |
| HuggingFaceTB/SmolLM2-360M-Instruct (base) | 360 M | no disponible | multilingüe (según modelo base) | Apache-2.0 | safetensors y otros |
| Modelos de corrección gramatical dedicados de mayor tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas.
- Entrenado con texto generado por IA, no con redacciones reales de estudiantes, lo que puede limitar la cobertura de errores típicos de escritores humanos.
- Riesgo de alucinación y de reescrituras excesivas: la app mitiga este riesgo con filtros de seguridad que descartan respuestas que cambian demasiado el texto, y con un corrector basado en reglas que tiene prioridad.
- Los resultados publicados (79,6 % de errores detectados) proceden de conjuntos de prueba propios del autor y no de benchmarks independientes.
- Longitud de contexto no documentada; el uso previsto es de una frase o párrafo por petición.
- Licencia Apache-2.0: permite uso comercial, pero exige mantener los créditos del autor al redistribuir el modelo.
- La ejecución en navegador depende de la disponibilidad de WebGPU; el fallback a WebAssembly puede reducir el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingman7785/intelliscribe-proofreader-fast-q4
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Librería transformers.js: https://github.com/huggingface/transformers.js
- Referencia a licencias de datos del entrenamiento: `scripts/gec/DATA-LICENSES.md` en el repositorio de IntelliScribe (no se proporciona URL directa)
