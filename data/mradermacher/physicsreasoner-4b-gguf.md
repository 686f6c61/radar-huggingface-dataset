# mradermacher/PhysicsReasoner-4B-GGUF

## Resumen

PhysicsReasoner-4B-GGUF es la colección de cuantizaciones en formato GGUF publicada por mradermacher del modelo base rvbabu/PhysicsReasoner-4B, un modelo de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) especializado en razonamiento físico y educativo, entrenado mediante aprendizaje por refuerzo con GRPO. El modelo original ha sido ajustado sobre dos conjuntos de datos: rvbabu/PhysicsReasoner-Problems y TIGER-Lab/WebInstruct-verified, con el objetivo de mejorar la resolución de problemas de física y el razonamiento paso a paso.

Esta versión GGUF está pensada para su despliegue local con llama.cpp y otros runtimes compatibles (Ollama, LM Studio, vLLM), ofreciendo 13 cuantizaciones estáticas que van desde Q2_K (2,1 GB) hasta f16 (8,8 GB). El modelo está orientado principalmente a inglés, es conversacional y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta publicación radica en que permite ejecutar un modelo de razonamiento especializado en física en hardware de consumo, algo poco habitual en modelos con entrenamiento por refuerzo, y facilita su integración en aplicaciones educativas, tutores automáticos y pipelines de resolución de problemas científicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (probablemente basada en Qwen2.5-3B o similar, no confirmado en la información disponible); pipeline: reinforcement-learning |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; archivos mmproj en Q8_0 y f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base PhysicsReasoner-4B fue entrenado mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), una técnica derivada de PPO que emplea recompensas basadas en grupos de respuestas para optimizar el razonamiento de múltiples pasos. Esta metodología, popularizada por modelos como DeepSeek-R1, permite mejorar capacidades de razonamiento matemático y científico sin necesidad de un modelo crítico separado.

Los datos de entrenamiento provienen de dos fuentes: rvbabu/PhysicsReasoner-Problems, un conjunto de problemas de física, y TIGER-Lab/WebInstruct-verified, un corpus verificado de instrucciones web. La información disponible no detalla el número exacto de tokens utilizados, la composición precisa del dataset ni si se aplicaron fases adicionales de RLHF o DPO. La cuantización GGUF fue realizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estáticas sin imatrix ponderada.

## Capacidades

- Generación de texto conversacional en inglés con soporte multi-turno.
- Razonamiento paso a paso orientado a problemas de física y ciencias.
- Resolución de problemas educativos y explicación de conceptos físicos.
- Capacidades multimodales aparentes: la publicación incluye archivos mmproj (proyección multimodal) en Q8_0 y f16, lo que sugiere soporte para entrada de imágenes (visión) en el modelo base, aunque no se detalla en la información disponible.
- Entrenado con refuerzo (GRPO) para mejorar la calidad del razonamiento.
- Soporte de despliegue compatible con endpoints (tag endpoints_compatible) y vLLM.
- No se documenta explícitamente soporte de tool calling, function calling ni capacidades de agente multi-paso.

## Casos de uso

- Tutoría automática de física: el modelo puede explicar paso a paso problemas de mecánica, termodinámica o electromagnetismo, aprovechando su entrenamiento por refuerzo orientado al razonamiento; adecuado para plataformas educativas que necesitan respuestas didácticas en inglés.
- Generación de ejercicios y soluciones: dado un tema, el modelo puede producir problemas de física con su desarrollo, útil para profesores que preparan materiales o para generadores automáticos de bancos de preguntas.
- Asistente de estudio offline en portátil: al ocupar apenas 2,7 GB en Q4_K_S, puede ejecutarse en un portátil con 8 GB de RAM mediante llama.cpp u Ollama, permitiendo a estudiantes practicar sin conexión ni costes de API.
- Integración en plataformas de e-learning: con licencia Apache 2.0 y soporte vLLM (según los tags), puede desplegarse en un servidor gestionado atendiendo consultas de física para alumnos de secundaria y universidad.
- Evaluación automática de respuestas: el modelo puede servir como juez o generador de soluciones de referencia en pipelines de evaluación de problemas de física, aunque su ventana de contexto no está documentada y limita el tamaño de los enunciados largos.
- Prototipado de pipelines de razonamiento científico: útil para investigadores que quieren probar técnicas de RL aplicadas a dominios STEM en un modelo compacto antes de escalar a variantes mayores.
- Análisis de diagramas físicos (si se confirma la capacidad multimodal): los archivos mmproj permitirían interpretar figuras o gráficas acompañadas de enunciado textual, caso a validar en despliegue real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos):
  - Q2_K: ~2,1 GB.
  - Q3_K_S / Q3_K_M: ~2,2–2,5 GB.
  - Q4_K_S / Q4_K_M: ~2,7–2,9 GB (recomendados por el autor de la cuantización).
  - Q5_K_S / Q5_K_M: ~3,2–3,3 GB.
  - Q6_K: ~3,7 GB.
  - Q8_0: ~4,7 GB.
  - f16: ~8,8 GB.
  - Si se usa visión, añadir ~0,5 GB (mmproj Q8_0) u ~0,8 GB (mmproj f16).
