# mangaba-ai/Mangaba-AI-Nordeste-4B

## Resumen

Mangaba-AI-Nordeste-4B es un adaptador de ajuste fino DoRA publicado por mangaba-ai (atribuido en la model card al Prof. Dheiver Santos) sobre el modelo abierto Qwen/Qwen3-4B-Instruct-2507. Su proposito es especializar un modelo de lenguaje de 4B parametros en portugues de Brasil como asistente de la plataforma Mangaba AI y del conocimiento empresarial de la region Nordeste de Brasil (Ceara, Pernambuco, Bahia y Paraiba). No es un modelo con pesos completos: el repositorio contiene un adaptador MLX de bajo rango que debe cargarse junto a la base cuantizada en 4 bits mlx-community/Qwen3-4B-Instruct-2507-4bit.

El modelo resuelve un problema muy concreto: disponer de un asistente local, ejecutable en Apple Silicon con 16 GB de memoria unificada, que responda con exactitud sobre productos de mangaba.ia.br y sobre companias y polos industriales del Nordeste brasileño. La relevancia actual radica en que demuestra el coste real de especializar dominios con tecnicas de adaptacion parametro-eficiente (rank 16, 12 capas, 110 ejemplos) en lugar de recurrir a modelos de cientos de miles de millones de parametros, inviables en equipos de consumo.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507 (transformer denso, 4B parametros, licencia Apache-2.0), aunque la ficha del adaptador no documenta longitud de contexto, datos de entrenamiento del modelo base ni evaluacion de benchmarks estandar. El ajuste se hizo enteramente en portugues de Brasil y el repo tiene un tamano publicado de 0,0 GB, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DoRA (Weight-Decomposed Low-Rank Adaptation) sobre Qwen3-4B-Instruct-2507; transformer denso en el modelo base |
| Parametros totales | No disponible (el adaptador DoRA tiene rango 16 en 12 capas; el modelo base tiene 4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenada en 4-bit MLX (mlx-community/Qwen3-4B-Instruct-2507-4bit); otros formatos no disponibles |
| Idiomas soportados | Portugues de Brasil (PT-BR); el modelo base soporta mas idiomas, no documentados aqui |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador MLX (library_name: mlx); pesos base en formato MLX cuantizado 4-bit |

## Arquitectura y entrenamiento

El modelo es un adaptador DoRA (variante de LoRA con descomposicion de pesos) de rango 16 aplicado sobre 12 capas del modelo Qwen/Qwen3-4B-Instruct-2507, en su version cuantizada a 4 bits y convertida al runtime MLX de Apple Silicon. La cadena de procedencia documentada es: Qwen/Qwen3-4B-Instruct-2507 (Alibaba Qwen, Apache-2.0) -> mlx-community/Qwen3-4B-Instruct-2507-4bit -> ajuste DoRA -> Mangaba-AI-Nordeste-4B. El adaptador oficial se encuentra en `adapters_dora_best/` y la configuracion de entrenamiento en `dora_config.yaml`.

El dataset de entrenamiento consta de 110 ejemplos en formato chat con campo `system` (archivo `data/train.jsonl`), todos con el system prompt de la persona Mangaba AI. Las fuentes de datos son el contenido institucional de mangaba.ia.br (productos como Mangaba Chat, Pixel, Voice, Router, Agent, Edge AI, IoT, Core y Runtime; modelos de negocio SaaS, White Label, Framework y End-to-End) y conocimiento sobre empresas y polos industriales del Nordeste de Brasil (M. Dias Branco, Grendene, Hapvida, J. Macedo, Esmaltec, Ypio ca, Grupo Edson Queiroz, Solar Coca-Cola, Acumuladores Moura, Grupo Joao Santos, Braskem/Camacari, Bahiagas, Grupo Sao Braz, polos de Suape, Pecem y Camacari, confecciones del Agreste, energia eolica y fruticultura del Vale do Sao Francisco). La model card indica que la seleccion de checkpoint se hizo por menor val loss (aproximadamente 0,53, minimo en la iteracion 350 con 0,453), descartando el checkpoint final para evitar sobreajuste, y que la consistencia del system prompt, mas que la tecnica, fue la que produjo el mayor salto en val loss (de 0,87 a 0,528). No se documenta uso de RLHF, DPO ni SFT adicional.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil, con el formato de chat del modelo base.
- Respuesta factual especializada en la plataforma Mangaba AI (mangaba.ia.br): productos, modelos de negocio y despliegue on-premises.
- Conocimiento sobre empresas y economia del Nordeste de Brasil: polos industriales, energia renovable y agronegocio.
- Persona de asistente brasileña activada mediante system prompt.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (razonamiento, codigo, matematica), no evaluadas en esta ficha.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente sobre productos Mangaba AI: el adaptador responde con la nomenclatura exacta de la plataforma (Mangaba Chat, Pixel, Voice, Router, Agent, Edge AI, IoT, Core, Runtime) y sus modos de licenciamiento, algo que un modelo generico suele confundir o inventar.
- Onboarding comercial: consultas sobre modelos de negocio SaaS, White Label, Framework y End-to-End, con argumentarios sobre soberania de datos y despliegue on-premises.
- Inteligencia empresarial regional: preguntas sobre empresas del Nordeste (sede, sector, productos) y polos industriales de Suape, Pecem y Camacari, utiles en plataformas de analisis sectorial o guias internas.
- Tutor o guia economico en portugues de Brasil: explicar la cadena de valor de la energia eolica y la fruticultura del Vale do Sao Francisco en un entorno local sin conexion a la nube.
- Inferencia local en portatiles Apple Silicon: el modelo cabe en 16 GB de memoria unificada, por lo que sirve como asistente offline en campo o entornos con restricciones de confidencialidad.
- Base de punto de partida para nuevos ajustes DoRA: el pipeline `setup.sh` / `run.sh` permite reciclar la configuracion (rango 16, 12 capas) para otras empresas o dominios en portugues.
- Demostraciones y evaluaciones educativas: ilustrar el impacto de la calidad del dataset y del system prompt en la val loss de un ajuste parametro-eficiente.

## Benchmarks y rendimiento

Los datos publicados por el autor se limitan a metricas de entrenamiento y a una evaluacion manual de exactitud factual; no hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | Valor |
|---|---|
| Exactitud factual (10 preguntas, 10 respuestas) | Base: 2 aciertos, 7 errores; ajustado: 6 aciertos, 3 errores |
| Val loss minima | 0,453 en la iteracion 350 (checkpoint del adaptador) |
| Val loss aproximada del adaptador final | ~0,53 |
| Salto por consistencia del system prompt | 0,87 -> 0,528 |
| MMLU / HumanEval / GSM8K | No disponible |

La propia model card advierte que una val loss menor mide ajuste al dataset y no precision generica, y cita errores residuales en hechos discriminatorios como Acumuladores Moura y la confusion entre Grendene y Melissa.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 2-3 GB para la base de 4B en 4 bits MLX mas el adaptador DoRA (rango 16 en 12 capas), sin contar el contexto. Dato no publicado por el autor; el modelo se entreno y ejecuta con 16 GB de MacBook Air M5.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4/M5) con MLX; no hay soporte documentado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Macs con 16 GB de memoria unificada (incluso MacBook Air). En GPU discretas no se documenta, al ser un adaptador MLX.
- Opciones de despliegue: `mlx-lm` (`python -m mlx_lm generate --adapter-path ...`), descarga via `huggingface-cli`; vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-AI-Nordeste-4B | Adaptador DoRA sobre 4B | No disponible | 6/10 aciertos factuales en evaluacion propia | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B denso | No disponible | 2/10 aciertos en la evaluacion del autor | Apache-2.0 | Popular en Hugging Face |
| mlx-community/Qwen3-4B-Instruct-2507-4bit | 4B base en 4 bits MLX | No disponible | No disponible | Apache-2.0 | Hugging Face |
| zai-org/GLM-5.1 (citado en la card) | ~753B | No disponible | No disponible | No disponible | Necesitaria ~1,5 TB; inviable en 16 GB |

