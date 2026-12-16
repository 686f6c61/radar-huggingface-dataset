# keinebenutzer/Bienenelfe-Mini-FREI

## Resumen

Bienenelfe-Mini-FREI es una variante "abliterated" (sin mecanismos de rechazo) del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario keinebenutzer en Hugging Face. El modelo base es un transformer de arquitectura MoE (Mixture of Experts) denominada Bienenelfe1, con 11.900 millones de parametros totales y solo 650 millones activos por token, lo que lo hace especialmente adecuado para inferencia en hardware modesto mediante offload a CPU/RAM. La variante se ha generado con la herramienta Heretic v2.1.0, que elimina la conducta de rechazo del modelo original manteniendo sus capacidades generales, a costa de una desviacion medible en la distribucion de pesos (KL ≈ 1,67).

El repositorio contiene unicamente una cuantizacion Q4_K_M en formato GGUF de aproximadamente 8,0 GB, lista para su uso con llama.cpp y Ollama. El modelo es un "thinking model": emite etiquetas think y genera un bloque de razonamiento antes de la respuesta, por lo que se recomienda limitar el presupuesto de razonamiento para evitar generaciones excesivamente largas. Esta pensado para entornos de investigacion y experimentacion con modelos sin censura, y no es una publicacion oficial de Aleph-Alpha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1 MoE (transformer con mezcla de expertos) |
| Parametros totales | 11,9B |
| Parametros activos | 0,65B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (incluida en el repo); Q8_0, IQ2_XS e IQ2_XXS existen pero no estan en este repositorio |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Bienenelfe1 MoE, compuesta por 50 capas, 384 expertos con enrutamiento top-6 mas 1 experto compartido, tamano oculto de 1024 y un vocabulario de 128.000 tokens. Con 11,9B parametros totales y solo 0,65B activos por token, el modelo logra un coste computacional por token muy reducido en comparacion con un transformer denso de tamano equivalente, lo que facilita su despliegue con offload parcial a CPU.

El entrenamiento original corresponde al modelo base Aleph-Alpha/Bienenelfe-Mini, del que no se dispone informacion detallada en la documentacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). La variante FREI se ha obtenido mediante abliteracion con Heretic v2.1.0, un proceso que identifica y neutraliza las direcciones de activacion responsables de la conducta de rechazo. Segun la model card, el resultado es una tasa de rechazo de aproximadamente el 4% en el conjunto de prueba, con una divergencia KL de aproximadamente 1,67 respecto a los pesos originales, lo que implica una deriva apreciable respecto al modelo alineado. El modelo conserva el modo de razonamiento del base: genera etiquetas think antes de la respuesta final.

## Capacidades

- Generacion de texto en ingles y aleman.
- Modo de razonamiento explicito (thinking model): emite etiquetas think con contenido de razonamiento antes de la respuesta; el presupuesto de razonamiento puede limitarse (por ejemplo, `reasoning_budget_tokens: 512`).
- Conducta de rechazo reducida (aproximadamente 4% en el conjunto de prueba) gracias a la abliteracion.
- Ejecucion local mediante llama.cpp y Ollama, con servidor compatible con la API de OpenAI (`llama serve`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni matematica avanzada en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como artefacto de estudio para analizar el efecto de la abliteracion sobre la distribucion de pesos (KL ≈ 1,67) y la tasa de rechazo (≈ 4%), comparando respuestas frente al modelo base alineado.
- Experimentacion con modelos de razonamiento en local: gracias a sus 0,65B parametros activos y a la cuantizacion Q4_K_M de 8,0 GB, puede ejecutarse en equipos sin GPU dedicada mediante offload a CPU/RAM con llama.cpp, permitiendo estudiar el comportamiento de las etiquetas think con presupuestos de razonamiento acotados.
- Generacion de texto en aleman e ingles en entornos sin conexion: el modelo puede desplegarse con `llama serve` u Ollama para tareas de redaccion o resumen en escenarios aislados donde no se requiere conexion a servicios en la nube.
- Evaluacion de cuantizaciones en arquitecturas MoE: el repositorio permite comparar el impacto de Q4_K_M frente a Q8_0 o las variantes IQ2 en el enrutamiento de expertos, un fenomeno que la propia model card senala como sensible a cuantizaciones muy bajas.
- Prototipado de asistentes conversacionales sin filtros: para casos de investigacion donde se necesita estudiar respuestas sin conducta de rechazo, el modelo ofrece una alternativa reproducible generada con Heretic v2.1.0.
- Integracion en pipelines de inferencia local compatibles con la API de OpenAI: mediante `llama serve` puede conectarse a clientes existentes que esperen un endpoint compatible, facilitando pruebas de integracion sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 8,0 GB para la cuantizacion Q4_K_M incluida en el repositorio; las variantes Q8_0, IQ2_XS e IQ2_XXS existen pero no estan en este repo y sus tamanos exactos no estan disponibles.
- GPU recomendadas: no disponible (no se especifican modelos concretos en la informacion proporcionada).
- Compatibilidad con GPU de consumo: el modelo cabe en GPUs de consumo con al menos 8 GB de VRAM en Q4_K_M, aunque la model card recomienda Q4_K_M como equilibrio para hardware con offload a CPU/RAM.
- Opciones de despliegue: llama.cpp (`llama serve` para servidor local compatible con OpenAI con interfaz web, `llama cli` para inferencia en terminal) y Ollama (`ollama run hf.co/keinebenutzer/Bienenelfe-Mini-FREI:Q4_K_M`).
- Latencia y throughput estimados: no disponible.
- Advertencia de la model card: la calidad en cuantizaciones muy bajas (IQ2) cae de forma notable en el enrutamiento MoE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini-FREI | 11,9B totales / 0,65B activos (MoE) | no disponible | Sin benchmarks publicados; tasa de rechazo ≈ 4%, KL ≈ 1,67 frente al base | no disponible | GGUF Q4_K_M en Hugging Face (8 descargas) |
| Aleph-Alpha/Bienenelfe-Mini | 11,9B totales / 0,65B activos (MoE) | no disponible | Modelo base alineado de referencia | no disponible | Hugging Face (modelo base oficial) |
| Otras variantes abliterated de modelos MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteracion introduce una deriva medible respecto al modelo original (KL ≈ 1,67), por lo que las respuestas pueden diferir del baseline alineado en calidad y estilo.
- La reduccion de la conducta de rechazo (≈ 4% en el conjunto de prueba) implica que el modelo puede generar contenido que el modelo base rechazaria; debe usarse con cautela en produccion y con politicas de moderacion externas.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse si se permite el uso comercial.
- Solo se soportan ingles y aleman; no hay soporte documentado para castellano ni otros idiomas.
- La longitud de contexto no esta disponible en la documentacion proporcionada.
- Es un artefacto de investigacion derivado del modelo base, no una publicacion oficial de Aleph-Alpha.
- En cuantizaciones muy bajas (IQ2) la calidad cae de forma notable en el enrutamiento MoE; Q4_K_M es la opcion recomendada.
- Al ser un thinking model, las generaciones largas pueden derivar en razonamiento excesivo si no se limita el presupuesto (`reasoning_budget_tokens`).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keinebenutzer/Bienenelfe-Mini-FREI
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
