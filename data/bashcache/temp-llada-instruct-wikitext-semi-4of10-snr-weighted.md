# BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted

## Resumen

BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted es una variante experimental del modelo de difusion de texto GSAI-ML/LLaDA-8B-Instruct, publicada por el usuario BashCache. Se trata de un modelo de 8.015.581.184 parametros basado en la arquitectura LLaDA (Large Language Diffusion with mAsking), un modelo generativo de difusion para texto que produce tokens de forma no autoregresiva mediante un proceso de denoising iterativo. El modelo subyacente LLaDA-8B-Instruct proviene de GSAI-ML (grupo de investigacion de la Universidad de Renmin y Ant Group).

La particularidad de esta publicacion es que el checkpoint contiene **pesos podados de forma semiestructurada**: en cada matriz de atencion y MLP se han puesto a cero 4 de cada 10 pesos de entrada consecutivos (proporcion keep:group = 6:10), seleccionados mediante puntuaciones K-FAC ponderadas por SNR y calibradas sobre WikiText-2. Los pesos conservan la forma densa original con los ceros en las posiciones podadas, por lo que el checkpoint sigue siendo un modelo denso de 8B parametros a efectos de carga, aunque el 40 % de los pesos de esas matrices sean nulos.

Es relevante ahora por su caracter de experimento reproducible de poda de modelos de difusion de texto, un campo emergente que compite con los transformers autoregresivos clasicos. No obstante, se trata de un checkpoint temporal (el nombre incluye "temp") con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaDA (difusion enmascarada no autoregresiva), con codigo personalizado (custom_code) |
| Parametros totales | 8.015.581.184 (8,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificado en el repositorio; los pesos se almacenan en safetensors a precision completa |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors con pesos podados en forma densa (ceros en las posiciones podadas); tamano del repo 16,0 GB |
| Modelo base | GSAI-ML/LLaDA-8B-Instruct |
| Adaptadores asociados | BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted-adapters (LoRA enmascarados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaDA de GSAI-ML, un modelo de difusion generativa para texto que enmascara una secuencia completa y la reconstruye mediante pasos iterativos de denoising condicionados por el contexto enmascarado, en lugar de generar token a token de forma autoregresiva. Los metadatos del Hub indican que requiere `custom_code` para cargarse y que el checkpoint deriva de una finetune sobre GSAI-ML/LLaDA-8B-Instruct.

Sobre el modelo base se ha aplicado un proceso de poda semiestructurada con puntuaciones de importancia K-FAC ponderadas por relacion senal-ruido (SNR) y calibradas con WikiText-2. En cada matriz de atencion y MLP se eliminan 4 de cada 10 pesos de entrada consecutivos (keep:group = 6:10), lo que corresponde a un 40 % de ceros en esas matrices. Los pesos podados se mantienen con la misma forma densa, por lo que el checkpoint no reduce el numero de parametros almacenados. Junto con el modelo se publican adaptadores LoRA enmascarados, presumiblemente para recuperar parte de la capacidad tras la poda. No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de tokens utilizados ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto mediante difusion enmascarada no autoregresiva, con reconstruccion iterativa de secuencias.
- Generacion de codigo, razonamiento y matematicas: capacidades heredadas del modelo base LLaDA-8B-Instruct, sin datos especificos de esta variante.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no declaradas en los metadatos; los idiomas soportados figuran como no disponibles.
- Capacidades especiales de esta variante: pesos podados al 40 % en matrices de atencion y MLP con puntuaciones K-FAC ponderadas por SNR, calibradas sobre WikiText-2, mas adaptadores LoRA enmascarados publicados aparte.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre compresion de modelos de difusion: esta variante permite estudiar el efecto de la poda semiestructurada (6:10) en modelos de texto no autoregresivos, comparando el rendimiento con el LLaDA-8B-Instruct original.
- Estudio de tecnicas de seleccion de pesos: las puntuaciones K-FAC ponderadas por SNR calibradas en WikiText-2 pueden reproducirse para validar que criterios de poda funcionan mejor en arquitecturas de difusion.
- Ajuste fino con adaptadores LoRA: al publicarse adaptadores enmascarados especificos, el modelo puede servir de base para experimentos de recuperacion de capacidad tras la poda en tareas concretas.
- Evaluacion de robustez ante reduccion de pesos en produccion simulada: permite medir degradacion de rendimiento en tareas de texto antes de decidir si una poda de este tipo es viable en despliegues con restricciones de memoria.
- Generacion de texto con metodos de decodificacion paralela: el modelo conserva la naturaleza de difusion de LLaDA, util para aplicaciones que se benefician de generar varios tokens a la vez en lugar de secuencialmente.
- Benchmarking academico de WikiText-2 y tareas de lenguaje: al estar calibrado sobre WikiText-2, es un candidato natural para pruebas de perplexity o generacion controlada en ese dominio.
- Reproduccion de pipelines de carga con `custom_code`: un caso tecnico, mantener y validar el codigo necesario para ejecutar el checkpoint y sus adaptadores en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa aproximadamente 16,0 GB, compatible con precision bf16 o fp16 en tarjetas de 24 GB o superiores. No se aporta informacion sobre cuantizaciones disponibles, por lo que las estimaciones para GGUF o 4 bits son no disponibles.
- GPU recomendadas: no documentadas; por tamano de pesos, modelos de 16 GB o mas como A100 40 GB, H100 80 GB o A6000 encajan sin cuantizacion. En consumer GPU, una RTX 4090 de 24 GB podria alojar el checkpoint en bf16, aunque la carga con `custom_code` y la generacion iterativa de difusion anaden sobrecarga de memoria que no esta cuantificada.
- Cabeza en consumer GPU: no confirmado, pero el tamano del repo (16 GB) sugiere que una tarjeta de 24 GB seria el minimo practico.
- Opciones de despliegue: no indicadas en el repositorio. Al requerir `custom_code` y tratarse de un modelo de difusion, no se pueden asumir compatibilidades con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted | 8,02 B (40 % ponderado en atencion/MLP) | No disponible | Sin benchmarks publicados | No disponible | Hub, 0 descargas |
| GSAI-ML/LLaDA-8B-Instruct | 8 B (modelo base denso) | No disponible en esta ficha | Sin datos en la informacion disponible | No disponible en esta ficha | Modelo base publico en Hugging Face |
| BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted-adapters | Adaptadores LoRA enmascarados | No aplica | No disponible | No disponible | Hub, repositorio complementario |

No hay datos suficientes para comparar rendimiento numerico con alternativas de poda equivalentes o con transformers autoregresivos de 8B; no disponible.

## Limitaciones y advertencias

- Es un checkpoint marcado como temporal ("temp") y recien creado (28 de diciembre de 2026), sin descargas ni likes; no debe tratarse como version estable.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- No se han publicado metricas de evaluacion; la poda del 40 % de pesos puede degradar la calidad del modelo, pero no se cuantifica.
- Los pesos tienen forma densa con ceros en las posiciones podadas, asique la poda no produce ahorro de memoria en almacenamiento ni en carga salvo que se aplique un formato comprimido adicional.
- La generacion con modelos de difusion requiere un esquema de decodificacion iterativo especifico; su integracion con herramientas tipo vLLM o llama.cpp no esta documentada.
- Riesgo de alucinacion y sesgos: inherente a modelos de lenguaje de 8B; no se aporta analisis especifico para esta variante.
- Idiomas y contexto maximo no declarados; no se recomienda asumir capacidades multilingues ni ventanas largas.
- La carga requiere `custom_code`, lo que implica revisar y confiar en el codigo remoto del repositorio antes de ejecutarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Adaptadores: BashCache/temp-llada-instruct-wikitext-semi-4of10-snr-weighted-adapters (repositorio del Hub mencionado en la model card)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
