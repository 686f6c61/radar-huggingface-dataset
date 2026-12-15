# JibayAi/jibay-math-1

## Resumen

Jibay Math-1 es un modelo de lenguaje autorregresivo de nivel de caracter, desarrollado por Jibay, disenado especificamente para aprender y generar respuestas aritmeticas. Se trata de un modelo experimental y de proposito muy concreto: dado un prompt como `123 + 456 =`, genera directamente la respuesta `579` a traves de sus pesos entrenados, sin invocar Python, una calculadora ni ninguna herramienta externa durante la generacion.

El modelo cuenta con 15.392.662 parametros y una arquitectura Transformer causal decoder-only de diseno propio ("Jibay custom Transformer"), con tokenizador a nivel de caracter y un vocabulario de solo 22 tokens. Fue entrenado desde cero sobre un dataset sintetico de 3.992.004 ejemplos aritmeticos que cubre sumas, restas, multiplicaciones y divisiones con operandos en el rango 1-999.

Su relevancia es fundamentalmente educativa y de investigacion: sirve como caso de estudio de un modelo pequeno, entrenado desde cero y con una tarea acotada, que permite analizar como un Transformer compacto aprende aritmetica basica y donde falla (multiplicacion y division presentan tasas de acierto notablemente inferiores a la suma y la resta). Se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con Hugging Face Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only de diseno propio (Jibay custom Transformer) |
| Parametros totales | 15.392.662 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuye en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (58,73 MB) |

Datos adicionales de arquitectura: tamano oculto 384, 8 capas Transformer, 8 cabezas de atencion, dimension de cabeza 48, feed-forward SwiGLU con tamano intermedio 1.152, normalizacion RMSNorm, codificacion posicional RoPE (Rotary Position Embeddings), tokenizador a nivel de caracter con vocabulario de 22 tokens.

## Arquitectura y entrenamiento

Jibay Math-1 es un Transformer causal decoder-only que predice el siguiente caracter de una secuencia de respuesta aritmetica. La arquitectura, de diseno original de Jibay, incluye embeddings de tokens, ocho bloques Transformer causales con atencion multi-cabeza de ocho cabezas, RoPE para la codificacion posicional, RMSNorm, capas feed-forward SwiGLU y una cabeza de salida de modelo de lenguaje. El vocabulario a nivel de caracter contiene digitos, operadores aritmeticos, el signo igual, el punto decimal, espacios en blanco y tokens especiales, lo que mantiene el vocabulario muy reducido y ajustado a la tarea.

El entrenamiento se realizo desde cero sobre el Jibay Math Arithmetic Dataset, un dataset sintetico generado internamente que contiene todos los pares ordenados de enteros del 1 al 999 para cada una de las cuatro operaciones aritmeticas: 998.001 ejemplos de suma, 998.001 de resta, 998.001 de multiplicacion y 998.001 de division, para un total de 3.992.004 ejemplos. Cada par de operandos se representa con cuatro ejemplos de texto en formato entrada-objetivo (por ejemplo, `123 + 456 = 579`). Los resultados de division se formatean con dos decimales. El entrenamiento uso una epoca y reservo aproximadamente el 1 % de los ejemplos generados para validacion. El dataset es generado programaticamente y no contiene conversaciones de usuario ni datos personales. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto autorregresiva a nivel de caracter para expresiones aritmeticas.
- Resolucion directa de sumas, restas, multiplicaciones y divisiones con operandos en el rango 1-999, sin herramientas externas ni ejecucion de codigo.
- Generacion de respuestas con signo para restas negativas (por ejemplo, `123 - 456 = -333`).
- Formateo de resultados de division a dos decimales.
- Capacidad limitada a la tarea aritmetica: no es un modelo conversacional de proposito general.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Soporte multilingue: solo ingles (en); en la practica, la tarea es aritmetica y el vocabulario es de caracteres.

## Casos de uso

