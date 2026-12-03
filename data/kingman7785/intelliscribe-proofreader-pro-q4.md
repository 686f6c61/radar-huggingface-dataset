# kingman7785/intelliscribe-proofreader-pro-q4

## Resumen

intelliscribe-proofreader-pro-q4 es un modelo de corrección de textos en inglés desarrollado por el usuario kingman7785 para la aplicación IntelliScribe. Se trata de un ajuste fino mediante LoRA de Qwen/Qwen2.5-1.5B-Instruct, orientado específicamente a devolver una copia corregida de un texto escolar modificando únicamente los errores reales. El modelo se distribuye como un único archivo ONNX cuantizado a 4 bits (1,2 GB) y está pensado para ejecutarse localmente en el navegador mediante `@huggingface/transformers`, con WebGPU o WebAssembly.

La propuesta de valor es la privacidad: el texto que se revisa no sale del dispositivo del usuario, ya que solo se descargan los archivos del modelo. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct (transformer decoder-only de 1.500 millones de parámetros), sin cambios estructurales; la especialización proviene del ajuste fino y del formato de salida (texto corregido en lugar de explicaciones).

Es relevante ahora porque demuestra un patrón práctico de despliegue de modelos pequeños cuantizados en el navegador para tareas acotadas de procesamiento de lenguaje natural, con un pipeline que combina un corrector basado en reglas y el modelo neuronal para reducir falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), exportado a ONNX |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5, sin confirmar) |
| Tipos de cuantizacion | 4 bits (MatMulNBits asimetrico, bloque 32; tabla de embeddings en int8) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo unico `onnx/model_q4.onnx`, 1224,7 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA para una tarea de corrección gramatical y ortográfica: dada una frase o párrafo, el modelo devuelve el texto corregido en lugar de una explicación. Posteriormente se exportó a ONNX en 4 bits con MatMulNBits asimétrico (bloque de 32) y la tabla de embeddings en int8, lo que reduce el artefacto a 1,2 GB.

Los datos de entrenamiento son párrafos con estilo de estudiante generados por modelos profesor (Gemma 4 E4B y Qwen/Qwen2.5-14B-Instruct, ambos Apache-2.0), sin escritura real de estudiantes. Se plantaron errores con correcciones conocidas y aproximadamente el 35 % de los párrafos estaban ya correctos, para enseñar al modelo a no tocar texto bien escrito. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO. La inferencia en la aplicación se hace con decodificación greedy (`do_sample: false`) y una instrucción fija de corrección como mensaje de sistema.

## Capacidades

- Corrección gramatical, ortográfica y de puntuación en inglés devolviendo el texto corregido.
- Preservación del texto correcto: entrenado con párrafos sin errores para minimizar cambios innecesarios.
- Generación de texto conversacional heredada del modelo base (Qwen2.5-1.5B-Instruct).
- Ejecución local en navegador mediante transformers.js (WebGPU o WebAssembly).
- Procesamiento de una frase o párrafo por petición, con instrucción de sistema fija.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Revisión de redacciones escolares en el navegador: el modelo devuelve una versión corregida de cada párrafo y el texto no abandona el dispositivo, lo que encaja con requisitos de privacidad en entornos educativos.
- Asistente de escritura integrado en aplicaciones web: al ejecutarse con transformers.js y WebGPU, puede incorporarse a un editor sin backend ni coste de inferencia en servidor.
- Corrección previa a la entrega de trabajos académicos: combinado con un corrector basado en reglas que tiene prioridad en solapamientos, reduce falsos positivos en textos de estudiantes.
- Filtrado de errores en pipelines de publicación de contenido generado por usuarios: el modelo señala y corrige fallos reales manteniendo intacto el texto correcto (1 de 80 frases correctas modificadas en su conjunto de prueba).
- Prototipado de correctores especializados: sirve como base para ajustes LoRA adicionales sobre Qwen2.5-1.5B-Instruct en dominios concretos.
- Despliegue en entornos con conectividad limitada o sin GPU dedicada: el formato ONNX de 4 bits permite inferencia en CPU vía WebAssembly.
- Evaluación de técnicas de cuantización en navegador: caso de referencia para medir el equilibrio entre tamaño (1,2 GB) y calidad en tareas de generación.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Errores plantados detectados | 84,6 % (de 553 errores) | 4 conjuntos ciegos de párrafos, con corrector basado en reglas delante |
| Frases correctas modificadas | 1 de 80 | fresh-errors-test |

Los resultados proceden de los conjuntos de prueba propios del autor (`npm run bench:all` en el repositorio IntelliScribe, ejecución `gen-qwen15-v3-q4`) y no constituyen una comparación con otros productos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto ONNX ocupa 1224,7 MB, por lo que la inferencia requiere al menos ese espacio en memoria más overhead del runtime.
- Ejecución en navegador con WebGPU (GPU integrada o dedicada) o WebAssembly en CPU.
- En servidor, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores; también en A100/H100 para despliegues de mayor volumen.
- Despliegue previsto: transformers.js con `@huggingface/transformers`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto ONNX concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| intelliscribe-proofreader-pro-q4 | 1,5 B | no disponible | ONNX 4 bits | Apache-2.0 | Corrección GEC en navegador |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | no disponible | safetensors, GGUF | Apache-2.0 | Instrucción general |
| Modelos GEC dedicados (p. ej. T5-base fine-tuned) | ~0,2 B | no disponible | safetensors, ONNX | variable | Corrección gramatical |

La comparación directa con otros correctores no está disponible en la información proporcionada. El modelo base Qwen2.5-1.5B-Instruct es la referencia natural: misma arquitectura y licencia, pero sin especialización en corrección ni exportación a ONNX de 4 bits para navegador.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado para otros idiomas.
- Entrenado exclusivamente con párrafos generados por IA, no con escritura real de estudiantes, lo que puede introducir un sesgo de estilo y limitar la generalización a errores humanos reales.
- Riesgo de alucinación: puede reescribir en exceso; el autor mitiga esto con filtros de seguridad en la aplicación que descartan respuestas que cambian demasiado texto.
- Los resultados reportados (84,6 % de errores detectados, 1/80 frases correctas modificadas) provienen de conjuntos de prueba propios y no son comparables con benchmarks externos.
- El modelo está diseñado para una instrucción de sistema fija y decodificación greedy; su comportamiento fuera de ese formato no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero exige mantener los créditos del autor y del modelo base al redistribuir.
- Artefacto único ONNX de 1,2 GB: requiere descarga completa en el navegador, lo que puede ser costoso en conexiones lentas.
- No se documentan salvaguardas adicionales frente a contenido dañino más allá de las del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingman7785/intelliscribe-proofreader-pro-q4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio IntelliScribe (referenciado en la model card, ruta no verificada): no disponible como URL directa en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
