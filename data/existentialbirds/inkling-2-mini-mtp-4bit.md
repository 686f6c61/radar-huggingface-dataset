# existentialbirds/Inkling-2-Mini-MTP-4bit

## Resumen

Inkling-2-Mini-MTP-4bit es un drafter especulativo de tipo DSpark, extraído del modelo base thinkingmachines/Inkling-2-Mini y publicado por el usuario existentialbirds. No es un modelo generativo autónomo: es un componente auxiliar de decodificación especulativa pensado para acelerar la inferencia del modelo objetivo Inkling-2-Mini cuantizado a 4 bits en Apple Silicon mediante la librería mlx-vlm. El checkpoint contiene tres capas transformer del módulo de predicción multi-token (MTP) del modelo original, cuantizadas a 4 bits afín con group_size=64, y conserva la cabeza markov_head en su precisión original.

El artefacto ocupa 247 MiB (frente a los 635,8 MB del módulo MTP original) y se distribuye con model_type inkling2_dspark. Comparte embeddings y lm_head con el modelo objetivo en tiempo de ejecución, por lo que no es utilizable de forma aislada. Su función es proponer tokens candidatos que el modelo principal verifica en paralelo, reduciendo el coste por token en cargas de trabajo con alta previsibilidad, como generación de código.

Es relevante porque permite exprimir hardware de consumo (Apple M4 Max, 48 GB) en despliegues locales de un modelo de la familia Inkling-2, con un incremento medido de throughput en código Python (54,3 tok/s frente a 46,5 tok/s sin drafter). La licencia Apache 2.0 y el cumplimiento de la política de uso aceptable de Thinking Machines Lab facilitan su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer especulativo (DSpark drafter) con 3 capas transformer y cabeza markov_head; model_type inkling2_dspark |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE; se mencionan routed experts en el modelo objetivo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín (affine), group_size=64, sobre las 3 capas transformer; markov_head en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines Lab |
| Formato de pesos | safetensors (librería mlx-vlm) |

## Arquitectura y entrenamiento

El checkpoint es un drafter de decodificación especulativa DSpark extraído del fichero mtp.safetensors del modelo thinkingmachines/Inkling-2-Mini (commit c9d028302cd0f035fdf8e7e91f089a4ce94d2195). Consta de tres capas transformer cuantizadas a 4 bits afín con group_size=64, más una markov_head que se mantiene en su precisión original. En tiempo de ejecución comparte los embeddings y el lm_head con el modelo objetivo, de modo que el drafter propone bloques de tokens candidatos que el modelo principal valida.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que el autor no los documenta en la model card. La innovación técnica principal es la propia extracción y cuantización del módulo MTP como drafter independiente para mlx-vlm, junto con la integración en el motor Peregrine. El autor recomienda un tamaño de bloque de 5 (unos 57 ms por ronda, con punto de equilibrio en 2,48 tokens por ronda) en lugar de 8 (unos 100 ms por ronda, equilibrio en 4,35), para limitar el crecimiento de la unión de expertos enrutados a lo largo de las 48 visitas al modelo objetivo.

## Capacidades

- Decodificación especulativa: propone tokens candidatos para que el modelo objetivo Inkling-2-Mini los verifique, acelerando la generación.
- Aceleración selectiva: mejora el throughput en cargas de alta previsibilidad (código Python), con efecto neutro o negativo en prosa de alta entropía.
- Integración con mlx-vlm: se sirve mediante mlx_vlm.server con los parámetros --draft-model, --draft-kind dflash y --draft-block-size.
- Compatibilidad con Peregrine: el autor reporta benchmarks ejecutados en este motor.
- Idiomas: únicamente inglés (en), heredado del modelo base.
- No soporta de forma autónoma generación de texto, tool calling, agentes, visión ni audio; esas capacidades residen en el modelo objetivo, no en el drafter.

## Casos de uso

