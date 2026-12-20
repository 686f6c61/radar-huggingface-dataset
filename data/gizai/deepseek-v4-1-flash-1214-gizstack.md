# gizai/DeepSeek-V4.1-Flash-1214-GizStack

## Resumen

DeepSeek-V4.1-Flash-1214-GizStack es una conversión cuantizada en precisión mixta del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) para el motor de inferencia Vok, publicada por el usuario gizai. Se trata de un modelo de lenguaje de arquitectura mixture-of-experts (MoE) orientado a generación de texto y conversación, distribuido bajo licencia MIT y con un tamaño de repositorio de 356,9 GB.

La conversión conserva los 384 expertos enrutados por capa del modelo original, aplicando cuantización de 2 bits a los pesos de los expertos, FP4 a otros pesos seleccionados y FP8 a la cabeza de salida. El codificador de visión ha sido eliminado, por lo que la variante es exclusivamente de texto. El paquete incluye pesos opcionales de borrador (draft) para decodificación especulativa.

Su relevancia radica en que permite ejecutar un modelo MoE de gran escala en una única GPU de consumo (RTX 5090 de 32 GB) apoyándose en memoria de sistema (249 GiB de RAM en las pruebas del autor), con tiempos de primer token de 753 ms y velocidades de decodificación de 46,5 tokens/s en carga de chat. No obstante, requiere el runtime Vok CLI 0.3.6 o superior y no es cargable directamente con Transformers, vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), 384 expertos enrutados por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ejemplo de ejecución con --context 16384) |
| Tipos de cuantizacion | Precisión mixta: 2 bits en expertos enrutados, FP4 en pesos seleccionados, FP8 en cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Vok; dos ficheros de nivel superior, 150,1 GB y 202,8 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura mixture-of-experts con 384 expertos enrutados por capa según la model card de la conversión. La variante GizStack mantiene todos los expertos del modelo original y aplica una cuantización de precisión mixta: 2 bits para los pesos de los expertos enrutados, FP4 para otros pesos seleccionados y FP8 para la cabeza de salida. La cuantización es por tensor, de modo que la precisión varía según el tensor concreto. El codificador de visión del modelo original se ha omitido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La conversión incluye pesos opcionales de borrador (4,0 GB adicionales) para decodificación especulativa, aunque en las pruebas del autor la decodificación especulativa con hasta cuatro tokens de borrador redujo el rendimiento de chat a 32,5 tokens/s, por lo que se recomienda desactivarla en la configuración probada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Generación de código, prosa y salida estructurada en JSON (cargas de trabajo evaluadas por el autor).
- Soporte de decodificación especulativa mediante pesos de borrador opcionales.
- Compatibilidad con clientes OpenAI a través del servidor Vok (`vok serve`).
- Capacidades de visión: no disponibles (el codificador de visión se ha eliminado).
- Tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia conversacional local en una estación de trabajo con una RTX 5090 y gran cantidad de RAM de sistema: el modelo gestiona chat multi-turno con 753 ms de primer token y 46,5 tokens/s en decodificación, adecuado para uso interactivo individual.
- Generación de código en entornos con restricciones de privacidad: al ejecutarse en hardware local sin depender de la nube, permite autocompletado y generación de código (53,5 tokens/s en la carga de código probada) sin enviar datos a terceros.
- Servicio de salida JSON estructurada: la carga de trabajo JSON alcanzó 60,8 tokens/s, lo que lo hace apto para extracción de datos y generación de respuestas estructuradas en pipelines internos.
- Procesamiento por lotes de solicitudes concurrentes: con 32 slots configurados, el servidor mantuvo 84,0 tokens/s de rendimiento agregado con un TTFT mediano de 2.146 ms, útil para tareas de generación masiva en segundo plano.
- Entornos de investigación con presupuesto limitado de VRAM: permite experimentar con un MoE de gran escala (384 expertos por capa) en una GPU de consumo apoyándose en memoria de sistema.
- Integración en herramientas con API compatible con OpenAI: el servidor Vok expone un endpoint compatible que permite conectar clientes existentes sin modificar el código de aplicación.

## Benchmarks y rendimiento

Los datos siguientes son autodeclarados por el autor (VokBench), medidos sobre una RTX 5090 (32 GB, límite de 400 W), PCIe 5.0 ×16, Ryzen 9 9950X y 249 GiB de RAM de sistema, con un servidor en caliente y excluyendo el tiempo de arranque.

Solicitud única:

| Carga | Tokens de entrada | Tokens de salida | TTFT | Decodificación (tokens/s) | Tiempo total |
|---|---:|---:|---:|---:|---:|
| Chat | 53 | 392 | 753 ms | 46,5 | 9,16 s |
| Prosa | 47 | 512 | 596 ms | 51,1 | 10,60 s |
| Código | 42 | 512 | 686 ms | 53,5 | 10,23 s |
| JSON | 57 | 512 | 948 ms | 60,8 | 9,36 s |

Con un prompt de 2.407 tokens de entrada, el primer token llegó en 4,05 s (594 tokens de entrada/s incluyendo la sobrecarga de la petición).

