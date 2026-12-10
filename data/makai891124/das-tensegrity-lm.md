# makai891124/das-tensegrity-lm

## Resumen

DAS-Tensegrity-LM es un modelo de lenguaje experimental publicado por el usuario makai891124 en Hugging Face, presentado como una "reconstruccion interdisciplinar de bajo overhead" de un modelo fundacional. Combina varias tecnicas poco habituales en un mismo diseno: pesos ternarios de 2 bits empaquetados (estilo BitNet), una capa de mezcla Walsh-Hadamard, un mecanismo de atencion hibrido basado en Gated DeltaNet con estado cuaternico de orden O(1), capas reversibles simplecticas y una mezcla de expertos (Top-2/8) denominada "Tensegrity Allosteric MoE". El autor afirma que el modelo esta fundamentado en 108 teoremas formalizados en Lean 4.35 y acoplado a un microkernel en Rust llamado tensegrity-os-kernel.

El modelo se presenta como un ejercicio de investigacion sobre eficiencia extrema: compresion de pesos de aproximadamente 7,94x frente a FP16, compresion de estado KV de 30,57x en contexto de 4k y reduccion de VRAM de activaciones de 27,08x mediante reversibilidad simplectica. El checkpoint publicado se entrena y evalua sobre WikiText-103 con tokenizador BPE de 8k, y el autor reporta una perplejidad de 429,81 en test, ligeramente por debajo de una variante "Kronecker-Legacy" (439,09) pero por encima de una linea base LLaMA densa (416,14).

