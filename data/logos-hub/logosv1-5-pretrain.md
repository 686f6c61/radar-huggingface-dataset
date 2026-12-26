# LOGOS-Hub/LOGOSv1.5-pretrain

## Resumen
LOGOS v1.5 Base es un modelo de lenguaje cientifico de tipo mixture-of-experts desarrollado por LOGOS-Hub (Token Foundry, Alibaba Token Hub) como continuacion del preentrenamiento de Qwen3.5-35B-A3B. Resuelve el problema de unificar lenguaje natural y lenguajes cientificos (secuencias de ADN, ARN, proteinas, anticuerpos, moleculas, reacciones de retrosintesis y materiales) en un unico vocabulario y un unico conjunto de parametros, en lugar de depender de modelos especialistas separados.

El checkpoint publicado es el estado final del preentrenamiento continuado, antes del postentrenamiento conjunto, por lo que esta pensado como base para que investigadores y desarrolladores lo adapten a sus propios datos y objetivos. La relevancia actual radica en que demuestra que un LLM general de ~35B parametros totales con ~3B activos puede aprender capacidades de modelos especialistas directamente a partir de secuencias cientificas sin perder sus habilidades generales de lenguaje. La arquitectura es un transformer autoregresivo con mezcla de expertos y se distribuye en formato safetensors con licencia CC-BY-4.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con mezcla de expertos (MoE), basado en Qwen3.5-35B-A3B (tag de libreria: qwen3_5_moe) |
| Parametros totales | 35.107.181.936 (~35B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en); no disponibles otros idiomas |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-35B-A3B, un transformer autoregresivo de mezcla de expertos con ~35B parametros totales y ~3B activos por token. LOGOS v1.5 extiende la gramatica LOGOS (Language Of Generative Objects in Science) a ADN y ARN, de modo que las secuencias cientificas y el lenguaje natural comparten vocabulario y parametros. El preentrenamiento continuado se realizo con dos corpus que suman 394,38 mil millones de tokens: un corpus general de 250B tokens (matematicas 35,1%, texto general 30,8%, codigo 22,3%, STEM 8,4% y otras fuentes 3,4%) y un corpus cientifico de 144,38B tokens (pares pregunta-respuesta cientificos 35,2%, entidades cientificas 33,7%, descripciones de objetos 25,6% y articulos cientificos 5,5%).

Hubo cuatro flujos de preentrenamiento: dos con texto general y secuencias cientificas nativas, y otros dos (Q&A y texto libre) que connectan lenguaje cientifico y natural mediante un vocabulario compartido, usando tokens de frontera para marcar entidades como proteinas y moleculas incrustadas en prosa. Las fuentes de datos incluyen NCBI RefSeq, UniRef90, Observed Antibody Space, PubChemQC, Open Reaction Database, Protein Data Bank y la base de datos MOF. No se indica en la informacion disponible el uso de RLHF o DPO; el checkpoint es el estado final del preentrenamiento continuado, previo al postentrenamiento conjunto.

## Capacidades
- Generacion de texto y razonamiento cientifico en lenguaje natural.
- Representacion y generacion de secuencias biologicas: ADN, ARN, proteinas y anticuerpos.
- Representacion y generacion de moleculas, reacciones quimicas y materiales (incluida ciencia de materiales y retrosintesis).
- Conexion entre objetos cientificos y descripciones en lenguaje natural mediante vocabulario compartido.
- Capacidades generales de lenguaje, matematicas y codigo heredadas del corpus general.
- Modo autoregresivo estandar; no se documentan etiquetas think ni modo de razonamiento extendido en la informacion disponible.
- No se documenta soporte explicito de tool calling, function calling ni de agentes multi-paso en la informacion disponible.
- Idiomas: ingles.

