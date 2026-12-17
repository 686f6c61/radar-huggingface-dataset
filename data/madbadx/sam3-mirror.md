# Madbadx/sam3-mirror

## Resumen

SAM 3 (Segment Anything Model 3) es un modelo de segmentacion de imagenes y video desarrollado por Meta, del que este repositorio es una copia no oficial mantenida por el usuario Madbadx. El repositorio contiene los ficheros en formato Hugging Face transformers necesarios para ejecutar SAM 3 (config, pesos safetensors, procesador y tokenizador), pero no incluye el checkpoint original de Meta en formato `sam3.pt`. La arquitectura declarada es `sam3_video` y el pipeline asociado es `feature-extraction`.

El modelo cuenta con aproximadamente 860 millones de parametros en los pesos (859.922.360 segun los metadatos del Hub) y un tamano de repositorio de 3,4 GB. Esta pensado para tareas de segmentacion y extraccion de caracteristicas en imagenes y video, con soporte de prompt mediante texto y tokens especiales (el repositorio incluye tokenizador y vocabulario). Su relevancia radica en que permite ejecutar SAM 3 directamente con transformers sin depender del formato propietario de Meta.

Este repositorio no esta afiliado, respaldado ni mantenido por Meta. La licencia es la SAM License de Meta, con restricciones de uso (incluidas prohibiciones para fines militares, nucleares, espionaje o armas, y para personas sujetas a sanciones comerciales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | sam3_video (transformer de segmentacion de imagen y video) |
| Parametros totales | 859.922.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | sam-license (Meta SAM License) |
| Formato de pesos | safetensors (model.safetensors, 3.439.938.512 bytes) |

## Arquitectura y entrenamiento

La arquitectura declarada en el repositorio es `sam3_video`, orientada a segmentacion y extraccion de caracteristicas en imagenes y video. El repositorio incluye `config.json`, `processor_config.json`, `tokenizer.json`, `vocab.json` y `merges.txt`, lo que indica un pipeline con procesador de imagen y tokenizador de texto (compatible con prompts textuales). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

No se documentan innovaciones tecnicas especificas en la informacion disponible. El repositorio es una copia byte a byte de los ficheros de `facebook/sam3` en el commit `3c879f39826c281e95690f02c7821c4de09afae7`, sin modificaciones.

## Capacidades

- Segmentacion de imagenes y video (pipeline `feature-extraction`).
- Extraccion de caracteristicas visuales.
- Soporte de prompts mediante tokenizador de texto (vocabulario y merges incluidos).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingue ni modo de razonamiento (thinking).
- No se documenta soporte de audio.

## Casos de uso

- Segmentacion de objetos en imagenes: el modelo puede generar mascaras de segmentacion a partir de prompts, util para pipelines de edicion y analisis visual.
- Segmentacion en video: la arquitectura `sam3_video` permite procesar fotogramas de video para seguimiento y segmentacion de objetos a lo largo del tiempo.
- Extraccion de caracteristicas para modelos下游: el pipeline `feature-extraction` permite obtener embeddings visuales para tareas de recuperacion o clasificacion.
- Preprocesado en pipelines de vision por computador: generar mascaras de regiones de interes antes de aplicar clasificadores o detectores.
- Prototipado con transformers: al estar en formato Hugging Face, permite integrar SAM 3 en flujos existentes de transformers sin usar el formato propietario de Meta.
- Investigacion academica en segmentacion: util para reproducir experimentos con SAM 3 en entornos que requieren el formato safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~860 millones de parametros en fp32 los pesos ocupan aproximadamente 3,4 GB, y en fp16/bf16 aproximadamente 1,7 GB, mas el overhead de activaciones y procesador de imagen.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos (1,7 GB en fp16) es plausible en GPUs consumer con 8 GB o mas, pero no hay datos oficiales.
- Opciones de despliegue: transformers (libreria declarada). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo original es `facebook/sam3`, del que este repositorio es una copia no oficial; no se dispone de datos de rendimiento comparativo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Madbadx/sam3-mirror | 859.922.360 | no disponible | sam-license | Hugging Face (copia no oficial) |
| facebook/sam3 | no disponible en esta ficha | no disponible | sam-license | Hugging Face (original de Meta) |

## Limitaciones y advertencias

- Repositorio no oficial: no esta hecho, respaldado ni mantenido por Meta; es una copia byte a byte de `facebook/sam3` en un commit concreto.
- No incluye el checkpoint original `sam3.pt` de Meta; solo los ficheros para transformers.
- Licencia SAM License con restricciones: prohibido su uso por personas sujetas a sanciones comerciales y para fines militares, belicos, nucleares, espionaje o armas (seccion 1.b).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Para produccion: verificar la licencia y el commit de origen antes de desplegar; al ser una copia no oficial, no hay garantia de mantenimiento ni de actualizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Madbadx/sam3-mirror
- Repositorio original de Meta en Hugging Face: https://huggingface.co/facebook/sam3
- Repositorio GitHub de Meta: https://github.com/facebookresearch/sam3
