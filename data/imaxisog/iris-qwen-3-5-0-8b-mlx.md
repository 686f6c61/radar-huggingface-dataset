# ImAXISOG/iris-qwen-3.5-0.8b-mlx

## Resumen

Iris Qwen 3.5 0.8B (MLX) es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-0.8B de Alibaba, desarrollado por ImAXISOG para la aplicación Iris, una herramienta de escritura y corrección gramatical que se ejecuta íntegramente en el dispositivo. El modelo está especializado en dos tareas concretas: la corrección de ortografía, gramática, mayúsculas y puntuación sin alterar el contenido ni el registro del texto original, y la reescritura de mensajes en distintos tonos (profesional, amable, más breve, más claro o divertido).

Con 752 millones de parámetros totales y un repositorio de 0,9 GB, el modelo se distribuye en formato MLX cuantizado a 4 bits (group size 64) con un peso de descarga de 444 MB. Está diseñado para funcionar en equipos con 4 GB de RAM, portátiles antiguos con CPUs de doble o cuádruple núcleo y Macs con poca memoria, ofreciendo correcciones en inglés en menos de un segundo.

La relevancia del modelo radica en su enfoque en la eficiencia extrema: prioriza la latencia y el consumo de memoria mínimos sobre la capacidad generalista, apostando por un modelo diminuto especializado en lugar de uno grande de propósito general. Esto lo hace adecuado para aplicaciones de escritura asistida en tiempo real donde la respuesta debe ser instantánea y el consumo de recursos, despreciable. La versión actual es la v0.8.0 e incorpora un mecanismo de edición híbrida que acelera significativamente los textos sin errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 3.5), ajuste fino con LoRA |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (group size 64) en MLX; Q5_K en la variante GGUF |
| Idiomas soportados | Ingles, hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 752 millones de parámetros, y se ajusta mediante LoRA para dos tareas específicas de escritura. El entrenamiento combina datos de corrección de edición (Fix) y datos de reescritura por tonos, con un equilibrio deliberado entre ambos tipos para permitir el mecanismo de edición híbrida introducido en la versión v0.8.0.

La innovación técnica más destacable es el sistema de edición híbrida (Hybrid Edit-only Fix), que emplea un token de confirmación (`✓`) cuando el borrador no contiene errores y líneas de fragmento modificado (`§k`) cuando solo hay errores localizados. Según el autor, esto permite respuestas entre 2,2 y 4,7 veces más rápidas en borradores largos sobre CPU x86 con AVX2, con un mecanismo de reserva automático al modo de corrección plano. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Correccion de ortografia, gramatica, mayusculas y puntuacion en ingles, preservando el vocabulario, las abreviaturas, el argot y el registro informal del texto original.
- Reescritura de mensajes en cinco tonos: profesional, amable, mas breve, mas claro y divertido.
- Preservacion de la estructura del mensaje: mantiene todos los puntos, quien hace que y las preguntas formuladas como preguntas.
- Modo de edicion híbrida: devuelve un token de confirmacion cuando el texto esta limpio y solo las lineas modificadas cuando hay errores localizados, con reserva automatica a correccion plana.
- Procesamiento de hindi y hinglish para correccion y reescritura hacia ingles, aunque con rendimiento notablemente inferior al ingles (se recomiendan los modelos de 2B o 4B para estos idiomas).
- Generacion de texto conversacional y text-generation estandar segun el pipeline declarado.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Correccion gramatical en tiempo real en aplicaciones de escritura: el modelo procesa borradores en menos de un segundo (0,08 s de mediana en Mac con MLX) y devuelve el texto corregido sin alterar el estilo, lo que permite integraciones en editores con retroalimentacion instantanea.
- Reescritura de correos profesionales: un usuario redacta un mensaje informal y el modelo lo transforma al tono profesional conservando todos los puntos y preguntas, adecuado para entornos laborales donde se requiere un registro formal.
- Aplicaciones de mensajeria en dispositivos de bajos recursos: con un consumo de pico de 0,87 GB en MLX y 836 MB en Windows, el modelo cabe en portatiles con 4 GB de RAM y CPUs antiguas, permitiendo asistencia de escritura sin conexion ni servicios en la nube.
- Suavizado de tono en comunicaciones sensibles: la funcion de tono amable permite reformular mensajes que podrian interpretarse como bruscos, manteniendo el contenido y las preguntas intactas.
- Acortamiento y clarificacion de textos: util para condensar mensajes largos o ambiguos en versiones mas breves y claras, con un 49 % de respuestas aceptadas en la prueba ciega del autor para el tono "Shorter and Clearer".
- Correccion de borradores en ingles para hablantes de hindi o hinglish: aunque con un 21 % de aceptacion en la prueba ciega, el modelo puede emplearse como primer paso de normalizacion hacia ingles en flujos de trabajo multilingues, recomendandose los modelos mayores para produccion.
- Integracion en pipelines de CI/CD de documentacion: el modelo puede validar y corregir ortografia y gramatica en archivos de documentacion o mensajes de commit, con la ventaja de su bajo consumo y su capacidad de ejecutarse en runners modestos.

