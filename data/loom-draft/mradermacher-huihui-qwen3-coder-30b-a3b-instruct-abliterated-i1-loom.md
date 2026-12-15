# loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-loom

## Resumen

Este repositorio no contiene un modelo entrenado por sí mismo, sino un paquete de despliegue en formato `.loom` para el runtime Loom de AMD (ROCm/hrx-system). El paquete empaqueta el checkpoint GGUF `Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated.i1-Q4_K_M.gguf`, publicado por mradermacher, que a su vez deriva de `huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated`, una variante "abliterated" (sin rechazos) del Qwen3-Coder-30B-A3B-Instruct de Alibaba.

El modelo subyacente es un transformer de tipo Mixture of Experts con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, orientado a generación de código, razonamiento y uso de herramientas. La cuantización Q4_K_M reduce el peso para caber en hardware de gama alta con memoria unificada, como el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Su relevancia es fundamentalmente de infraestructura: demuestra la generación automática de programas Loom (kernels y runtime) a partir de un GGUF sin intervención de un LLM en el bucle, mediante la herramienta `loom-port`. El paquete se publica como borrador y sus mediciones de rendimiento y corrección en Strix Halo aún no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base Qwen3-Coder-30B-A3B |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones, aproximadamente) |
| Longitud de contexto | 40.960 tokens por peticion (segun la configuracion del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer Mixture of Experts de Qwen3 con 30B parámetros totales y 3B activos, especializado en código. Sobre esa base, huihui-ai aplicó una modificación de tipo "abliterated", que elimina o atenúa los mecanismos de rechazo del modelo alineado original. mradermacher convirtió el resultado a GGUF y lo cuantizó en Q4_K_M; el repositorio de loom-draft toma ese GGUF sin modificar y lo compila a programas Loom mediante `loom-port` (commit `40c6eb6cf9`), construido contra ROCm/hrx-system `4804a0259e`.

El paquete Loom incluye `program/*.loom` y `weights.loom`, además de `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. La generación es puramente mecánica: no hay un LLM en el bucle de compilación. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y código, heredadas de Qwen3-Coder-30B-A3B-Instruct.
- Razonamiento y matemáticas (capacidades del modelo base, no verificadas en este paquete).
- Tool calling / function calling: estado "no determinado" en la tabla de características del paquete.
- Agentes y razonamiento multi-paso: la puerta `agent` de corrección no se ha vuelto a medir.
- Capacidades multilingües: no disponibles en la información del paquete.
- API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición; concurrencia de 1 petición simultánea; máximo de 4.096 tokens de salida (preset `max_tokens`).
- Sin modo thinking, sin decodificación especulativa, sin entrada de imagen ni audio (marcados como "no aplicable").
- Muestreo: estado "no determinado".

## Casos de uso

- Asistencia de código en local sobre Strix Halo: el paquete permite servir el modelo con `loom-serve` en un AMD Ryzen AI Max+ 395, ofreciendo una API OpenAI-compatible para autocompletado y generación de código sin depender de la nube.
- Evaluación de la cadena de herramientas Loom: sirve como caso de prueba real para validar `loom-port`, `loom-fetch` y `loom-serve` con un GGUF MoE de 30B cuantizado en Q4_K_M.
- Integración en Lemonade: el flujo `lemonade pull` permite desplegar el paquete desde el gestor de modelos de Lemonade, útil para prototipos en equipos con GPU AMD.
- Chat multi-turno con contexto largo: los 40.960 tokens por petición permiten conversaciones extensas o análisis de documentos de hasta decenas de miles de tokens, aunque con concurrencia limitada a 1.
- Generación de código en pipelines internos: la API compatible con OpenAI facilita sustituir un endpoint remoto por uno local en herramientas de revisión o generación de parches, siempre que se valide antes la puerta `agent` de tool calling.
- Investigación sobre modelos "abliterated": permite estudiar el comportamiento de una variante sin rechazos en tareas de código y razonamiento, con la advertencia de que el paquete es un borrador sin mediciones de corrección registradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que los resultados de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay comparación numérica frente a llama.cpp en este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 30B suele requerir del orden de 18-20 GB de memoria, pero el dato no está en la información proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), único hardware mencionado en la model card.
- Cabe en GPU de consumo: no confirmado; el paquete está orientado a memoria unificada de Strix Halo, no a GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`), Lemonade (`lemonade pull`), y `loom-fetch` para descarga. La versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit de loom-port indicado.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 30B totales / 3B activos | 40.960 tokens | MIT | Borrador, runtime no publicado |
| mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-GGUF | 30B totales / 3B activos | no disponible | MIT | GGUF estándar, servible con llama.cpp |
| Qwen3-Coder-30B-A3B-Instruct (base alineado) | 30B totales / 3B activos | no disponible | no disponible | Modelo original de Alibaba |

La diferencia principal frente al GGUF de origen es el formato de ejecución: el paquete Loom compila kernels específicos para AMD y no es compatible con llama.cpp, mientras que el GGUF de mradermacher sí lo es. Frente al modelo alineado original, la variante "abliterated" elimina los rechazos, lo que cambia el perfil de seguridad.

## Limitaciones y advertencias

- Es un borrador de runtime: hrx-loom 0.3.0 y Lemonade no pueden servir estos programas sin compilar `loom-serve` desde el commit indicado.
- Ninguna puerta de corrección tiene evidencia registrada; el comportamiento frente a llama.cpp no está verificado.
- Tool calling y muestreo figuran como "no determinado".
- La variante "abliterated" elimina los mecanismos de rechazo, con el consiguiente riesgo de generar contenido inapropiado o no seguro en producción.
- Riesgo de alucinación inherente al modelo base; no hay mediciones que lo cuantifiquen en este paquete.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe verificada.
- Licencia MIT declarada en el paquete, pero conviene verificar las condiciones del modelo base y de la variante abliterated antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el paquete está incompleto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
