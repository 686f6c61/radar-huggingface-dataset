# Jibay-Ai/jibay-math-1

## Resumen

Jibay Math-1 es un modelo de lenguaje autorregresivo de tipo causal, con tokenizacion a nivel de caracter, desarrollado por Jibay para aprender y generar respuestas aritmeticas. Se trata de un modelo experimental y especifico de tarea, entrenado desde cero sobre un dataset sintetico de aritmetica generado por el propio equipo. No es un modelo conversacional de proposito general: no invoca Python, una calculadora ni ninguna herramienta externa durante la generacion, sino que produce las respuestas directamente a partir de sus pesos.

El modelo cuenta con 15.392.662 parametros, una arquitectura Transformer decoder-only propia de Jibay, un vocabulario de solo 22 tokens y una longitud de contexto de 32 tokens. Cubre suma, resta, multiplicacion y division sobre operandos en el rango 1-999, con resultados de division formateados a dos decimales. Su relevancia radica en ser un caso de estudio de entrenamiento desde cero de un modelo muy pequeno y especializado, con arquitectura y tokenizador propios, publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only propia de Jibay (RMSNorm, RoPE, SwiGLU) |
| Parametros totales | 15.392.662 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 58,73 MB) |

Otras especificaciones de arquitectura declaradas por el autor:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 22 |
| Tokenizacion | Character-level |
| Hidden size | 384 |
| Capas Transformer | 8 |
| Cabezas de atencion | 8 |
| Dimension por cabeza | 48 |
| Feed-forward | SwiGLU, tamano intermedio 1.152 |
| Normalizacion | RMSNorm |
| Codificacion posicional | Rotary Position Embeddings (RoPE) |
| Atencion | Causal self-attention |
| Salida | Generacion del siguiente caracter/token |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

Jibay Math-1 es un Transformer causal decoder-only de diseno propio que predice el siguiente caracter de una secuencia de respuesta aritmetica. La arquitectura incluye embeddings de token, ocho bloques Transformer causales, atencion multi-cabeza con ocho cabezas, RoPE para la codificacion posicional, normalizacion RMSNorm, capas feed-forward SwiGLU con tamano intermedio de 1.152 y una cabeza de salida de lenguaje. El vocabulario a nivel de caracter contiene digitos, operadores aritmeticos, el signo igual, el punto decimal, espacios en blanco y tokens especiales, lo que mantiene el vocabulario muy reducido y lo ajusta a la tarea de generacion aritmetica.

El entrenamiento se realizo desde cero sobre el Jibay Math Arithmetic Dataset, un dataset sintetico generado programaticamente por el equipo de Jibay. Contiene todos los pares ordenados de enteros del 1 al 999 para cada una de las cuatro operaciones: 998.001 ejemplos de suma, 998.001 de resta, 998.001 de multiplicacion y 998.001 de division, para un total de 3.992.004 ejemplos. Cada par de operandos se representa con cuatro ejemplos de texto en formato entrada-y-objetivo (por ejemplo, "123 + 456 = 579"). Los resultados de division se formatean a dos decimales. El entrenamiento uso una epoca y reservo aproximadamente el 1% de los ejemplos generados para validacion. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto a nivel de caracter para respuestas aritmeticas.
- Suma, resta, multiplicacion y division de operandos enteros en el rango 1-999.
- Formateo de resultados de division con dos decimales.
- Generacion directa mediante pesos aprendidos, sin llamadas a herramientas externas, calculadora ni interprete de Python.
- Modelo causal autorregresivo compatible con la libreria transformers de Hugging Face.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues: solo ingles (etiqueta de idioma "en"), aunque la tarea es esencialmente numerica.
- No dispone de modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Validacion de pipelines de entrenamiento desde cero: el modelo sirve como banco de pruebas para verificar que una arquitectura Transformer propia, un tokenizador a nivel de caracter y un bucle de entrenamiento funcionan correctamente sobre una tarea con respuesta determinista y verificable.
- Investigacion educativa sobre tokenizacion: permite estudiar el efecto de un vocabulario de 22 tokens y una ventana de 32 tokens en el aprendizaje de operaciones aritmeticas, comparando con modelos de tokenizacion subword.
- Estudio de generalizacion aritmetica: util para analizar por que un modelo entrenado sobre el rango 1-999 alcanza el 100% en suma y resta pero solo el 48% en multiplicacion, lo que lo convierte en un caso de estudio sobre memorizacion frente a generalizacion.
- Prototipado de evaluaciones de exactitud: su salida es facilmente comparable con la respuesta correcta, por lo que puede integrarse en scripts de evaluacion automatica de modelos aritmeticos sin necesidad de un juez LLM.
- Demostracion de despliegue minimo en transformers: con 58,73 MB de pesos y 15,4 millones de parametros, puede cargarse en cualquier entorno con transformers para ilustrar el ciclo completo de carga e inferencia de un modelo causal.
- Base para experimentos de destilacion o ajuste fino: al ser un modelo pequeno y con licencia Apache 2.0, puede servir como punto de partida para experimentos de ajuste sobre otras tareas aritmeticas o de mayor rango de operandos.

