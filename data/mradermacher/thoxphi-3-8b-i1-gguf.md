# mradermacher/ThoxPhi-3.8B-i1-GGUF

## Resumen

ThoxPhi-3.8B-i1-GGUF es el conjunto de cuantizaciones GGUF con calibración imatrix del modelo ThoxPhi-3.8B, desarrollado por Thox-ai y cuantizado por mradermacher. Se trata de un modelo de 3.836.021.856 parámetros (aproximadamente 3,8B), ajustado mediante SFT sobre el dataset Thox-ai/thox-factory-sft-v5 y orientado a despliegue local ("local-first") y en el borde ("edge-ai").

La relevancia de esta publicación radica en que ofrece variantes cuantizadas desde 1,3 GB (IQ1_S) hasta 3,3 GB (Q6_K), lo que permite ejecutar el modelo en equipos de consumo y dispositivos con recursos limitados mediante llama.cpp y Ollama. El repositorio incluye además el fichero imatrix empleado para generar las cuantizaciones, útil para quien quiera producir sus propias variantes.

La información disponible es limitada: no se publican en la model card datos sobre arquitectura interna, longitud de contexto, números de benchmark ni detalles del proceso de entrenamiento, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base con prefijo "Phi", librería transformers) |
| Parametros totales | 3.836.021.856 (aproximadamente 3,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_XS, i1-Q3_K_L, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; existe version estatica en el repositorio ThoxPhi-3.8B-GGUF |
| Idiomas soportados | en (ingles, segun metadatos de la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (transformers, llama.cpp, ollama); el modelo base Thox-ai/ThoxPhi-3.8B se distribuye en formato transformers |
| Tamano del repositorio | 48,2 GB |
| Descargas | 2.473 |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos indican que el modelo base es Thox-ai/ThoxPhi-3.8B, con 3.836.021.856 parametros, y que las cuantizaciones se generaron con el metodo imatrix de llama.cpp a partir de la conversion HF (convert_type: hf, quantize_version: 2). El nombre "ThoxPhi" sugiere una base de la familia Phi, pero no se confirma en la model card.

En cuanto al entrenamiento, la model card indica que el modelo esta ajustado mediante SFT (supervised fine-tuning) sobre el dataset Thox-ai/thox-factory-sft-v5. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales. Las etiquetas "merged" y "flagship" aparecen en los metadatos del repositorio, pero no hay explicacion de su significado.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Modelo orientado a despliegue local y en dispositivos ("on-device", "edge-ai", "local-first").
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Compatible con herramientas de inferencia local: llama.cpp, Ollama y transformers.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en escritorio: con cuantizaciones Q4_K_M (2,6 GB) o Q5_K_M (2,9 GB), el modelo puede ejecutarse en portatiles con GPU modesta o mediante CPU, manteniendo la conversacion en local sin enviar datos a servicios externos.
- Prototipado rapido de aplicaciones de chat en ingles: la licencia MIT permite integrar el modelo en proyectos comerciales y de investigacion sin restricciones de uso.
- Despliegue en entornos con GPU de baja VRAM (4-8 GB): las variantes IQ3 o Q4 caben en tarjetas de gama media y permiten servir un asistente de texto basico.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes y el fichero imatrix, lo que permite estudiar el compromiso entre tamano y calidad en un mismo modelo.
- Inferencia en dispositivos de borde con llama.cpp u Ollama: las variantes IQ2 o IQ3 (1,4-2,1 GB) son utilizables en equipos con poca memoria, segun indicaciones del autor sobre la calidad esperada de cada cuantizacion.
- Generacion de cuantizaciones propias: el fichero imatrix (0,1 GB) incluido permite a desarrolladores crear sus propias variantes GGUF con calibracion para sus casos de uso especificos.
- Uso educativo y de investigacion en ajuste fino y cuantizacion: al ser un modelo SFT con licencia MIT y pesos publicados, sirve como caso de estudio para pipelines de cuantizacion con imatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el tamano de cada cuantizacion, segun los ficheros de la model card):
  - IQ1_S / IQ1_M: 1,3 GB (variantes de minimo tamano).
  - IQ2_XXS a IQ2_M: 1,4-1,7 GB.
  - IQ3_XXS a Q3_K_M: 1,8-2,2 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: 2,3-2,6 GB (Q4_K_M recomendada por el autor como "fast, recommended"; Q4_K_S como "optimal size/speed/quality").
  - Q5_K_S / Q5_K_M: 2,8-2,9 GB.
  - Q6_K: 3,3 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de las cuantizaciones, las variantes Q4-Q6 caben en GPUs de consumo como RTX 3060/4060/4090 y en GPUs de datacenter como A100 o H100, aunque el modelo esta orientado a despliegue local.
- Cabe en GPU de consumo: todas las variantes caben en GPUs con 4 GB o mas de VRAM (salvo el modelo base sin cuantizar en FP16, que requiriria aproximadamente 8 GB). Las variantes IQ1-IQ3 pueden ejecutarse incluso en dispositivos con 2 GB de memoria.
- Opciones de despliegue: llama.cpp, Ollama, transformers (libreria indicada en los metadatos) y endpoints compatibles. El autor remite a los README de TheBloke para el uso de ficheros GGUF y a su pagina de resumen de cuantizaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThoxPhi-3.8B-i1-GGUF | 3,8B | no disponible | MIT | GGUF (multiples cuantizaciones) | Hugging Face, 2.473 descargas |
| ThoxPhi-3.8B (base, Thox-ai) | 3,8B | no disponible | MIT | transformers | Hugging Face |
| ThoxPhi-3.8B-GGUF (estatico) | 3,8B | no disponible | MIT | GGUF | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento ni de modelos comparables adicionales de la misma categoria con los que contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado sobre un dataset propio (Thox-ai/thox-factory-sft-v5) cuyas caracteristicas no se detallan, se recomienda evaluar sesgos antes de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; al ser un modelo de 3,8B de la familia Phi y sin datos de benchmark, debe validarse en tareas criticas.
- Limitaciones de idioma: la model card declara unicamente ingles ("en"); no se garantiza el rendimiento en castellano ni en otros idiomas.
- Limitaciones de contexto: la longitud de contexto no esta documentada, por lo que no debe asumirse una ventana larga.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; revise los avisos de copyright del modelo base Thox-ai/ThoxPhi-3.8B.
- Cuantizaciones de baja precision: el propio autor advierte de la calidad de las variantes IQ1/IQ2 ("for the desperate", "mostly desperate", "very low quality", "lower quality") y recomienda Q4_K_S, Q4_K_M o superiores para uso general.
- El repositorio ocupa 48,2 GB; descargar todas las variantes no es necesario ni recomendable en entornos con espacio limitado.
- Caveat adicional: la model card no documenta arquitectura, datos de entrenamiento ni benchmarks, lo que dificulta evaluar el modelo de forma rigurosa sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ThoxPhi-3.8B-i1-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxPhi-3.8B
- Dataset de SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ThoxPhi-3.8B-GGUF
- Pagina de resumen de cuantizaciones del autor: https://hf.tst.eu/model#ThoxPhi-3.8B-i1-GGUF
- Solicitudes y FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
