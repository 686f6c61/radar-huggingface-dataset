# jajmangold/Nanbeige4.3-3B-ninfer

## Resumen
Nanbeige4.3-3B-ninfer es una conversion al formato NInfer del modelo Nanbeige4.3-3B, un modelo de lenguaje compacto orientado a tareas de agente desarrollado por Nanbeige. El artefacto lo publica jajmangold y su unico proposito es permitir servir el modelo con el motor NInfer sobre hardware SM70 (Volta, por ejemplo V100), algo que el checkpoint original no permite con transformers estandar. El repositorio contiene dos artefactos: una copia directa en BF16 (8,4 GB) sin perdida respecto al checkpoint fuente y una version Q8 (4,6 GB) para servicio.

El modelo base es un transformer con arquitectura "Looped Transformer" de 3B parametros no de embedding, entrenado con destilacion on-policy (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL. Segun la model card, supera a todas las lineas base de 4B o menos en 41 benchmarks y lidera frente a modelos de 9B y 15B en el promedio general, con un modo "non-thinking" de baja latencia. Es relevante ahora para quien necesite un agente local de 3B en GPUs Volta antiguas, donde la mayoria de motores modernos ya no dan soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con bucles) |
| Parametros totales | 3B (parametros no de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (sin perdida) y Q8 groupwise |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | .ninfer (nanbeige43-3b.bf16.ninfer, nanbeige43-3b.q8.ninfer) |
| Modelo base | Nanbeige/Nanbeige4.3-3B |
| Motor de inferencia | NInfer (ninfer-3090, PRs #797, #798, #800) |
| Tamano del repositorio | 13,3 GB |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura Looped Transformer con 3B parametros no de embedding. Segun la model card, el entrenamiento incluye una etapa de destilacion on-policy (OPD) situada entre SFT y RL, que transfiere capacidades agenticas de largo horizonte desde Nanbeige4.3-33B al estudiante de 3B. La OPD combina alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta, y cura los datos centrandose en turnos criticos y propensos a error donde el profesor destaca y el estudiante aun falla. La model card menciona tambien formatos de contexto hibridos que mezclan modos con y sin razonamiento.

La conversion a NInfer no altera los pesos: el artefacto BF16 se declara sin perdida respecto al checkpoint fuente. El autor verifica en SM70 (V100) que la numerica del forward coincide con la referencia FP32 de Hugging Face (argmax 67/67 posiciones de prefill) y que el motor pasa las pruebas end-to-end (tokens, chat, reutilizacion de prefijo). NInfer implementa decodificacion con grafos CUDA, especulacion por n-gramas y recuantizacion Q8_0 al cargar.

## Capacidades
- Generacion de texto en ingles y chino.
- Razonamiento y modo "non-thinking" (`enable_thinking=False`) para interaccion de baja latencia.
- Codigo y tareas de ingenieria de software de largo horizonte.
- Uso de herramientas (tool use) y comportamiento agentico multi-turno.
- Tareas de investigacion profunda y trabajo de oficina profesional.
- Generalizacion entre distintos arneses de agente (CodeBuddy Code, DeepSeek Harness y Claude Code, segun la model card).
- Soporte de reutilizacion de prefijo en el motor NInfer.

## Casos de uso
- Agente de programacion local en V100: el modelo puede ejecutar bucles de edicion y uso de herramientas en un arnes tipo Claude Code o CodeBuddy Code, aprovechando que la model card reporta buen rendimiento en Terminal-Bench 4.1 y DeepSWE y que NInfer soporta decodificacion con grafos CUDA.
- Servicio de chat de baja latencia en chino e ingles: con el modo non-thinking y el artefacto Q8 (4,6 GB), se obtiene un asistente conversacional en GPUs Volta sin necesidad de GPU de datacenter moderna.
- Automatizacion de tareas de oficina: generacion de documentos, resumenes y flujos administrativos en entornos donde la model card reporta ventaja en OfficeQA-Pro v2 frente a lineas base de 4B o menos.
- Investigacion profunda asistida: descomposicion de preguntas en pasos, busqueda y sintesis multi-turno, apoyada en la reutilizacion de prefijo del motor para mantener contexto de conversacion.
- Rehabilitacion de infraestructura antigua: despliegue de un agente de 3B en servidores con V100 que no pueden usar motores modernos con kernels para arquitecturas mas nuevas.
- Prototipado de agentes multi-paso: evaluacion de arneses propios contra un modelo pequeno con buena generalizacion entre arneses, antes de escalar a modelos mayores.

## Benchmarks y rendimiento
La model card no publica cifras numericas por benchmark; solo afirma que el modelo supera a todas las lineas base de 4B o menos en 41 benchmarks y que lidera el promedio general frente a modelos de 9B y 15B. Los unicos datos numericos disponibles son de rendimiento del motor en SM70 (V100):

| Metrica | Valor |
|---|---|
| Coincidencia argmax en prefill (vs. referencia FP32) | 67/67 posiciones |
| Decodificacion Q8 | ~59 tok/s |
| Prefill con 128 tokens y Q8 | ~1100 tok/s |
| Pruebas end-to-end del motor | superadas |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~8,4 GB para el artefacto BF16 y ~4,6 GB para el Q8, mas memoria de trabajo del motor y cache KV.
- GPU objetivo: SM70/Volta, verificado en V100. El repositorio esta pensado para esta generacion.
- No se indica compatibilidad con GPUs consumer modernas (RTX 4090, etc.); el soporte de NInfer se documenta para SM70.
- Despliegue: exclusivamente con un build de NInfer que incluya los PRs #797 (tokenizer Metaspace), #798 (modelo y forward) y #800 (cableado del motor, decodificacion con grafos CUDA, especulacion por n-gramas y recuantizacion Q8_0 al cargar).
- No es cargable con transformers estandar.
- Throughput medido en V100 con Q8: ~59 tok/s en decodificacion y ~1100 tok/s en prefill de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-ninfer | 3B (no embedding) | no disponible | Apache 2.0 | HF, formato .ninfer |
| Nanbeige/Nanbeige4.3-3B | 3B (no embedding) | no disponible | Apache 2.0 | HF, transformers estandar |
| Nanbeige4.3-33B | 33B | no disponible | no disponible | HF, modelo profesor |
| Nanbeige4.2-3B | 3B | no disponible | no disponible | HF, modelo predecesor |

La model card menciona lineas base de 4B o menos, 9B y 15B, pero no las identifica por nombre, por lo que no se ofrece una comparativa nominal con alternativas concretas.

## Limitaciones y advertencias
- Solo soporta ingles y chino; no hay datos de otros idiomas.
- No es cargable con transformers estandar: requiere un build de NInfer con los PRs indicados, lo que limita su portabilidad.
- El soporte de hardware documentado se limita a SM70/Volta; no hay evidencia de funcionamiento en otras arquitecturas.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de contexto largo.
- Los benchmarks de calidad se describen de forma agregada sin cifras por tarea, lo que dificulta validar afirmaciones concretas.
- Riesgo de alucinacion inherente a un modelo de 3B; no se documentan mitigaciones especificas.
- Sesgos conocidos no documentados.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto depende de un motor externo cuyas condiciones no se detallan en el repositorio.
- El repositorio tiene 49 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/jajmangold/Nanbeige4.3-3B-ninfer
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo predecesor: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Motor NInfer: https://github.com/ashalliants/ninfer-3090
- Informe tecnico (PDF): https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Discord: https://discord.gg/H6pNjbt8Ad
