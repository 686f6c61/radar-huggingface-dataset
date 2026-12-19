# infosave/Spark-X2.6-4B-turbo-cmf

## Resumen

Spark-X2.6-4B-turbo-cmf es una cuantizacion de 4 bits del modelo base Spark-X2.6-4B (desarrollado por XHToken) empaquetada en el formato CMF (Cortiq Model File) por el usuario infosave. El objetivo del paquete es resolver un problema concreto de inferencia en contexto largo: mantener acotada la memoria de dispositivo y la velocidad de decodificacion cuando el prompt crece hasta decenas de miles de tokens, algo que en transformers estandar degrada de forma pronunciada.

El modelo base tiene 4B de parametros y 36 capas, de las cuales 27 usan sliding-window attention de 512 filas y 9 usan atencion completa. La cuantizacion q4tp ocupa unos 2,16 GB de pesos y se ejecuta mediante `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de ML, con soporte para Metal, Vulkan, DX12 y CPU.

Su relevancia actual radica en que demuestra una via practica para servir modelos de 4B con ventanas de hasta 131 072 tokens en GPUs consumer y en portatiles Apple Silicon, con un coste de memoria que no crece linealmente con la longitud del prompt y con preservacion exacta de cadenas criticas (contrasenas, codigos) mediante un mecanismo de filas exactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida: 27 capas de sliding-window attention (512 filas) y 9 capas de atencion completa |
| Parametros totales | 4B (modelo base Spark-X2.6-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131 072 tokens con `CMF_MAX_SEQ=131072`; limite por defecto de 32 768 tokens |
| Tipos de cuantizacion | q4tp (4 bits) empaquetado en CMF |
| Idiomas soportados | Multilingue; ingles (en), chino (zh) y ruso (ru) declarados explicitamente |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (Cortiq Model File), un unico archivo `spark-x2.6-4b-q4tp-turbo.cmf` |
| Tamano del repositorio | 6,3 GB (incluye assets); pesos del modelo: 2,16 GB |
| Libreria de inferencia | cortiq (Rust), version 0.8.64 o superior |
| Modelo base | XHToken/Spark-X2.6-4B |

## Arquitectura y entrenamiento

El modelo base Spark-X2.6-4B emplea una arquitectura transformer de 36 capas con atencion hibrida: 27 capas operan con sliding-window attention de 512 filas (ventana fija que no crece con el prompt) y 9 capas mantienen atencion completa. Sobre esa base, el paquete turbo-cmf introduce dos mecanismos propios del formato CMF descritos en la model card:

- **Campo lejano (far field) con techo fijo**: las 9 capas de atencion completa leen exactamente las primeras 8192 filas del prompt en el dispositivo; las claves y valores de filas posteriores se descargan a RAM a medida que se leen. Antes de las ultimas 512 filas, el campo lejano se construye capa a capa a partir de esas claves y valores, conservando las primeras 4 filas y las ultimas 1800 exactas, y representando el resto mediante 32 landmarks por cabeza. El resultado es que la memoria de dispositivo y el coste por token dejan de crecer con la longitud del texto. El autor cita la solicitud de patente No. 19/738,763.
- **Filas exactas**: cada fila se puntua segun lo que hacen con ella las capas y las 248 mejores se mantienen exactas, de modo que una pregunta al final del prompt puede leerlas antes de responder. Esto evita la perdida de contrasenas y codigos que sufre un campo lejano puro.

Para prompts por debajo de 8192 tokens se ejecuta atencion exacta, igual que en el archivo estandar. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en contexto largo, con ventana configurable hasta 131 072 tokens.
- Razonamiento multi-paso y modo de pensamiento, desactivable con el flag `--no-think` en la CLI (etiquetas think del modelo base).
- Tool calling / function calling, declarado en los tags del repositorio.
- Capacidades multilingues en ingles, chino y ruso.
- Preservacion exacta de cadenas criticas (contrasenas, codigos) dentro de prompts largos gracias al mecanismo de filas exactas.
- Ejecucion en Metal, Vulkan, DX12 y CPU mediante el motor cortiq.
- Servidor compatible con la API de OpenAI (`cortiq serve`), con impresion de velocidad de prompt y decodificacion por peticion.
- Aceleracion opcional en Apple Neural Engine para los FFN del prompt (`CMF_ANE=1`).

## Casos de uso

- **Analisis de documentos largos en portatil**: procesar informes, contratos o expedientes de decenas de miles de tokens con una ventana de hasta 131 072 tokens y un consumo de memoria acotado (2,85 GB de footprint tras un prompt de 14 000 tokens en un MacBook Air M4), lo que permite trabajar sin GPU dedicada.
- **Atencion al cliente automatizada**: conversaciones multi-turno con historial extenso; el modelo mantiene 33 tok/s de decodificacion incluso con prompts de 64 000 tokens, evitando la degradacion tipica de otros motores en ese regimen.
- **Extraccion fiable de credenciales y codigos**: casos en los que el prompt contiene contrasenas, tokens o identificadores que deben reproducirse literalmente; el mecanismo de filas exactas conserva las 248 filas mas relevantes sin perdida.
- **Servidor de inferencia local compatible con OpenAI**: desplegar `cortiq serve` en una estacion de trabajo o en un portatil para integrar el modelo en aplicaciones existentes que ya hablan el protocolo de OpenAI, sin Python ni frameworks de ML.
- **Pipelines de agentes con tool calling**: usar el soporte de function calling para orquestar herramientas en flujos multi-paso donde el contexto acumulado crece rapidamente y la memoria de dispositivo es limitada.
- **Procesamiento multilingue en ingles, chino y ruso**: tareas de traduccion, resumen o clasificacion en esos tres idiomas con un unico modelo de 4B y licencia Apache-2.0.
- **Inferencia en GPUs consumer de gama media**: con 4,2 GB de VRAM en una RTX 2000 Ada a 64 000 tokens (frente a 7,9 GB del archivo estandar), el modelo cabe en tarjetas de 8 GB o menos.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de velocidad y memoria, no benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de calidad en la informacion disponible.

Rendimiento en MacBook Air M4 (GPU de 10 nucleos, 24 GB, sin ventilador), 96 tokens greedy tras cada prompt:

| Prompt (tokens) | Primer token, s (turbo) | Decodificacion, tok/s (turbo) | Decodificacion, tok/s (mlx-lm) | Decodificacion, tok/s (llama.cpp) |
|---:|---:|---:|---:|---:|
| 2 000 | 6,5 | 36,3 | 36,4 | 28,8 |
| 14 000 | 56,4 | 33,0 | 30,9 | 22,3 |
| 32 000 | 131,2 | 33,1 | 20,8 | 15,0 |
| 64 000 | 262,1 | 33,5 | 12,6 | 8,8 |

Con `CMF_ANE=1`, el primer token de un prompt de 14 000 tokens baja de 54,8 s a 33,6 s en el mismo equipo.

Memoria tras el prompt en MacBook Air M4 (footprint / residente, GB):

| Prompt | turbo | mlx-lm 4-bit | llama.cpp Q4_K_M |
|---|---:|---:|---:|
| 2 000 tokens | 1,20 / 3,05 | 3,74 / 2,40 | 0,33 / 3,61 |
| 14 000 tokens | 2,85 / 4,70 | 5,09 / 2,43 | 0,83 / 4,11 |

En RTX 2000 Ada con un prompt de 64 000 tokens: 56,2 tok/s de decodificacion y 4,2 GB de VRAM, frente a 18,5 tok/s y 7,9 GB del archivo estandar.

## Requisitos de hardware

- **VRAM estimada**: 4,2 GB en una RTX 2000 Ada con prompt de 64 000 tokens; 2,16 GB de pesos en disco. En MacBook Air M4, footprint de 2,85 GB tras 14 000 tokens.
- **GPU recomendadas**: RTX 2000 Ada (medicion oficial), cualquier GPU con 8 GB o mas de VRAM para contexto largo; en Apple Silicon, chips M-series con Metal.
- **GPU consumer**: cabe en tarjetas de 8 GB o menos gracias al techo fijo de memoria; el autor demuestra ejecucion en un MacBook Air M4 de 24 GB sin ventilador.
- **Opciones de despliegue**: `cortiq` (CLI y servidor compatible con OpenAI), con backends Metal, Vulkan, DX12 y CPU. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este archivo CMF.
- **Latencia y throughput**: 33 tok/s estables de decodificacion hasta 64 000 tokens en MacBook Air M4; 56,2 tok/s en RTX 2000 Ada a 64 000 tokens. Primer token de 262,1 s para un prompt de 64 000 tokens en M4.
- **Requisitos de software**: cortiq 0.8.64 o superior; `CMF_MAX_SEQ=131072` para levantar el limite por defecto de 32 768 tokens; `CMF_ANE=1` opcional en Mac para acelerar los FFN del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento a 64k (M4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-turbo-cmf | 4B (q4tp) | 131 072 | 33,5 tok/s, 262 s primer token | Apache-2.0 | CMF, cortiq |
| Spark-X2.6-4B-cmf (estandar) | 4B (q4) | 131 072 | 24,5 tok/s, 426 s primer token | Apache-2.0 | CMF, cortiq |
| Spark-X2.6-4B en mlx-lm 4-bit | 4B | no disponible | 12,6 tok/s, 352 s primer token | Apache-2.0 (modelo base) | MLX |
| Spark-X2.6-4B en llama.cpp Q4_K_M | 4B | no disponible | 8,8 tok/s, 494 s primer token | Apache-2.0 (modelo base) | GGUF |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados miden velocidad y memoria, no calidad de generacion; no hay datos de MMLU, HumanEval ni GSM8K para evaluar la precision del modelo.
- El mecanismo de campo lejano comprime el contexto remoto a 32 landmarks por cabeza, por lo que la informacion mas alla de las primeras 4 y ultimas 1800 filas (y fuera de las 248 filas exactas) se representa de forma aproximada.
- La preservacion exacta de cadenas criticas esta limitada a 248 filas; prompts con mas de 248 cadenas sensibles podrian perder alguna.
- El modelo esta atado al motor `cortiq` y al formato CMF: no es directamente utilizable con transformers, vLLM, llama.cpp ni Ollama sin conversion.
- El limite por defecto es de 32 768 tokens; es necesario configurar `CMF_MAX_SEQ` para contextos mayores.
- Los idiomas declarados son ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan los datos de entrenamiento del modelo base ni posibles sesgos heredados de ellos.
- La aceleracion con `CMF_ANE=1` solo aplica a Apple Silicon y unicamente a la fase de prompt, no a la decodificacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Spark-X2.6-4B-turbo-cmf
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Archivo estandar (sin turbo): https://huggingface.co/infosave/Spark-X2.6-4B-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Pagina del autor en Hugging Face: https://huggingface.co/infosave
- mlx-lm: https://github.com/ml-explore/mlx-lm