- Aceleración de generación de código en local: en un Mac con M4 Max y 48 GB, activar el drafter con block-size 5 eleva el throughput a 54,3 tok/s en código Python a temperatura 0,6, frente a 46,5 tok/s sin drafter. Adecuado para asistentes de programación en estación de trabajo.
- Servidor de inferencia personal con mlx_vlm.server: lanzar el servidor con --draft-model y --draft-kind dflash permite servir el modelo Inkling-2-Mini 4-bit con decodificación especulativa a clientes locales vía HTTP en el puerto 8080.
- Evaluación de técnicas de decodificación especulativa: investigadores pueden comparar el rendimiento con y sin drafter en distintas cargas (código, prosa, lotes c4) usando Peregrine como banco de pruebas.
- Prototipado de pipelines de código en CI: para tareas de generación de tests o parches con alta previsibilidad sintáctica, el drafter reduce la latencia por token en comparación con la decodificación estándar.
- Despliegue en hardware de consumo Apple: al ocupar solo 247 MiB adicionales, encaja en equipos con memoria unificada de 48 GB junto al modelo objetivo cuantizado, sin necesidad de GPU dedicada.
- Investigación sobre cuantización de módulos MTP: sirve como referencia de cómo cuantizar a 4 bits afín un drafter manteniendo la markov_head en precisión original y midiendo el impacto en la tasa de aceptación.

## Benchmarks y rendimiento

Los datos disponibles proceden de la model card y se midieron en Apple M4 Max con 48 GB.

| Metrica | Sin drafter | Con drafter (block-size 5) |
|---|---|---|
| Throughput en código Python (T=0,6) | 46,5 tok/s | 54,3 tok/s |
| Throughput en prosa de alta entropía | no disponible | recomendado desactivar |
| Throughput en lotes c4 | 93,3 tok/s | recomendado desactivar |
| Latencia por ronda (block-size 5) | no aplica | ~57 ms (equilibrio 2,48 tok/tanda) |
| Latencia por ronda (block-size 8) | no aplica | ~100 ms (equilibrio 4,35 tok/tanda) |
| Huella del drafter | 635,8 MB (MTP original) | 247 MiB (4-bit) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el drafter ocupa 247 MiB adicionales sobre el modelo objetivo; se comparte con este en embeddings y lm_head.
- Hardware de referencia: Apple M4 Max con 48 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el checkpoint está en formato MLX y depende de mlx-vlm, orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente para alojar también el modelo objetivo cuantizado a 4 bits.
- Despliegue: mlx_vlm.server con --draft-model, --draft-kind dflash, --draft-block-size 5 y --prefill-step-size 512; benchmarks en el motor Peregrine. No se contemplan vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: ~57 ms por ronda con block-size 5; 54,3 tok/s en código Python a T=0,6.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| existentialbirds/Inkling-2-Mini-MTP-4bit | Drafter especulativo DSpark 4-bit | 247 MiB | no disponible | Apache 2.0 | Hugging Face (mlx-vlm) |
| thinkingmachines/Inkling-2-Mini (MTP original) | Modulo MTP del modelo base | 635,8 MB | no disponible | Apache 2.0 | Hugging Face |
| existentialbirds/Inkling-2-Mini-mlx-vlm-4bit | Modelo objetivo cuantizado 4-bit | no disponible | no disponible | Apache 2.0 | Hugging Face (mlx-vlm) |

No se dispone de información sobre otros drafters especulativos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo existentialbirds/Inkling-2-Mini-mlx-vlm-4bit para funcionar; no genera texto por sí solo.
- Dependencia de plataforma: formato MLX y librería mlx-vlm, por lo que no es portable a CUDA, vLLM o llama.cpp sin conversión.
- Beneficio condicional: en prosa de alta entropía o lotes c4 el drafter reduce el throughput (93,3 tok/s sin drafter en c4), por lo que debe desactivarse en esas cargas.
- Sesgos: no documentados por el autor; hereda los del modelo base y sus datos de entrenamiento.
- Alucinación: el drafter no introduce contenido propio, pero la calidad final depende del modelo objetivo y de su verificación de tokens.
- Idioma: solo inglés (en); no se garantiza comportamiento en castellano ni en otros idiomas.
- Licencia: Apache 2.0, pero sujeta a la Model Acceptable Use Policy de Thinking Machines Lab; conviene revisarla antes de uso comercial.
- Recuento de parámetros sin verificar: no debe inferirse el tamaño del modelo ni la VRAM a partir de los metadatos del repo.
- Sin datos de benchmarks estándar publicados; las cifras disponibles son de un único hardware (M4 Max, 48 GB) y un único motor (Peregrine).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/existentialbirds/Inkling-2-Mini-MTP-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo objetivo cuantizado: https://huggingface.co/existentialbirds/Inkling-2-Mini-mlx-vlm-4bit
- Repositorio Peregrine: https://github.com/existential-birds/peregrine
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentación de datos de entrenamiento: https://thinkingmachines.ai/training-data-documentation/
