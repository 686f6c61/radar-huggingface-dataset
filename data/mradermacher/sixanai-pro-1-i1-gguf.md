# mradermacher/SixanAI-Pro-1-i1-GGUF

## Resumen

SixanAI-Pro-1-i1-GGUF es la distribucion en formato GGUF del modelo SixanAI-Pro-1, publicada por mradermacher, un cuantizador habitual de Hugging Face que convierte modelos originales a formatos ligeros y ejecutables en hardware de consumo. El modelo base, SixanAI/SixanAI-Pro-1, es un modelo conversacional multilingue etiquetado con la familia gemma4 y entrenado con tecnicas de ajuste fino eficiente (peft, dora, trl).

La relevancia de esta publicacion radica en que ofrece cuantizaciones con imatrix (metodo i1) en un rango muy amplio de precisiones, desde 3,4 GB en IQ1_S hasta 6,3 GB en Q6_K, lo que permite desplegar el modelo en equipos con memoria limitada. El repositorio incluye ademas el fichero imatrix original (0,1 GB) para quienes quieran generar sus propias cuantizaciones.

La model card indica que se trata de un modelo de vision (los ficheros mmproj se distribuyen en el repositorio estatico complementario) y que el modelo base esta entrenado sobre la arquitectura gemma4. No se proporcionan datos sobre numero de parametros, longitud de contexto ni composicion del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como gemma4 en la model card) |
| Parametros totales | no disponible (el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizacion imatrix i1) |
| Idiomas soportados | multilingue (lista de idiomas concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors en el repositorio del modelo base) |

## Arquitectura y entrenamiento

El modelo base SixanAI/SixanAI-Pro-1 esta etiquetado con la familia gemma4, lo que sugiere que deriva de la arquitectura Gemma 4 de Google. Los metadatos indican un proceso de ajuste fino con PEFT, DoRA (una variante de LoRA) y TRL (Transformer Reinforcement Learning), lo que apunta a un entrenamiento de ajuste fino parametrizado eficiente, posiblemente con tecnicas de preferencia (RLHF/DPO) dado el uso de TRL, aunque la model card no detalla el metodo exacto.

La cuantizacion de mradermacher utiliza el metodo i1 con fichero imatrix, un enfoque de cuantizacion con importancia ponderada que mejora la calidad frente a cuantizaciones estaticas de tamano equivalente. El repositorio incluye tambien una version estatica en SixanAI-Pro-1-GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas concretas del modelo base.

## Capacidades

- Generacion de texto conversacional multilingue.
- Capacidades de vision, segun la model card ("This is a vision model"), con ficheros mmproj disponibles en el repositorio estatico.
- Ajuste fino con PEFT/DoRA y entrenamiento con TRL, orientado a tareas conversacionales.
- Compatible con text-generation-inference y endpoints compatibles con la API de transformers.
- No se especifican en la informacion disponible capacidades de tool calling, agentes, modo thinking ni razonamiento multi-paso.

## Casos de uso

- Chat conversacional multilingue en local: el modelo puede ejecutarse con llama.cpp u Ollama en precisiones Q4_K_M (5,4 GB) o inferiores, adecuado para asistentes personales en equipos de consumo.
- Aplicaciones de vision por computador en local: con los ficheros mmproj del repositorio estatico, puede procesar imagenes junto a texto para tareas de descripcion o respuesta visual, aunque no se detallan capacidades especificas.
- Prototipado rapido de aplicaciones conversacionales: las cuantizaciones IQ2_M (3,9 GB) a IQ3_M (4,8 GB) permiten pruebas en portatiles con GPU integrada o dedicada de gama media.
- Despliegue en entornos con memoria restringida: las cuantizaciones IQ1_S (3,4 GB) y IQ1_M (3,5 GB) sirven para entornos donde el modelo completo no cabe, asumiendo perdida de calidad.
- Generacion de contenido multilingue: el modelo esta etiquetado como multilingue y puede emplearse para tareas de traduccion o redaccion en varios idiomas, aunque la lista concreta no esta disponible.
- Integracion en pipelines con TGI: la etiqueta text-generation-inference y endpoints_compatible indica compatibilidad con el servidor de Hugging Face para servir el modelo via API.
- Investigacion y evaluacion comparativa: el fichero imatrix y las multiples cuantizaciones permiten estudiar el impacto de cada nivel de cuantizacion en la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El tamano de cada cuantizacion permite estimar la VRAM necesaria para pesos: desde 3,4 GB (IQ1_S) hasta 6,3 GB (Q6_K), sin contar cache KV ni overhead.
- Con cuantizaciones Q4_K_M (5,4 GB) o Q5_K_M (5,8 GB) cabe en GPUs de consumo con 8 GB de VRAM (RTX 3060 8 GB, RTX 4060, RTX 3070) y tambien en 6 GB con cuantizaciones IQ3/IQ4.
- Las cuantizaciones IQ4_XS (5,1 GB) y Q4K_S (5,3 GB) son la opcion recomendada para 8 GB de VRAM.
- Para GPUs de 4 GB son necesarias cuantizaciones IQ2/IQ3, con menor calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y potencialmente TGI con soporte GGUF; la model card remite a los README de TheBloke para uso de GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SixanAI-Pro-1-i1-GGUF | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| SixanAI-Pro-1-GGUF (estatico) | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF estatico) |
| Otros modelos de la familia gemma4 | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para construir una comparativa detallada con modelos alternativos. Los modelos estrechamente comparables serian otras cuantizaciones GGUF de la familia gemma4, pero no se dispone de especificaciones de estos en el material consultado.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- Las cuantizaciones IQ1/IQ2 tienen calidad notablemente inferior; la propia model card las describe como "for the desperate" o "mostly desperate".
- Se trata de un modelo conversacional con posible riesgo de alucinacion, no cuantificado en la informacion disponible.
- La lista concreta de idiomas soportados no esta detallada; solo se indica "multilingual".
- La longitud de contexto, el dataset de entrenamiento y los benchmarks no estan disponibles, lo que impide evaluar su rendimiento frente a alternativas.
- Aunque la licencia es Apache 2.0, que permite uso comercial, no se verifica si los datos de entrenamiento o el modelo base imponen restricciones adicionales.
- Es necesario verificar la compatibilidad real con TGI y con la arquitectura gemma4 en las versiones actuales de llama.cpp y Ollama, dado que la etiqueta gemma4 puede referirse a una arquitectura muy reciente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SixanAI-Pro-1-i1-GGUF
- Repositorio estatico: https://huggingface.co/mradermacher/SixanAI-Pro-1-GGUF
- Modelo base: https://huggingface.co/SixanAI/SixanAI-Pro-1
- Lista de descargas del cuantizador: https://hf.tst.eu/model#SixanAI-Pro-1-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
