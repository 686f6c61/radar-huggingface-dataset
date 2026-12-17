# loom-draft/bartowski-Llama-3.3-70B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue para AMD Loom (formato `.loom`) generado a partir del checkpoint GGUF `Llama-3.3-70B-Instruct-Q4_K_M.gguf` de bartowski. Lo publica el usuario `loom-draft` y lo produce la herramienta `loom-port`, que compila los programas Loom sin intervención de un LLM en el bucle. El modelo subyacente es Llama 3.3 70B Instruct de Meta, en su variante cuantizada Q4_K_M.

El interés del paquete es de infraestructura: permite ejecutar el modelo sobre GPUs AMD (en concreto la APU Ryzen AI Max+ 395 "Strix Halo", gfx1151) mediante `loom-serve` o Lemonade, con una API compatible con OpenAI. Es un artefacto en estado de borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y que las mediciones de rendimiento y las compuertas de corrección no se han vuelto a medir.

Dado que el checkpoint base es Llama 3.3 70B Instruct, las capacidades del modelo son las de este (generación de texto, razonamiento, código, tool calling), mientras que las restricciones prácticas vienen impuestas por el runtime Loom y por la cuantización Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3 70B Instruct), empaquetado como programas `.loom` |
| Parametros totales | 70B (heredados del checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el modelo base soporta 128.000 |
| Tipos de cuantizacion | Q4_K_M (GGUF de bartowski, empaquetado en `weights.loom`) |
| Idiomas soportados | No disponibles en la ficha (el modelo base es multilingüe) |
| Licencia | MIT (etiqueta del repositorio); el modelo base tiene licencia Llama 3.3 Community License |
| Formato de pesos | GGUF empaquetado en formato `.loom` (`program/*.loom`, `weights.loom`) |
| Concurrencia | 1 petición simultánea |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no aporta entrenamiento propio: es una recompilación del checkpoint `Llama-3.3-70B-Instruct-Q4_K_M.gguf` de bartowski (commit `b6c5c9f`) a programas Loom mediante `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e`. Los ficheros generados son `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` y `info.json`. La arquitectura del modelo subyacente es un transformer decoder-only de 70.000 millones de parámetros con atención por grupos (GQA) y ventana de contexto nativa de 128.000 tokens, entrenado por Meta con datos multilingües y ajustado con instrucciones y preferencias (RLHF/DPO); la ficha no detalla cifras de tokens de entrenamiento.

La innovación técnica relevante está en la capa de ejecución: Loom compila kernels específicos para la GPU AMD y expone el modelo a través de un servidor compatible con OpenAI, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (memoria reservada por adelantado). El autor indica que la decodificación especulativa, el razonamiento con esfuerzo configurable, la entrada de imagen y la entrada/salida de audio no son aplicables en este paquete.

## Capacidades

- Generación de texto y razonamiento conversacional (heredados de Llama 3.3 70B Instruct).
- Generación de código y matemáticas, con calidad de modelo de 70B en Q4_K_M.
- Tool calling: estado "no determinado" en la tabla de características del paquete; existe una compuerta `agent` para probar bucles multi-turno de llamadas a herramientas, pero no hay medición registrada.
- Agentes y razonamiento multi-paso: soportado por el modelo base, sujeto a las limitaciones del runtime (1 petición concurrente, 4.096 tokens de salida).
- Capacidades multilingües: el modelo base es multilingüe; la ficha no declara idiomas concretos.
- Modo de razonamiento y esfuerzo de razonamiento: no aplicable en este paquete.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen y audio: no aplicable en este paquete.
- API HTTP compatible con OpenAI (`/v1/chat/completions`).
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "no determinado".

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: ejecutar Llama 3.3 70B en cuantización Q4_K_M sobre una Ryzen AI Max+ 395 mediante `loom-serve`, útil para prototipos de IA local en hardware AMD sin GPU NVIDIA.
- Servidor de chat compatible con OpenAI: sustituir un endpoint OpenAI por `http://127.0.0.1:8080/v1/chat/completions` en aplicaciones existentes, con 1 petición concurrente y hasta 4.096 tokens de salida.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye compuertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Generación de código asistida en local: el modelo base rinde bien en tareas de programación; con Q4_K_M cabe en memoria unificada de APU, adecuado para autocompletado y revisión de código sin salida a la nube.
- Procesamiento de documentos largos: el preset admite 40.960 tokens de contexto por petición, suficiente para resumir o consultar contratos, informes o documentación técnica de decenas de miles de palabras.
- Investigación sobre runtimes alternativos: el paquete sirve como caso de estudio de compilación de modelos GGUF a programas específicos de GPU y de verificación de corrección numérica frente a llama.cpp.
- Integración con Lemonade: `lemonade pull loom-draft/bartowski-Llama-3.3-70B-Instruct-loom` permite desplegar el paquete desde el gestor de Lemonade, aunque el autor advierte de que la versión publicada todavía no puede servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del autor indica explícitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las compuertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) carecen de ejecución registrada.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint Q4_K_M de un modelo de 70B ocupa del orden de 40 GB de pesos; el paquete está orientado a memoria unificada de APU AMD (Ryzen AI Max+ 395 "Strix Halo", gfx1151), no a VRAM dedicada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151) es el objetivo declarado; no se documentan otras GPU AMD ni NVIDIA.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos en Q4_K_M; requiere memoria unificada o varias GPU.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilación desde el commit `c78994a957` de loom-port) y Lemonade; la API es compatible con OpenAI.
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones para este paquete.
- Nota de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/bartowski-Llama-3.3-70B-Instruct-loom | 70B | 40.960 (preset Loom) | `.loom` (GGUF Q4_K_M empaquetado) | MIT (repo); Llama 3.3 Community License (base) | Runtime AMD Loom, estado borrador, sin mediciones |
| bartowski/Llama-3.3-70B-Instruct-GGUF | 70B | 128.000 (modelo base) | GGUF | Llama 3.3 Community License | Checkpoint de origen; ejecutable con llama.cpp |
| Llama-3.3-70B-Instruct (Meta) | 70B | 128.000 | safetensors | Llama 3.3 Community License | Modelo original en precisión completa |
| llama.cpp (runtime) | No aplica | Configurable | GGUF | MIT | Referencia de corrección usada por las compuertas del paquete |

