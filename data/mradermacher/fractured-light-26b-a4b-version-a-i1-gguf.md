# mradermacher/Fractured-Light-26B-A4B-Version-A-i1-GGUF

## Resumen
Fractured-Light-26B-A4B-Version-A-i1-GGUF es una colección de cuantizaciones GGUF en formato i1 (generadas con imatrix) del modelo Sorihon/Fractured-Light-26B-A4B-Version-A, publicada por el usuario mradermacher el 23 de diciembre de 2026. El modelo base tiene 25.971.339.550 parámetros totales (aproximadamente 26B, como indica su nombre) y procede de un merge realizado con mergekit, lo que lo convierte en un modelo derivado de la fusión de otros pesos más que en un entrenamiento desde cero.

La relevancia práctica de esta publicación reside en que ofrece el modelo en decenas de variantes GGUF con tamaños que van desde 8,6 GB (IQ1_S) hasta 23,3 GB (Q6_K), lo que permite ejecutar un modelo de ~26B en hardware de consumo mediante llama.cpp u Ollama. La nomenclatura "A4B" y "Version-A" es coherente con una arquitectura MoE de tipo Mixture-of-Experts con una fracción de parámetros activos reducida, aunque la model card no explicita el número de parámetros activos.

El repositorio ocupa 309 GB en el Hub, incluye el fichero imatrix para rehacer cuantizaciones propias y declara compatibilidad con endpoints. La model card menciona además que el modelo base es un modelo de visión, con ficheros mmproj disponibles en el repositorio estático hermano.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deducido del sufijo "A4B"; no confirmado en la model card) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix/weighted): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); pesos originales del modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento
El modelo base ha sido construido mediante mergekit, segun las etiquetas de la model card (`mergekit`, `merge`). No se dispone de informacion sobre la composicion del merge (metodo, modelos fuente, hiperparametros), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o instruccion. El sufijo "A4B" y el prefijo "26B" apuntan a una arquitectura de mezcla de expertos con una fraccion de parametros activos por token reducida, pero la model card no detalla el numero de expertos, el top-k de enrutamiento ni los parametros activos reales.

La model card indica que se trata de un modelo de vision, con ficheros mmproj (proyeccion multimodal) alojados en el repositorio estatico hermano (mradermacher/Fractured-Light-26B-A4B-Version-A-GGUF). No se documenta innovacion tecnica adicional como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades
- Generacion de texto en ingles, heredada del modelo base Sorihon/Fractured-Light-26B-A4B-Version-A.
- Capacidad multimodal de vision declarada en la model card (fijese que los ficheros mmproj no estan en este repositorio, sino en el estatico).
- Soporte de tool calling y function calling: no confirmado en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la model card.
- Capacidades multilingues: no disponibles (solo `en` declarado).
- Modo de pensamiento o etiquetas think: no mencionado en la model card.

## Casos de uso
- Despliegue local en estaciones de trabajo con GPU de consumo: las variantes Q4_K_S (16,0 GB) y Q4_K_M (17,3 GB) caben en GPUs con 24 GB de VRAM (RTX 3090/4090) y permiten ejecutar un modelo de ~26B sin depender de la nube.
- Prototipado rapido en portatiles con CPU y poca VRAM: las variantes IQ2_XXS (9,6 GB) e IQ1_M (9,0 GB) permiten experimentar con el modelo en equipos con 12 GB de RAM/VRAM, con la advertencia de calidad reducida que indica la propia model card.
- Inferencia con llama.cpp u Ollama en servidor modesto: el formato GGUF es directamente consumible por llama.cpp, Ollama y LM Studio, lo que simplifica el despliegue en entornos sin acceso a frameworks de alto nivel.
- Generacion y analisis de imagenes en local: al ser un modelo de vision segun la model card, con el mmproj del repositorio estatico puede emplearse en tareas de descripcion de imagenes o extraccion de informacion de capturas, aunque la calidad concreta no esta documentada.
- Fine-tuning o cuantizacion personalizada: el repositorio incluye el fichero imatrix (0,2 GB), lo que permite generar cuantizaciones propias con calibrado especifico para el dominio de aplicacion.
- Evaluacion comparativa de metodos de cuantizacion: la disponibilidad de 23 variantes con distintos niveles y anchos de bit permite medir el impacto de la cuantizacion en perplejidad y calidad para este modelo concreto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (segun los tamanos de fichero publicados, con margen adicional para KV cache): IQ1_S ~9 GB, IQ2_XXS ~10 GB, Q3_K_M ~14 GB, Q4_K_S ~16-17 GB, Q4_K_M ~17-18 GB, Q5_K_M ~20 GB, Q6_K ~24 GB.
- GPU recomendadas: RTX 4090, RTX 3090 o RTX 4080 Super (24 GB o mas) para Q4_K_M o superiores; RTX 4060 Ti de 16 GB para Q4_K_S con margen justo; A100 40 GB u H100 80 GB para Q6_K con contexto amplio y mayor throughput.
- Caben en GPU de consumo: si, las cuantizaciones IQ1_S a IQ4_XS en GPUs de 16 GB o mas; las cuantizaciones Q4_K_M y superiores requieren 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo tambien se etiqueta como `endpoints_compatible` para el inference endpoints de Hugging Face.
- Latencia y throughput: no disponibles; dependen de la cuantizacion elegida, la GPU y la longitud de contexto, y no hay datos publicados.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Fractured-Light-26B-A4B-Version-A-i1-GGUF | ~26B | no disponible | no disponible | GGUF (i1) | no disponible |
| Sorihon/Fractured-Light-26B-A4B-Version-A | ~26B | no disponible | no disponible | HF/transformers | no disponible |
| Fractured-Light-26B-A4B-Version-A-GGUF (estatico) | ~26B | no disponible | no disponible | GGUF (estatico) | no disponible |

No hay benchmarks ni datos de terceros disponibles para comparar el rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias
- La model card no declara la licencia, por lo que el uso comercial y la redistribucion no pueden evaluarse sin consultar el repositorio del modelo base.
- El modelo declara unicamente idioma ingles (`en`); el rendimiento en castellano no esta garantizado ni documentado.
- Es un merge de mergekit sin documentacion del proceso: no se conocen los modelos fuente ni los datos de entrenamiento, lo que limita la trazabilidad.
- Las cuantizaciones de muy bajo bit (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S) degradan significativamente la calidad, como indica la propia model card ("for the desperate", "very low quality").
- La etiqueta "vision model" de la model card no se acompana de ficheros mmproj en este repositorio; deben obtenerse del repositorio estatico hermano.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en produccion.
- El repositorio ocupa 309 GB, lo que hace inviable descargarlo completo en la mayoria de entornos; conviene descargar solo la variante deseada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-A-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Fractured-Light-26B-A4B-Version-A
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-A-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Fractured-Light-26B-A4B-Version-A-i1-GGUF
- Guia de uso de ficheros GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
