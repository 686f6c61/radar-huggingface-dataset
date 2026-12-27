# hwanchang00/Qwen3.5-27B-1225-SkillPair-WithoutSkill-3ep

## Resumen

Qwen3.5-27B-1225-SkillPair-WithoutSkill-3ep es un ajuste fino por supervisión completa (Full SFT) publicado por el usuario hwanchang00 sobre el modelo base Qwen/Qwen3.5-27B. Se corresponde con la condición "Accepted environment without skills" de un experimento de ablación con Mini-SWE-Agent, orientado a evaluar el efecto de entrenar agentes con trayectorias de resolución de tareas sin la capa de habilidades (skills) adicionales. El ajuste actualiza todas las capas del decodificador de texto y la cabeza de salida, mientras que los pesos de visión y de predicción multi-token permanecen sin cambios respecto al modelo original.

El entrenamiento empleó 1.011 trayectorias por época (3.033 vistas efectivas) procedentes del archivo privado without_skill.jsonl.zst, con un total de 133.579.232 tokens de entrada y 84.158.201 tokens de pérdida del asistente, sin truncar ninguna trayectoria. El proceso se realizó en tres épocas continuas sobre 8 GPU H200, con una ventana de contexto máxima de 262.144 tokens y licencia Apache 2.0.

Su relevancia es metodológica: permite reproducir y auditar una ablación concreta sobre agentes de edición de software (SWE) con un modelo de 27.781.427.952 parámetros, y sirve como punto de referencia frente a la variante con skills. No es un modelo publicado oficialmente por el equipo Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (decodificador transformer con pesos de visión y predicción multi-token, tipología qwen3_5) |
| Parametros totales | 27.781.427.952 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (máximo durante el entrenamiento, tokenizer y plantilla de chat nativos) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors en BF16/FP32; no se publican versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); archivo lossless .tar.zst en archive/ con manifiesto SHA256 del modelo de 2 épocas |
| Tamaño del repositorio | 98,9 GB |
| Modelo base | Qwen/Qwen3.5-27B |
| Pipeline | text-generation (image-text-to-text en la carga con AutoModelForImageTextToText) |
| Fecha de creación | 2026-12-27 18:10:51 UTC |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5-27B, cargada mediante `AutoModelForImageTextToText` con procesador asociado, es decir, decodificador de texto con soporte de entrada imagen-texto. El ajuste fine-tuning actualiza únicamente las capas del decodificador de texto y la cabeza de salida; los pesos de visión y los de predicción multi-token no se modifican. No se especifican más detalles de la arquitectura interna (atención provista, número de capas, cabezas o tipo de attention) en la documentación aportada.

El entrenamiento consistió en Full SFT con esquema de cosine learning rate extendido a 192 pasos de optimizador: 128 actualizaciones iniciales más 64 de continuación. El continuo restauraó el optimizador, los pesos maestros FP32, los momentos de Adam y el estado del RNG para aplicar solo el tramo final del cosine; pico de LR inicial de 1e-5 con warmup lineal del 3 % (4 pasos), y 2,6476726e-06 en el primer paso de continuación, decayendo a 0 en 192 pasos totales con 6 pasos de warmup en la curva completa. Optimizador Distributed Fused AdamW (beta 0.9 y 0.999, epsilon 1e-8, weight decay 0, gradient clipping 1.0). El batch es de 16 trayectorias globales con microbatch 1 y packing THD por batch global online; la pérdida se calcula únicamente sobre tokens de razonamiento, contenido, llamadas a herramientas y fin de turno del asistente. Precisión BF16 con pesos maestros, gradientes y estados de Adam en FP32, semilla 1234 re-mezclada en cada época, sobre 8 GPU H200 con TP 4, CP 2, DP 1 y recomputación completa de activaciones.

## Capacidades

- Generación de texto conversacional integrada en la familia Qwen3.5-27B, con soporte de modo thinking (etiquetas think en la plantilla de chat).
- Generación y ejecución de tareas agenticas multi-paso orientadas a SWE (edición de repositorios, exploración de código, ejecución de comandos) gracias al bloque de trayectorias de entrenamiento.
- Soporte de llamadas a herramientas (tool calls) incluido explícitamente en la máscara de pérdida de entrenamiento.
- Razonamiento condicionado sobre tokens de razonamiento y contenido del asistente.
- Procesamiento imagen-texto a través de la pila `AutoModelForImageTextToText` heredada del base, aunque los pesos de visión no fueron actualizados durante el SFT.
- Capacidades multilingües no documentadas en la ficha; dependen del modelo base Qwen3.5-27B.
- Ventana de contexto larga: entrenado con un máximo de 262.144 tokens sin truncar trayectorias.

## Casos de uso