La comparativa relevante es de runtime, no de modelo: el paquete Loom y llama.cpp ejecutan el mismo GGUF, y las compuertas del paquete están diseñadas para verificar que la salida de Loom coincide con la de llama.cpp.

## Limitaciones y advertencias

- Estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; se requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Sin mediciones: rendimiento y compuertas de corrección no re-medidos en Strix Halo; no hay evidencia publicada de que la salida coincida con llama.cpp.
- Tool calling y muestreo sin determinar: la tabla de características marca ambos como "no determinado".
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens, lo que restringe cargas de producción con múltiples usuarios.
- Contexto efectivo de 40.960 tokens por petición, inferior a los 128.000 del modelo base.
- Licencia: el repositorio declara MIT, pero el modelo base está sujeto a la Llama 3.3 Community License; conviene revisar las condiciones de uso comercial de la licencia de Meta antes de desplegar en producción.
- Cuantización Q4_K_M: pérdida de precisión respecto al modelo en precisión completa, con mayor riesgo de alucinación en tareas de razonamiento largo o matemáticas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo ni de seguridad en esta ficha.
- El paquete no incluye visión, audio, decodificación especulativa ni modo de razonamiento.
- El tamaño del repositorio se lista como 0,0 GB, lo que sugiere que los pesos pueden no estar presentes o no estar medidos en la ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Llama-3.3-70B-Instruct-loom
- Checkpoint base: https://huggingface.co/bartowski/Llama-3.3-70B-Instruct-GGUF
- Herramienta de portado: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
