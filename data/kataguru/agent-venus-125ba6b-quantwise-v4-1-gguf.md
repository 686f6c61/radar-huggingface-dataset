# kataguru/Agent-Venus-125BA6B-QuantWise-v4.1-GGUF

## Resumen

Agent-Venus-125BA6B-QuantWise-v4.1-GGUF es una cuantización en formato GGUF del modelo inclusionAI/Agent-Venus-125BA6B, publicada por el usuario kataguru bajo la metodología propia QuantWise 4.1. Se trata de un modelo MoE multimodal (pipeline image-text-to-text) de 128.350.804.608 parámetros en pesos completos, del que solo se activan aproximadamente 6B parámetros por token, lo que permite ejecutarlo en configuraciones híbridas GPU + RAM.

La relevancia de esta ficha radica en que el modelo es un 125B MoE multimodal con visión, con tres niveles de cuantización (Good, Medium y Small) generados directamente desde los pesos BF16 oficiales sin poda de expertos (0 % de poda), y con cuantizaciones verificadas sobre el conjunto de validación. El repositorio ocupa 231,2 GB e incluye archivos auxiliares para proyección visual (mmproj) y tablas de embeddings por capa Engram (--ple), necesarias para el motor qwen4exp.

El modelo declara soporte de llama.cpp y LM Studio, licencia qwen-community-1.0, y un rendimiento verificado de 21,2 tok/s en modo híbrido GPU + RAM con la variante Small. Su enfoque "uncensored" mediante la técnica SOMA-LAST es una característica diferencial frente a las cuantizaciones estándar del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con vision y embeddings Engram (--ple), decodificador transformer con SwiGLU |
| Parametros totales | 128.350.804.608 (según metadatos del Hub) |
| Parametros activos | Aproximadamente 6B por token |
| Longitud de contexto | 32768 tokens (configuración de ejemplo en la model card con -c 32768) |
| Tipos de cuantizacion | QuantWise 4.1 en tres niveles: Good (61,47 GiB), Medium (47,44 GiB) y Small (42,45 GiB); Engram en IQ4_NL y Q5_1; mmproj en Q8_0 y f16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp / LM Studio), con archivos divididos con llama-gguf-split para Good y Medium |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Agent-Venus-125BA6B es un MoE multimodal de unos 128.350.804.608 parámetros totales con aproximadamente 6B parámetros activos por token. La cuantización incorpora un proyector visual (mmproj) en Q8_0 o f16 para comprensión de imágenes y una tabla Engram (Per-Layer Embedding, --ple) que se carga desde RAM o SSD y no ocupa VRAM, con versiones IQ4_NL (26,82 GiB) y Q5_1 (35,76 GiB). El autor indica que la cuantización se construye directamente desde los pesos BF16 oficiales del modelo base, sin derivados de terceros y con 0 % de poda de expertos.

La metodología QuantWise 4.1 se describe en la cita como una combinación de GPTQ con Cholesky sin parches ("Zero-Patch Cholesky GPTQ"), ridge unificado para SwiGLU y rotación de Paley Hadamard para cuantización GGUF orientada a consumidores. Los tags de la model card mencionan también técnicas de quantwise-4.1, imatrix y ridge. El autor publica métricas de validación: MSE held-out X_va frente a RTN con reducciones del 30,7 % (Good), 33,1 % (Medium) y 30,1 % (Small), y una mejora de perplejidad en finés no visto del 5,62 % (de 3,9468 a 3,7248) con la variante Small. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La liberación incorpora una técnica denominada SOMA-LAST para eliminar censura en la salida.

## Capacidades

- Generación de texto conversacional en formato multi-turno (tag conversational).
- Comprensión de imágenes mediante el proyector visual mmproj (pipeline image-text-to-text).
- Razonamiento y generación de código, verificado con una salida Python "fib(n)" exacta en las pruebas del autor.
- Capacidad multilingüe parcial: el autor verifica salida correcta en finés.
- Modo agente y razonamiento multi-paso asumido por la etiqueta de modelo base Agent-Venus; no se detallan herramientas de function calling en la información disponible.
- Comportamiento "uncensored" mediante la técnica SOMA-LAST, con verificación de salida factual declarada por el autor.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Compatibilidad con llama.cpp (build b13709) y LM Studio, incluido el desplazamiento de expertos MoE a CPU mediante `-ot "\.ffn_.*_exps\.=CPU"`.

## Casos de uso

- Asistencia multimodal en local: el modelo puede procesar imágenes con el proyector mmproj Q8_0 (585 MiB) y combinarlas con contexto de 32768 tokens en un servidor llama.cpp, útil para tareas de OCR, descripción y VQA sin enviar datos a la nube.
- Generación de código en estación de trabajo: con 6B parámetros activos y 21,2 tok/s verificados en modo híbrido, es viable para completado y revisión de código en un entorno sin GPU de 80 GB.
- Agentes conversacionales de larga duración: los 32768 tokens de contexto permiten mantener conversaciones multi-turno con historial amplio; la etiqueta conversational y el modelo base orientado a agentes lo hacen adecuado para pipelines de atención al cliente.
- Investigación de cuantización: los tres niveles (Good, Medium, Small) junto con las métricas X_va MSE y perplejidad permiten estudiar el compromiso entre precisión y hardware, comparando directamente con RTN del mismo tamaño.
- Despliegue en Apple Silicon: el autor indica requisitos de 96 a 128 GB de RAM unificada, por lo que el modelo es apto para Mac de gama alta que no tienen GPU dedicada.
- Evaluación de modelos sin censura: el pipeline SOMA-LAST y las verificaciones declaradas lo orientan a experimentos de alineación y evaluación de sesgos.
- Servidor de inferencia con offload de expertos: con `-ngl 99 -ot "\.ffn_.*_exps\.=CPU"` se ejecuta en una RTX con 12-16 GB de VRAM más 64-96 GB de RAM, adecuado para prototipado con LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí aporta métricas internas de cuantización y de inferencia:

| Metrica | Good | Medium | Small |
|---|---|---|---|
| Tamano de pesos | 61,47 GiB | 47,44 GiB | 42,45 GiB |
| MSE X_va vs. RTN | 0,0290 → 0,0201 (-30,7 %) | 0,1466 → 0,0981 (-33,1 %) | 0,2691 → 0,1882 (-30,1 %) |
| Perplejidad finés no visto | No disponible | No disponible | 3,9468 → 3,7248 (-5,62 %) |
| Throughput verificado | 13,3 tok/s (-ngl 28, finés) | 22,6 tok/s | 21,2 tok/s (híbrido) |

Configuración de verificación declarada: RTX 5070 Ti + 2× RTX 5060 Ti, llama.cpp b13709, temperatura 0,0 y contexto de 2048 tokens para las pruebas de tok/s.

## Requisitos de hardware

- VRAM para inferencia al 100 % en GPU: 48-96 GB según el nivel (Medium verificado a 22,6 tok/s con 48-64 GB; Small con 48 GB; Good con 64-96 GB).
- Modo híbrido GPU + RAM: 12-16 GB de VRAM más 64-96 GB de RAM para Medium y Small; 16-24 GB de VRAM más 96 GB de RAM para Good. Exige `-ot "\.ffn_.*_exps\.=CPU"`.
- Apple Silicon: 96 GB de RAM unificada para Medium y Small; 96-128 GB para Good.
- La tabla Engram (--ple) se mantiene en RAM o SSD y no consume VRAM (26,82 GiB en IQ4_NL o 35,76 GiB en Q5_1).
- Opciones de despliegue: llama.cpp (build b13709), llama-server, LM Studio; también compatible con endpoints.
- Latencia y throughput: 21,17 tok/s verificados en modo híbrido con Small, 22,6 tok/s con Medium al 100 % GPU, 13,3 tok/s con Good y `-ngl 28`. La model card cita además 198 ms para una tarea OCR de visión con Medium (no se especifica la configuración exacta).
- GPU recomendadas: el autor no publica una lista formal; las pruebas se hicieron con una RTX 5070 Ti y dos RTX 5060 Ti. No se mencionan A100 ni H100.
- Cabe en GPU de consumo únicamente en modo híbrido con offload de expertos a CPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Agent-Venus-125BA6B QuantWise v4.1 (esta ficha) | 128.350.804.608 | ~6B | 32768 | qwen-community-1.0 | GGUF (+ mmproj, Engram) | Hub, llama.cpp, LM Studio |
| inclusionAI/Agent-Venus-125BA6B (base) | 128.350.804.608 | ~6B | No disponible | No disponible | Pesos BF16 | Hub |
| Cuantizaciones RTN del mismo modelo (referencia del autor) | 128.350.804.608 | ~6B | No disponible | No disponible | GGUF | No verificada externamente |

No se han encontrado en la información proporcionada otros modelos comparables de la misma categoría (MoE multimodal de ~125B con cuantización GGUF verificada); los datos de rendimiento comparativo con alternativas no están disponibles.

## Limitaciones y advertencias

- La licencia qwen-community-1.0 es "other" y no se detallan en la ficha las restricciones comerciales; hay que revisar el texto íntegro antes de uso en producción.
- El modelo es una cuantización de terceros (kataguru) y no está respaldado oficialmente por inclusionAI; la precisión puede degradarse respecto a los pesos BF16, especialmente en nivel Small.
- La etiqueta "uncensored" y la técnica SOMA-LAST implican que el modelo puede generar contenido sin los filtros originales del modelo base; no es apto para productos con requisitos de moderación sin capas adicionales.
- El autor reporta resultados de finés y Python en pruebas puntuales; no hay benchmarks públicos independientes de razonamiento, matemáticas ni visión.
- El despliegue en modo híbrido depende de LM Studio o llama.cpp con offload explícito de expertos MoE; no funcionará correctamente en motores que no soporten `-ot` o archivos GGUF divididos.
- Los archivos Good y Medium están divididos en dos partes, lo que incrementa la complejidad de descarga y despliegue.
- El tamaño total del repositorio (231,2 GB) y la necesidad obligatoria de la tabla Engram (--ple) para qwen4exp suponen un requisito de almacenamiento considerable.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos.
- El contexto operativo verificado en pruebas es de 2048-32768 tokens; no hay evaluación de degradación a contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Agent-Venus-125BA6B-QuantWise-v4.1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Publicación QuantWise 4.1 (DOI): https://zenodo.org/record/25700661
- Licencia qwen-community-1.0: no disponible como enlace directo en la información proporcionada.
- Repositorio de llama.cpp: no se proporciona enlace explícito en la información; se cita la versión b13709.
- LM Studio: no se proporciona enlace explícito en la información.
