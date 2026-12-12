# irenkadj/mamaylm-4b-ukr-math-sft-v1

## Resumen

MamayLM-4B · Ukrainian grade-5 math · LoRA SFT v1 es un adaptador LoRA publicado por el usuario irenkadj sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante de Gemma 3 de 4.000 millones de parametros ajustada para ucraniano por el INSAIT Institute. El adaptador no modifica la arquitectura del modelo base: anade matrices de bajo rango entrenadas especificamente para resolver problemas de matematicas de quinto de primaria en ucraniano, razonando paso a paso y terminando la respuesta con la linea canonica "Відповідь: <numero>".

El modelo surge como entregable del curso de Inteligencia Artificial 2026 de la UCU (Universidad Catolica de Ucrania), en el marco de una tarea de competicion con un conjunto de validacion fijo de 915 problemas. Su interes practico es doble: por un lado, demuestra una mejora medible sobre el modelo base (0,882 a 0,963 de exactitud en validacion) mediante destilacion de cadenas de razonamiento generadas por un profesor abierto (gemma-3-27b-it); por otro, ejemplifica un flujo de trabajo reproducible de SFT con datos sinteticos filtrados por verificacion de respuesta, sin uso de modelos propietarios.

Se trata de un adaptador pequeno (0,1 GB en el repositorio) que requiere cargar el modelo base completo (Gemma 3 4B, que incluye una torre de vision no entrenada) para funcionar. Su alcance es deliberadamente estrecho: matematicas de primaria en ucraniano, con contexto de 1024 tokens durante el entrenamiento y decodificacion greedy a un maximo de 512 tokens nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (adaptador de bajo rango) |
| Parametros totales | Modelo base: 4.000 millones (aprox., Gemma 3 4B); adaptador LoRA: r=16 sobre q/k/v/o y gate/up/down (vision tower no entrenada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (max length de entrenamiento); el modelo base Gemma 3 soporta contextos mayores, no especificado en la model card |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma 3, no documentadas aqui) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma3ForConditionalGeneration, el modelo multimodal de Gemma 3, aunque solo se entrena el decoder de texto: la torre de vision queda congelada. La configuracion LoRA usa r=16, alpha=32, dropout 0,05 y se inserta en las proyecciones q/k/v/o y gate/up/down del decoder. El entrenamiento se realizo con TRL SFTTrainer en formato prompt-completion, calculando la perdida solo sobre la solucion, con 2 epocas, learning rate 2e-4, schedule coseno, warmup del 5%, batch 4 con acumulacion de gradiente 4, bf16, gradient checkpointing, longitud maxima 1024 y semilla 42.

Los datos de entrenamiento son 611 problemas del train.csv del curso (excluyendo el split de validacion, que nunca se mostro al profesor ni al alumno). El profesor es google/gemma-3-27b-it, un modelo abierto, que genera 6 muestras por problema con temperatura 0,7, top-p 0,95 y hasta 768 tokens nuevos mediante vLLM, usando el mismo prompt de cadena de razonamiento en ucraniano que vera el alumno. El filtrado conserva solo las muestras cuya linea final "Відповідь:" coincide con la respuesta de referencia tras normalizacion al formato canonico; los problemas no resueltos reciben una segunda ronda con las pistas del dataset anadidas al prompt del profesor (el alumno nunca ve pistas). Se seleccionan hasta 2 soluciones correctas distintas por problema, con una precision del profesor de 0,97 y cobertura completa de los 611 problemas, resultando en 1207 ejemplos. De ellos, el 10% (122 ejemplos) se reserva para seleccion de checkpoint por eval loss, dejando 1085 ejemplos de entrenamiento. La eval loss final es 0,117 y la exactitud de tokens en evaluacion 0,962. No se emplearon modelos propietarios en ninguna fase.

## Capacidades

- Generacion de texto en ucraniano con razonamiento matematico paso a paso (cadena de razonamiento).
- Resolucion de problemas verbales de matematicas de quinto de primaria: aritmetica de varios digitos, redondeo, reduccion de fracciones, division con cociente incompleto.
- Formato de respuesta canonico: termina con "Відповідь: <numero>" en formato normalizado (entero, decimal con punto o fraccion irreducible a/b).
- Capacidad multimodal heredada del modelo base (Gemma 3 incluye torre de vision), aunque no fue entrenada ni evaluada en esta tarea.
- Soporte de tool calling / function calling: no documentado en la model card; heredado potencialmente del base, no verificado.
- Soporte de agentes y razonamiento multi-paso: limitado al razonamiento aritmetico de un solo turno; no se documenta uso agentico.
- Capacidades multilingues: solo ucraniano declarado; el base MamayLM esta orientado a bulgaro e ingles, pero este adaptador no fue evaluado en otros idiomas.
- Modo thinking explicito: no disponible; el razonamiento se produce como texto plano en la respuesta.

## Casos de uso

