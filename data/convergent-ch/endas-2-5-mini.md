# Convergent-ch/Endas-2.5-Mini

## Resumen

Endas 2.5 Mini es el componente divisor de entrada de "Army of Models", una arquitectura multiagente desarrollada por Convergent, un laboratorio independiente con sede en Suiza. El sistema reparte una petición del usuario en tareas especializadas (aritmética, problemas de palabras, código o texto) y las enruta a modelos pequeños especializados que trabajan en equipo; este repositorio contiene únicamente el divisor, un ajuste fino de Quasar 3.2 Max 800M, junto con el script `endas.py` que orquesta todo el conjunto.

El modelo divisor tiene 805,4 millones de parámetros, una ventana de contexto no especificada en la documentación, y se distribuye en formatos safetensors y GGUF bajo licencia Apache 2.0. Su función es concreta: leer la petición y emitir un plan de una tarea por línea con prefijos `CALC:`, `SOLVE:`, `CODE:` o `TEXT:`, que después ejecutan un modelo matemático de 8,1 M con calculadora de fracciones exactas, un modelo programador de 2B y un escritor de respuestas de 246 M.

El conjunto completo concentra unos 3,06 B de parámetros contando cada modelo una sola vez. Es relevante porque demuestra un patrón alternativo al escalado monolítico: en lugar de aumentar parámetros, descomponer la tarea y aplicar verificación externa (calculadora, ejecución de Python, ejecución de tests). En las pruebas publicadas obtiene 96/100 en aritmética frente a 53/100 del modelo 2B en solitario, y 66/100 en HumanEval frente a 64/100.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia Quasar), fine-tune LoRA fusionado del divisor de entrada |
| Parámetros totales | 805.400.064 (805,4 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (disponible en el repositorio); no se detallan niveles concretos |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El divisor es un fine-tune de Quasar 3.2 Max 800M mediante LoRA de rango 64 aplicado a todas las proyecciones de atención y MLP. El entrenamiento duró 2 épocas y los adaptadores se fusionaron en pesos completos en bf16. Los datos de entrenamiento son 10 337 planes, equivalentes a 1,6 millones de tokens, extraídos de GSM8K y MetaMathQA (problemas de palabras), MBPP y self-oss-instruct (peticiones de código), SmolTalk (peticiones cotidianas y de conocimiento), preguntas aritméticas generadas con múltiples formulaciones, y peticiones mixtas y preguntas sobre Endas.

La innovación del sistema no está en el divisor aislado, sino en el protocolo que impone. El divisor emite un plan con una tarea por línea y prefijo; el componente matemático (`CALC:`) calcula operaciones simples y una calculadora de fracciones exactas verifica cada resultado, sustituyéndolo si el modelo falla. El programador (`SOLVE:` y `CODE:`) resuelve problemas de palabras tanto en lenguaje natural como en Python y ejecuta este último en un subproceso aislado con `python -I -S`, límite de 10 segundos, importaciones restringidas a módulos matemáticos y bloqueo de acceso a ficheros, procesos y red. Si el resultado lingüístico y el programático no coinciden, el programador razona en modo de etiquetas think. En la ruta de código, un ejecutor de tests valida los ejemplos de la petición y concede una ronda de corrección al programador. Finalmente, el escritor redacta la respuesta y se reinsertan los números calculados que haya omitido, de modo que el código y los resultados nunca los reescribe un modelo.

## Capacidades

- Generación de texto en inglés con soporte conversacional.
- Planificación y descomposición de peticiones en tareas etiquetadas (`CALC`, `SOLVE`, `CODE`, `TEXT`).
- Enrutado de tareas a modelos especializados y componente de orquestación multiagente.
- Aritmética exacta delegada, verificada por calculadora de fracciones.
- Resolución de problemas matemáticos de palabras mediante doble vía (texto y programa ejecutable).
- Generación de código validada con ejecución de tests y una ronda de corrección.
- Modo de razonamiento con etiquetas think en el componente programador.
- Soporte de ejecución con llama.cpp, Ollama y text-generation-inference (endpoints compatibles).
- Aviso: el repositorio contiene solo el divisor; las capacidades finales dependen de los otros tres modelos del equipo y del script `endas.py`.

## Casos de uso

- Asistentes de cálculo verificable: el divisor detecta la expresión aritmética, la delega al modelo matemático y la calculadora confirma cada operación, evitando los errores típicos de un modelo pequeño en productos grandes y porcentajes.
- Enseñanza de matemáticas de primaria y secundaria: los problemas de palabras se resuelven por doble vía (texto y Python) y la respuesta final añade la explicación en lenguaje natural del escritor.
- Generación de utilidades de código pequeñas: peticiones como validación de palíndromos o transformaciones de cadenas se generan y se comprueban contra los ejemplos dados antes de devolverse.
- Local-first en hardware modesto: el sistema completo arranca con Ollama sobre una sola RTX 3060 Ti, lo que permite desplegar asistencia con ejecución de código en máquinas de sobremesa.
- Prototipado de arquitecturas multiagente: el repositorio y `endas.py` sirven como referencia reproducible (sin dependencias salvo Python 3.10+ y Ollama) para experimentar con routers y grounded execution.
- Enrutado de consultas mixtas en atención al cliente: el divisor separa preguntas numéricas de consultas de conocimiento y las despacha a componentes distintos con trazabilidad (`--trace`).
- Sistemas donde no se puede confiar la aritmética a un LLM: pipelines que necesitan números exactos por requisitos contables o de ingeniería pueden fijar la ruta `CALC:` y auditar la ejecución.

## Benchmarks y rendimiento

Resultados publicados por el autor, todos con Ollama a temperatura 0. Las pruebas comparan Endas 2.5 Mini y Quasar 3.0 2B en solitario (modo sin razonamiento); GSM8K añade además la variante con razonamiento.

| Prueba | Endas 2.5 Mini | Quasar 3.0 2B en solitario | 2B con razonamiento |
|---|---:|---:|---:|
| Aritmética: 100 problemas generados | 96/100 | 53/100 | - |
| GSM8K, problemas de test 100-199 | 77/100 | 73/100 | 68/100 |
| HumanEval, 100 tareas (código ejecutado) | 66/100 | 64/100 | - |
| Planes: 206 peticiones retenidas | 195/206 | - | - |

Notas del autor: solo la brecha en aritmética es claramente significativa; con 100 problemas, 2 a 5 puntos de diferencia son ruido. Los primeros 100 problemas de GSM8K se usaron para elegir la ruta de problemas de palabras. La primera versión de la ruta de código, con reformulación de la petición por el divisor, obtuvo 55/100.

## Requisitos de hardware

- Divisor (805 M parámetros): ocupación aproximada de 0,8 a 1,7 GB de VRAM según cuantización, no cifrada oficialmente en la model card.
- Sistema completo: el autor reporta unos 6 segundos por respuesta conversacional corta en una RTX 3060 Ti, lo que implica que cabe en GPU de consumo.
- Componentes: 805 M (divisor) + 2B (programador) + 8,1 M (math) + 246 M (escritor); el tamaño del repositorio del divisor es de 2,5 GB.
- Despliegue: Ollama es la vía documentada (`ollama create` con los Modelfiles; `endas.py` invoca el servidor local); también se anuncia compatibilidad con llama.cpp y text-generation-inference.
- Variables de entorno `ENDAS_DIVISOR`, `ENDAS_CODER`, `ENDAS_MATH` y `ENDAS_WRITER` para sustituir modelos.
- Latencia: los problemas de palabras tardan más que el chat, porque requieren varias llamadas a modelos y, a veces, una pasada de razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Endas 2.5 Mini (sistema) | 3,06 B en equipo (805 M el divisor) | No disponible | Router + especialistas + calculadora/tests | Apache 2.0 en el divisor | Pública; escritor bajo solicitud |
| Quasar 3.0 2B | 2 B | No disponible | Modelo monolítico | No disponible | Pública |
| Quasar 3.2-Math-8.1M | 8,1 M | No disponible | Aritmética especializada | No disponible | Pública |
| Endas 2.5 Mini Writer | 246 M | No disponible | Generación de respuesta | Acceso bajo solicitud | Restringida |

No hay comparaciones publicadas con sistemas de enrutado de terceros ni con modelos de tamaño similar ajenos a la familia Quasar.

## Limitaciones y advertencias

- Chat: el escritor de 246 M es fluido pero inventa detalles y se repite; las respuestas conversacionales no superan a las de un único modelo más grande.
- Peticiones mixtas: a veces el plan solo genera una tarea para una petición con varias preguntas.
- Idioma: exclusivamente inglés; el divisor se entrenó con peticiones en inglés.
- Solo el divisor está en este repositorio; el escritor pertenece a otro repositorio con acceso bajo solicitud, por lo que la licencia del sistema completo no queda cubierta por este Apache 2.0.
- El ejecutor de Python es una precaución, no un sandbox real: el autor recomienda usarlo solo con peticiones de confianza.
- La ventana de contexto no está documentada, lo que impide prever el comportamiento con entradas largas.
- Riesgo de alucinación en la ruta `TEXT:` y en la redacción del escritor; las rutas numéricas y de código están mitigadas por verificación externa.
- Los resultados de HumanEval y GSM8K caen dentro del ruido estadístico frente al modelo 2B según el propio autor; la única ventaja clara es la aritmética.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Endas-2.5-Mini
- Página del modelo en Convergent: https://convergent-web.vercel.app/models/endas-2-5-mini
- Listado de modelos: https://convergent-web.vercel.app/models
- Sobre el autor: https://convergent-web.vercel.app/about
- Modelo base: https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Programador: https://huggingface.co/Convergent-ch/Quasar-3.0-2B
- Modelo matemático: https://huggingface.co/Convergent-ch/Quasar-3.2-Math-8.1M
- Escritor: https://huggingface.co/Convergent-ch/Endas-2.5-Mini-Writer
