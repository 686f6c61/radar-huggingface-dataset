# kismetJ/GTR

## Resumen

GTR+ (Generative Retrieval for Unsupervised Text-Based Person Search) es un framework de generacion-y-recuperacion para la busqueda de personas basada en texto en regimen no supervisado (TBPS), desarrollado por el grupo Flame-Chasers y publicado en IEEE TPAMI en 2026. El repositorio de Hugging Face (kismetJ/GTR) contiene los pesos del modelo y el codigo de inferencia asociado a la implementacion oficial en PyTorch.

El problema que resuelve es la dependencia de descripciones textuales anotadas por humanos, que son caras y dificiles de escalar. GTR+ genera descripciones pseudoetiquetadas de forma automatica y aprende un modelo de recuperacion imagen-texto robusto frente al ruido de esa supervision. Se apoya en BLIP como backbone multimodal y en el dataset de preentrenamiento LargeFine-Person.

Es relevante ahora porque propone una alternativa practica a los metodos supervisados de TBPS, con resultados de estado del arte en los benchmarks CUHK-PEDES e ICFG-PEDES sin requerir anotaciones humanas, lo que facilita su aplicacion en dominios donde no existen conjuntos etiquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (BLIP como backbone) con generacion de pseudo-descripciones y recuperacion imagen-texto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin versiones GGUF/cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoints PyTorch (enlaces en Google Drive); tamano del repo en Hugging Face: 19,2 GB |

## Arquitectura y entrenamiento

GTR+ es un framework de dos etapas: primero genera descripciones textuales diversas y de grano fino para cada imagen de persona mediante un esquema de generacion en tres niveles; despues entrena un modelo de recuperacion imagen-texto (con BLIP como backbone) usando aprendizaje con ponderacion adaptativa de confianza, que reduce el impacto de las pseudoetiquetas ruidosas.

El preentrenamiento se realiza sobre LargeFine-Person, un dataset a gran escala creado por los autores para TBPS no supervisado. El modelo se evalua en los benchmarks estandar CUHK-PEDES, ICFG-PEDES y RSTPReid. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de descripciones textuales de personas a partir de imagenes (pseudo-anotacion).
- Recuperacion imagen-texto y texto-imagen para busqueda de personas.
- Aprendizaje no supervisado con pseudoetiquetas y ponderacion de confianza.
- Preentrenamiento sobre LargeFine-Person y ajuste fino opcional en CUHK-PEDES, ICFG-PEDES y RSTPReid.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo de razonamiento o thinking: no disponible.
- Soporte de agentes: no disponible.

## Casos de uso

- Busqueda de personas en videovigilancia sin anotaciones: el modelo permite recuperar imagenes de una persona a partir de una descripcion textual libre, sin necesidad de un conjunto etiquetado, usando el checkpoint preentrenado de GTR+.
- Sistemas de seguridad y control de accesos: integracion de la recuperacion texto-imagen en pipelines de identificacion donde las descripciones provienen de testigos o informes, aprovechando la robustez frente a ruido de pseudoetiquetas.
- Anotacion automatica de datasets de re-identificacion: el componente generativo produce descripciones diversas y de grano fino que pueden usarse para aumentar conjuntos existentes (CUHK-PEDES, ICFG-PEDES, RSTPReid).
- Investigacion en recuperacion multimodal: base para experimentos de TBPS no supervisado, con checkpoints publicados y codigo oficial para reproducir resultados.
- Aplicaciones de comercio o moda: busqueda de personas por atributos textuales (ropa, accesorios) en catalogos o imagenes de producto.
- Analisis forense de imagenes: localizacion de individuos descritos verbalmente en grandes volumenes de imagenes, beneficiandose del preentrenamiento a gran escala en LargeFine-Person.
- Ajuste fino en dominios especificos: el checkpoint preentrenado admite fine-tuning (con resultados superiores en la tabla de resultados) para adaptarlo a datasets propios.

## Benchmarks y rendimiento

Resultados en CUHK-PEDES (baseline BLIP):

| Metodo | Fine-tuning | R@1 | R@5 | R@10 | mAP |
|---|---|---|---|---|---|
| GTR | no | 47,53 | 68,23 | 75,91 | 42,91 |
| GAAP | no | 47,64 | 67,79 | 76,08 | 41,28 |
| MUMA | no | 59,52 | 77,79 | 84,65 | 52,75 |
| GTR+ | no | 61,35 | 79,35 | 85,75 | 55,75 |
| GTR+ (Pre-trained) | no | 62,65 | 78,80 | 84,76 | 55,27 |
| GTR+ (Pre-trained) | si | 64,65 | 80,72 | 86,78 | 58,67 |

Resultados en ICFG-PEDES (baseline BLIP):

| Metodo | Fine-tuning | R@1 | R@5 | R@10 | mAP |
|---|---|---|---|---|---|
| GTR | no | 28,25 | 45,21 | 53,51 | 13,82 |
| GAAP | no | 27,12 | 44,91 | 53,56 | 11,43 |
| MUMA | no | 38,11 | 56,01 | 63,96 | 19,02 |
| GTR+ | no | 47,81 | 64,97 | 71,94 | 28,75 |
| GTR+ (Pre-trained) | no | 47,53 | 64,32 | 71,39 | 25,38 |

Los resultados de GTR+ (Pre-trained) con fine-tuning en ICFG-PEDES no aparecen completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 19,2 GB, lo que sugiere pesos de varios GB y requiere GPU con memoria suficiente para cargar el backbone BLIP y los modulos de recuperacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: implementacion oficial en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Baseline | Enfoque | CUHK-PEDES R@1 | ICFG-PEDES R@1 | Licencia |
|---|---|---|---|---|---|
| GTR | BLIP | Generativo supervisado | 47,53 | 28,25 | no disponible |
| GAAP | BLIP | No supervisado | 47,64 | 27,12 | no disponible |
| MUMA | BLIP | No supervisado | 59,52 | 38,11 | no disponible |
| GTR+ | BLIP | Generativo no supervisado | 61,35 (64,65 con FT) | 47,81 | no disponible |

GTR+ supera a los metodos comparables en ambos benchmarks, tanto en R@1 como en mAP, con y sin fine-tuning.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El modelo depende de pseudoetiquetas generadas automaticamente, por lo que puede heredar sesgos de las descripciones generadas.
- Riesgo de alucinacion en las descripciones textuales generadas, que puede afectar a la precision de la recuperacion.
- Idiomas soportados no disponibles; los datasets de evaluacion son en ingles.
- No se dispone de informacion sobre cuantizacion ni despliegue en entornos de produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que indica escasa validacion comunitaria.
- Tamano del repositorio elevado (19,2 GB), lo que implica requisitos de almacenamiento y memoria considerables.

## Enlaces

- Hugging Face: https://huggingface.co/kismetJ/GTR
- Paper (IEEE TPAMI): https://ieeexplore.ieee.org/abstract/document/11619579/
- Codigo: https://github.com/Flame-Chasers/GTR
- Dataset LargeFine-Person: https://flame-chasers.github.io/GTR/dataset/
- arXiv GTR: https://arxiv.org/abs/2305.12964
- CUHK-PEDES: https://github.com/ShuangLI59/Person-Search-with-Natural-Language-Description
- ICFG-PEDES: https://github.com/zifyloo/SSAN
- RSTPReid: https://github.com/NjtechCVLab/RSTPReid-Dataset
- Checkpoints: enlaces de Google Drive incluidos en la model card (CUHK-PEDES e ICFG-PEDES)
