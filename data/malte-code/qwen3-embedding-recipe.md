# Malte-Code/qwen3-embedding-recipe

## Resumen

`Malte-Code/qwen3-embedding-recipe` es una receta de despliegue del paquete `ai-stack` (version 1.0.0) que configura el modelo de embeddings `Qwen/Qwen3-Embedding-0.6B` sobre el motor vLLM. El repositorio no contiene pesos: solo incluye los ficheros de configuracion (`recipe.toml` y `config.toml`) que permiten instalarlo y arrancarlo de forma reproducible mediante `./scripts/recipe.sh` y `./scripts/serve.sh vllm:Qwen3-Embedding-0.6B`.

El modelo subyacente, desarrollado por Qwen, genera embeddings de texto de 1024 dimensiones con una ventana de entrada de hasta 2048 tokens, en un footprint de unos 3 GiB de memoria. La receta esta orientada a entornos `aarch64` con GPU GB10 (DGX Spark) y documenta mediciones reales: 0,0089 segundos por peticion en serie y 272 peticiones por segundo con 8 peticiones en paralelo sobre entradas en ingles de unos 108 tokens.

Es relevante ahora porque ofrece una via rapida y verificable (con checksums SHA-256 y revision fijada del modelo base) para desplegar un modelo de embeddings ligero junto a un modelo generativo grande que permanece ocioso, algo util en infraestructuras donde ya se sirve vLLM y se quiere anadir busqueda semantica o RAG sin levantar un endpoint adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es una receta de despliegue, no el modelo; remite al modelo base Qwen/Qwen3-Embedding-0.6B) |
| Parametros totales | no disponible en la informacion de la receta (el nombre del modelo base indica 0.6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens de entrada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las mediciones se hicieron con entradas en ingles) |
| Licencia | Apache-2.0 (segun la tabla de pesos de la receta; la etiqueta de licencia del repositorio figura como no disponible) |
| Formato de pesos | no disponible (el repositorio no contiene pesos; se descargan de Qwen/Qwen3-Embedding-0.6B, revision `97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3`) |
| Dimension de embedding | 1024 |
| Motor de inferencia | vLLM (imagen `vllm-openai-local:v0.30.0-validated-20260926`) |
| Requisito de ai-stack | 0.2.0 o superior |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base ni su proceso de entrenamiento: la model card corresponde a una receta de `ai-stack` que unicamente configura el despliegue de `Qwen/Qwen3-Embedding-0.6B` en vLLM. No se detallan numero de tokens de entrenamiento, composicion del dataset ni tecnicas de ajuste como RLHF o DPO.

La contribucion tecnica del repositorio es la propia receta: fija la revision concreta del modelo base (`97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3`), especifica una imagen de vLLM validada y publica checksums SHA-256 de `recipe.toml` y `config.toml` (`602aace5d6033028b7346ffd35444b1fcb5759dfb68928380607e79020d0bd56` y `313eb812cded620dd006fc6747fcbe887008173d1fd80454137443fc0b480860`). El aviso de la model card indica explicitamente que el repositorio no contiene pesos y que `ai-stack` no ejecuta nada desde el mismo.

## Capacidades

- Generacion de embeddings de texto de 1024 dimensiones, pensados para busqueda semantica, similitud y recuperacion.
- Procesamiento de entradas de hasta 2048 tokens.
- Servido mediante API compatible con OpenAI a traves de vLLM (`serve.sh vllm:Qwen3-Embedding-0.6B`).
- Convivencia con un modelo generativo cargado simultaneamente (segun las condiciones de medicion, habia un modelo de generacion cargado pero mayoritariamente ocioso).
- No se describen capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.
- Idiomas: no disponible.

## Casos de uso

