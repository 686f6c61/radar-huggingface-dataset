# 0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF es una coleccion de cuantizaciones GGUF del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario 0xref. El modelo base es una arquitectura hibrida de NVIDIA que combina Mamba-2 (SSM), capas de atencion NoPE y mezcla de expertos (MoE), con 31.577.940.288 parametros totales y aproximadamente 3B parametros activos. El modelo esta orientado a razonamiento, generacion de codigo agentico y conversacion.

La relevancia de esta publicacion radica en la tecnica de cuantizacion FiskQ (Fisher-Knapsack Quantization), que resuelve un problema especifico del modelo base: sus dimensiones (hidden_size 2688, intermedio MoE 1856, experto compartido 3712) son divisibles por 32 pero no por 256, lo que provoca que la cuantizacion estandar de llama.cpp con Q4_K_M caiga a Q5_0 uniforme. FiskQ asigna tipos de bloque GGUF estandar (Q8_0, Q5_0, IQ4_NL, MXFP4) por tensor mediante un algoritmo de mochila guiado por sensibilidad KL-Fisher.

El resultado son cuatro niveles de cuantizacion que van de 17,12 GB a 24,41 GB, pensados para caber en GPU de consumo de 24 GB (RTX 3090, 4090, 5090) con contexto amplio, manteniendo una alta fidelidad frente al modelo BF16 original de 63,18 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 (SSM) + MoE + atencion NoPE; 52 capas (23 Mamba-2, 23 MoE, 6 NoPE Attention) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_0_XL, Q5_0, Q4_NL, Q4_S (bloques GGUF Q8_0, Q5_0, IQ4_NL, MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida poco convencional: 23 capas Mamba-2 (state space model), 23 capas de mezcla de expertos y 6 capas de atencion sin codificacion posicional (NoPE Attention), sumando 52 capas. La dimension oculta es 2688, con intermedio MoE de 1856 y experto compartido de 3712. Los detalles sobre el dataset de entrenamiento, numero de tokens, composicion y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion FiskQ. Se perfila la sensibilidad KL-Fisher exacta en las 52 capas y se resuelve un problema de mochila global (multiple-choice knapsack) que asigna Q8_0, Q5_0, IQ4_NL o MXFP4 a cada tensor. Posteriormente, cada tensor se optimiza mediante descenso de coordenadas con Hessiana por Gauss-Seidel en CUDA (cdvp_block_step_qk32), con compensacion de error GPTAQ y Hessianas ReLU² por experto con Empirical-Bayes. El codigo de cuantizacion es open source en github.com/daboisadasd/fiskq, y el enfoque es una extension del trabajo GSQ+RCO de ISTA-DASLab.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento y codigo agentico, segun las etiquetas del repositorio (agentic-coding, reasoning).
- Capacidad de razonamiento multi-paso y modo de pensamiento (etiquetas think), segun las etiquetas del modelo base.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible (el modelo es de texto).

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de asistencia a programadores y revision de codigo, ya que las etiquetas del repositorio indican orientacion a agentic-coding y razonamiento. La cuantizacion Q5_0 mantiene un 96,35% de acuerdo Top-1 en Code+Math frente a BF16.
- Agentes autonomos multi-paso: la arquitectura MoE con ~3B parametros activos permite ejecutar tareas de planificacion y uso de herramientas con coste computacional reducido por token generado, adecuado para bucles agenticos.
- Asistente de razonamiento en local: los niveles Q4_NL y Q4_S (18,53 GB y 17,12 GB) permiten desplegar un modelo de razonamiento de 31,6B en equipos con 20-24 GB de VRAM, sin depender de la nube.
- Atencion al cliente automatizada: con la ventana de contexto del modelo base (no disponible) y la cuantizacion Q5_0, se puede gestionar conversaciones multi-turno en una sola GPU de 24 GB.
- Procesamiento de contexto largo: el nivel Q4_NL esta disenado para maximizar el presupuesto de KV cache, lo que lo hace adecuado para tareas de resumen y analisis de documentos extensos.
- Investigacion en cuantizacion: los ficheros de recetas de asignacion por tensor (carpeta allocations/) y el kl_summary.json permiten reproducir y comparar estrategias de cuantizacion en modelos hibridos SSM+MoE.
- Despliegue en estaciones de trabajo con llama.cpp: al usar bloques GGUF estandar, cualquier motor compatible con llama.cpp puede cargar estos pesos sin forks personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de divergencia KL y acuerdo Top-1 frente al modelo BF16 de 63,18 GB en cuatro dominios:

| Nivel | Tamano | Compresion | FineWeb KL↓ (Top-1↑) | WT2 OOD KL↓ (Top-1↑) | Code+Math KL↓ (Top-1↑) | LongCtx KL↓ (Top-1↑) | Media 4 dominios KL↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| FiskQ-Q5_0_XL | 24,41 GB | 2,59x | 0,02205 (93,02%) | 0,02714 (91,91%) | 0,01589 (96,50%) | 0,01679 (93,72%) | 0,02047 |
| FiskQ-Q5_0 | 21,82 GB | 2,90x | 0,02785 (92,65%) | 0,03235 (91,13%) | 0,01776 (96,35%) | 0,01987 (93,33%) | 0,02446 |
| FiskQ-Q4_NL | 18,53 GB | 3,41x | 0,05707 (89,36%) | 0,06436 (87,68%) | 0,02541 (95,20%) | 0,03282 (91,22%) | 0,04492 |
| FiskQ-Q4_S | 17,12 GB | 3,69x | 0,09498 (85,44%) | 0,10804 (83,45%) | 0,04402 (92,83%) | 0,07212 (86,49%) | 0,07979 |

El salto de Q4_NL a Q5_0 reduce la KL media casi a la mitad (0,04492 a 0,02446) manteniendo el ajuste en 24 GB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,12 GB (Q4_S), 18,53 GB (Q4_NL), 21,82 GB (Q5_0), 24,41 GB (Q5_0_XL), sin contar KV cache ni overhead del runtime.
- GPU recomendadas: RTX 3090, RTX 4090 y RTX 5090 (24 GB) para el nivel Q5_0; 32 GB o mas de VRAM o memoria unificada (Mac 36+ GB) para Q5_0_XL.
- Cabe en GPU de consumo: si, en RTX 3090/4090/5090 con los niveles Q5_0, Q4_NL y Q4_S; Q5_0_XL requiere 32 GB o memoria unificada.
- Opciones de despliegue: llama.cpp y cualquier motor compatible con GGUF estandar (por ejemplo, Ollama o servidores basados en llama.cpp). No se mencionan vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona como referencia metodologica el trabajo GSQ+RCO de ISTA-DASLab, pero no ofrece una comparativa de rendimiento con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La informacion sobre sesgos conocidos, idiomas soportados y riesgo de alucinacion del modelo base no esta disponible en la documentacion proporcionada.
- La licencia openmdw-1.1 (etiquetada como "other" en el Hub) debe revisarse antes de uso comercial; no se detallan restricciones en la informacion disponible.
- La cuantizacion introduce perdida de fidelidad frente al BF16; en el nivel Q4_S la KL media asciende a 0,07979 y el Top-1 en FineWeb baja al 85,44%.
- Los niveles Q5_0 y Q5_0_XL dejan poco margen de VRAM en GPU de 24 GB y 32 GB respectivamente, por lo que el contexto efectivo puede verse limitado por el tamano de la KV cache.
- La longitud de contexto del modelo base no esta indicada, por lo que no se puede garantizar el comportamiento en ventanas muy largas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que implica poca validacion comunitaria.
- Requiere una version reciente de llama.cpp (la model card indica "use a recent llama.cpp", aunque el texto aparece truncado en la informacion proporcionada).

## Enlaces

- Repositorio GGUF: https://huggingface.co/0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Codigo de cuantizacion FiskQ: https://github.com/daboisadasd/fiskq
- Trabajo de referencia GSQ+RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
