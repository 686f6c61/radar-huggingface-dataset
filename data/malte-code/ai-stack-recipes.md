# Malte-Code/ai-stack-recipes

## Resumen

`Malte-Code/ai-stack-recipes` no es un modelo de pesos, sino un catalogo de recetas de configuracion para el NVIDIA DGX Spark (GB10). Lo mantiene el usuario Malte-Code y su contenido se limita a un fichero `catalog.json` que indexa repositorios de receta fijados a un commit concreto, junto con el SHA-256 de sus ficheros. El repositorio no contiene ni pesos ni codigo.

El catalogo define dos recetas de modelo conversacional (Swift Qwen4 35B-A3B sobre el motor Basalt y Swift 1.5 / Qwen3.8 Flash-Next sobre vLLM) y cuatro recetas auxiliares de embedding, reranking, texto a voz y voz a texto. Su relevancia ahora es documental: sirve como referencia reproducible de ajustes de despliegue en hardware GB10, dado que la herramienta `ai-stack` (version 0.2.0 o superior) es privada y no se ha publicado.

Al no existir pesos en este repositorio, no hay arquitectura, tamano ni ventana de contexto propios. Los datos de rendimiento que aparecen (86,5 / 295 tokens por segundo y 35,9 / 104 tokens por segundo con 1 y 8 peticiones) corresponden a los modelos subyacentes ejecutados con las recetas indicadas, medidos en un unico DGX Spark con prompts sinteticos de 8k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de catalogo, sin pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (del repositorio de catalogo) |
| Formato de pesos | no disponible (no aloja pesos; solo `catalog.json`) |

## Arquitectura y entrenamiento

No procede: el repositorio no describe una arquitectura de red neuronal ni contiene artefactos de entrenamiento. Su estructura es un indice JSON con entradas que apuntan a repositorios de receta fijados a un commit y verificables por hash SHA-256. Las recetas referenciadas apuntan a modelos publicados por terceros (Qwen y otros proveedores), de los que el catalogo no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de ajuste como RLHF o DPO.

Los motores de inferencia mencionados en el catalogo son Basalt y vLLM, y las recetas cubren tanto modelos conversacionales como auxiliares de embeddings, reranking, sintesis de voz y reconocimiento automatico del habla (Parakeet TDT 0.6B v3 y Phonon 40M en aleman). No se documenta ninguna innovacion tecnica del propio catalogo mas alla del pinning por commit y la verificacion de integridad mediante SHA-256.

## Capacidades

- Catalogo reproducible de configuraciones de despliegue para NVIDIA DGX Spark (GB10).
- Indexacion de recetas de modelos conversacionales con motor Basalt y motor vLLM.
- Recetas auxiliares: embeddings de texto (Qwen3 Embedding 0.6B, en GPU con vLLM), reranking de resultados de busqueda (Qwen3 Reranker 0.6B, en GPU con vLLM), texto a voz (Phonon 40M en aleman, en CPU, requiere login y no comercial) y voz a texto (Parakeet TDT 0.6B v3, en CPU).
- Verificacion de integridad de los ficheros de cada receta mediante SHA-256.
- Datos de rendimiento de referencia en tokens por segundo para 1 y 8 peticiones concurrentes.
- No ofrece generacion de texto, razonamiento, codigo ni tool calling por si mismo: esas capacidades pertenecen a los modelos referenciados en las recetas.

## Casos de uso

- Aprovisionamiento repetible de un DGX Spark: usar `catalog.json` para desplegar exactamente las mismas versiones de receta, fijadas a commit, en varios equipos y comprobar los hashes SHA-256 tras la instalacion.
- Auditoria de configuraciones de inferencia: revisar las recetas de Basalt y vLLM como referencia de parametros ajustados para GB10 cuando `ai-stack` no esta disponible.
- Estimacion de capacidad: consultar los valores de 86,5 / 295 tokens por segundo y 35,9 / 104 tokens por segundo (1 y 8 peticiones, prompts de 8k tokens) para dimensionar la concurrencia de un servidor concreto.
- Construccion de un stack RAG completo: combinar las recetas de Qwen3 Embedding 0.6B y Qwen3 Reranker 0.6B en GPU con vLLM para indexar y ordenar resultados de busqueda junto a un modelo conversacional.
- Servicios de voz en local: emplear la receta de Parakeet TDT 0.6B v3 en CPU para transcripcion y, solo en escenarios no comerciales con acceso autenticado, la de Phonon 40M para sintesis de voz en aleman.
- Trazabilidad de despliegues en entornos regulados: registrar en un repositorio el commit y los hashes de cada receta empleada en produccion para reproducir el estado exacto del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo proporciona metricas de velocidad de las recetas, medidas en un DGX Spark con prompts sinteticos de 8k tokens; el total de 8 peticiones se da como suma de las mismas.

