# javipercor/minigolfo-cauce-control-gb10-s101

## Resumen

minigolfo-cauce-control-gb10-s101 es un checkpoint experimental de la familia `parametro-golfo` / `minigolfo`, publicado por el usuario javipercor. Se trata de la reproduccion local completa de la variante "Cauce Lexico" (PR #48 de EduardGilM sobre el repositorio `parametro-golfo` de CervantesLabs), ejecutada en una unica GPU NVIDIA GB10 en BF16 compilado. El objetivo declarado es servir como control pareado dentro de una campana de evaluacion de "ramas compartidas", con un resultado reportado de 1,0388 BPB (bits por byte).

El repositorio ocupa 2.0 GB e incluye cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) en safetensors FP32, lo que permite analizar la evolucion del entrenamiento en distintos hitos. El tokenizador empleado es el oficial `spanislm-16k-baseline`, con un vocabulario de 16.384 tokens.

Su relevancia es acotada pero concreta: no es un modelo generalista listo para produccion, sino un artefacto de reproducibilidad para investigacion sobre arquitecturas de parametros compartidos en lenguas ibericas (castellano, catalan, gallego y euskera) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de parametros compartidos (familia `parametro-golfo` / "Cauce Lexico"); detalles concretos no disponibles |
| Parametros totales | No disponible (el repositorio pesa 2.0 GB en safetensors FP32 con 5 checkpoints) |
| Parametros activos | No aplica segun la informacion disponible (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en FP32/BF16 |
| Idiomas soportados | Castellano, catalan, gallego y euskera (segun las etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), 5 checkpoints |

## Arquitectura y entrenamiento

El modelo pertenece a la linea `parametro-golfo`, desarrollada por CervantesLabs, y en concreto a la variante "Cauce Lexico" introducida en el pull request #48 del repositorio por EduardGilM. El nombre `minigolfo` sugiere una version reducida de esa familia, aunque la model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni el esquema exacto de comparticion de parametros.

El entrenamiento se realizo sobre el dataset `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`) con el tokenizador oficial `spanislm-16k-baseline` de 16.384 tokens. La ejecucion se llevo a cabo integramente en una NVIDIA GB10 en BF16 compilado, y se publican checkpoints en los hitos 10 %, 25 %, 50 %, 75 % y 100 % del entrenamiento. El resultado de evaluacion reportado es de 1,0388 BPB, pensado como referencia de control pareado para comparar ramas compartidas. No se especifica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto en castellano, catalan, gallego y euskera, segun las etiquetas declaradas; no hay ejemplos de uso ni evaluaciones por idioma en la model card.
- Modelado de lenguaje y evaluacion en bits por byte (BPB), que es la metrica declarada del experimento.
- Trazabilidad experimental: los cinco checkpoints intermedios permiten estudiar curvas de aprendizaje y comparar ramas de arquitectura.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Reproduccion de experimentos de investigacion: el commit exacto, la revision del dataset y el tokenizador estan fijados explicitamente, lo que permite reconstruir la ejecucion de principio a fin en una sola GB10.
- Control pareado en campanas de ablacion: el valor de 1,0388 BPB sirve como linea base numerica frente a variantes de ramas compartidas.
- Analisis de dinamica de entrenamiento: los checkpoints en los hitos 10 %, 25 %, 50 %, 75 % y 100 % permiten medir convergencia y estabilidad sin reentrenar.
- Evaluacion de tokenizacion para lenguas ibericas: el tokenizador `spanislm-16k-baseline` (16.384 tokens) puede analizarse en terminos de eficiencia de compresion sobre castellano, catalan, gallego y euskera.
- Estudio comparado de modelos pequenos multilingues: util como referencia frente a otros minigolfo o modelos europeos de tamano similar en tareas de modelado de lenguaje.
- Base para experimentos academicos de comparticion de parametros: el artefacto es adecuado como punto de partida reproducible para tesis, trabajos de fin de master o publicaciones sobre eficiencia de parametros.
- Validacion de infraestructura de entrenamiento en GB10: el repositorio documenta una reproduccion completa en una sola GPU, util para calibrar rendimiento real en ese hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es 1,0388 BPB como control pareado de la campana de ramas compartidas; no hay datos de MMLU, HumanEval, GSM8K ni tareas equivalentes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio de 2.0 GB en safetensors FP32 con 5 checkpoints sugiere un modelo pequeno, potencialmente utilizable en GPUs consumer de 8-24 GB, pero la cifra no esta confirmada en la documentacion.
- GPU de referencia del entrenamiento: una unica NVIDIA GB10 en BF16 compilado.
- GPU recomendadas: no disponibles; por el tamano del repo, cualquier GPU con 16-24 GB o mas deberia resultar sobrada, pero es una estimacion no verificada.
- Despliegue: no se indica soporte de vLLM, llama.cpp, Ollama ni TGI. Los checkpoints publicados estan en safetensors FP32, no en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-cauce-control-gb10-s101 | No disponible | No disponible | 1,0388 BPB (control pareado) | Apache 2.0 | HF, 0 descargas, 0 likes |
| parametro-golfo (CervantesLabs) | No disponible | No disponible | No disponible | Apache 2.0 (segun el proyecto base) | GitHub, repo fuente |
| Cauce Lexico (PR #48, EduardGilM) | No disponible | No disponible | No disponible | Apache 2.0 | GitHub PR |
| Otros minigolfo | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa detallada con alternativas equivalentes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: 0 descargas y 0 likes, sin pipeline declarado y sin ejemplos de inferencia en la model card.
- No hay datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- Longitud de contexto desconocida, lo que impide planificar casos de uso con ventanas largas.
- La evaluacion reportada (BPB) no es directamente comparable con benchmarks de tareas (MMLU, HumanEval), por lo que no se puede inferir capacidad practica.
- Los pesos estan en FP32; su uso en produccion exigiria cuantizacion o conversion a formatos como GGUF, algo no documentado.
- El idioma y la arquitectura estan poco documentados; la lista de idiomas procede unicamente de etiquetas, no de evaluaciones.
- Aunque la licencia es Apache 2.0 (permite uso comercial con atribucion), al tratarse de una reproduccion sobre `parametro-golfo` y Cauce Lexico conviene verificar la atribucion y las condiciones del proyecto base antes de redistribuir derivados.
- Repositorio de un unico autor y creado y actualizado el mismo dia (2026-12-30); no consta mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/javipercor/minigolfo-cauce-control-gb10-s101
- Codigo exacto: https://github.com/Javipercor/parametro-golfo/commit/95e383658947f645d05a50f6af44bdb8451322e5
- Proyecto base parametro-golfo: https://github.com/cervanteslabs/parametro-golfo
- Cauce Lexico, PR #48: https://github.com/cervanteslabs/parametro-golfo/pull/48
- Dataset: `rubenfb23/parametro-golfo-train`, revision `afaac338583a34e7437504a26f2bfb12f7424285` (no se proporciona URL completa)