- Reproducción de la ablación Mini-SWE-Agent sin skills: sirve para comparar, contra la variante con skills, el impacto de entrenar agentes exclusivamente con trayectorias de entorno aceptado y sin catálogo de habilidades.
- Investigación en aprendizaje por imitación de agentes: el archivo de 1.011 trayectorias por época y máscara estricta sobre tokens del asistente permite estudiar cómo el SFT de 3 épocas afecta a la generalización de tareas SWE.
- Evaluación de trayectorias con ventana de 262.144 tokens: permite auditar si el modelo reproduce estrategias de exploración de repositorios y búsqueda de archivos en entornos largos sin truncar.
- Base experimental comparativa para ablaciones de skills: al compartir arquitectura, base Qwen3.5-27B y datos filtrados comunes con el modelo de 2 épocas, aísla el efecto de la tercera época y del tramo final del cosine.
- Generación de código con herramienta: las llamadas a herramientas están dentro de la máscara de pérdida, por lo que puede usarse en pipelines de agentes que editan código en modo no interactivo.
- Estudio de sensibilidad a la duración del SFT: comparar 2 frente a 3 épocas para decidir si el coste adicional de cómputo justifica la ganancia empírica en tareas agenticas.
- Procesamiento multimodal ligero: carga con `AutoModelForImageTextToText` y `AutoProcessor` permitiendo entradas imagen-texto, aunque el rendimiento visual debería validarse porque los pesos de visión no fueron entrenados en este run.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha solo documenta la configuración de entrenamiento, el conteo de pasos (192), tokens de entrada (133.579.232) y tokens de pérdida del asistente (84.158.201), sin cifras de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada: ~55,6 GB solo para pesos en BF16 (27,78 mil millones de parámetros × 2 bytes). Con el procesador y espacio de activaciones, la inferencia realista de larga ventana se sitúa por encima de 60-70 GB.
- GPU recomendadas: 8 GPU H200 para el entrenamiento (TP 4, CP 2, DP 1). Para inferencia, H200 o H100 de 80 GB permiten ejecución holgada en BF16.
- Consumer GPU: no cabe en una GPU de consumo (24 GB o menos) en BF16. Con cuantización de 4 bits podría acercarse a 16-18 GB, pero no se publican pesos cuantizados ni resultados de calidad.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoProcessor` (flujo documentado). Para vLLM, TGI, llama.cpp u Ollama no se aportan pesos GGUF ni configuración específica en la ficha.
- Latencia y throughput: no disponibles.
- Tamaño en disco: repositorio de 98,9 GB, que incluye el archivo `.tar.zst` de los pesos de 2 épocas junto a los pesos activos. Se puede descargar solo lo necesario con `--exclude 'archive/*'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-1225-SkillPair-WithoutSkill-3ep | 27.781.427.952 | 262.144 tokens | Full SFT 3 épocas, 1.011 trayectorias/época | Apache 2.0 | Hugging Face (repositorio de usuario) |
| hwanchang00/Qwen3.5-27B-1225-SkillPair-WithoutSkill-2ep | No disponible explícitamente | No disponible | Full SFT 2 épocas (base del 3ep) | Apache 2.0 | Hugging Face (archivado dentro del 3ep) |
| Qwen/Qwen3.5-27B | No disponible explícitamente | No disponible en la ficha | Modelo base generalista | No disponible en la información aportada | Hugging Face |

Las variantes "SkillPair-WithoutSkill" (2ep y 3ep) son comparables directas entre sí y frente al base Qwen3.5-27B. No se aportan datos de rendimiento que permitan ordenar cuantitativamente las tres opciones.

## Limitaciones y advertencias

- Sesgos: no disponibles; el ajuste hereda los sesgos del modelo base Qwen3.5-27B, no evaluados aquí.
- Riesgo de alucinación: no se publican evaluaciones; el entrenamiento sobre 1.011 trayectorias por época es reducido y puede favorecer la memorización de formatos de trayectoria.
- Dominio limitado: el SFT está centrado en la condición "Accepted environment without skills" de Mini-SWE-Agent, por lo que las capacidades fuera de este dominio pueden degradarse respecto al base.
- Idiomas: no especificados en la ficha; no hay evidencia de que el SFT haya preservado los idiomas no presentes en el dataset de trayectorias.
- Contexto: aunque la ventana es de 262.144 tokens, no hay evaluación de calidad en longitudes cercanas al límite tras el SFT.
- Licencia: Apache 2.0 sobre el ajuste, pero conviene verificar la licencia del modelo base Qwen3.5-27B y del dataset privado sin trayectorias de skills antes de uso comercial.
- Repositorio experimental: 0 descargas y 0 likes en la fecha de creación, sin revisión externa; el autor recomienda usar el archivo `archive/` con verificación SHA256 para recuperar fielmente los pesos de 2 épocas.
- Pesos de visión sin actualizar: las prestaciones imagen-texto dependen íntegramente del modelo base y no han sido comprobadas.
- Advertencia de carga: usar `AutoModelForImageTextToText`, no `AutoModelForCausalLM`, para que el procesador y el flujo documentado se apliquen correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-SkillPair-WithoutSkill-3ep
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Revisión del base usada en el ajuste: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Modelo de 2 épocas: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-SkillPair-WithoutSkill-2ep
- Dataset de ablación (privado): https://huggingface.co/datasets/hwanchang00/data_ablation_1225/blob/f7421f5426412c68e1d0bcf2f3f279b1d6e0a7a1/skill_ablation/trajectories/without_skill.jsonl.zst
- Archivo lossless de los pesos de 2 épocas: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-SkillPair-WithoutSkill-3ep/resolve/main/archive/Qwen3.5-27B-1225-SkillPair-WithoutSkill-2ep.tar.zst
- Manifiesto SHA256 del archivo: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-SkillPair-WithoutSkill-3ep/blob/main/archive/manifest.json