- Aprendizaje y docencia de aritmetica basica: el modelo puede usarse como demostracion en un aula o taller para ilustrar como un Transformer pequeno entrenado desde cero resuelve operaciones elementales y donde falla, gracias a su tamano reducido y a su entrenamiento transparente.
- Investigacion sobre modelos pequenos y entrenamiento desde cero: sirve como banco de pruebas reproducible para estudiar el comportamiento de arquitecturas Transformer compactas en tareas acotadas, con un dataset sintetico abierto y un pipeline de evaluacion documentado.
- Evaluacion de tokenizacion a nivel de caracter: al operar con un vocabulario de 22 tokens, permite analizar el efecto de la tokenizacion por caracter en tareas de generacion de digitos y operadores.
- Prototipado de asistentes de calculo en entornos educativos: puede integrarse en aplicaciones de practica aritmetica donde se requiera generar respuestas a operaciones simples sin dependencias de herramientas externas.
- Estudio de limitaciones de modelos de lenguaje en aritmetica: su brecha de rendimiento entre suma/resta (100 %) y multiplicacion/division (48 % y 73 %) lo convierte en un caso de analisis sobre generalizacion aritmetica.
- Base para experimentos de ajuste fino o destilacion: al ser un modelo pequeno (15,4 M de parametros) y con licencia Apache 2.0, puede utilizarse como punto de partida para experimentos academicos de fine-tuning en tareas aritmeticas o de formato numerico.

## Benchmarks y rendimiento

Resultados de un benchmark interno de 400 ejemplos ejecutado tras el entrenamiento (100 tests por operacion), con distribucion de dificultad: 50 % facil (operandos 1-99), 20 % medio (100-499) y 30 % dificil (500-999). Se trata de resultados internos heredados, no de una evaluacion independiente de terceros.

| Operacion | Correctos | Total | Precision |
|---|---|---|---|
| Suma | 100 | 100 | 100,00 % |
| Resta | 100 | 100 | 100,00 % |
| Multiplicacion | 48 | 100 | 48,00 % |
| Division | 73 | 100 | 73,00 % |
| **Global** | **321** | **400** | **80,25 %** |

Nota: el benchmark muestreo operandos del mismo rango 1-999 cubierto por el dataset de entrenamiento, por lo que los resultados no miden generalizacion fuera de distribucion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 58,73 MB en safetensors (15,4 M de parametros en precision completa); en FP16 ocuparia aproximadamente 31 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en hardware integrado.
- Opciones de despliegue: Hugging Face Transformers (libreria declarada en el Hub); no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, y al tratarse de una arquitectura personalizada con codigo custom, la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo es de una categoria distinta a los LLM de proposito general: se trata de un modelo de 15,4 M de parametros, contexto de 32 tokens y vocabulario de 22 tokens, orientado exclusivamente a aritmetica de cuatro operaciones con operandos 1-999. No se identifican en la informacion disponible alternativas directamente comparables en la misma categoria (modelos de nivel de caracter entrenados desde cero para aritmetica), por lo que la comparativa detallada se indica como no disponible.

## Limitaciones y advertencias

- No es un modelo conversacional de proposito general: no debe esperarse calidad en tareas fuera de la aritmetica basica.
- Precision limitada en multiplicacion (48,00 %) y division (73,00 %) segun el benchmark interno; la suma y la resta alcanzan el 100 % en la muestra evaluada.
- Los resultados de evaluacion son internos y heredados, no verificados por terceros, y el benchmark muestrea del mismo rango de operandos que el entrenamiento, por lo que no miden generalizacion fuera de distribucion.
- Contexto muy corto (32 tokens), suficiente para expresiones aritmeticas pero inadecuado para conversaciones o documentos.
- Vocabulario de 22 tokens a nivel de caracter: no maneja texto general ni idiomas distintos del ingles.
- Riesgo de alucinacion en el sentido de generar respuestas incorrectas con aparente confianza, especialmente en multiplicacion y division; no hay mecanismo de verificacion ni invocacion de herramientas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es experimental y no se recomienda para produccion sin evaluacion adicional.
- Arquitectura personalizada con codigo custom: puede requerir `trust_remote_code` y no esta garantizada la compatibilidad con motores de inferencia estandar.
- El modelo se encuentra en fase experimental y con muy baja adopcion (0 descargas, 1 like en el Hub en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/JibayAi/jibay-math-1