- Busqueda semantica sobre documentacion interna: indexar documentos troceados en fragmentos de hasta 2048 tokens, generar embeddings y consultar por similitud coseno; el modelo cabe en unos 3 GiB y se sirve desde el mismo endpoint vLLM que ya usa la organizacion.
- RAG en pipelines existentes de vLLM: reutilizar la infraestructura vLLM para llamar a `/embeddings` y `/v1/embeddings` sin desplegar un servidor separado, gracias a que el modelo puede coexistir con un modelo generativo en la misma maquina.
- Clasificacion y deduplicacion de contenido: convertir textos en vectores de 1024 dimensiones para agrupar tickets, noticias o registros duplicados por distancia entre embeddings.
- Recomendacion basada en contenido: calcular la similitud entre descripciones de productos o articulos y el perfil textual del usuario.
- Moderacion y filtrado: comparar mensajes entrantes con un conjunto de ejemplos etiquetados para detectar temas o contenido problematico por vecindad semantica.
- Evaluacion offline de calidad de recuperacion: al medir 0,0089 s/peticion y 272 req/s con 8 hilos, permite reindexar grandes corpus en pruebas de regresion sin cuellos de botella.
- Servicio de embeddings multiusuario de baja latencia: con 272 peticiones por segundo en paralelo en DGX Spark (GB10), es adecuado para un endpoint compartido de векторizacion en un equipo pequeno o medio.

## Benchmarks y rendimiento

La model card incluye mediciones de inferencia (no de calidad de embedding) realizadas el 2026-12-27 en DGX Spark (GB10, 128 GB) con esta configuracion exacta:

| Metrica | Valor | Condiciones |
|---|---|---|
| Segundos por peticion | 0,0089 | Mediana de 30 peticiones en serie, entradas en ingles de ~108 tokens |
| Peticiones por segundo, 8 en paralelo | 272 | 160 peticiones a 8 en paralelo, con un modelo generativo cargado pero ocioso |

No se han publicado resultados de benchmarks de calidad (MMLU, MTEB, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria del modelo: aproximadamente 3 GiB segun la descripcion de la model card.
- Memoria total del sistema: al menos 115 GiB (MemTotal), requerido por la receta.
- Disco: 35 GiB.
- Plataforma: `aarch64`, GPU GB10 (NVIDIA DGX Spark), 1 nodo.
- Cabe en GPU de consumo: no disponible (la receta esta validada para GB10; no documenta RTX 4090 ni otras GPU de escritorio).
- Despliegue: vLLM mediante la imagen `vllm-openai-local:v0.30.0-validated-20260926` (plan de build `openai-v0.30`) gestionada por `ai-stack` 0.2.0 o superior; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,0089 s por peticion en serie y 272 peticiones/s a 8 en paralelo segun las mediciones citadas.

## Comparativa con modelos similares

| Aspecto | Qwen3-Embedding-0.6B via esta receta | Qwen/Qwen3-Embedding-0.6B directo | Modelos alternativos |
|---|---|---|---|
| Tipo de artefacto | Receta de despliegue (config.toml, recipe.toml) | Pesos del modelo | no disponible |
| Contexto | 2048 tokens (limitacion documentada por la receta) | no disponible | no disponible |
| Dimension de embedding | 1024 | no disponible | no disponible |
| Licencia | Apache-2.0 (los pesos) | Apache-2.0 | no disponible |
| Motor | vLLM en aarch64/GB10 | variable | no disponible |

No se han proporcionado datos de otros modelos comparables en la informacion disponible; la unica referencia verificable es el propio modelo base, por lo que no es posible una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: su utilidad depende de descargar `Qwen/Qwen3-Embedding-0.6B` en la revision fijada y de tener `ai-stack` 0.2.0 o superior instalado.
- La model card advierte de que `ai-stack` no ejecuta nada desde el repositorio; conviene revisar `recipe.toml` y `config.toml` y verificar los checksums SHA-256 antes de su uso en produccion.
- La licencia declarada en los metadatos del repositorio aparece como "no disponible"; la unica referencia a licencia es la de los pesos (Apache-2.0), que la propia receta indica como aplicable.
- Contexto limitado a 2048 tokens: los documentos mas largos deben trocearse antes de generar embeddings.
- Las mediciones se realizaron con entradas en ingles y en un unico entorno (GB10); no hay confirmacion de rendimiento en otras GPU ni en otros idiomas.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluacion de calidad de los embeddings.
- No existe evidencia de validacion en plataformas `x86_64` ni en GPU de consumo.

## Enlaces

- Repositorio de la receta: https://huggingface.co/Malte-Code/qwen3-embedding-recipe
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Motor vLLM: https://github.com/vllm-project/vllm
