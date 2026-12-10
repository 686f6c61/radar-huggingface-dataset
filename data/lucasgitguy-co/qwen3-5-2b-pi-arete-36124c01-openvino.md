# Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-OpenVINO

## Resumen

Qwen3.5-2B-Pi-Arete-36124c01-OpenVINO es una distribucion en formato OpenVINO IR del modelo Qwen3.5-2B-Pi-Arete-36124c01, un transformer de 2.000 millones de parametros derivado de la familia Qwen3.5. El autor de esta publicacion es el usuario de Hugging Face Lucasgitguy-co, que ha exportado los pesos originales mediante optimum-intel y los ha comprimido con NNCF a traves de la herramienta lvw-calibrate. El resultado son dos variantes cuantizadas, int8 e int4, pensadas para ejecutarse en CPU, GPU y NPU de Intel, asi como en CPU de Apple silicon.

El interes de esta ficha no reside en un modelo nuevo, sino en el proceso de compresion y en la evaluacion cuantitativa de la degradacion que introduce cada nivel de cuantizacion. El autor publica una tabla de divergencia KL frente al modelo BF16 de referencia, con percentil 99 y tasa de coincidencia del token mas probable, lo que permite decidir con datos que variante usar en produccion. La variante int8 alcanza una KLD media de 0,0050 y un 94,8 % de coincidencia de token superior, mientras que int4 sube a 0,0701 y un 86,1 %.

El modelo base tiene 2.000 millones de parametros y esta orientado a generacion de texto y razonamiento general, con etiquetas think segun la nomenclatura habitual de la familia Qwen3.5. La licencia es "other", lo que obliga a revisar los terminos del modelo original antes de cualquier uso comercial. El repositorio ocupa 3,1 GB e incluye los conjuntos de calibracion y la documentacion de entrenamiento y ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), exportado a OpenVINO IR |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8, 1833 MiB) e int4 (NNCF AWQ + scale-estimation con calibracion wikitext2, 1202 MiB) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base, requiere revision) |
| Formato de pesos | OpenVINO IR (compatible con optimum-intel); el modelo base ofrece tambien GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 2.000 millones de parametros perteneciente a la familia Qwen3.5. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card del repositorio OpenVINO remite a la carpeta `training/` del propio repositorio para la explicacion del entrenamiento y del proceso de ajuste fino, pero ese contenido no se ha facilitado.

La innovacion tecnica de esta publicacion es el pipeline de compresion. La exportacion se realiza con optimum-intel y la cuantizacion con NNCF: la variante int4 emplea AWQ combinado con estimacion de escala y un conjunto de calibracion basado en wikitext2. El autor incluye ademas un conjunto de validacion reservado (`calibration/heldout.txt`) y mide la divergencia KL siguiendo el mismo procedimiento que llama-perplexity para GGUF: 32 fragmentos de 512 tokens, puntuando solo la segunda mitad de cada uno, lo que suma 8.160 tokens evaluados.

## Capacidades

- Generacion de texto autoregresiva y razonamiento general, heredadas del modelo base Qwen3.5-2B.
- Modo de razonamiento con etiquetas think, segun la convencion de la familia Qwen3.5.
- Inferencia en CPU, GPU y NPU de Intel mediante OpenVINO, y en CPU de Apple silicon.
- Dos perfiles de precision intercambiables (int8 e int4) para ajustar el equilibrio entre calidad y huella de memoria.
- Compatibilidad con el ecosistema Hugging Face Transformers a traves de `OVModelForCausalLM` y `AutoTokenizer`.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en portatiles y equipos de sobremesa sin GPU dedicada: la variante int8 ocupa 1833 MiB y la int4 1202 MiB, de modo que caben holgadamente en la memoria de un portatil convencional y se ejecutan sobre la CPU con OpenVINO.
- Inferencia en dispositivos Intel con NPU: al estar exportado como OpenVINO IR, el modelo puede aprovechar la unidad neuronal integrada en procesadores Intel recientes para tareas de generacion de texto en local sin depender de la nube.
- Prototipado de asistentes conversacionales en local: un modelo de 2B cuantizado a int8 permite iterar sobre prompts y flujos multi-turno en una maquina de desarrollo, con una calidad cercana al BF16 segun la KLD medida (0,0050).
- Evaluacion de pipelines de cuantizacion: el repositorio sirve como referencia reproducible para comparar int8 frente a int4 y frente a alternativas GGUF y MLX sobre el mismo texto de validacion, con scripts publicos en `lm_kld.py`.
- Filtrado y clasificacion de texto por lotes en servidores sin acelerador: la variante int4, con 1202 MiB, permite mantener el modelo residente en memoria junto a otros procesos en un servidor de CPU.
- Educacion e investigacion: el paquete incluye conjuntos de calibracion, resultados y comandos, lo que facilita estudiar el efecto de AWQ y la estimacion de escala en un modelo pequeno antes de aplicar la tecnica a modelos mayores.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse en local sobre CPU, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

