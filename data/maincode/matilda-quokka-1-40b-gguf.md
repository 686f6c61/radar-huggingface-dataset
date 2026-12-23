# Maincode/Matilda-Quokka-1-40B-GGUF

## Resumen

Matilda Quokka 1 40B es un modelo de razonamiento multimodal desarrollado por Maincode que acepta texto e imagenes como entrada y genera respuestas en texto. Con 39.523.515.648 parametros (aproximadamente 40B), emplea una arquitectura "retrofit-transformer" denominada `quokka`, que combina capas de atencion con un componente recurrente (el modelo mantiene un estado recurrente de 224 MiB por secuencia). El repositorio analizado contiene las cuantizaciones GGUF del modelo base `Maincode/Matilda-Quokka-1-40B`, preparadas para su uso con llama.cpp.

La relevancia de esta publicacion radica en que lleva un modelo de 40B con capacidades de vision y razonamiento a hardware de consumo mediante cuantizacion, con opciones que van desde 14,0 GB (IQ2_M) hasta 42,1 GB (Q8_0), y con un projector de imagen separado (`mmproj`) de 0,93 GB. Ademas, incorpora una cabeza de prediccion para decodificacion especulativa integrada en los propios ficheros GGUF, lo que acelera la generacion sin necesidad de un segundo modelo.

Un caveat importante: la arquitectura `quokka` no esta soportada por llama.cpp estandar, Ollama ni LM Studio; requiere aplicar un parche incluido en el repositorio contra llama.cpp `b13085`, o usar la imagen Docker preconstruida que proporciona el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Retrofit-transformer (`quokka`), con componente recurrente y capa "Relay" en float32 |
| Parametros totales | 39.523.515.648 (~40B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo; el consumo es de ~96 KiB por token de contexto, 3 GiB a 32k) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M; mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); projector de imagen GGUF `mmproj` separado |

## Arquitectura y entrenamiento

El modelo se describe como un "retrofit-transformer" de arquitectura `quokka`, un diseno hibrido que combina atencion con un mecanismo recurrente: el autor indica que cada secuencia necesita 224 MiB de estado recurrente, ademas de ~96 KiB por token de contexto. La capa denominada "Relay" se almacena en float32 en todos los ficheros GGUF. El modelo base es `Maincode/Matilda-Quokka-1-40B`, y esta publicacion contiene unicamente las cuantizaciones GGUF, no los pesos originales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta que el modelo esta orientado al razonamiento (con modo de pensamiento activado por defecto, devuelto como `reasoning_content` y desactivable por peticion) y que cada fichero GGUF de texto incluye una pequena cabeza de prediccion entrenada sobre las propias salidas del modelo, que permite decodificacion especulativa (`--spec-type draft-mtp`) sin cargar un segundo modelo. Las cuantizaciones Q4_K_M y menores se generaron con importance matrix (imatrix).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think), desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Entrada multimodal de imagen y texto: procesa imagenes mediante el projector `mmproj` (F16, 0,93 GB) y responde en texto. Cada imagen consume un token por cada bloque de 32x32 pixeles de la imagen redimensionada.
- Soporte de tool calling / function calling: las llamadas se devuelven como `tool_calls`.
- Compatibilidad con endpoints estilo OpenAI (`/v1/chat/completions`), con contenido `image_url` en base64.
- Conversacional multi-turno mediante plantilla de chat embebida (`--jinja`).
- Decodificacion especulativa integrada mediante cabeza de prediccion MTP incluida en los GGUF de texto.
- Capacidades multilingues: no disponible (no se documentan idiomas).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de productos, documentos) gracias a su ventana de 32k tokens y a la entrada `image_url` compatible con la API de OpenAI, integrándose en backends existentes sin cambios de protocolo.
- Analisis de documentos y capturas en local: con `--image-max-tokens 4096` o hasta 16384 se pueden procesar paginas completas o imagenes grandes; adecuado para extraccion de informacion en entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Asistente de codigo con razonamiento: el modo de pensamiento y el soporte de `tool_calls` permiten integrarlo en pipelines de CI/CD o editores para tareas de generacion y revision de codigo, con la cabeza MTP acelerando la generacion en servidores.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la cuantizacion IQ4_XS (21,5 GB) cabe completa en una GPU de 24 GB con contexto de 32k, lo que permite uso interactivo local con vision.
- Servidores de inferencia en CPU: las variantes Q4_K_M (24,6 GB) y Q4_K_S (22,9 GB) estan pensadas para CPU; el autor recomienda los ficheros Q*_K frente a los IQ en CPU porque estos ultimos decodifican mas lento sin GPU.
- Razonamiento agentico multi-paso: el modo thinking y el soporte de tool calling lo hacen apto para agentes que planifican y ejecutan llamadas a herramientas, con la posibilidad de desactivar el pensamiento por peticion para reducir latencia en pasos simples.
- Clasificacion y descripcion de imagenes por lotes: mediante `llama-mtmd-cli` o `llama-server` con `--mmproj`, se pueden procesar imagenes en scripts de linea de comandos para etiquetado o descripcion automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de calidad de cuantizacion frente a los pesos BF16 (perplejidad en WikiText-2 y porcentaje de coincidencia del token top):

