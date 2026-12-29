# Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless

## Resumen

Muse-Glimmer-1.5-30B-Thinkingless es un ajuste fino del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` (30B parametros en BF16, 52 capas) publicado por Ash-Eriga con licencia Apache 2.0. La intervencion aplica un parche en el espacio de pesos (weight-space programming) consistente en una edicion de rango 1 en 11 sitios de la red —10 capas `o_proj` de atencion y la capa `L51.gate_proj`— sin ningun paso de entrenamiento ni gradiente, con el objetivo de reducir la verbosidad inducida por el modo de razonamiento explicito (thinking).

El punto clave es que no se trata de un modelo nuevo ni de un destilado: los pesos resultantes son un checkpoint BF16 "drop-in" (~55,5 GB) que se puede intercambiar directamente por el del modelo base, y los adaptadores LoRA de rango 1 se publican por separado en `adapters/peft/`. Segun la model card, en BF16 con DFlash-2 y un limite de 64k tokens, el modelo reduce un 33% los tokens generados a `high` manteniendo la precision combinada (88,47%, +0,27 pp) y baja las truncaciones de 8 a 2; a `xhigh` alcanza 90,08% combinado (90,40% en GPQA Diamond, cero truncaciones en LCB) con un 35% menos de tokens.

Es relevante ahora porque propone una alternativa de coste casi nulo al redescubrimiento de razonamiento largo: en lugar de reentrenar, modifica quirurgicamente el espacio de pesos para que el modelo "piense menos" sin perder calidad. La model card incluye un control ortogonal de norma equivalente que muestra un efecto nulo de compresion (-0,6% tokens), lo que respalda la causalidad del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 52 capas; se infiere estructura MoE por la capa `L51.gate_proj` mencionada, aunque la model card no lo confirma explicitamente |
| Parametros totales | ~30B (modelo base nombrado 30B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 64k cap documentado en evaluacion (no se especifica la ventana maxima nativa) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint BF16 fusionado, ~55,5 GB), mas adaptadores PEFT/LoRA en `adapters/peft/` y `adapters/thinkingless_control.safetensors` |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Libreria / pipeline | transformers, image-text-to-text |
| Tamano del repo | 59,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitecura del base `Muse-Glimmer-1.5-30B`: 30B parametros en BF16 y 52 capas, con capacidad de entrada multimodal (imagen y texto) y decodificacion compatible con el modo DFlash-2. La modificacion de Thinkingless no anade capas ni entrena parametros: introduce una edicion de rango 1 cerrada en 11 sitios concretos —10 proyectores de salida de atencion (`o_proj`) y el `gate_proj` de la capa 51—. El resultado es un checkpoint fusionado de ~55,5 GB que actua como sustituto directo del original.

No hay datos sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion disponible. Respecto al ajuste Thinkingless, se indica explicitamente "zero training": son adaptadores tipo LoRA de rango 1 con cero pasos de gradiente, generados por programacion en el espacio de pesos. La evaluacion se hizo en BF16 con DFlash-2 sobre los cuatro niveles de `reasoning_effort` (`n=373`), junto con un control ortogonal de norma equivalente que muestra un efecto de compresion de -0,6% en tokens. Los parametros de generacion recomendados son `temperature=0.6`, `top_p=0.95` y esfuerzo `high` o `xhigh`.

## Capacidades

- Generacion de texto multimodal (entrada imagen-texto) y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Razonamiento con modo thinking suprimido o abreviado (de ahi el nombre "Thinkingless"): reduce tokens de traza de pensamiento manteniendo la respuesta.
- Resolucion de problemas cientificos y de codigo competitivo, evaluados en GPQA Diamond y LiveCodeBench v6.
- Decodificacion acelerada compatible con DFlash-2.
- Etiquetas think del formato de razonamiento del base: no se detalla su comportamiento exacto en la info disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente (la model card se centra en razonamiento y codigo).
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento cientifico con presupuesto de tokens: en aplicaciones de QA de dominio cientifico (estilo GPQA), `xhigh` alcanza 90,40% con un 35% menos de tokens y cero truncaciones, lo que permite encajar conjeturas largas dentro de limites de coste sin perder precision.
- Generacion de codigo competitivo en entornos con limite estricto de tokens: para evaluaciones estilo LiveCodeBench, el modelo evita la mayoria de truncaciones (de 16 a 3 en la evaluacion global) a `high`, lo que resulta util en sistemas con corte de 64k.
- Asistentes de programacion en produccion: al ser un sustituto directo del checkpoint base en BF16, se puede integrar en pipelines existentes de transformers sin rediseñar el pipeline ni re-cuantizar.
- Reduccion de coste de inferencia en servidores de razonamiento: la reduccion de ~33-35% de tokens a `high`/`xhigh` traduce directamente en ahorro de GPU-hora por consulta en servicios con alto volumen.
- Investigacion sobre edicion en el espacio de pesos: el paquete incluye adaptadores LoRA de rango 1 y un control ortogonal, ideal como banco de pruebas reproducible para estudiar intervenciones de rango bajo sin entrenamiento.
- Evaluacion de la causalidad de la traza de pensamiento: el control ortogonal de norma equivalente permite contrastar efectos y verificar que la compresion de tokens no es un artefacto de regularizacion.
- Despliegue multimodal: al conservar el pipeline `image-text-to-text` del base, sirve para tareas de comprension imagen-texto con comportamiento de razonamiento concreto.

## Benchmarks y rendimiento

| Benchmark | Resultado documentado | Notas |
|---|---|---|
| Combinado (n=373) a `high` | 88,47% (+0,27 pp vs base), -33% tokens, truncaciones 8 → 2 | BF16 + DFlash-2, cap 64k, seed=42 |
| Combinado (n=373) a `xhigh` | 90,08%, -35% tokens, 0 truncaciones LCB | Supera `Base high` con -21% tokens |
| GPQA Diamond (n=198) | 90,40% a `xhigh` | Reportado en resiliencia de la model card |
| LiveCodeBench v6 (n=175) | truncaciones reducidas; 16 → 3 en la evaluacion global | El detalle completo de la tabla queda truncado en el README |
| Control ortogonal | -0,6% tokens | Efecto de compresion nulo |
| `low` / `medium` | GPQA preservado; regresion en LCB `hard` | No recomendado segun el autor |

Nota: la tabla completa de evaluacion por nivel de esfuerzo (`n=373`) aparece truncada en la model card proporcionada; no se inventan el resto de cifras. No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un checkpoint BF16 de ~55,5 GB, se necesita, como minimo, alrededor de 60-70 GB de VRAM para cargarlo en BF16, mas espacio para KV cache y activaciones.
- GPU recomendadas: no disponibles en la model card; por tamano, H100 80GB o A100 80GB son las opciones naturalmente compatibles en BF16. Multi-GPU puede ser necesario segun arquitectura y batch.
- ¿Cabe en consumer GPU?: en BF16 no cabe en GPUs de consumo (RTX 4090 24GB). No se documentan cuantizaciones (no disponible) que permitan ejecutarlo en 24-48 GB.
- Opciones de despliegue: transformers (libreria declarada), compatible con DFlash-2; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card reporta reducciones porcentuales de tokens (33-35%), no valores absolutos de tokens/s.
- Adaptadores: los LoRA de rango 1 en `adapters/peft/` permiten aplicar el efecto sobre un despliegue del base sin reemplazar los 55,5 GB del checkpoint fusionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Thinkingless | ~30B (52 capas, multimodal) | 64k cap evaluado | 88,47% (`high`), 90,08% (`xhigh`) combinado; 90,40% GPQA | Apache 2.0 | HF, transformers |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30B (52 capas) | no disponible | Base `high` referenciado en la comparacion | no disponible en la info | HF |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa se limita al modelo base, ya que la model card no menciona modelos competidores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la model card; un modelo multilingual/multimodal de este tipo hereda los sesgos del base, pero no se documentan.
- Riesgo de alucinacion: no evaluado explicitamente en la informacion; los benchmarks reportados (GPQA, LiveCodeBench) no lo cubren.
- Limitacion de escenario: la edicion esta recomendada solo para `high` y `xhigh`; en `low` y `medium` el autor reporta regresion en LiveCodeBench `hard` aunque GPQA se preserve.
- Contexto: la evaluacion se limita a un cap de 64k; la longitud nativa maxima no se especifica.
- Idioma: no se declara lista de idiomas soportados; no asumir multilingue sin verificar en el base.
- Licencia: Apache 2.0 declarada para este modelo; el autor del base y sus terminos no se detallan en la informacion disponible, por lo que conviene verificar la licencia del base antes de uso comercial.
- Nivel de evidencia: los resultados proceden de la model card del autor y la tabla completa de evaluacion por esfuerzo aparece truncada; no se ha reproducido de forma independiente.
- Parametros sin verificar: la model card indica que el recuento de parametros no esta verificado; el tamano de 30B procede del nombre del base.
- Inferencia: requiere GPU de 80 GB en BF16; no hay cuantizaciones publicadas que permitan ejecucion en hardware de consumo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Adaptadores PEFT: `adapters/peft/` (en el repo del modelo)
- Control safetensors: `adapters/thinkingless_control.safetensors` (en el repo del modelo)
- Articulos adicionales, papers o demos: no disponibles en la informacion proporcionada.