Solicitudes concurrentes de código (`--slots 32 --rows 2048`, 256 tokens de salida por petición):

| Peticiones | Tokens de salida | Tiempo de pared | TTFT mediano | Tokens/s por lote | Tasa por petición |
|---:|---:|---:|---:|---:|---:|
| 2 | 512 | 11,60 s | 938 ms | 44,1 | 22,1 |
| 4 | 1.024 | 17,41 s | 989 ms | 58,8 | 14,7 |
| 8 | 2.048 | 31,45 s | 1.314 ms | 65,1 | 8,1 |
| 32 | 8.064 | 96,00 s | 2.146 ms | 84,0 | 2,6 |

Nota del autor: en la ejecución de 32 peticiones se solapó una operación local de checksum. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 356,9 GB para el paquete completo, más espacio temporal; se recomienda SSD rápido. Los dos ficheros safetensors de nivel superior suman 352,9 GB (150,1 GB y 202,8 GB); los pesos de borrador opcionales añaden 4,0 GB.
- Memoria: el motor utiliza GPU y memoria de sistema de forma conjunta. El requisito mínimo de RAM de sistema no ha sido medido; la configuración probada usó 249 GiB de RAM utilizable.
- GPU recomendada: una RTX 5090 de 32 GB (configuración verificada). Otras configuraciones de hardware no están verificadas para este paquete.
- Cabe en GPU de consumo: sí, en una RTX 5090 con 32 GB de VRAM, siempre que se acompañe de gran cantidad de RAM de sistema.
- Opciones de despliegue: exclusivamente el runtime Vok CLI 0.3.6 o superior con su motor de inferencia correspondiente. Los cargadores estándar Transformers, vLLM y llama.cpp no pueden leer estos pesos directamente.
- Latencia y throughput: 753 ms de TTFT y 46,5 tokens/s en chat; hasta 60,8 tokens/s en JSON; 84,0 tokens/s agregados con 32 peticiones concurrentes (datos autodeclarados del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GizStack | no disponible (MoE, 384 expertos/capa) | no disponible | 46,5-60,8 tokens/s en RTX 5090 (autodeclarado) | MIT | Hugging Face, requiere Vok |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-Vok (rama fp4) | no disponible | no disponible | no disponible | no disponible | Hugging Face (vok-sh) |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores de la misma categoría.

## Limitaciones y advertencias

- Restricción de runtime: solo funciona con Vok CLI 0.3.6 o superior; Transformers, vLLM y llama.cpp no pueden cargar estos pesos directamente.
- Requisito de memoria híbrida: necesita GPU y gran cantidad de RAM de sistema; el mínimo de RAM no está medido y solo se ha verificado una configuración (RTX 5090 + 249 GiB).
- Sin visión: el codificador de visión ha sido eliminado, por lo que no admite entradas de imagen.
- Decodificación especulativa contraproducente: con hasta cuatro tokens de borrador el rendimiento de chat cayó a 32,5 tokens/s; el autor recomienda desactivarla.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Contexto no especificado: la longitud máxima de contexto del modelo no está documentada; el ejemplo de ejecución usa 16.384 tokens.
- Benchmarks autodeclarados: los resultados de rendimiento provienen del propio autor y no han sido verificados de forma independiente; no hay resultados en benchmarks estándar de calidad (MMLU, HumanEval, GSM8K).
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1214 antes de desplegarlo en producción.
- Tamaño de descarga elevado: 356,9 GB más espacio temporal, lo que exige planificación de almacenamiento y ancho de banda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Rama fp4 del paquete Vok: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-Vok/tree/fp4
- Lista de ficheros del paquete Vok: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-Vok/tree/main
- Documentación del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Guía de instalación de Vok: https://vok.sh/download
- Catálogo de releases de Vok: https://vok.sh/api/releases
- Resultados VokBench del modelo: https://bench.vok.sh/models/deepseek-v4.1-flash-1214
- Ejecución de chat: https://bench.vok.sh/runs/run-01a275195e36d61c80fd
- Ejecución de prosa: https://bench.vok.sh/runs/run-01a275195e38d84024cc
- Ejecución de código: https://bench.vok.sh/runs/run-01a275195e39cc66738a
- Ejecución de JSON: https://bench.vok.sh/runs/run-01a275195e3a4ffee220
- Ejecución con prompt largo: https://bench.vok.sh/runs/run-01a275195e3be0e7758d
- Ejecución con decodificación especulativa: https://bench.vok.sh/runs/run-01a275149e1faba9788d
- Ejecución concurrente (2 peticiones): https://bench.vok.sh/runs/run-01a27526086f8489816d
- Ejecución concurrente (4 peticiones): https://bench.vok.sh/runs/run-01a2752608700fa0459f
- Ejecución concurrente (8 peticiones): https://bench.vok.sh/runs/run-01a275260872a0ca98d9
- Ejecución concurrente (32 peticiones): https://bench.vok.sh/runs/run-01a2751f351339d91317
