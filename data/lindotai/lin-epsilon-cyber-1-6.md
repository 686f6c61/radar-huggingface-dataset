# LindotAI/Lin-Epsilon-Cyber-1.6

## Resumen

Lin Epsilon Cyber 1.6 es un modelo de lenguaje de 0,5 mil millones de parámetros desarrollado por LindotAI, especializado en análisis estático de binarios Linux x86-64 compilados con rustc. Deriva de Qwen2.5-Coder-0.5B-Instruct mediante un ajuste fino encadenado a través del modelo intermedio Lin-1.1 Epsilon, y resuelve dos tareas concretas: descompilar el ensamblador de un binario Rust sin símbolos de vuelta a código fuente Rust compilable, y describir el comportamiento de funciones individuales con etiquetas de comportamiento (E/S de ficheros, red, ejecución de procesos, criptografía, FFI inseguro, etc.).

La relevancia del modelo está en su relación tamaño/especialización: con menos de 500 millones de parámetros y un repositorio de 1 GB, es ejecutable en CPU de portátil, algo poco habitual en tareas de ingeniería inversa. La versión 1.6 mejora a la 1.5 en los niveles Mid y Hard de descompilación, recupera más firmas de funciones en crates reales y clasifica con mayor precisión el comportamiento relevante para seguridad.

El modelo se distribuye bajo licencia Apache 2.0, solo soporta inglés y está pensado exclusivamente para análisis estático de binarios sobre los que el usuario tenga autorización. Su arquitectura es la de Qwen2 (transformer decoder-only) heredada del modelo base, con un contexto que el autor recomienda limitar a unas 12 000 tokens de ensamblador por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el autor recomienda mantener cada peticion por debajo de ~12k tokens de ensamblador |
| Tipos de cuantizacion | No disponible (el autor menciona un despliegue propio en 8 bits para la evaluacion de Mid, sin detallar el esquema) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Qwen2 con 494 millones de parámetros, obtenido por ajuste fino supervisado de Qwen2.5-Coder-0.5B-Instruct a través de una cadena que pasa por Lin-1.1 Epsilon, el modelo general de Rust de LindotAI. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card solo indica que las tareas y crates de los benchmarks no se usaron para entrenamiento, aunque una auditoría posterior detectó casi-duplicados de algunas tareas (mismo programa con identificadores renombrados) en los datos de entrenamiento.

El entrenamiento está orientado a dos formatos de prompt muy específicos: descompilación de un crate completo a partir de su desensamblado Intel (`objdump -d -M intel --no-show-raw-insn`), y descripción de una función individual con etiquetas de comportamiento de un conjunto cerrado (file_io, dir_walk, process_exec, network, crypto, encoding, compression, env_args, threads_sync, time, parsing, unsafe_ffi, pure computation). El modelo espera nombres `sub_<addr>` para funciones sin símbolo y conserva los nombres de símbolos libc importados; los literales de cadena y constantes flotantes de `.rodata` se presentan como comentarios. La decodificación recomendada es greedy o con temperatura ≤ 0,2.

## Capacidades

- Descompilación de crates Rust completos: genera un `src/lib.rs` compilable (solo std, sin tests ni `main`) a partir del desensamblado de un binario stripped, exportando `sub_401000` como `pub fn f0` con los tipos inferidos.
- Descripción de comportamiento de funciones: resumen en una o dos frases, etiquetas de comportamiento y código Rust aproximado.
- Etiquetado de seguridad para triaje: detección de E/S de ficheros, recorrido de directorios, ejecución de procesos, red, criptografía y FFI inseguro.
- Recuperación de firmas de funciones (tipos de parámetros y retorno) en crates reales.
- Generación de código Rust idiomático con nombres de variables y funciones auxiliares significativos.
- Comprensión de ensamblador x86-64 en sintaxis Intel para binarios Linux compilados con rustc.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de malware o binarios sospechosos escritos en Rust: el modelo etiqueta funciones con file_io, network, process_exec o crypto, lo que permite priorizar la revisión manual de las funciones con comportamiento sensible sin ejecutar el binario.
- Reconstrucción de código fuente perdido: a partir del desensamblado de un crate stripped, genera un `src/lib.rs` que sirve como punto de partida para recuperar la lógica de una biblioteca de la que solo queda el ejecutable.
- Auditoría de seguridad de dependencias compiladas: dado un binario de producción, el modelo identifica funciones que realizan llamadas de red o FFI inseguro para dirigir la revisión hacia las superficies de ataque relevantes.
- Análisis de firmware o utilidades Linux en entornos con recursos limitados: al caber en CPU de portátil, puede ejecutarse en el propio equipo de análisis o en un portátil de campo sin GPU.
- Documentación de binarios legados: generar descripciones de comportamiento por función para alimentar documentación técnica de software del que no se dispone del código.
- Formación y análisis forense: comparar el Rust generado con el original (recompilando y comparando) como ejercicio de verificación en pipelines de análisis.
- Prefiltrado en pipelines de ingeniería inversa: usar las etiquetas de seguridad como primera pasada automática sobre cientos de funciones, reservando modelos mayores (como Lin-1.1 Locus Cyber Preview 2 o Gemini) para las funciones marcadas como sensibles.

## Benchmarks y rendimiento

Descompilación (porcentaje de tareas que pasan, hasta 2 turnos de reparación con feedback del compilador):