No se dispone de comparativa con otros modelos especializados en portugues de Brasil en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere cargar el adaptador junto a la base especifica mlx-community/Qwen3-4B-Instruct-2507-4bit; no es un modelo autonomo.
- Riesgo de alucinacion en hechos empresariales regionales: el autor reconoce errores en Acumuladores Moura y confusion entre Melissa y Grendene por dilucion de datos.
- Dataset muy pequeno (110 ejemplos) y centrado en mangaba.ia.br, lo que limita la generalizacion fuera de ese dominio.
- Validacion exclusivamente sobre el propio conjunto de 10 preguntas del autor; sin benchmark independiente.
- El comportamiento depende fuertemente del system prompt: la card indica que la consistencia del mismo explica el mayor salto de rendimiento.
- Longitud de contexto no documentada; no recomendado para conversaciones muy largas sin verificar el limite real de la base.
- Solo documentado para portugues de Brasil; no se evalua su calidad en otros idiomas.
- Licencia Apache-2.0 sin restricciones comerciales conocidas, pero sin garantias de idoneidad para produccion.
- Entrenado y pensado para MLX/Apple Silicon; el despliegue en stacks Linux/CUDA no esta soportado en la informacion disponible.
- El adaptador forma parte de una estructura de proyecto local (`finetuning-mlx`) cuyas rutas y scripts pueden requerir ajustes; el repo publicado pesa 0,0 GB y no tiene actividad registrada.

## Enlaces

- [Hugging Face: mangaba-ai/Mangaba-AI-Nordeste-4B](https://huggingface.co/mangaba-ai/Mangaba-AI-Nordeste-4B)
- [Modelo base: Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [Base cuantizada: mlx-community/Qwen3-4B-Instruct-2507-4bit](https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit)
- [Coleccion Mangaba AI de ajustes finos en portugues](https://huggingface.co/collections/mangaba-ai/mangaba-ai-ajustes-finos-em-portugues-6b0c19c6fb054100327464ed)
- [Sitio de Mangaba AI](https://www.mangaba.ia.br/)
- [MLX (Apple)](https://github.com/ml-explore/mlx)
- [zai-org/GLM-5.1](https://huggingface.co/zai-org/GLM-5.1)