El autor publica una tabla de divergencia KL frente al modelo BF16 de referencia (commit `b76d26d`, ejecutado en PyTorch) sobre el texto reservado `calibration/heldout.txt`. Menor es mejor. La velocidad se mide generando 128 tokens nuevos con decodificacion greedy en un Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KLD media | Percentil 99 | Coincidencia token superior | tok/s |
|---|---:|---:|---:|---:|
| MLX 4bit | 0,0877 | 0,412 | 83,2 % | 84,7 |
| OpenVINO int8 (CPU) (este repositorio) | 0,0050 | 0,023 | 94,8 % | 12,6 |
| OpenVINO int4 (CPU) (este repositorio) | 0,0701 | 0,421 | 86,1 % | 12,5 |

Como referencia, el autor cita la tabla GGUF medida sobre el mismo texto con llama.cpp: Q4_K_M obtiene 0,0326 en modo estandar y 0,0145 en modo dinamico. La variante int8 de este repositorio es la que menor degradacion presenta de todas las comparadas, mientras que int4 queda en un rango similar a MLX 4bit. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada: 1833 MiB para int8 y 1202 MiB para int4, segun los tamanos de carpeta publicados; a ello hay que sumar el overhead del runtime OpenVINO y del tokenizador.
- GPU recomendadas: no disponible; el autor no especifica modelos de GPU concretos. El soporte declarado cubre CPU, GPU y NPU de Intel.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de memoria libre para int8 y 1,2 GB para int4, aunque el rendimiento medido en la tabla corresponde a CPU.
- Opciones de despliegue: OpenVINO con optimum-intel (`OVModelForCausalLM`), NNCF para la compresion y lvw-calibrate como herramienta de calibracion. El modelo base dispone ademas de variantes GGUF (llama.cpp) y MLX en repositorios separados.
- Latencia y throughput: 12,6 tok/s en int8 y 12,5 tok/s en int4 sobre CPU de Apple M4 con 16 GB, generando 128 tokens en modo greedy. No se han publicado mediciones sobre hardware Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD media (texto de validacion) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.5-2B-Pi-Arete OpenVINO int8 (este) | 2B | no disponible | 0,0050 | other | Hugging Face, OpenVINO |
| Qwen3.5-2B-Pi-Arete OpenVINO int4 (este) | 2B | no disponible | 0,0701 | other | Hugging Face, OpenVINO |
| Qwen3.5-2B-Pi-Arete MLX 4bit | 2B | no disponible | 0,0877 | other | Hugging Face, MLX |
| Qwen3.5-2B-Pi-Arete GGUF Q4_K_M | 2B | no disponible | 0,0326 (0,0145 dinamico) | other | Hugging Face, llama.cpp |

Las cuatro variantes derivan del mismo modelo base, por lo que la comparacion mide exclusivamente el efecto del formato y del nivel de cuantizacion, no diferencias de capacidad. No se dispone de datos para comparar con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- La licencia es "other" y no se detalla en la informacion proporcionada; es imprescindible consultar los terminos del modelo base antes de cualquier uso comercial.
- La variante int4 presenta una degradacion notable frente a int8: la KLD media pasa de 0,0050 a 0,0701 y la coincidencia del token superior cae del 94,8 % al 86,1 %, con un percentil 99 de 0,421 que indica colas de error apreciables.
- La variante int8, aunque mas fiel al BF16, es un 52 % mas grande (1833 MiB frente a 1202 MiB) y su velocidad medida es practicamente identica a int4 en CPU.
- Las mediciones de velocidad se han realizado unicamente en un Apple M4 con 16 GB; no hay datos de rendimiento en CPU, GPU o NPU de Intel, que es el objetivo principal del formato.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto del modelo base.
- Al ser un modelo de 2B, su capacidad de razonamiento y de codigo es limitada en comparacion con modelos mayores; la cuantizacion anade ademas ruido sobre esa base.
- El repositorio tiene un uso muy bajo (15 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no cuenta con validacion independiente de la comunidad.
- El pipeline no esta declarado en Hugging Face, lo que puede afectar a la integracion automatica con algunas herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01
- Variante GGUF del modelo base: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de evaluacion lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
