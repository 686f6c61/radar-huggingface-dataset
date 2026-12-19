# infosave/Nemotron-Labs-Dory1.0-4B-cmf

## Resumen

Nemotron-Labs Dory 1.0 4B en formato CMF es una cuantizacion del modelo base de NVIDIA `NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16`, publicada por el usuario `infosave` para su uso con `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de machine learning. El modelo original es un transformer recurrente ("looped transformer") de NVIDIA: un bloque recurrente de 40 subcapas se ejecuta varias veces sobre los mismos pesos, de modo que un unico checkpoint puede operar con 1, 2 o 4 pasadas. Esta version cuantizada reduce el peso en disco a entre 2,09 GB (4 bits) y 4,01 GB (8 bits), lo que permite ejecutarlo en GPUs de consumo.

La relevancia de esta publicacion es de infraestructura mas que de modelado: demuestra que un modelo de 4B con razonamiento y llamada a herramientas puede servirse en GPUs NVIDIA (CUDA o Vulkan/DX12), AMD e Intel (Vulkan/DX12), Apple Silicon (Metal) y CPU, con una API HTTP compatible con OpenAI y con memoria de tarjeta grafica estable independientemente de la longitud del prompt. El autor reporta 201 tok/s en una RTX 3090 por CUDA y la lectura de 64 000 tokens en 33 s dentro de 3,8 GB en una RTX 2000 Ada de 16 GB.

Se trata, por tanto, de una ficha de despliegue: el interes esta en la combinacion de cuantizacion agresiva, motor nativo en Rust y una arquitectura recurrente que reduce el coste por token frente a un transformer denso equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (looped transformer): bloque recurrente de 40 subcapas reutilizado en 1, 2 o 4 pasadas |
| Parametros totales | 4B (segun el nombre del modelo; no se detalla el desglose en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 131 072 tokens configurable via `CMF_MAX_SEQ`; valor por defecto 32 768 tokens |
| Tipos de cuantizacion | 4 bits GPTQ (`q4tp`, `q4tp-v2`, fichero turbo) y 8 bits (`q8_2f`) |
| Idiomas soportados | Ingles, ruso, chino |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, etiquetada como `other` en Hugging Face) |
| Formato de pesos | CMF (ficheros unicos para el motor `cortiq`); el modelo base esta en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer recurrente: en lugar de apilar capas independientes, un bloque de 40 subcapas se aplica repetidamente sobre el mismo conjunto de pesos. Un unico checkpoint sirve para 1, 2 o 4 iteraciones del bloque, lo que permite intercambiar calidad por coste computacional en tiempo de inferencia. El fichero `dory-q4tp-v2.cmf` ejecuta dos pasadas sobre cada token; el fichero turbo aplica un mecanismo de enrutado que decide, tras la primera pasada, si reconstruye el estado con una o con dos pasadas, usando dos subespacios PCA aislados para elegir la mejor opcion.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta que el modelo razona con etiquetas think y que soporta llamada a herramientas. La cuantizacion a 4 bits es GPTQ, con dos variantes (`q4tp-v2` y turbo) y una variante de 8 bits (`q8_2f`) mas cercana al original. Las metricas de perplejidad publicadas por el autor son: 13,42 para el BF16 original, 13,44 para `q8_2f`, 13,96 para `q4tp-v2` y 14,22 para el turbo, medidas sobre doce ventanas de 512 tokens del test de wikitext-2.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento (etiquetas think), desactivable con `--no-think` o `enable_thinking: false`.
- Generacion de codigo y matematicas; el autor reporta resultados en GSM8K.
- Soporte de llamada a funciones y herramientas (`tools` en la API de chat completions).
- Razonamiento multi-paso y uso en flujos de agente, segun la model card del modelo base.
- Capacidad multilingue en ingles, ruso y chino.
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) con streaming y dashboard web.
- Concurrencia de conversaciones mediante `CMF_SERVE_SLOTS=N`, cada una con sus propias filas de memoria en la GPU.
- Reutilizacion de contexto: un turno que continua el anterior solo lee lo nuevo.

## Casos de uso

- Asistente de programacion en local: el modelo genera funciones y explicaciones en Rust, Python u otros lenguajes, y puede invocarse con `cortiq run` o a traves de la API compatible con OpenAI. Su tamano de 4B y su cuantizacion a 2,09 GB permiten integrarlo en el flujo de trabajo de un desarrollador sin depender de la nube.
- Atencion al cliente automatizada: con `CMF_MAX_SEQ` configurable hasta 131 072 tokens y memoria de tarjeta plana, el modelo puede mantener conversaciones multi-turno largas sin que el consumo de VRAM crezca con el historial.
- Procesamiento de documentos extensos: el autor documenta la lectura de un documento de 60 000 caracteres (15 277 tokens) en 8,3-9,4 s y respuestas a 79 tok/s en una RTX 2000 Ada, lo que lo hace adecuado para resumen y extraccion sobre informes largos.
- Agente con herramientas en pipelines internos: el soporte de `tools` en `/v1/chat/completions` permite conectar el modelo a funciones de negocio (consultas a bases de datos, APIs internas) y encadenar varios pasos de razonamiento.
- Despliegue en hardware heterogeneo: al ejecutarse sobre CUDA, Vulkan/DX12, Metal y CPU, es viable en estaciones de trabajo con GPU AMD o Intel, portatiles Apple Silicon y servidores sin GPU dedicada, algo poco comun en modelos de esta categoria.
- Servicio multi-cliente en una sola GPU: con `CMF_SERVE_SLOTS=N` se atienden varias conversaciones simultaneas en una misma tarjeta, util para equipos pequenos o entornos de pruebas.
- Evaluacion de arquitecturas recurrentes: investigadores pueden comparar el comportamiento del modelo con 1, 2 o 4 pasadas del bloque recurrente usando los distintos ficheros cuantizados, sin necesidad de reentrenar.

## Benchmarks y rendimiento

| Metrica | BF16 original | `q8_2f` | `q4tp-v2` | `dory-turbo` |
|---|---:|---:|---:|---:|
| Perplejidad wikitext-2 (12 ventanas de 512 tokens) | 13,42 | 13,44 | 13,96 | 14,22 |
| GSM8K (60 preguntas, respuesta directa, greedy) | no disponible | 51 | 53 | 52 |

Rendimiento de inferencia reportado por el autor:

| Escenario | Hardware | Resultado |
|---|---|---|
| Generacion con fichero turbo | RTX 3090, CUDA | 201 tok/s |
| Lectura de prompt de 64 000 tokens | RTX 3090, CUDA | 33 s |
| Lectura de prompt de 64 000 tokens | RTX 2000 Ada 16 GB, CUDA | 33 s, maximo 3,8 GB de VRAM |
| Documento de 60 000 caracteres (15 277 tokens) | RTX 2000 Ada 16 GB, CUDA | 8,3-9,4 s de lectura, 79 tok/s de respuesta, 3,77 GB |
| Mismo documento por Vulkan | RTX 2000 Ada 16 GB | 66 s de lectura, 55 tok/s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1 GB para los ficheros de 4 bits (`dory-turbo.cmf` y `dory-q4tp-v2.cmf`) y 4,0 GB para el de 8 bits (`dory-q8_2f.cmf`), segun el tamano de los ficheros.
- GPU recomendadas: NVIDIA con CUDA (se menciona una RTX 3090 y una RTX 2000 Ada de 16 GB); tambien funciona por Vulkan/DX12 en NVIDIA, AMD e Intel, y por Metal en Apple Silicon.
- Cabe en GPU de consumo: si, con 4 bits cabe en tarjetas de 4 GB o mas; el autor demuestra ejecucion estable en una RTX 2000 Ada de 16 GB con un maximo de 3,77 GB usados incluso con prompts largos.
- Opciones de despliegue: motor `cortiq` (binario Rust, `cortiq-cli` desde crates.io, compilacion con `--features cuda` para NVIDIA), modo servidor `cortiq serve` con API compatible con OpenAI y dashboard web. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 201 tok/s en RTX 3090 por CUDA; 79 tok/s de respuesta y 8,3-9,4 s de lectura de 15 277 tokens en RTX 2000 Ada por CUDA; 55 tok/s y 66 s de lectura por Vulkan en la misma tarjeta.
- Requisitos de software: `cortiq` 0.8.57 o superior (0.8.72 o superior para el backend CUDA); en tiempo de ejecucion, `libnvrtc` y `libcublas` 12.x del toolkit de CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs Dory 1.0 4B CMF (este) | 4B | Hasta 131 072 tokens (32 768 por defecto) | CMF / cortiq | OpenMDW 1.1 | Hugging Face (`infosave`) |
| NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | 4B | no disponible en la informacion | BF16 | OpenMDW 1.1 (modelo base) | Hugging Face (`nvidia`) |
| Alternativas de 4B cuantizadas en GGUF | 4B | no disponible | GGUF / llama.cpp | variable | Hugging Face |

La informacion proporcionada no incluye datos de benchmarks de modelos de terceros, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria. La comparativa relevante dentro de la propia familia es entre los tres ficheros cuantizados: `q8_2f` es el mas fiel al original (perplejidad 13,44 frente a 13,42), mientras que `dory-turbo` es el mas rapido y el que aplica enrutado adaptativo, con un coste de perplejidad de 0,8 puntos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; el modelo base es de NVIDIA y la cuantizacion no anade filtros.
- Riesgo de alucinacion propio de un modelo de 4B: los resultados de GSM8K (51-53 sobre 60 preguntas) indican una tasa de error apreciable en razonamiento matematico.
- Cobertura linguistica limitada a ingles, ruso y chino; no se declara soporte de castellano.
- La licencia OpenMDW 1.1 (`other`) debe revisarse antes de uso comercial; no se detallan en la informacion disponible las restricciones concretas.
- El formato CMF solo es utilizable con el motor `cortiq`; no hay conversion documentada a GGUF, safetensors ni otros formatos.
- El servidor `cortiq serve` no comprueba clave de API y escucha en todas las interfaces por defecto; debe restringirse con `--host 127.0.0.1` o un proxy delante.
- El modo pensamiento esta activado por defecto y consume tokens adicionales; sin `--no-think` o `enable_thinking: false` hay que aumentar `max_tokens`.
- En turnos que continuan una conversacion tras el "sello" de un documento largo, el modelo relee la conversacion completa, lo que incrementa la latencia.
- El backend CUDA requiere `libnvrtc` y `libcublas` 12.x en tiempo de ejecucion; el rendimiento por Vulkan es notablemente inferior (66 s frente a 8,3-9,4 s en la lectura del documento de prueba).
- El repositorio ocupa 10,3 GB, muy por encima del tamano de los ficheros individuales, por lo que conviene descargar solo el fichero necesario con `hf download`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Nemotron-Labs-Dory1.0-4B-cmf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Repositorio del motor CMF / cortiq: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
