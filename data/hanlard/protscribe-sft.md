# Hanlard/ProtScribe-SFT

## Resumen

ProtScribe-SFT es un modelo de lenguaje de proteinas de 9.475.349.744 parametros (aproximadamente 9B), desarrollado por Hanlard, que transforma una descripcion en lenguaje natural de una funcion proteica deseada en una secuencia de aminoacidos. Se construye mediante ajuste fino supervisado (SFT) sobre el checkpoint de preentrenamiento continuado ProtScribe-CPT, que a su vez parte del backbone Qwen/Qwen3.5-9B. El modelo forma parte de una trayectoria de entrenamiento en cuatro etapas descrita en el preprint "Toward Bounded Recursive Self-Improvement in Protein Design" (bioRxiv, doi:10.64898/2026.12.01.770703).

La relevancia de este checkpoint radica en que obtiene la mejor recuperacion media de InterPro de toda la familia evaluada en el benchmark ProteinArena (78,11 %, 2,21 puntos por encima de Claude Opus 5) y la mayor tasa de secuencias validas (100,00 % con filtrado de validez), ademas del mejor pLDDT entre las etapas posteriores al preentrenamiento continuado (77,69). Se distribuye con licencia Apache 2.0 y pesos en safetensors, y esta pensado para generacion de texto conversacional de un solo turno orientada al diseno de proteinas.

El modelo se publica junto a otros tres checkpoints de la misma trayectoria (CPT, RL-Stage1 y RL-Stage2) para que el efecto del curriculum pueda inspeccionarse etapa por etapa. Su ventana de contexto, el numero de tokens de entrenamiento y los detalles de cuantizacion no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen/Qwen3.5-9B), ajuste fino supervisado |
| Parametros totales | 9.475.349.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 18,9 GB en disco) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B (9B parametros, bf16) y se inicializa desde ProtScribe-CPT, el checkpoint de preentrenamiento continuado sobre un corpus anotado automaticamente de aproximadamente 60B tokens. Sobre esa base se aplica ajuste fino supervisado durante 950 pasos (checkpoint `top1sft_sft5e5_rl1e5-step950`). Para cada punto de conocimiento, el pipeline muestrea N candidatos y conserva el que el verificador ProTrek puntua mejor, de modo que el SFT se realiza sobre disenos filtrados por verificador (Best@N).

La tarea es de un solo turno de chat: descripcion de funcion en lenguaje natural a secuencia de aminoacidos. La trayectoria completa consta de cuatro etapas (preentrenamiento continuado, SFT, RL condicionado por recuperacion y RL composicional), cada una publicada en su propio repositorio. No se detallan en la informacion disponible innovaciones como decodificacion especulativa o atencion lineal, ni la composicion exacta del dataset de SFT mas alla del filtrado por verificador.

## Capacidades

- Generacion de secuencias de proteinas a partir de descripciones en lenguaje natural de la funcion deseada.
- Generacion de texto conversacional de un solo turno (pipeline text-generation, image-text-to-text segun los tags).
- Diseno de proteinas con alta recuperacion de dominios InterPro y plegamiento plausible (pLDDT estimado con ESMFold).
- Salida restringida al alfabeto de 20 aminoacidos estandar con longitud 1 <= |x| <= 1024 en la evaluacion.
- Capacidades multilingues: solo ingles declarado.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Diseno de proteinas guiado por texto: un investigador describe la funcion deseada ("hidrolasa con plegamiento tipo TIM barrel") y el modelo devuelve candidatos de secuencia que despues se filtran con ESMFold e InterProScan.
- Generacion de candidatos para cribado experimental: el modelo produce diez candidatos por prompt a temperatura 0,6 y top-p 0,95, lo que permite priorizar secuencias con pLDDT e InterPro recovery altos antes de sintetizarlas.
- Ingenieria de proteinas de familia conocida: gracias a su mejor recuperacion InterPro (78,11 %), es adecuado para tareas donde se busca conservar dominios funcionales anotados.
- Generacion de datos sinteticos para entrenamiento: las secuencias validas y novedosas pueden emplearse como corpus aumentado para otros modelos de proteinas.
- Investigacion en diseno computacional: sirve como linea base SFT frente a los checkpoints RL de la misma familia para estudiar el efecto del curriculum.
- Exploracion de espacio de secuencias: la alta tasa de validez (100,00 % con filtrado) reduce el coste de descartar salidas malformadas en pipelines automatizados.

