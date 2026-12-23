# jhlyu/aiwa_ces_r5

## Resumen

aiwa_ces_r5 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por el usuario jhlyu en Hugging Face, derivado del modelo base Qwen/Qwen3.6-35B-A3B mediante cuantizacion a FP8 con la libreria compressed-tensors y un ajuste fino posterior con LoRA y DPO. El modelo esta orientado a generacion de texto, tool calling y aplicaciones de robotica, y se distribuye bajo licencia Apache 2.0 en formato safetensors.

Con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B del modelo base), el modelo busca ofrecer un equilibrio entre capacidad y coste de inferencia, con soporte declarado para vLLM. Su relevancia actual radica en que combina cuantizacion FP8 lista para produccion con tecnicas de alineacion (DPO) y adaptacion ligera (LoRA), lo que facilita su despliegue en infraestructura de inferencia estandar.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El repositorio ocupa 108 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Qwen3 |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen3.6-35B-A3B) |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de la familia Qwen3 del modelo base Qwen/Qwen3.6-35B-A3B, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Los pesos se han cuantizado a FP8 mediante compressed-tensors, un formato compatible con motores de inferencia como vLLM que reduce el uso de memoria y acelera la ejecucion en GPU con soporte nativo de FP8.

Sobre el modelo base se ha aplicado un ajuste fino con LoRA y una etapa de optimizacion por DPO (Direct Preference Optimization), segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de alineacion. Las etiquetas indican especial enfasis en tool calling y robotica.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen3, no verificadas con benchmarks en esta ficha).
- Tool calling / function calling, explicitamente etiquetado en el repositorio.
- Uso en entornos de robotica y agentes, segun las etiquetas del modelo.
- Ajuste por preferencias (DPO) para alinear respuestas.
- Compatibilidad con vLLM para despliegue en produccion.
- No se declara soporte de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino; la longitud de contexto no esta documentada, por lo que habria que validarla antes de desplegarlo en escenarios con historiales largos.
- Generacion de codigo asistida: al estar etiquetado con tool calling, puede integrarse en asistentes de programacion que invocan herramientas externas (ejecucion de tests, consulta de documentacion) dentro de pipelines de desarrollo.
- Agentes roboticos: la etiqueta "robot" sugiere su uso como planificador de acciones o interprete de instrucciones en sistemas de robotica que requieren function calling para controlar actuadores o servicios.
- Automatizacion de flujos con herramientas: el soporte de function calling permite conectarlo a APIs internas para tareas de extraccion de datos, clasificacion o enrutamiento de peticiones.
- Despliegue de bajo coste en produccion: la cuantizacion FP8 y la arquitectura MoE con ~3B parametros activos reducen el coste por token frente a modelos densos de tamano equivalente, siendo adecuado para servicios de alto volumen.
- Chat multilingue ingles-chino: util para productos dirigidos a mercados angloparlantes y sinofonos con un unico modelo.
- Investigacion en alineacion: al incluir LoRA y DPO sobre un modelo base conocido, sirve como punto de partida para experimentos de ajuste fino reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 35B parametros en FP8, se requiere aproximadamente 35-40 GB de VRAM solo para pesos, mas memoria para KV cache y overhead del runtime; el contexto no esta documentado, por lo que el KV cache debe dimensionarse tras verificar la ventana real.
- GPU recomendadas: A100 80GB, H100 80GB o GPUs con al menos 48 GB de VRAM para FP8 nativo; en GPUs sin soporte FP8 el rendimiento puede degradarse.
- GPU de consumo: no cabe en GPUs consumer tipicas (RTX 4090 24GB) en FP8 sin cuantizacion adicional a 4 bits, que no se distribuye en este repositorio.
- Opciones de despliegue: vLLM (explicitamente etiquetado), compatible con compressed-tensors; no se declara soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aiwa_ces_r5 | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Publico en Hugging Face |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con su modelo base Qwen/Qwen3.6-35B-A3B, del que hereda arquitectura y parametros; aiwa_ces_r5 anade cuantizacion FP8, ajuste LoRA y DPO, y restringe el acceso. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- No hay benchmarks publicados que validen las capacidades declaradas (tool calling, robotica, codigo).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta ningun mecanismo de mitigacion especifico.
- La cuantizacion FP8 puede introducir degradacion de calidad frente al modelo base en precision completa; no se cuantifica dicha perdida.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones o documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la ausencia de documentacion de entrenamiento limitan la evaluacion de riesgos de sesgo.
- Repositorio sin descargas ni likes: no hay evidencia de uso en comunidad ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/jhlyu/aiwa_ces_r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