## Benchmarks y rendimiento

Los resultados proceden de la prueba ciega del autor (iris-blind-test) y no estan verificados de forma independiente.

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 borradores) | accepted (%) | 72 |
| Professional and Friendly | Iris blind test (100 respuestas) | would send (%) | 67 |
| Shorter and Clearer | Iris blind test (100 respuestas) | would send (%) | 49 |
| Funny | Iris blind test (50 respuestas) | would send (%) | 20 |
| Hindi and Hinglish, Fix (hacia ingles) | Iris blind test (82 borradores) | accepted (%) | 21 |
| Hindi and Hinglish, tones (hacia ingles) | Iris blind test (120 respuestas) | would send (%) | 3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0,87 GB de pico en MLX (Mac); 0,79-0,85 GB de conjunto de trabajo en Windows 11 con la variante GGUF Q5_K.
- Tamano de descarga: 444 MB en MLX (4 bits, group size 64); 471 MB en GGUF Q5_K.
- GPU recomendadas: no se especifican GPU dedicadas; el modelo esta optimizado para CPU y Apple Silicon. Funciona en CPUs x86 con AVX2 y en Macs con memoria unificada.
- Cabe en GPU de consumo: si, aunque el objetivo declarado son equipos con 4 GB de RAM y CPUs antiguas; no se detallan requisitos de GPU dedicada.
- Opciones de despliegue: MLX (libreria nativa del repositorio) para Apple Silicon; llama.cpp con la variante GGUF para Windows y Linux.
- Latencia y throughput: 0,08 s de mediana por correccion en Mac (MLX); 1,47 s en caliente para Fix en una VM Windows 11 de 2 vCPU y 4 GB de RAM. El modo de edicion hibrida acelera entre 2,2 y 4,7 veces los borradores largos en CPU x86 AVX2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iris-qwen-3.5-0.8b-mlx | 752 M | No disponible | Correccion y tono en ingles, on-device | Apache 2.0 | MLX y GGUF |
| iris-qwen-3.5-2b-mlx | No disponible | No disponible | Correccion y tono, mejor hindi/hinglish | Apache 2.0 | MLX y GGUF |
| iris-gemma-4-e4b-it-mlx | No disponible | No disponible | Correccion y tono, maxima calidad | No disponible | MLX y GGUF |

La comparativa se limita a los modelos de la misma familia Iris, ya que la informacion disponible no incluye alternativas externas con especificaciones detalladas. El modelo de 0,8B es la opcion mas ligera de la familia, mientras que el de 2B y el basado en Gemma 4 E4B ofrecen mayor calidad a costa de mas memoria (1,4 GB y 3,6 GB de pico respectivamente).

## Limitaciones y advertencias

- Modelo especializado exclusivamente en correccion y reescritura de tono; no esta entrenado para generacion general, razonamiento, codigo ni matematicas.
- El rendimiento en hindi y hinglish es muy bajo (21 % de aceptacion en correccion y 3 % en tonos), por lo que el autor recomienda los modelos de 2B o 4B para esos idiomas.
- El tono divertido obtiene solo un 20 % de respuestas aceptadas en la prueba ciega del autor, lo que sugiere una calidad limitada en esa tarea.
- Los resultados de benchmarks son declarados por el autor, no verificados de forma independiente y proceden de una prueba ciega propia con tamanos de muestra reducidos (50 a 120 elementos).
- Riesgo de alucinacion y de alteracion no deseada del contenido en textos con errores complejos o ambiguedades, aunque el diseno busca preservar el texto original.
- La longitud de contexto no esta documentada, lo que limita la planificacion de casos de uso con textos largos.
- Licencia Apache 2.0 permite uso comercial, pero se trata de una version modificada de Qwen 3.5 0.8B y el autor remite a la seccion de licencia del repositorio para condiciones adicionales.
- El modelo esta disenado para Apple Silicon (MLX) y CPU x86; no se documenta soporte para GPU NVIDIA ni CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Variante GGUF: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Modelo de 2B (Fast): https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Modelo basado en Gemma 4 E4B (Best quality): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Coleccion de modelos Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Aplicacion Iris: https://iris.imabhishek.fyi/
- Modelo base Qwen 3.5 0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