- GPU compatibles: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100, H100 son válidas en cuantizaciones altas. El modelo f16 cabe en RTX 3080/4080 (≥10 GB) o A100 40 GB.
- Caben en GPU de consumo: sí, desde Q2_K hasta Q8_0 en tarjetas de 6–8 GB; f16 requiere ≥10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, vLLM (con adaptadores GGUF), text-generation-webui. El tag endpoints_compatible facilita el uso con API compatible con OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 4,3B parámetros en Q4_K_M sobre una RTX 3090 se espera un rango típico de decenas de tokens por segundo, pero es una estimación orientativa no confirmada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysicsReasoner-4B (GGUF, mradermacher) | 4,33B | No disponible | No disponible | Apache 2.0 | Hugging Face (esta publicación) |
| Qwen2.5-3B-Instruct | 3B | 32K | MMLU ~64 | Apache 2.0 | Hugging Face, ampliamente disponible |
| Llama 3.2 3B Instruct | 3B | 128K | MMLU ~63 | Llama 3.2 Community | Hugging Face, meta |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32K | MMLU ~59 | MIT | Hugging Face |

Nota: las cifras de los modelos comparables son orientativas y proceden de publicaciones conocidas fuera de la información proporcionada; este apartado debe considerarse meramente comparativo de categoría y no de rendimiento directo, dado que PhysicsReasoner-4B no publica benchmarks en la ficha.

## Limitaciones y advertencias

- Idioma: entrenado y etiquetado únicamente en inglés; su rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Ventana de contexto: no documentada en la información disponible; no es posible garantizar resolución de problemas con enunciados extensos.
- Riesgo de alucinación: al ser un modelo de razonamiento refinado con RL y sin datos de benchmarks publicados, no existen garantías cuantificadas de fiabilidad en respuestas físicas; validar en producción.
- Sesgos: no se proporciona información sobre sesgos demográficos o domain-specific; los datos de WebInstruct-verified pueden introducir sesgos de dominio web.
- Licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene verificar la licencia del modelo base original por si se añadieron términos adicionales no reflejados en esta ficha.
- Cuantizaciones: las etiquetas Q2_K, Q3_K_S y Q3_K_M pueden producir degradaciones significativas de calidad; el autor recomienda Q4_K_S o Q4_K_M.
- Imatrix: no hay cuantizaciones ponderadas con imatrix publicadas por mradermacher para esta versión, lo que puede afectar la calidad frente a cuantizaciones con matriz de importancia.
- MMProj: la existencia de archivos mmproj sugiere capacidad multimodal, pero no se documenta su uso correcto ni los requisitos de contexto para visión.
- Modelo recién publicado (0 descargas, 0 likes en el momento de la consulta): falta validación comunitaria y pruebas independientes.

## Enlaces

- Página Hugging Face de esta cuantización: https://huggingface.co/mradermacher/PhysicsReasoner-4B-GGUF
- Modelo base: https://huggingface.co/rvbabu/PhysicsReasoner-4B
- Conjunto de datos de problemas: https://huggingface.co/datasets/rvbabu/PhysicsReasoner-Problems
- Conjunto de datos de instrucciones verificadas: https://huggingface.co/datasets/TIGER-Lab/WebInstruct-verified
- Página de descarga resumida del cuantizador: https://hf.tst.eu/model#PhysicsReasoner-4B-GGUF
- Ejemplo de README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Web del cuantizador (nethype GmbH): https://www.nethype.de/