| Modelo | Low | Mid | Hard |
|---|---|---|---|
| Lin Epsilon Cyber 1.6 (0,5B) | 22,5 | 19,4 | 4,7 |
| Lin Epsilon Cyber 1.5 (0,5B) | 23,1 | 17,4 | 3,7 |
| Lin-1.1 Locus Cyber Preview 2 (4B, solo API) | 48,3 | 35,1 | 14,0 |
| Gemini 3.8 Flash (Low) | 54,1 | 27,3 | 12,3 |
| Tencent Hy4-flash (220B) | — | 15,4 | — |
| Qwen3.8-27B | — | 8,1 | — |
| Qwen3-Coder-30B-A3B | — | 5,7 | — |
| Qwen3.5-9B | — | 2,7 | — |
| Lin-1.1 Epsilon (0,5B, modelo general de Rust) | 1,9 | 2,0 | 1,2 |

Crates reales (624 funciones de crates publicados en crates.io, O0/O2/Oz, con y sin símbolos):

| Modelo | chrF | Coincidencia exacta de firma |
|---|---|---|
| Lin Epsilon Cyber 1.6 (0,5B) | 29,0 | 12,0 |
| Lin Epsilon Cyber 1.5 (0,5B) | 27,4 | 9,6 |
| Lin-1.1 Locus Cyber Preview 2 (4B, solo API) | 31,1 | 5,9 |

Descripción de comportamiento (658 funciones):

| Modelo | F1 de etiquetas | F1 de etiquetas de seguridad | Conjunto exacto de etiquetas |
|---|---|---|---|
| Lin Epsilon Cyber 1.6 (0,5B) | 53,7 | 37,2 | 53,5 |
| Lin Epsilon Cyber 1.5 (0,5B) | 50,9 | 31,6 | 55,3 |

Nota del autor: una auditoría posterior detectó casi-duplicados de algunas tareas de benchmark en los datos de entrenamiento. Excluyéndolos, Lin Epsilon Cyber 1.6 obtiene 17,5 en Low y 4,8 en Hard; en Mid, el modelo servido en 8 bits obtiene 11,9 sobre las 256 tareas restantes. Las tablas anteriores usan los conjuntos completos para mantener la comparabilidad con resultados previos.

## Requisitos de hardware

- VRAM estimada: no publicada por el autor; con 494 millones de parámetros, en fp16 ocupa aproximadamente 1 GB de pesos y en cuantizaciones de 4-8 bits alrededor de 0,3-0,5 GB, más el coste del contexto.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente; también funciona en CPU de portátil, que es el escenario que el autor destaca.
- Cabe en GPU consumer: sí, en tarjetas de gama baja y en iGPU con memoria compartida suficiente.
- Opciones de despliegue: transformers (el quick start de la model card usa `AutoModelForCausalLM` con `torch_dtype="auto"` y `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF, aunque el autor no los menciona.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda decodificación greedy o temperatura ≤ 0,2 y limita cada petición a unos 12k tokens de ensamblador, dividiendo crates grandes por módulos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Descompilacion (Mid) | Firma exacta (crates reales) | F1 seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Lin Epsilon Cyber 1.6 | 0,5B | ~12k tokens recomendados | 19,4 | 12,0 | 37,2 | Apache 2.0 | Pesos abiertos en HF |
| Lin Epsilon Cyber 1.5 | 0,5B | No disponible | 17,4 | 9,6 | 31,6 | Apache 2.0 | Pesos abiertos en HF |
| Lin-1.1 Locus Cyber Preview 2 | 4B | No disponible | 35,1 | 5,9 | No medido | No disponible | Solo API |
| Gemini 3.8 Flash | No disponible | No disponible | 27,3 | No medido | No medido | Propietaria | API |

## Limitaciones y advertencias

- Solo análisis estático: el modelo está pensado para leer binarios sobre los que el usuario tiene autorización; no debe ejecutarse software desconocido para obtener entradas.
- Ámbito restringido a rustc sobre Linux x86-64: otros compiladores, lenguajes y arquitecturas quedan fuera de alcance.
- Con 0,5B de parámetros comete errores; el autor recomienda tratar la salida como punto de partida y verificarla, por ejemplo recompilando y comparando el resultado.
- Contaminación de benchmarks detectada: la auditoría interna encontró casi-duplicados de tareas de evaluación en el entrenamiento; las cifras corregidas son notablemente inferiores (17,5 en Low, 4,8 en Hard, 11,9 en Mid para el modelo en 8 bits).
- Solo inglés: no hay soporte documentado de castellano ni de otros idiomas.
- Contexto práctico limitado a ~12k tokens de ensamblador por petición; los crates grandes deben dividirse por módulos.
- Riesgo de alucinación de firmas y tipos: la coincidencia exacta de firmas en crates reales es del 12,0 %, por lo que muchas firmas generadas serán incorrectas.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni condiciones adicionales del autor.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera del dominio de binarios Rust.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LindotAI/Lin-Epsilon-Cyber-1.6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Modelo intermedio de la cadena de ajuste fino: https://huggingface.co/LindotAI/Lin-1.1-Epsilon
- Imagen de benchmarks referenciada en la model card: Lin-Epsilon-Cyber-1.6-benchmarks.png (en el repositorio del modelo)
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
