# bogdan-radulescu/qwen4-35B-A3B-asym-GGUF

## Resumen

Qwen4-35B-A3B-asym-GGUF es una cuantizacion asimetrica en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario independiente bogdan-radulescu. El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, con 256 expertos enrutados por capa de los cuales se activan 8 por token, y una arquitectura que incluye un bloque de prediccion multi-token (MTP) y una tabla de busqueda n-gram (PLE) de 11,5 GB.

La innovacion de esta publicacion no reside en el modelo base sino en la estrategia de cuantizacion: en lugar de comprimir mas los mismos expertos, parte de la cuantizacion UD-IQ2_XXS de Unsloth (unos 2,3 bits por peso), elimina los 32 expertos menos utilizados de cada capa (de 256 a 224) mediante un recorte a nivel de byte y conserva el resto sin recuantizar. El resultado ocupa 10,2 GB en memoria (frente a los 10,8 GB de UD-IQ1_M) y mantiene una fidelidad superior al modelo completo en rumano y codigo, a costa de una ligera perdida en ingles.

Es relevante para desarrolladores que necesitan ejecutar un modelo de clase 35B en hardware con memoria limitada, como un portatil con GPU integrada y unos 11 GB de memoria grafica utilizable. El modelo esta orientado a ingles, rumano y codigo, y su autoria lo vincula al proyecto Fono, una herramienta de inferencia multilingue con el rumano como idioma de primera clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con bloque MTP y tabla de busqueda n-gram (PLE) |
| Parametros totales | 51.488.912.512 (dato de safetensors del modelo base) |
| Parametros activos | 8 expertos enrutados por token de 256 por capa (antes del recorte a 224) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS (expertos); Q4_K a Q8_0, BF16, F32 (atencion, shared experts, normas); IQ4_NL (tabla n-gram) |
| Idiomas soportados | en, ro |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa y 8 activos por token, lo que da lugar a una relacion entre parametros totales (unos 51,5 mil millones) y parametros activos muy favorable para la inferencia. Incluye ademas un bloque de prediccion multi-token (MTP) y una tabla de busqueda n-gram (PLE) de 11,5 GB que se mapea en memoria y se lee por filas, por lo que no necesita residir completa en RAM ni en VRAM.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). La publicacion se limita al proceso de cuantizacion: parte de los expertos enrutados de UD-IQ2_XXS de Unsloth, elimina los 32 expertos menos utilizados de cada capa (256 a 224) y recorta el router en consecuencia, sin recuantizar ningun tensor. La seleccion de expertos se basa en cuatro matrices de importancia (tres publicas de mradermacher, pcuenq y Unsloth, y una propia calculada sobre texto rumano de Wikipedia y literatura), de modo que un experto se conserva si es relevante para cualquiera de esos dominios. Los 32 expertos eliminados por capa gestionaban entre el 1,4 % y el 2,9 % del enrutamiento en los conjuntos publicos y el 0,6 % en rumano. Tambien se elimina el bloque MTP.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline declarado como image-text-to-text.
- Razonamiento y resolucion de problemas, incluidos problemas verbales con respuesta numerica en rumano.
- Generacion y comprobacion de codigo (tareas de programacion en Python evaluadas con tests ocultos).
- Restauracion de diacriticos en rumano (tarea de normalizacion de texto).
- Soporte multilingue limitado a ingles y rumano.
- Capacidad multimodal de entrada imagen-texto segun el pipeline declarado del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking y otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en portatiles con GPU integrada: el modelo cabe en unos 11 GB de memoria grafica utilizable, lo que permite ejecutar un modelo de clase 35B en un Intel i7-1255U con Iris Xe y 16 GB de RAM, medido a 7,3 tok/s de generacion en Vulkan.
- Procesamiento de texto en rumano: la cuantizacion preserva mejor la fidelidad en rumano que alternativas del mismo tamano (divergencia KL de 0,357 frente a 0,459 de UD-IQ1_M), lo que la hace adecuada para tareas de generacion y normalizacion en ese idioma.
- Restauracion de diacriticos: util para limpiar corpus de texto rumano sin diacriticos, con una precision de palabra de 0,975 en la evaluacion realizada.
- Asistencia a la programacion en entornos con recursos limitados: obtuvo 26 de 30 problemas de codigo resueltos, adecuado para autocompletado y revision en editores locales.
- Razonamiento numerico y problemas verbales: resolvio 12 de 16 problemas verbales en rumano, apropiado para tutoria o generacion de ejercicios.
- Prototipado y experimentacion con modelos MoE: el recorte de expertos y la tabla n-gram mapeada en memoria permiten estudiar el equilibrio entre tamano y calidad en hardware de gama baja.
- Despliegue en entornos con restricciones de memoria: los 11,5 GB de tabla n-gram no necesitan cargarse en RAM ni VRAM, lo que reduce el requisito efectivo a 10,2 GB.