## Benchmarks y rendimiento

Resultados en ProteinArena design track (870 prompts, diez candidatos por prompt; validez sobre todos los candidatos, pLDDT/IPR/novelty sobre los que pasan validez):

| Configuracion | SR / Valid | pLDDT | IPR | Novelty-Hard (Seq) |
|---|---:|---:|---:|---:|
| ProtScribe-SFT (este checkpoint) | 100,00 | 77,69 | 78,11 | 29,29 |
| ProtScribe-CPT + rules | 100,00 | 76,80 | 73,10 | 30,70 |
| ProtScribe-RL-Stage1 | 99,89 | 71,19 | 68,09 | 34,01 |
| ProtScribe-RL-Stage2 (161k) | 95,30 | 75,04 | 72,55 | 26,58 |
| Claude Opus 5 (0813) | 79,89 | 76,23 | 75,90 | 34,05 |
| Datos de laboratorio (referencia) | -- | -- | -- | -- |

Recompensa de validacion ProTrek (x100): 14,92 para SFT, frente a 23,74 en RL-Stage1, 29,18 en RL-Stage2 y 28,44 en datos de laboratorio. En la tabla por familia, la configuracion SFT + rules alcanza IPR 78,11 y pLDDT 77,69; la variante SFT + wiki + DPLM2 obtiene SR 82,72, pLDDT 73,09, IPR 67,19 y novelty 46,56.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos, mas overhead de activaciones y KV cache.
- En cuantizacion de 8 bits cabria en GPUs de 24 GB (RTX 4090, A10G); en 4 bits, en GPUs de 16 GB, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas para bf16 sin cuantizar: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IPR (ProteinArena) | pLDDT | Licencia |
|---|---:|---|---:|---:|---|
| ProtScribe-SFT | 9B | no disponible | 78,11 | 77,69 | Apache 2.0 |
| ProtScribe-RL-Stage1 | 9B | no disponible | 68,09 | 71,19 | Apache 2.0 |
| ProtScribe-RL-Stage2 | 9B | no disponible | 72,55 | 75,04 | Apache 2.0 |
| Claude Opus 5 (0813) | no disponible | no disponible | 75,90 | 76,23 | propietaria |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Tarea de un solo turno: no esta disenado para conversaciones multi-turno ni para uso como agente.
- Riesgo de alucinacion: las secuencias generadas no estan garantizadas como funcionales; requieren validacion estructural (ESMFold) y funcional (InterProScan) antes de uso experimental.
- La validez del 100,00 % se obtiene con filtro de validez aplicado; sin filtro, la tasa de secuencias validas puede ser menor (ver filas sin `rules`).
- El checkpoint SFT tiene menor novelty (29,29) que los RL o que la variante wiki + DPLM2 (46,56), lo que puede implicar menor diversidad de candidatos.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre datos de entrenamiento.
- No se dispone de informacion sobre sesgos, contexto maximo ni cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Hanlard/ProtScribe-SFT
- Coleccion ProtScribe: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design
- ProtScribe-CPT: https://huggingface.co/Hanlard/ProtScribe-CPT
- ProtScribe-RL-Stage1: https://huggingface.co/Hanlard/ProtScribe-RL-Stage1
- ProtScribe-RL-Stage2: https://huggingface.co/Hanlard/ProtScribe-RL-Stage2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.12.01.770703v5
- DOI: https://doi.org/10.64898/2026.12.01.770703
- Codigo y resultados: https://github.com/HanlardResearch/ProtScribe-protein-design
- Curvas de entrenamiento RL (SwanLab): https://swanlab.cn/@Hanlard_ZH_PCL/ProtScribe-2Stage-RL-Public/v1/392wng/runs
