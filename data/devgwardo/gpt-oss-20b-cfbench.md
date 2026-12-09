# DevGwardo/gpt-oss-20b-cfbench

## Resumen

gpt-oss-20b-cfbench es un checkpoint fusionado (merged) del modelo abierto `openai/gpt-oss-20b` de OpenAI, publicado por el usuario DevGwardo en Hugging Face. El autor ha aplicado un post-entrenamiento de tipo SFT con STaR on-policy (generacion propia, filtrado por recompensa y reentrenamiento) sobre problemas de Codeforces, con el objetivo de mejorar la resolucion de problemas competitivos de programacion. El modelo se presenta a la competicion White Circle Halo en la pista de post-entrenamiento `ft-gpt-oss`.

El modelo conserva la arquitectura del base: un transformer de tipo MoE (mixture of experts) con 20.914.757.184 parametros totales, segun los datos de safetensors del repositorio. El ajuste se hizo con LoRA (r=32, alpha=64, use_rslora=true) sobre las proyecciones q/k/v/o, con una longitud maxima de 4096 tokens, 2 epocas y 182 pasos de entrenamiento, partiendo de 738 filas de datos generadas a partir de 500 problemas no vistos de Codeforces.

Su relevancia es acotada y muy especifica: es un experimento de post-entrenamiento orientado a razonamiento y generacion de codigo competitivo, no un modelo generalista nuevo. La ganancia medida es modesta (+2,38 puntos de pass rate en el split de test retenido) y el propio autor la situa dentro de una desviacion estandar de la variabilidad del modelo base, lo que conviene tener en cuenta antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (max_length usado en entrenamiento; no se especifica el contexto nativo del base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El checkpoint parte de `openai/gpt-oss-20b`, un modelo MoE de aproximadamente 20,9 mil millones de parametros totales. Sobre esa base se aplico un ajuste fino supervisado (SFT) on-policy con el metodo STaR: para cada uno de 500 problemas no vistos de Codeforces se generaron k=8 rollouts, se evaluaron a profundidad completa de 20 tests y se seleccionaron las dos completions correctas con mayor puntuacion WhiteCircle, dando lugar a 738 filas de entrenamiento. Se mantuvo el canal `analysis` de harmony como contexto enmascarado y se entreno el canal `final`.

El ajuste uso LoRA con r=32, lora_alpha=64 y use_rslora=true sobre las proyecciones q/k/v/o, con learning rate 1e-5, scheduler coseno, max_length=4096, 2 epocas (182 pasos) y `reset_sinks=false`. El resultado es un checkpoint fusionado que conserva los pesos del modelo base mas la actualizacion LoRA. El autor declara una auditoria de contaminacion superada frente al split de seleccion `val_200` y al split de test retenido (0 coincidencias exactas, 0 pares de 8-gramas marcados, max_containment = 0.0). No se documentan datos sobre composicion del corpus de preentrenamiento original, RLHF o DPO, ni innovaciones de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo en lenguajes de programacion competitiva, orientada a problemas de Codeforces (rango de dificultad 800-2400).
- Razonamiento multi-paso con canal de analisis (etiquetas think) heredado de gpt-oss, con `reasoning_effort` configurable.
- Resolucion de problemas matematicos y de algoritmia, con rendimiento medido en GSM8K del 98,0% (n=50, 1024 tokens).
- Generacion de texto general, heredada del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de soluciones de programacion competitiva: el modelo puede generar codigo para problemas de algoritmos y estructuras de datos en el rango 800-2400, util como generador de candidatos en pipelines de entrenamiento o evaluacion de jueces automaticos.
- Generacion de soluciones de referencia en plataformas de practica: sirve para producir propuestas iniciales de codigo que un humano revise, especialmente en problemas de dificultad baja (73,33% de pass rate en el rango 800-1199).
- Aumento de datos para fine-tuning: sus salidas pueden usarse como material de partida para construir datasets de SFT filtrados por tests, replicando el propio proceso STaR del autor.
- Investigacion en post-entrenamiento: es un caso documentado y reproducible de LoRA + STaR sobre un modelo MoE abierto, con splits de validacion y test declarados y auditoria de contaminacion.
- Razonamiento matematico aplicado: con un 98,0% en GSM8K, puede emplearse en tareas de aritmetica y problemas verbales de nivel escolar dentro de pipelines de evaluacion.
- Baseline para experimentos de RL y seleccion de rollouts: su configuracion (k=8, evaluacion a 20 tests, seleccion por recompensa) sirve como referencia para comparar metodos de post-entrenamiento en codigo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 56 problemas retenidos de Codeforces (800-2400), 3 semillas (42/43/44), `max_new_tokens=2048`, T=0.6, top_p=0.95, `reasoning_effort=low`:

| Modelo | Pass rate | no_code | 800-1199 | 1200-1599 | 1600-1999 | 2000-2400 | GSM8K (n=50, 1024) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base openai/gpt-oss-20b | 32,74% ± 3,37% | 32,74% | 68,89% | 23,33% | 26,19% | 11,76% | 96,0% |
| run1-wc (este checkpoint) | 35,12% ± 2,23% | 20,83% | 73,33% | 23,33% | 26,19% | 15,69% | 98,0% |
| run0-exec (ablacion) | 38,69% ± 0,84% | 17,86% | - | - | - | - | 96,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 20,9 mil millones de parametros en safetensors ocupa aproximadamente 41,9 GB en el repositorio (tamano del repo), lo que exige cuantizacion o paralelismo para caber en GPUs de consumo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el peso en precision original (41,9 GB) no cabe en una sola GPU de consumo sin cuantizar.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Pass rate Codeforces (56 problemas) | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gpt-oss-20b-cfbench (este) | 20.914.757.184 | 4096 (entrenamiento) | 35,12% ± 2,23% | 98,0% | no disponible | Hugging Face |
| openai/gpt-oss-20b (base) | 20.914.757.184 | no disponible | 32,74% ± 3,37% | 96,0% | no disponible | Hugging Face |
| run0-exec (ablacion del autor) | 20.914.757.184 | 4096 (entrenamiento) | 38,69% ± 0,84% | 96,0% | no disponible | no publicada |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora de +2,38 puntos en el split retenido queda dentro de una desviacion estandar de la variabilidad del modelo base (3,37%), por lo que no es estadisticamente concluyente.
- La ablacion `run0-exec` obtiene 38,69% ± 0,84%, 3,57 puntos mejor que este checkpoint, pero no se publica porque el autor considera que elegirla seria seleccion sobre el test set. El checkpoint publicado se selecciono sobre `val_200`.
- El `reasoning_effort` esta fijado a `low` en la evaluacion; con el valor por defecto el modelo consume todo el presupuesto de 2048 tokens en el canal de analisis, lo que degrada la utilidad practica.
- El ajuste se limita a problemas de Codeforces; no hay evidencia de mejora en otras tareas de codigo o razonamiento.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni restricciones de licencia para uso comercial (licencia no disponible).
- No se especifican idiomas soportados ni contexto nativo del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La fecha de creacion del repositorio (2026-12-08) es posterior a la fecha actual, lo que conviene verificar antes de cualquier adopcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevGwardo/gpt-oss-20b-cfbench
- Dataset de entrenamiento y evaluaciones: https://huggingface.co/datasets/DevGwardo/halo-cfbench-gptoss-dataset
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