## Casos de uso
- Generacion de candidatos de proteinas o variantes para investigacion: el modelo puede condicionar la generacion a descripciones en lenguaje natural y producir secuencias en la gramatica LOGOS, util para exploracion previa a experimentos.
- Diseno y analisis de anticuerpos: permite trabajar con secuencias procedentes de Observed Antibody Space y relacionarlas con descripciones funcionales en texto, como paso inicial para pipelines de cribado.
- Quimica computacional y retrosintesis: puede plantear reacciones y rutas sinteticas a partir de moleculas y descripciones, usando los datos de PubChemQC y Open Reaction Database, como asistente de generacion de hipotesis.
- Ciencia de materiales: representa y genera estructuras del tipo MOF a partir de texto o de estructuras existentes, util para priorizar candidatos antes de simulacion.
- Extraccion y normalizacion de entidades cientificas en literatura: el flujo de texto libre con tokens de frontera permite convertir prosa cientifica en entidades estructuradas (proteinas, moleculas), lo que facilita la construccion de bases de conocimiento.
- Informes tecnicos y resumentes de resultados experimentales: como base de preentrenamiento, puede adaptarse con fine-tuning para redactar resumenes de experimentos a partir de resultados estructurados.
- Desarrollo de modelos especialistas: punto de partida para investigadores que quieran hacer fine-tuning en dominios concretos con menos datos, conservando el rendimiento general del modelo.
- Revision automatizada de secuencias en pipelines de laboratorio: integrado en procesos de control de calidad donde se necesita describir o comparar secuencias en lenguaje natural.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (BF16/FP16): alrededor de 70 GB para los ~35B parametros totales, compatible con GPU de 80 GB.
- Cuantizacion a 8 bits: aproximadamente 35 GB, cabe en una A100 80 GB o una H100; en 4 bits se situaria alrededor de 18-20 GB (estimaciones orientativas; no se publican cuantizaciones oficiales).
- GPU recomendadas: A100 80 GB, H100 80 GB y multiples GPU para inferencia simultanea a full precision.
- Consumer GPU: no cabe de forma comoda en 24 GB en precision completa; con cuantizacion agresiva (4 bits) podria ser posible en RTX 4090, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue estimadas: transformers por la libreria declarada, vLLM para MoE en GPU, llama.cpp/Ollama sujeto a conversiones disponibles (no confirmadas), TGI no confirmado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LOGOS v1.5 Base | ~35B totales, ~3B activos | no disponible | CC-BY-4.0 | Cientifico multilingua de dominios (biologia, quimica, materiales) + lenguaje natural |
| Qwen3.5-35B-A3B | ~35B totales, ~3B activos | no disponible | no disponible en esta informacion | Generalista, modelo base del anterior |
| LOGOS v1 (LOGOS-8B) | 8B | no disponible | no disponible | Cientifico con gramatica unificada para proteinas, moleculas, reacciones y materiales, sin ADN/ARN |
| Otros modelos cientificos (BioGPT, ChemBERTa, etc.) | De 100M a varios B | no disponible | no disponible | Especializados y de menor muestreo; no comparables en capacidad general |

## Limitaciones y advertencias
- Es un checkpoint de preentrenamiento continuado, no postentrenado: no esta optimizado para seguir instrucciones ni para chat; se recomienda fine-tuning posterior.
- Riesgo de alucinacion en contenido cientifico: no debe usarse para conclusiones experimentales sin validacion humana y verificacion redis.
- El idioma principal documentado es el ingles; no se garantiza buen rendimiento en castellano.
- No hay informacion publica sobre longitud de contexto, cuantizaciones oficiales ni evaluaciones de rendimiento.
- Sesgos no documentados en lo disponible: el corpus cientifico tiene sesgos de cobertura por fuente (RefSeq, UniRef90, OAS, PubChemQC, ORD, PDB, MOF Database).
- La licencia CC-BY-4.0 permite uso comercial y adaptaciones, pero exige atribucion al autor.
- En produccion, el uso como modelo de chat o de agentes sin postentrenamiento puede dar resultados inconsistentes.

## Enlaces
- Hugging Face: https://huggingface.co/LOGOS-Hub/LOGOSv1.5-pretrain
- Technical report: https://arxiv.org/abs/2612.37338
- Repositorio GitHub: https://github.com/LOGOS-Hub/LOGOS-v1.5
- Modelo anterior: https://huggingface.co/LOGOS-Hub/LOGOS-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Listado de modelos del hub: https://huggingface.co/LOGOS-Hub/models