## Benchmarks y rendimiento

El autor publica resultados de un benchmark interno de 400 ejemplos ejecutado tras el entrenamiento, con 100 pruebas por operacion. El autor indica que son resultados internos heredados y no una evaluacion independiente de terceros.

| Operacion | Correctas | Total | Precision |
|---|---|---|---|
| Suma | 100 | 100 | 100,00% |
| Resta | 100 | 100 | 100,00% |
| Multiplicacion | 48 | 100 | 48,00% |
| Division | 73 | 100 | 73,00% |
| Total | 321 | 400 | 80,25% |

Composicion de dificultad por operacion:

| Dificultad | Numero de pruebas por operacion | Rango de operandos |
|---|---|---|
| Facil | 50 (50%) | 1-99 |
| Media | 20 (20%) | 100-499 |
| Dificil | 30 (30%) | 500-999 |
| Total | 100 (100%) | 1-999 |

Nota del autor: el benchmark muestreo operandos del mismo rango 1-999 cubierto por el dataset de entrenamiento. La model card se interrumpe en este punto, por lo que no se dispone de la advertencia completa sobre el posible solapamiento entre entrenamiento y evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (pesos de 58,73 MB), dado que el modelo tiene 15,4 millones de parametros.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente; no se requiere A100 ni H100. Funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: carga directa con la libreria transformers de Hugging Face mediante safetensors. No se publican pesos en GGUF, por lo que no hay artefactos listos para llama.cpp u Ollama. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponible. No se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros ni de una comparativa publicada por el autor frente a otros modelos. Como referencia cualitativa de la misma categoria (modelos muy pequenos de aritmetica o de proposito especifico), se puede senalar lo siguiente, sin cifras de rendimiento comparables:

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Jibay Math-1 | 15,39 M | 32 tokens | Character-level, 22 tokens | Apache-2.0 | Aritmetica 1-999, entrenado desde cero |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables directos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo experimental y especifico de tarea: no es un modelo conversacional ni de proposito general; no debe usarse para generacion de texto libre.
- Rendimiento desigual: 100% en suma y resta, pero 48% en multiplicacion y 73% en division segun el benchmark interno del autor.
- Sesgo de evaluacion: el benchmark muestreo operandos del mismo rango 1-999 del dataset de entrenamiento, por lo que las cifras pueden reflejar memorizacion y no generalizacion a operandos fuera de ese rango.
- Contexto muy limitado: 32 tokens, suficiente para una operacion aritmetica corta pero insuficiente para cadenas de razonamiento o conversaciones multi-turno.
- Idioma: etiqueta "en"; no hay soporte multilingue declarado.
- Alucinacion: al generar directamente desde pesos sin verificar el resultado, puede producir respuestas incorrectas con apariencia plausible, especialmente en multiplicacion y division.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de cambios.
- Caveat de produccion: la model card del autor aparece truncada en la seccion de evaluacion, por lo que no se dispone de la advertencia completa sobre el solapamiento entrenamiento-evaluacion.
- No se publican pesos cuantizados ni artefactos GGUF, lo que limita las opciones de despliegue fuera de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/Jibay-Ai/jibay-math-1
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
