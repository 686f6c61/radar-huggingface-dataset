# hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo hletrd/kanana-2-o-1.3b-Uncensored, una variante sin censura del modelo Kanana de 1.300 millones de parametros. El autor de la cuantizacion es hletrd, que publica una familia completa de versiones (8, 6, 4 y 3 bits) para ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo resuelve el problema de desplegar un LLM conversacional bilingue (coreano e ingles) en dispositivos con memoria limitada, como portatiles Mac, reduciendo el peso a 0,84 GB.

La arquitectura subyacente es de tipo transformer con decodificador denso (denominada step3p5 en la model card), con 1.455.663.872 parametros totales. La cuantizacion aplica un esquema de 3 bits por peso con group_size=64 sobre las 224 proyecciones lineales del decodificador, manteniendo los embeddings y la cabeza de salida (lm_head) en 8 bits para preservar calidad. Emplea una tecnica de optimizacion basada en Hessiana (OBS de dos pasadas con refinado Gauss-Seidel acoplado de escala y sesgo) que reduce el error cuadratico medio de la Hessiana un 80% frente a la cuantizacion por redondeo simple (RTN).

Es relevante para desarrolladores que quieran probar inferencia local en Mac sin GPU dedicada, aceptando una perdida notable de fidelidad respecto al modelo BF16 original. La model card advierte explicitamente que las versiones por debajo de 4,5 bits por peso estan pensadas para dispositivos con memoria limitada, y los datos de fidelidad publicados confirman esa degradacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador denso (step3p5), solo texto |
| Parametros totales | 1.455.663.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (group_size=64) en 224 proyecciones lineales; embeddings y lm_head en 8 bits (group_size=64) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm >= 0.31.3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de decodificador denso con 1.300 millones de parametros (1.455.663.872 exactos segun los safetensors), identificado en la model card como arquitectura step3p5. La variante aqui descrita es una cuantizacion post-entrenamiento: no se ha reentrenado el modelo, sino que se han comprimido los pesos del modelo base sin censura publicado por hletrd. La cuantizacion afecta a las 224 proyecciones lineales del decodificador, aplicando un esquema de 3 bits con group_size=64 y una optimizacion de dos pasadas basada en la Hessiana (OBS) con cuatro barridos de refinado acoplado de escala y sesgo mediante Gauss-Seidel, lo que segun el autor reduce el MSE de la Hessiana un 80% respecto a RTN.

Los encoders de vision y audio del modelo original se han omitido, por lo que esta variante es exclusivamente de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card menciona ficheros auxiliares (AIHUB_DATASETS.md, NOTICE) que documentan el origen de los datos, pero su contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Respuestas sin censura (variante "Uncensored" del modelo base), orientada a contenido que los modelos alineados rechazan.
- Razonamiento y respuesta a preguntas generales (la model card incluye un ejemplo de pregunta sobre la capital de Corea del Sur).
- Inferencia local en Apple Silicon mediante mlx-lm, sin necesidad de GPU dedicada.
- No soporta vision ni audio en esta variante (encoders omitidos).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `python -m mlx_lm generate` en un portatil Apple Silicon para validar prompts y flujos conversacionales antes de desplegar la version de mayor precision en servidor.
- Asistente conversacional bilingue coreano-ingles en dispositivos con poca memoria: el peso de 0,84 GB permite mantener el modelo cargado junto a otras aplicaciones en equipos de 8 GB de RAM unificada.
- Generacion de texto creativo sin restricciones de contenido: la variante Uncensored resulta adecuada para experimentacion literaria o de investigacion sobre filtrado y alineamiento, con las cautelas legales correspondientes.
- Evaluacion de tecnicas de cuantizacion: util como referencia practica para estudiar el impacto de 3 bits frente a 4, 6 y 8 bits, ya que el autor publica las cuatro variantes con metricas de fidelidad comparables.
- Educacion e investigacion sobre modelos pequenos: permite a estudiantes ejecutar un LLM de 1.300 millones de parametros en hardware asequible para experimentos de prompting y analisis de sesgos.
- Pruebas offline y entornos sin conectividad: al ejecutarse localmente con mlx-lm, no requiere llamadas a API externas, lo que facilita escenarios de privacidad o redes aisladas.
- No recomendado para produccion con requisitos de calidad alta: la fidelidad medida (75,38% de top-1 en WikiText-2) es insuficiente para tareas donde la precision sea critica.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion medidas en mlx-lm 0.31.3 contra la referencia MLX BF16 de texto, sobre WikiText-2 (80x512), Chat (33x512) y un conjunto bilingue Held-out (39x512). No son benchmarks de capacidad (MMLU, HumanEval, GSM8K), sino de divergencia respecto al modelo sin cuantizar.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,55 GB | 0,002152 | 97,51% | 0,001334 | 98,17% | 0,001827 | 97,69% | 0,001771 | 6/7 |
| MLX 6-bit | 1,27 GB | 0,005247 | 95,83% | 0,004215 | 96,86% | 0,005333 | 96,11% | 0,004932 | 6/7 |
| MLX 4-bit | 0,98 GB | 0,042427 | 88,96% | 0,039666 | 90,67% | 0,052364 | 88,43% | 0,044819 | 6/7 |
| MLX 3-bit | 0,84 GB | 0,229463 | 75,38% | 0,226546 | 77,77% | 0,296489 | 74,37% | 0,250833 | 7/7 |