La relevancia actual del modelo es fundamentalmente conceptual: explora si un modelo fundacional puede disenarse alrededor de representaciones ternarias, estado recurrente de coste constante y ejecucion no von Neumann, en lugar de la pila transformer densa convencional. No obstante, el repositorio es de muy reciente creacion, sin descargas ni likes, con documentacion limitada a la model card y sin resultados de benchmarks estandar de razonamiento, codigo o matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet con estado cuaternico (hibrido 3:1), atencion Anchor GQA, FFN con MoE Top-2/8, capas reversibles simplecticas, pesos ternarios 2-bit |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE Top-2/8 activa el 25,0% de los parametros de cada bloque segun el autor) |
| Longitud de contexto | 4k (contexto de evaluacion reportado) |
| Tipos de cuantizacion | Ternaria de 2 bits empaquetada (PrecStream, formato DTOSv1); checkpoint PyTorch en precision de entrenamiento |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.tensegrity` (arena ternaria empaquetada de 2 bits, alineada a 64 bytes), `.pt` (checkpoint PyTorch) |

## Arquitectura y entrenamiento

La arquitectura sustituye el bloque transformer denso por una pila hibrida: capas de Gated DeltaNet con representacion de estado en cuaterniones (SU(2)) que aportan estado recurrente de coste O(1), combinadas en proporcion 3:1 con atencion Anchor GQA. La FFN se reemplaza por una mezcla de expertos Top-2/8 ("Tensegrity Allosteric MoE") que activa solo el 25,0% de los parametros de cada bloque. Sobre esta pila se anaden dos mecanismos de eficiencia: capas reversibles simplecticas que permiten reconstruir activaciones en el backward (reduciendo VRAM de activaciones) y un mecanismo de "salto metabolico" basado en codificacion predictiva cortical que omite la ejecucion de la FFN en aproximadamente el 40,0% de los tokens predecibles.

Los pesos se almacenan en formato ternario de 2 bits empaquetado con mezcla Walsh-Hadamard, lo que el autor cuantifica en una compresion de 7,94x frente a FP16 y 15,89x frente a FP32. El entrenamiento y la evaluacion se realizan sobre WikiText-103 con un tokenizador BPE de 8k y un presupuesto de 921,6k tokens, segun la model card. No se especifica el numero total de tokens de entrenamiento, la composicion del dataset mas alla de WikiText-103, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla la inicializacion, el numero de capas o la dimension oculta.

El componente "no von Neumann" hace referencia a la integracion con un microkernel en Rust que mapea directamente la arena ternaria en memoria (zero-copy mediante MapViewOfFile en Windows NT) y expone un ABI de anillo de capacidades latentes en lugar de IPC basado en JSON. El autor reporta una reduccion de trafico de bus de memoria de 35,46x y una mejora de throughput de CPU de 2,93x (12.076 tok/s frente a 4.126 tok/s) en ese kernel. Estos datos corresponden al kernel, no al modelo en si, y no se han verificado de forma independiente.

## Capacidades

- Generacion de texto autoregresiva sobre el dominio de WikiText-103 (texto enciclopedico en ingles).
- Modelado de lenguaje con estado recurrente de coste constante, adecuado para secuencias largas dentro de la ventana de 4k.
- Ejecucion con pesos ternarios de 2 bits, lo que habilita despliegue de muy baja huella de memoria.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades especiales: modo de pensamiento, vision o audio: no disponibles.
- Integracion con un runtime no von Neumann propio (tensegrity-os-kernel) para inferencia de baja latencia.

## Casos de uso

- Investigacion sobre cuantizacion ternaria extrema: el modelo sirve como banco de pruebas para estudiar el impacto de pesos de 2 bits con mezcla Walsh-Hadamard en la calidad del modelado de lenguaje, comparando su PPL de 429,81 frente a lineas base densas.
- Estudio de arquitecturas recurrentes hibridas: las capas Gated DeltaNet con estado cuaternico permiten analizar el compromiso entre memoria de estado O(1) y calidad frente a atencion completa en contextos de 4k.
- Experimentacion con MoE de activacion reducida: el esquema Top-2/8 que activa el 25,0% de parametros es util para medir el equilibrio entre coste computacional y perplejidad en tareas de modelado de lenguaje.
- Prototipado de inferencia de bajo consumo en CPU: la integracion con el microkernel en Rust y el formato `.tensegrity` zero-copy permiten evaluar despliegues sin GPU con throughput reportado de 12.076 tok/s en CPU multinucleo.
- Docencia y divulgacion de tecnicas no convencionales: el modelo ilustra de forma concreta conceptos como capas reversibles, atencion linear y representaciones cuarticas, con telemetria reproducible incluida en el repositorio.
- Validacion de pipelines de compresion de estado KV: la compresion de 30,57x en contexto de 4k es un caso de estudio para tecnicas de gestion de memoria en servidores de inferencia.

## Benchmarks y rendimiento

| Modelo | PPL en test WikiText-103 (BPE-8k, presupuesto 921,6k tokens) |
|---|---|
| Dense-VonNeumann-LLaMA | 416,14 |
| DAS-Tensegrity-LM | 429,81 |
| H2Q-Kronecker-Legacy | 439,09 |

Metricas de eficiencia reportadas por el autor (RTX 4070 Ti SUPER y kernel en CPU):

| Metrica | Valor |
|---|---|
| Compresion de pesos frente a FP16 | 7,94x |
| Compresion de pesos frente a FP32 | 15,89x |
| Compresion de estado KV en contexto 4k | 30,57x |
| Reduccion de VRAM de activaciones (20 capas) | 27,08x |
| Tokens que omiten la FFN | 40,0% |
| Parametros MoE activados | 25,0% |
| Reduccion de trafico de bus de memoria (kernel) | 35,46x |
| Throughput CPU multinucleo (kernel) | 12.076 tok/s frente a 4.126 tok/s (2,93x) |
| Latencia de ABI de capacidades latentes frente a IPC JSON | 0,0012 us frente a 0,7407 us (631,19x) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma absoluta; el autor reporta una compresion de pesos de 7,94x frente a FP16, por lo que la huella depende del numero total de parametros, que no se especifica.
- GPU de referencia usada por el autor: NVIDIA GeForce RTX 4070 Ti SUPER (16 GB), suficiente para el checkpoint publicado segun la model card.
- Cabe en GPU de consumo: si, segun la telemetria del autor en una RTX 4070 Ti SUPER.
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch (`.pt`) y arena ternaria (`.tensegrity`) para el microkernel `tensegrity-os-kernel` en Rust. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12.076 tok/s en CPU multinucleo con el kernel propio (frente a 4.126 tok/s del bucle von Neumann clasico). No se reporta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-103 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAS-Tensegrity-LM | no disponible | 4k | 429,81 | MIT | Hugging Face (repo 0,1 GB) |
| Dense-VonNeumann-LLaMA (linea base del autor) | no disponible | no disponible | 416,14 | no disponible | no disponible |
| H2Q-Kronecker-Legacy (linea base del autor) | no disponible | no disponible | 439,09 | no disponible | no disponible |

No se dispone de comparaciones con modelos publicos de referencia (BitNet, LLaMA, etc.) en la informacion proporcionada; las unicas alternativas documentadas son las lineas base internas del autor.

## Limitaciones y advertencias

- Modelo de investigacion sin validacion externa: cero descargas y cero likes en el momento de la consulta, sin revision por pares ni replicaciones independientes.
- No se especifican parametros totales, numero de capas, dimension oculta ni tokens de entrenamiento, lo que impide estimar su escala real y compararlo con modelos publicos.
- El unico benchmark reportado es perplejidad en WikiText-103; no hay datos de razonamiento, codigo, matematicas ni tareas de instruccion.
- Idioma: solo se documenta entrenamiento sobre WikiText-103 (ingles); el soporte multilingue no esta disponible y probablemente sea nulo.
- Riesgo de alucinacion: no evaluado; al ser un modelo de modelado de lenguaje sin ajuste por instrucciones documentado, no es adecuado para uso conversacional directo.
- Las metricas de eficiencia (compresion, trafico de bus, latencia de ABI) proceden de la telemetria del propio autor y no han sido verificadas de forma independiente.
- La licencia MIT permite uso comercial, pero la ausencia de evaluaciones de seguridad, sesgos y robustez hace desaconsejable su uso en produccion sin auditoria previa.
- Dependencia de un runtime propietario del autor (`tensegrity-os-kernel`) para aprovechar el formato `.tensegrity`; el checkpoint `.pt` es la via estandar.
- Fecha de creacion del repositorio posterior a la fecha actual de referencia, lo que sugiere que puede tratarse de un artefacto con metadatos inconsistentes; conviene verificar la integridad antes de cualquier uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makai891124/das-tensegrity-lm
- Repositorio de teoremas Lean 4: https://github.com/makai891124-prog/das-distinction-foundations
- Microkernel no von Neumann en Rust: https://github.com/makai891124-prog/das-tensegrity-os
