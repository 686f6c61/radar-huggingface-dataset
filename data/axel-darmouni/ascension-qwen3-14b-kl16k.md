# axel-darmouni/ascension-qwen3-14b-kl16k

## Resumen

Ascension Qwen3-14B KL16K es un adaptador LoRA de destilación (distillation) publicado por axel-darmouni sobre el modelo base Qwen/Qwen3-14B. No se trata de un modelo completo, sino de un conjunto de pesos PEFT que se aplica sobre una revisión concreta del modelo base (commit 40c0698...) para especializarlo en la toma de decisiones dentro de un entorno de juego: recibe una observación compacta y un menú ordenado de acciones legales, y emite la elección. El autor lo presenta como la entrega de su equipo (liderado por @axeld5) para la competición White Circle Halo.

El interés técnico del artefacto es acotado y muy específico: documenta un experimento de imitación sobre 16.000 decisiones de un profesor denominado AlphaDefect Ironclad EMA v24782 en Slay the Spire 2 v0.114.0, replicado sobre seis tamaños densos del modelo base. La model card reporta una mejora en la concordancia codiciosa restringida con el profesor (de 89 a 151 coincidencias sobre un panel de 256 decisiones) y una reducción de la KL profesor-política de 4,84507 a 0,60256.

Es relevante únicamente como referencia metodológica para quien investigue destilación de políticas sobre modelos Qwen3 o evaluación de agentes en entornos con espacio de acciones discreto. El propio autor advierte de que el rendimiento en juego real y la retención de capacidades generales del adaptador no se han evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-14B |
| Parametros totales | no disponible (adaptador LoRA; el repo ocupa 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención de rango 16 con alpha 32, aplicado sobre Qwen3-14B, un transformer denso. El entrenamiento se realizó con Halo 1.3.1 durante una época sobre una GPU Hyperbolic H200, en BF16, con padding a la derecha, batch de 8, semilla 42 y 2.000 actualizaciones con decaimiento coseno desde una tasa de aprendizaje de 0,0001. El autor indica que el barrido original con padding a la izquierda se detuvo por pérdida no finita y que la comparación se reinició con padding a la derecha.

Los datos de entrenamiento son 16.000 decisiones procedentes del conjunto ascension-transfer-16k, generadas por el profesor AlphaDefect Ironclad EMA v24782 sobre Slay the Spire 2 v0.114.0. El mismo conjunto se empleó sobre seis tamaños densos para comparar. No se documentan fases de RLHF ni DPO; el objetivo es puramente de imitación (destilación por KL y concordancia con la acción del profesor bajo decodificación codiciosa restringida al menú de acciones legales).

## Capacidades

- Selección de acción en un espacio discreto y ordenado de opciones legales, condicionada a una observación compacta del entorno.
- Decodificación restringida: el modelo se evalúa emitiendo una elección entre las opciones válidas suministradas externamente.
- Imitación de una política profesora (AlphaDefect Ironclad EMA v24782) en el dominio del juego Slay the Spire 2.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) para este adaptador.
- Capacidades multilingües: no disponibles.
- Retención de capacidades generales del modelo base: no evaluada según el autor.

## Casos de uso

- Investigación en destilación de políticas: servir de referencia reproducible para estudiar cómo un adaptador LoRA de rango 16 transfiere el comportamiento de un profesor a un modelo denso de 14B con un presupuesto de 2.000 actualizaciones.
- Evaluación de agentes en entornos discretos: usar el adaptador como política de referencia en un banco de pruebas con menú de acciones legal, midiendo concordancia con el profesor y KL.
- Reproducción de experimentos de padding: el autor documenta el fallo con padding a la izquierda y el reinicio con padding a la derecha, lo que permite replicar y analizar el efecto del padding en la estabilidad del entrenamiento.
- Comparación entre tamaños de modelo: al haberse entrenado el mismo conjunto sobre seis tamaños densos, el adaptador sirve como punto de comparación en estudios de escalado de imitación.
- Prototipado de políticas para juegos de cartas por turnos: integrar el adaptador en un bucle que construya la observación compacta y el menú de opciones, y consuma la elección del modelo.
- Docencia y formación: ejemplo práctico de flujo PEFT completo (preparación de datos, configuración LoRA, entrenamiento en H200 y evaluación con panel de desarrollo).

## Benchmarks y rendimiento

| Metrica | Antes | Despues |
|---|---|---|
| Concordancia codiciosa restringida con AlphaDefect (panel de 256 decisiones) | 89 coincidencias | 151 coincidencias |
| KL profesor-politica | 4,84507 | 0,60256 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor señala que el panel de 256 decisiones se usó para seleccionar el modelo y que se trata de una medida de imitación, no de rendimiento en juego.

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido (el repositorio ocupa 0,0 GB), por lo que el coste de almacenamiento es despreciable frente al modelo base.
- Para inferencia se requiere cargar Qwen3-14B completo más el adaptador. En BF16, el modelo base de 14B necesita aproximadamente 28 GB de VRAM solo para pesos, más memoria para activaciones y caché KV.
- GPU recomendadas: H200 (usada en entrenamiento), A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) resulta insuficiente en BF16 y requiere cuantización.
- En GPU de consumo: viable con cuantización de 4 bits (por ejemplo, GGUF Q4) en tarjetas de 12-16 GB, aunque el adaptador se distribuye en safetensors y su conversión a GGUF no está documentada.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama previa conversión. No se documentan latencia ni throughput.
- Entrenamiento: una GPU H200 durante una época con 2.000 actualizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascension Qwen3-14B KL16K | LoRA sobre 14B | no disponible | Destilacion de politica para Slay the Spire 2 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros adaptadores de la competicion Halo | no disponible | no disponible | Destilacion sobre el mismo conjunto | no disponible | no disponible |

No se dispone de información sobre adaptadores comparables de la misma competición ni de resultados que permitan una comparación cuantitativa más allá del modelo base.

## Limitaciones y advertencias

- El autor declara explícitamente que el rendimiento en juego y la retención de capacidades generales no se han evaluado para este adaptador.
- La métrica reportada es de imitación (concordancia con el profesor y KL), no de calidad de decisión ni de victoria en el juego.
- El adaptador está ligado a una revisión concreta del modelo base (commit 40c0698...); aplicarlo sobre otra revisión puede degradar el comportamiento.
- Requiere un formato de entrada específico: observación compacta y menú ordenado de opciones legales. Fuera de ese formato no hay garantías.
- El panel de desarrollo de 256 decisiones se usó para seleccionar el modelo, por lo que las cifras reportadas pueden estar optimistas respecto a un conjunto de test independiente.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; al ser un adaptador de política, la salida esperada es una elección entre opciones válidas.
- Licencia Apache 2.0 permite uso comercial, pero los derechos de terceros (incluido el juego y el profesor) permanecen con sus titulares, según indica el NOTICE.
- El repositorio no incluye pesos del modelo base; es necesario descargarlo por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axel-darmouni/ascension-qwen3-14b-kl16k
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18
- Conjunto de datos: https://huggingface.co/datasets/axel-darmouni/ascension-transfer-16k
- Informe de transferencia: https://huggingface.co/spaces/axel-darmouni/ascension-transfer