La variante de 3 bits multiplica por aproximadamente 5 el KL medio respecto a la de 4 bits y por mas de 140 respecto a la de 8 bits, con una caida de top-1 de unos 22 puntos frente a 8 bits. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: unos 0,84 GB solo para pesos; con overhead de mlx-lm y KV cache, el consumo practico ronda 1,5-2 GB para contextos moderados.
- Cabe en cualquier Mac con Apple Silicon (M1 o posterior) y en modelos con 8 GB de memoria unificada.
- GPU recomendadas: no aplica CUDA; esta pensado para Metal via MLX. No se ejecuta en GPU NVIDIA con este formato sin conversion previa.
- Opciones de despliegue: mlx-lm >= 0.31.3 (comando `mlx_lm.generate`); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-3bit (este) | 1,46 B | no disponible | MLX 3-bit | Kanana Open License | 0,84 GB, top-1 75,38% en WikiText-2 |
| kanana-2-o-1.3b-Uncensored-MLX-8bit | 1,46 B | no disponible | MLX 8-bit | Kanana Open License | 1,55 GB, top-1 97,51% |
| kanana-2-o-1.3b-Uncensored (base) | 1,46 B | no disponible | safetensors BF16 | Kanana Open License | Referencia de maxima fidelidad |
| Otros modelos de ~1,3 B en MLX | no disponible | no disponible | MLX | variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa mas directa es con las otras cuantizaciones del mismo autor: la de 4 bits (0,98 GB, top-1 88,96%) ofrece un equilibrio mucho mejor entre tamano y fidelidad, y la de 8 bits es la opcion recomendada si la memoria lo permite. No se dispone de informacion sobre modelos alternativos de tamano similar en formato MLX para una comparacion cruzada rigurosa.

## Limitaciones y advertencias

- Degradacion de fidelidad severa: el KL medio de 0,250833 y el top-1 de 75,38% en WikiText-2 implican una divergencia considerable respecto al modelo BF16; no apto para tareas que exijan precision alta.
- La propia model card advierte que las variantes por debajo de 4,5 bits por peso estan pensadas para dispositivos con memoria limitada, no como sustituto del modelo completo.
- Variante "Uncensored": el modelo base ha sido modificado para eliminar restricciones de contenido, lo que aumenta el riesgo de generar material ofensivo, ilegal o danino; requiere filtrado y supervision en cualquier despliegue.
- Riesgo de alucinacion: inherente a modelos de 1,3 B y agravado por la cuantizacion de 3 bits.
- Cobertura linguistica limitada a coreano e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera pobre.
- Longitud de contexto no documentada en la informacion disponible.
- Licencia Kanana Open License Agreement: no es una licencia permisiva estandar; es necesario revisar el fichero LICENSE antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Solo texto: los encoders de vision y audio han sido omitidos, por lo que no admite entradas multimodales.
- Ecosistema restringido: requiere mlx-lm >= 0.31.3 y hardware Apple Silicon; no es portable directamente a otros runtimes sin conversion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- Modelo base sin cuantizar: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Variante MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
- Datos de precision por tamano: accuracy-by-size.csv en el repositorio del modelo
- Licencia: LICENSE en el repositorio del modelo
- Documentacion de datasets: AIHUB_DATASETS.md en el repositorio del modelo
- Aviso legal: NOTICE en el repositorio del modelo