| Receta | Modelo | Motor | Tokens/s (1 peticion) | Tokens/s (total 8 peticiones) |
|---|---|---|---:|---:|
| swift-qwen4-basalt | Swift Qwen4 35B-A3B | Basalt | 86,5 | 295 |
| swift-1.5-vllm | Swift 1.5 (Qwen3.8 Flash-Next) | vLLM | 35,9 | 104 |

El propio autor advierte que los modelos comparados son distintos, por lo que la tabla mide velocidad y no calidad.

## Requisitos de hardware

- Inferencia objetivo: una unica unidad NVIDIA DGX Spark con GPU GB10, segun las condiciones de medida declaradas.
- VRAM estimada: no disponible para los modelos del catalogo; el repositorio no publica huella de memoria ni cuantizaciones.
- GPU recomendadas: DGX Spark (GB10). No se documentan otras GPU soportadas.
- Modelos auxiliares: Qwen3 Embedding 0.6B y Qwen3 Reranker 0.6B se ejecutan en GPU con vLLM; Parakeet TDT 0.6B v3 y Phonon 40M se ejecutan en CPU.
- Opciones de despliegue: Basalt y vLLM para los modelos conversacionales, vLLM para embedding y reranking, CPU para voz. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 86,5 tokens/s con 1 peticion y 295 tokens/s con 8 para la receta Basalt; 35,9 tokens/s con 1 peticion y 104 tokens/s con 8 para la receta vLLM. Latencia por peticion no disponible.

## Comparativa con modelos similares

No aplica como comparativa de modelos: el repositorio es un catalogo, no un modelo. Se compara consigo mismo como indice de recetas.

| Elemento | Tipo | Motor / entorno | Licencia | Disponibilidad |
|---|---|---|---|---|
| ai-stack-recipes | Catalogo de recetas | Basalt y vLLM sobre DGX Spark (GB10) | Apache 2.0 | Publico en Hugging Face; requiere `ai-stack` 0.2.0 o superior para instalar |
| Recetas individuales (swift-qwen4-basalt, swift-1.5-vllm, qwen3-embedding, qwen3-reranker, phonon-tts-de, parakeet-stt) | Repositorios de receta referenciados | Segun receta | La de cada modelo original; Phonon 40M no comercial | Publicos en Hugging Face; los pesos provienen siempre de sus editores originales |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo; sin `ai-stack` solo sirve como referencia de ajustes.
- `ai-stack` es una herramienta privada no publicada, por lo que la instalacion automatica de las recetas no esta disponible para terceros.
- Las cifras de tokens por segundo se midieron con prompts sinteticos de 8k tokens en un unico DGX Spark; no son extrapolables a otras cargas ni a otros equipos.
- La comparativa de velocidad entre recetas no implica comparativa de calidad, ya que los modelos subyacentes son distintos.
- La receta de texto a voz Phonon 40M es en aleman, requiere inicio de sesion y tiene licencia no comercial: no debe usarse en productos comerciales.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica de los modelos referenciados en este repositorio.
- La licencia Apache 2.0 cubre el catalogo, no los pesos de los modelos de terceros, que se rigen por sus propias licencias.
- Fijar las recetas a commits concretos y verificar los SHA-256 es obligatorio para garantizar reproducibilidad; un cambio de commit invalida la comparacion con las metricas publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Malte-Code/ai-stack-recipes
- Receta swift-qwen4-basalt: https://huggingface.co/Malte-Code/Swift-Qwen4-35B-A3B-DGX-Spark-Basalt-recipe
- Receta swift-1.5-vllm: https://huggingface.co/Malte-Code/Swift-1.5-Qwen3.8-Flash-Next-DGX-Spark-vLLM-recipe
- Receta qwen3-embedding: https://huggingface.co/Malte-Code/qwen3-embedding-recipe
- Receta qwen3-reranker: https://huggingface.co/Malte-Code/qwen3-reranker-recipe
- Receta phonon-tts-de: https://huggingface.co/Malte-Code/phonon-tts-de-recipe
- Receta parakeet-stt: https://huggingface.co/Malte-Code/parakeet-stt-recipe