| Fichero | Tamano | Perplejidad vs BF16 | Mismo token top que BF16 | Uso recomendado |
|---|---|---|---|---|
| Q8_0 | 42,1 GB | +0,02% | 98,3% | GPUs de 48 GB+, servidores |
| Q6_K | 32,6 GB | +0,19% | 97,2% | no especificado |
| Q5_K_M | 28,6 GB | +0,64% | 95,8% | GPUs de 32 GB |
| Q4_K_M | 24,6 GB | +0,78% | 94,4% | Solo CPU; mejor calidad 4-bit |
| Q4_K_S | 22,9 GB | +0,93% | 93,8% | Solo CPU, algo mas rapido |
| IQ4_XS | 21,5 GB | +1,48% | 93,8% | GPUs de 24 GB (cabe con contexto 32k) |
| Q3_K_M | 19,8 GB | +4,92% | 89,8% | Solo CPU, mas rapido |
| IQ3_XXS | 16,8 GB | +6,92% | 86,6% | GPUs de 16-20 GB |
| IQ2_M | 14,0 GB | +15,5% | 81,6% | GPUs de 12-16 GB |

La model card incluye ademas una tabla de velocidad (tokens por segundo) con decodificacion especulativa medida en una AMD Instinct MI355X y en CPU EPYC 9575F con 16 hilos, pero los valores concretos quedan truncados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion, desde 14,0 GB (IQ2_M) hasta 42,1 GB (Q8_0), mas 0,93 GB del projector `mmproj` si se usa vision, mas ~96 KiB por token de contexto (3 GiB a 32k) y 224 MiB de estado recurrente por secuencia.
- GPUs recomendadas: el autor indica Q8_0 para GPUs de 48 GB+ (A100 80GB, H100), Q5_K_M para GPUs de 32 GB, IQ4_XS para GPUs de 24 GB (RTX 4090, RTX 3090), IQ3_XXS para GPUs de 16-20 GB e IQ2_M para GPUs de 12-16 GB.
- Cabe en consumer GPU: si, en RTX 4090/3090 con IQ4_XS (21,5 GB) y contexto de 32k; en GPUs de 16 GB con IQ3_XXS; en GPUs de 12 GB con IQ2_M (con perdida notable de calidad, +15,5% de perplejidad).
- Opciones de despliegue: llama.cpp parcheado (compilacion propia con `0001-quokka-architecture.patch` contra `b13085`), imagen Docker preconstruida `maincodehq/matilda-quokka:quokka-1-40b-llama-server-cpu`, y recetas de imagen GPU y build de Ollama contra el llama.cpp parcheado en el repositorio GitHub del autor. llama.cpp estandar, Ollama y LM Studio no funcionan sin el parche (error `unknown model architecture: 'quokka'`).
- Latencia y throughput: el autor publica mediciones de tokens por segundo con y sin decodificacion especulativa (2 tokens de borrador) en MI355X y EPYC 9575F, pero los valores no estan completos en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor frente a otros modelos, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, los modelos de ~40B multimodales con licencia Apache 2.0 y cuantizaciones GGUF para llama.cpp son un nicho reducido; la comparativa detallada con alternativas concretas queda como no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un build parcheado de llama.cpp: llama.cpp estandar, Ollama y LM Studio fallan con `unknown model architecture: 'quokka'`. Esto limita el ecosistema de herramientas disponibles hasta que la arquitectura se integre aguas arriba.
- La cuantizacion IQ2_M degrada la perplejidad un +15,5% y solo conserva el 81,6% de coincidencia en el token top; no es recomendable para tareas sensibles a la precision.
- En CPU sin GPU, los ficheros IQ decodifican mas lento que los Q*_K por el mayor coste computacional por peso.
- El limite por defecto de llama.cpp para imagenes es de 2.116 tokens (aproximadamente 1.470x1.470 pixeles); imagenes mayores se redimensionan salvo que se aumente `--image-max-tokens`, con mayor coste de memoria y tiempo.
- El estado recurrente consume 224 MiB por secuencia, lo que limita el numero de peticiones concurrentes en GPUs con poca memoria.
- La cabeza de prediccion MTP anade 0,26 GB (Q4 y menores) o 0,45 GB (Q5_K_M, Q6_K, Q8_0) cuando se activa.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones de la licencia (atribucion y aviso de cambios).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Maincode/Matilda-Quokka-1-40B-GGUF
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Repositorio GitHub con scripts de build, recetas GPU y build de Ollama: https://github.com/MaincodeHQ/matilda-quokka
- llama.cpp (requiere el parche `llama.cpp/0001-quokka-architecture.patch` incluido en el repositorio): https://github.com/ggml-org/llama.cpp
- Imagen Docker CPU preconstruida: `maincodehq/matilda-quokka:quokka-1-40b-llama-server-cpu`
