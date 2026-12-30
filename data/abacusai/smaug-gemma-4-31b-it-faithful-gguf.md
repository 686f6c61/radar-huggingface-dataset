# abacusai/Smaug-gemma-4-31B-it-faithful-GGUF

## Resumen

Smaug-gemma-4-31B-it-faithful-GGUF es la distribucion en formato GGUF del modelo Smaug-gemma-4-31B-it-faithful, desarrollado por Abacus.AI. El modelo base es `google/gemma-4-31B-it` al que se le ha fusionado un DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activacion que modifica el comportamiento del modelo sin necesidad de fine-tuning, adaptadores ni prompt de sistema. Esta variante GGUF esta pensada para su uso en llama.cpp, Ollama y LM Studio.

La propuesta tecnica del autor se centra en la reduccion de alucinaciones: segun la model card, la tasa de alucinacion medida con HHEM sobre el conjunto publico de Vectara pasa de un 6,58 % en el modelo sin DIAL a un 0,20 % con el DIAL aplicado, con el modo de razonamiento desactivado. El repositorio incluye cuantizaciones desde IQ4_XS hasta Q8_0, una matriz de importancia (imatrix) generada por el autor y un proyector multimodal F32 para entrada de imagenes.

El modelo cuenta con aproximadamente 30.700 millones de parametros (30,7 B segun metadatos del Hub) y un tamano de repositorio de 117,4 GB repartido entre todas las cuantizaciones. Su relevancia actual radica en que ofrece una ruta directa para desplegar un modelo de 31 B con supuesta fidelidad reducida frente a alucinaciones en hardware de consumo, sin salir del ecosistema GGUF y respetando el objetivo del proyecto original de Abacus.AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de google/gemma-4-31B-it; detalles especificos no disponibles) |
| Parametros totales | ~30,7 mil millones (30.697.345.596 segun metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (referenciado en las instrucciones de despliegue y en el calculo de VRAM de la model card) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponibles (la model card no los detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero proyector multimodal F32 adicional en GGUF |

Tabla de ficheros de cuantizacion, segun la model card:

| Fichero | Cuantizacion | Tamano | VRAM a 32K de contexto |
|---|---|---:|---:|
| `Smaug-gemma-4-31B-it-faithful-IQ4_XS.gguf` | IQ4_XS | 16,74 GB | 20,0 GiB |
| `Smaug-gemma-4-31B-it-faithful-Q4_K_M.gguf` | Q4_K_M | 18,69 GB | 21,8 GiB |
| `Smaug-gemma-4-31B-it-faithful-Q5_K_M.gguf` | Q5_K_M | 21,85 GB | 24,7 GiB |
| `Smaug-gemma-4-31B-it-faithful-Q6_K.gguf` | Q6_K | 25,20 GB | 27,9 GiB |
| `Smaug-gemma-4-31B-it-faithful-Q8_0.gguf` | Q8_0 | 32,64 GB | 34,8 GiB |
| `imatrix.gguf` | matriz de importancia | 0,03 GB | No aplica |
| `mmproj-Smaug-gemma-4-31B-it-faithful-F32.gguf` | proyector multimodal | 2,30 GB | No aplica |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Google Gemma 4 de 31 B en su variante instruct (`-it`), sobre cuyo peso se ha fusionado un DIAL. El DIAL, segun la documentacion del autor, es un fichero que contiene niveles de activacion aplicados en inferencia; actua sobre el comportamiento del modelo sin necesidad de reentrenar pesos ni cargar adaptadores externos. La model card no detalla los hiperparametros exactos del DIAL (donde se inyecta, cuantas capas afecta ni como se optimizo), ni los datos usados para ajustarlo.

No se ha publicado informacion tecnica sobre el proceso de entrenamiento de Gemma 4-31B-it en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO, etc.). Las cuantizaciones incluidas se generaron con llama.cpp build b12969 a partir de los pesos bf16 del modelo principal, usando una matriz de importancia incluida en el repositorio (`imatrix.gguf`, 0,03 GB). La model card indica que cada fichero fue probado en llama-server con razonamiento activo, razonamiento desactivado, una llamada a herramienta y una imagen.

## Capacidades

- Generacion de texto conversacional en modo instruct (`-it`).
- Modo de razonamiento configurable: la model card hace referencia a usar el modelo con razonamiento activado o desactivado, y senala que los resultados de reduccion de alucinacion se obtuvieron con las etiquetas think desactivadas.
- Soporte de llamadas a herramientas (tool calling): la model card menciona que los ficheros fueron validados con una llamada a herramienta.
- Capacidad multimodal de entrada de imagenes: el repositorio incluye un proyector F32 (`mmproj-Smaug-gemma-4-31B-it-faithful-F32.gguf`) que, segun las instrucciones del autor, se carga con `--mmproj` para procesar imagenes.
- Reduccion de alucinaciones cuantificada con HHEM (Vectara): 6,58 % -> 0,20 % con el DIAL aplicado (segun las cifras de la model card; ver limitaciones).
- Capacidad de agente y razonamiento multi-paso: no verificada de forma independiente en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.
- Generacion de codigo y matematicas: no se detalla de forma concreta para esta variante.

## Casos de uso

- Sistemas de respuesta con citas en bases de conocimiento: el modelo, al reducir la tasa de alucinacion con el DIAL fusionado, es candidato para tareas de respuesta extractiva sobre documentos, donde la probabilidad de fabricar contenido afecta a la fiabilidad del sistema.
- Atencion al cliente con verificacion en base a politicas: combinando el modo de razonamiento desactivado (que segun el autor es el ajuste detras de las cifras de fidelidad) con llamadas a herramientas para consultar pedidos, tickets o articulos, se puede construir un asistente multi-turno con contexto de hasta 32.768 tokens.
- Automatizacion de extraccion de datos con imagenes: gracias al proyector multimodal incluido, se puede cargar el mmproj con `--mmproj` para procesar capturas, formularios escaneados o diagramas en entornos locales.
- Despliegue en portatiles y estaciones de trabajo: la cuantizacion IQ4_XS ocupa 16,74 GB de fichero y requiere ~20,0 GiB de VRAM a 32K de contexto con todos los layers en GPU, lo que permite ejecutarlo con Ollama o LM Studio en equipos de 24 GB.
- Generacion asistida con tool calling en pipelines de desarrollo: la model card valida las cuantizaciones con al menos una llamada a herramienta, por lo que puede integrarse en flujos que invocan APIs o funciones locales mediante el modo server de llama.cpp.
- Evaluacion de fidelidad en tareas de QA factual: el mejor uso documentado es como modelo de respuesta factual de bajo nivel de fabricacion en dominios donde no se dispone de acceso a un modelo fronterizo.
- Inferencia offline en entornos sin red: ideal para escenarios de procesamiento local de documentos sensibles, gracias a que el formato GGUF y llama.cpp no requieren acceso a APIs externas.

## Benchmarks y rendimiento

| Benchmark / metrica | Base (Smaug-gemma-4-31B-it-faithful sin DIAL) | Con DIAL |
|---|---|---|
| HHEM hallucination rate (Vectara public set) | 6,58 % | 0,20 % |

Notas sobre la tabla anterior: las cifras corresponden a la model card del repositorio principal (`abacusai/Smaug-gemma-4-31B-it-faithful`), no a estos GGUF. Segun el propio autor, los numeros se midieron sobre los pesos bf16 del modelo principal, con razonamiento desactivado, y las cuantizaciones pueden comportarse ligeramente distinto. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada a 32K de contexto, con todos los layers en GPU y sin proyector:
  - IQ4_XS: 20,0 GiB
  - Q4_K_M: 21,8 GiB
  - Q5_K_M: 24,7 GiB
  - Q6_K: 27,9 GiB
  - Q8_0: 34,8 GiB
- Si cabe en GPU de consumo: si.
  - IQ4_XS encaja en GPUs de 24 GB (RTX 3090, RTX 4090, RTX 4090 Laptop) a 32K de contexto.
  - Q4_K_M exige mas de 21,8 GiB, por lo que en GPUs de 24 GB puede necesitar reducir el contexto o recurrir a offload de capas a CPU.
  - Q5_K_M, Q6_K y Q8_0 requieren GPUs de 32 GB o superiores (A100 40 GB, H100, RTX 5090 si se dispone de 32 GB o mas).
- GPUs recomendadas:
  - Despliegue de produccion: A100 40 GB, H100 80 GB para Q8_0 y contextos largos.
  - Estaciones de trabajo: RTX 4090 24 GB para Q4_K_M o IQ4_XS; RTX A6000 48 GB para Q8_0.
  - Equipos de consumo: RTX 3090 24 GB para IQ4_XS.
- Opciones de despliegue soportadas segun la model card:
  - llama.cpp (`llama-server -hf abacusai/Smaug-gemma-4-31B-it-faithful-GGUF:Q4_K_M --jinja -c 32768 --temp 0`).
  - Ollama (`ollama run hf.co/abacusai/Smaug-gemma-4-31B-it-faithful-GGUF:Q4_K_M`).
  - LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el proyector multimodal F32 ocupa 2,30 GB adicionales si se usa `--mmproj`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|---|
| Smaug-gemma-4-31B-it-faithful-GGUF (este) | ~30,7 B | 32.768 | GGUF | Apache-2.0 | Hugging Face, Ollama, llama.cpp, LM Studio | DIAL fusionado; HHEM 0,20 % segun autor |
| Smaug-gemma-4-31B-it-faithful (pesos bf16) | ~30,7 B | No disponible | safetensors | Apache-2.0 | Hugging Face | Modelo principal con DIAL, sin cuantizar |
| google/gemma-4-31B-it | No disponible | No disponible | No disponible | No disponible | Hugging Face | Modelo base sin DIAL |
| abacusai/gemma-4-31B-it-GGUF | No disponible | No disponible | GGUF | Apache-2.0 | Hugging Face | Mismo modelo base sin DIAL, para comparacion directa |

No se dispone de mas datos de modelos comparables (rendimiento, contexto o licencia) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio ecosistema Smaug/gemma-4 citadas por el autor.

## Limitaciones y advertencias

- Las cifras de reduccion de alucinacion (HHEM 6,58 % -> 0,20 %) provienen de ejecuciones del propio autor sobre los pesos bf16 del modelo principal, no de los GGUF; las cuantizaciones pueden desviarse ligeramente.
- El HHEM es una metrica automatica de fidelidad en tareas extractivas; no garantiza ausencia de alucinacion en generacion abierta ni en dominios fuera del conjunto de Vectara.
- El autor recomienda usar el modelo con razonamiento desactivado para obtener los resultados publicados; activar el modo de razonamiento puede cambiar su comportamiento.
- No se detalla la cobertura de idiomas; el modelo se distribuye sin documentar que idiomas estan soportados en la practica.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- Aunque la licencia es Apache-2.0, la model card remite a `LICENSE` y `NOTICE` del repositorio principal; el autor indica que la licencia y avisos son los del modelo principal. Conviene revisar ambos antes de uso comercial en produccion.
- El DIAL no es un fine-tune: modifica las activaciones en inferencia. Los efectos pueden depender del runtime (llama.cpp b12969 o superior) y no estan documentados para otros frameworks.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay verificacion independiente de la comunidad.
- Los requisitos de VRAM citados son para una sola ranura (slot) a 32.768 tokens con todos los layers en GPU y sin proyector; anadir un proyector o servir varios usuarios incrementa el consumo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-GGUF
- Modelo principal (bf16, con DIAL): https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful
- Modelo base sin DIAL en GGUF: https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Modelo base de Google: https://huggingface.co/google/gemma-4-31B-it
- Web de Abacus.AI: https://abacus.ai
