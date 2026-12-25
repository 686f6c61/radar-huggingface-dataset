# ambitionmagician/drbrentallenjensen-virology

## Resumen

`ambitionmagician/drbrentallenjensen-virology` es un modelo especializado en virologia publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un ajuste fino del modelo base SmolLM3-3B de HuggingFaceTB, con un adaptador especializado fusionado y distribuido unicamente en formato GGUF cuantizado en Q4_K_M de aproximadamente 1,9 GB.

El objetivo declarado es ofrecer un asistente offline de estudio sobre virologia: replicacion viral, ciclos de infeccion, vacunas, inmunidad del huesped y lectura de informes de brotes. La propuesta de valor es la ejecucion local sin nube ni cuenta, pensada para entornos sin conectividad. El autor lo presenta explicitamente como una demo gratuita de un kit "Pro" de pago con un modelo mayor y una biblioteca de referencia.

Es relevante ahora por dos motivos: demuestra el patron de especializacion barata sobre modelos abiertos pequenos con distribucion via Ollama, y porque el propio autor publica una metrica de evaluacion (delta de F1 sobre un examen propio) junto con advertencias claras sobre sus limites. El modelo tiene 132 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B); detalles de atencion y capas no disponibles |
| Parametros totales | 3.075.098.624 (3,08 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de HuggingFaceTB/SmolLM3-3B, un transformer decoder-only de 3.075.098.624 parametros. Sobre ese modelo base se ha aplicado un adaptador especializado en virologia que, segun la model card, esta fusionado en los pesos finales antes de la cuantizacion a GGUF Q4_K_M. No se detalla el metodo de ajuste (LoRA, QLoRA, SFT completo), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO: todos esos datos figuran como no disponibles.

La unica evidencia cuantitativa de entrenamiento publicada es una "receipt" de examen: un delta de +0,7065 de F1 medio sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen de virologia propio del autor, retirado del entrenamiento. El propio autor advierte que se trata de ejercicios plantillados dentro de la distribucion y que una puntuacion de examen no garantiza rendimiento en campo.

## Capacidades

- Generacion de texto conversacional en ingles, con foco declarado en virologia: replicacion viral, ciclos de infeccion, inmunidad y vacunas.
- Explicaciones simplificadas de conceptos tecnicos ("explain an idea simply").
- Comparacion entre opciones o mecanismos y desarrollo de ejemplos paso a paso.
- Generacion de preguntas tipo examen y simulacion de cuestionarios de estudio.
- Redaccion de preguntas para consultar a un experto humano.
- Funcionamiento totalmente offline en hardware de consumo.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito ni capacidades multimodales (vision, audio).

## Casos de uso

- Estudio de conceptos de virologia sin conexion: el modelo puede explicar mecanismos de replicacion o inmunidad en un portatil modesto, util en aulas, laboratorios de campo o vuelos donde no hay red.
- Preparacion de examenes: generar cuestionarios y preguntas de repaso sobre ciclos de infeccion y respuesta inmune, aprovechando su entrenamiento especifico en la materia.
- Lectura asistida de informes de brotes: pedir resumenes y aclaraciones de terminologia en informes epidemiologicos en ingles, con la advertencia de verificar cifras contra la fuente primaria.
- Apoyo a la comunicacion cientifica: borradores de explicaciones divulgativas sobre vacunas y respuesta inmunitaria para publicos no tecnicos.
- Triage de preguntas en entornos educativos: primer nivel de respuesta a dudas de estudiantes antes de escalar al docente, reduciendo carga repetitiva.
- Prototipado de asistentes especializados: servir como base para desarrolladores que quieran evaluar el patron de especializacion sobre SmolLM3-3B antes de entrenar su propio dominio.
- Uso como banco de pruebas de cuantizacion: su tamano (1,9 GB en Q4_K_M) permite medir latencia y calidad en CPU o GPU de gama baja en pipelines de llama.cpp u Ollama.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Examen propio de virologia (held-out, ejercicios plantillados) | +0,7065 de F1 medio sobre conjuntos de tokens frente al modelo base SmolLM3-3B |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es interna, del autor, y no es comparable con evaluaciones publicas de terceros.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,9 GB de pesos en Q4_K_M; en la practica, entre 2,5 y 3,5 GB de memoria total contando contexto y overhead del runner (estimacion basada en el tamano del archivo, no dato del autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para 3B parametros.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y tambien en CPU con llama.cpp, dado el tamano reducido.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-virology`), llama.cpp y cualquier runner compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Distribucion | Notas |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-virology | 3,08 B | No disponible | Apache-2.0 | GGUF Q4_K_M, Ollama, HF | Especializado en virologia, solo ingles |
| HuggingFaceTB/SmolLM3-3B (base) | 3,08 B | No disponible en la informacion proporcionada | Apache-2.0 | Safetensors y GGUF en el Hub | Modelo generalista; el especialista reporta +0,7065 F1 sobre el en su examen propio |
| Modelos generalistas de ~3B (p. ej. familia Llama 3.2 3B o Qwen 2.5 3B) | ~3 B | No disponible en la informacion proporcionada | Licencias diversas | Multiples formatos | No se dispone de comparacion directa con este especialista |

La comparativa con alternativas de dominio (otros especialistas en virologia o biomedicina de ~3B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor lo califica como "small demo model": puede ser fluido y estar equivocado. No es sustituto de juicio profesional licenciado, normativa vigente ni procedimientos de sitio.
- Riesgo de alucinacion relevante en un dominio de salud: cualquier dato clinico, epidemiologico o de seguridad debe verificarse contra fuentes primarias.
- La metrica reportada (+0,7065 F1) proviene de ejercicios plantillados dentro de la distribucion de entrenamiento; no es una garantia de rendimiento en campo.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Longitud de contexto no documentada, lo que impide planificar usos con documentos largos.
- Licencia Apache-2.0: permisiva para uso comercial, pero al derivar de SmolLM3-3B conviene revisar las condiciones del modelo base y las obligaciones de atribucion.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines automatizados que requieran llamadas a funciones.
- Adopcion muy baja (132 descargas, 0 likes) y mantenimiento por un unico autor independiente: riesgo de falta de soporte y de actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-virology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-virology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