## Benchmarks y rendimiento

Divergencia KL y acuerdo de token superior frente a la referencia Q8_0, sobre texto no usado en la calibracion (14 fragmentos de 512 tokens por idioma):

| Cuantizacion | Memoria | Ingles | Rumano | Codigo |
|---|---:|---|---|---|
| Unsloth UD-IQ2_XXS (original) | 11,9 GB | 0,244 / 80,3 % | 0,353 / 75,7 % | 0,216 / 90,4 % |
| Esta publicacion | 10,2 GB | 0,283 / 79,1 % | 0,357 / 76,6 % | 0,227 / 89,7 % |
| Unsloth UD-IQ1_M (original) | 10,8 GB | 0,284 / 78,0 % | 0,459 / 74,5 % | 0,259 / 89,2 % |
| Unsloth UD-IQ1_S (original) | 9,8 GB | 0,364 / 75,7 % | 0,526 / 72,5 % | 0,304 / 88,0 % |

Tareas objetivas a temperatura 0:

| Cuantizacion | Codigo | Diacriticos rumanos | Razonamiento rumano |
|---|---|---|---|
| Esta publicacion | 26 / 30 | 0,975 | 12 / 16 |
| Unsloth UD-IQ1_M | 27 / 30 | 0,980 | 10 / 16 |

Velocidad con llama-bench (prompt de 512 tokens, 128 tokens generados), medida en Intel i7-1255U con Iris Xe y 16 GB de RAM, llama.cpp b13004: 70,6 tok/s de prompt y 7,3 tok/s de generacion en Vulkan para esta publicacion, frente a 70,4 / 7,3 de UD-IQ1_M.

## Requisitos de hardware

- VRAM estimada: 10,2 GB de pesos efectivos en memoria; la tabla n-gram de 11,5 GB se mapea en memoria y no requiere residir en VRAM ni RAM.
- GPU recomendadas: el autor lo valida en una GPU integrada Intel Iris Xe con unos 11 GB de memoria grafica utilizable; no se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun la validacion del autor en hardware integrado con 11 GB; no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: llama.cpp (version b13004 usada en las mediciones); compatibilidad con otros motores no disponible.
- Latencia y throughput: 70,6 tok/s de prompt y 7,3 tok/s de generacion en Vulkan (Iris Xe); en CPU con 10 hilos los datos de velocidad quedan truncados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Memoria | Rumano (KL) | Codigo (KL) | Ingles (KL) | Licencia |
|---|---:|---|---|---|---|
| Esta publicacion | 10,2 GB | 0,357 | 0,227 | 0,283 | apache-2.0 |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,353 | 0,216 | 0,244 | apache-2.0 |
| Unsloth UD-IQ1_M | 10,8 GB | 0,459 | 0,259 | 0,284 | apache-2.0 |
| Unsloth UD-IQ1_S | 9,8 GB | 0,526 | 0,304 | 0,364 | apache-2.0 |

Frente a UD-IQ1_M, la alternativa mas cercana en tamano, esta publicacion reduce la divergencia un 22 % en rumano y un 12 % en codigo, mantiene el ingles y mejora el acuerdo de token en los tres idiomas. Frente a su modelo padre UD-IQ2_XXS, sacrifica algo de ingles (0,244 a 0,283) a cambio de 1,7 GB menos de memoria.

## Limitaciones y advertencias

- Perdida de fidelidad en ingles respecto al modelo padre UD-IQ2_XXS: si se dispone de memoria suficiente, el padre es mejor modelo para ingles.
- El recorte de 32 expertos por capa puede degradar dominios poco representados en las matrices de importancia empleadas; la seleccion se optimizo para ingles, rumano y codigo.
- Idiomas soportados limitados a ingles y rumano; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a la cuantizacion agresiva a 2 bits en los expertos enrutados; la divergencia KL frente al modelo completo es medible y no nula.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su proceso de entrenamiento y alineamiento.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Publicacion con 0 descargas y 0 likes en el momento de la consulta; no cuenta con validacion de la comunidad.
- Las mediciones de velocidad y calidad se realizaron en un unico equipo (Intel i7-1255U, Iris Xe, 16 GB RAM) con una version concreta de llama.cpp, por lo que la reproducibilidad en otro hardware no esta garantizada.
- El bloque MTP se ha eliminado, lo que puede afectar a funcionalidades que dependan de prediccion multi-token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bogdan-radulescu/qwen4-35B-A3B-asym-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto Fono: https://github.com/bogdanr/fono