- Correccion automatica de deberes de matematicas de primaria en ucraniano: el adaptador recibe el enunciado y devuelve el procedimiento y la respuesta en formato canonico, lo que permite comparacion exacta con la solucion de referencia en plataformas educativas.
- Generacion de soluciones paso a paso para tutores virtuales: el modelo produce cadenas de razonamiento legibles que pueden mostrarse al alumno como explicacion, con la ventaja de que el formato de respuesta es predecible y parseable.
- Construccion de datasets de razonamiento matematico en ucraniano: el adaptador puede actuar como generador de soluciones verificables (con filtrado por respuesta) para aumentar corpus de entrenamiento en un idioma con pocos recursos.
- Evaluacion comparativa de adaptadores LoRA: sirve como caso de referencia reproducible (semilla 42, split fijo de 915 problemas) para medir el impacto de SFT sobre un base concreto.
- Prototipado de asistentes educativos en entornos con requisitos de datos abiertos: al no usar modelos propietarios en la generacion de datos, encaja en proyectos que exigen trazabilidad de la cadena de entrenamiento.
- Investigacion sobre destilacion de cadenas de razonamiento: el par (profesor 27B, alumno 4B) con filtrado por verificacion de respuesta es un ejemplo concreto para estudiar la transferencia de capacidad aritmetica entre escalas.
- Despliegue en hardware modesto para demos educativas: al ser un adaptador sobre un 4B, puede servirse en una unica GPU consumer con cuantizacion del base (aunque la cuantizacion del adaptador no esta documentada).

## Benchmarks y rendimiento

| Modelo | Exactitud en validacion (915 problemas, greedy) |
|---|---|
| MamayLM-4B base, prompt chain-of-thought | 0,882 |
| MamayLM-4B + este adaptador, mismo prompt | 0,963 |

Datos adicionales de entrenamiento: eval loss final 0,117; exactitud de tokens en evaluacion 0,962; precision del profesor (gemma-3-27b-it) 0,97 sobre las muestras generadas. Los errores restantes del adaptador se concentran en fallos aritmeticos dentro de procedimientos largos (resta en columna, factorizacion para MCD) y en 3 de 915 respuestas donde la decodificacion greedy entra en bucle de repeticion hasta el limite de 512 tokens.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,1 GB; el modelo base Gemma 3 4B requiere aproximadamente 8-9 GB en bf16 (pesos) mas overhead de activaciones y KV cache. En cuantizacion de 4 bits del base, el conjunto puede caber en torno a 3-4 GB, aunque la model card no documenta cuantizaciones del adaptador.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con throughput alto; RTX 4090 o RTX 3090 para uso individual en bf16.
- GPU consumer: si, el base 4B en bf16 cabe en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); en cuantizacion de 4 bits cabe en 8 GB.
- Precaucion: Gemma 3 puede desbordar en float16; usar bfloat16 o float32.
- Opciones de despliegue: transformers + PEFT (documentado en la model card), vLLM (usado para generar los datos del profesor, no confirmado para servir el adaptador), llama.cpp/Ollama requeririan fusionar el adaptador con el base y convertir a GGUF (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B + este adaptador | 4B (base) + LoRA r=16 | 1024 (entrenamiento) | 0,963 exactitud en validacion del curso | no disponible | Hugging Face (adaptador PEFT) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no especificado en esta ficha | 0,882 exactitud en la misma validacion | no disponible | Hugging Face |
| google/gemma-3-27b-it (profesor) | 27B | no especificado en esta ficha | 0,97 de precision en muestras generadas | licencia Gemma (terminos de Google) | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de matematicas en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre problemas de quinto de primaria del dataset del curso; el rendimiento fuera de esa distribucion no esta medido.
- Los procedimientos aritmeticos largos (resta digito a digito, factorizacion para MCD) son el punto mas debil; la entrega del curso delega las habilidades puramente aritmeticas a codigo Python generado por el modelo base.
- Riesgo de bucle de repeticion con decodificacion greedy: 3 de 915 respuestas alcanzaron el limite de 512 tokens sin cerrar la respuesta.
- Riesgo de alucinacion en pasos intermedios: el filtrado de datos garantiza la respuesta final correcta, no la validez de cada paso del razonamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, el adaptador hereda las restricciones de la licencia del modelo base Gemma 3.
- Solo idioma ucraniano declarado; no hay evaluacion en otros idiomas ni en tareas distintas de matematicas.
- Longitud de contexto de entrenamiento limitada a 1024 tokens; enunciados o soluciones mas largas pueden degradar el rendimiento.
- El adaptador depende del modelo base completo (incluida la torre de vision, no entrenada); no es un modelo autonomo.
- Sesgos: no documentados en la model card; al derivar de Gemma 3 y de datos sinteticos de un unico profesor, pueden heredarse sesgos del base y del generador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/irenkadj/mamaylm-4b-ukr-math-sft-v1
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/google/gemma-3-27b-it
