# JunjieMeng/MoE-MOPD-GLM-4.7-Flash

## Resumen

MoE-MOPD · GLM-4.7-Flash es una coleccion de 20 especialistas de dominio unico obtenidos mediante ajuste fino con aprendizaje por refuerzo (RLVR con GSPO) sobre el modelo base zai-org/GLM-4.7-Flash, un transformer de tipo mezcla de expertos (MoE) con arquitectura `glm4_moe_lite`. El autor, JunjieMeng, publica cada especialista como una exportacion independiente de Transformers, organizada en subcarpetas del tipo `experts/{dominio}/checkpoint-{paso}`, de modo que el usuario debe seleccionar una subcarpeta concreta al cargar el modelo.

El objetivo es obtener especialistas de dominio (seguimiento de instrucciones, matematicas, codigo y busqueda web) con mejor rendimiento en tareas acotadas que el modelo base, mediante entrenamiento por refuerzo con recompensas verificables. La relevancia inmediata es limitada: el repositorio esta en estado "Upload in progress", sin descargas ni likes registrados y sin idiomas declarados, por lo que debe considerarse una publicacion tecnica en curso mas que un modelo listo para produccion.

La arquitectura conserva los 47 capas del base: una capa densa y 46 capas MoE con atencion latente multi-cabeza (MLA), enrutamiento sigmoide con sesgo de correccion FP32 fijo y seleccion de 4 de 64 expertos enrutados mas un experto compartido. Cada exportacion mantiene 9,445 tensores BF16 y 46 buffers de correccion FP32, con repackaging orientado a shards de 5 GB de datos tensoriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm4_moe_lite`) con atencion latente multi-cabeza (MLA); 47 capas: 1 densa y 46 MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (cada capa MoE selecciona 4 de 64 expertos enrutados mas 1 experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (las exportaciones se publican en BF16; 46 buffers de correccion en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Transformers (safetensors, inferido de la exportacion BF16); el autor indica que cada carpeta es una exportacion autonoma de Transformers |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura MoE de 47 capas con atencion latente multi-cabeza (MLA), una unica capa densa y 46 capas de mezcla de expertos. Cada capa MoE utiliza enrutamiento sigmoide con un sesgo de correccion `e_score_correction_bias` fijo en FP32, que selecciona 4 de 64 expertos enrutados junto a un experto compartido. Las exportaciones no incluyen capa MTP (multi-token prediction).

El ajuste fino se realizo mediante RLVR con GSPO en dominios separados (seguimiento de instrucciones, matematicas, codigo y busqueda). Los pasos 50, 100 y 150 proceden de una ejecucion continua de 150 pasos por dominio con batch de 64, ocho muestras por prompt, tasa de aprendizaje constante de 3e-6 y token IcePop `0.5_5.0`. Los pasos 200 y 250 corresponden a los pasos locales 50 y 100 de una continuacion de 100 pasos desde la exportacion BF16 del paso 150; el orden exacto de muestras se reconstruyo desde `global_step_150/data.pt`, con solapamiento nulo respecto a la primera fase, y AdamW con cinco pasos de calentamiento seguidos de tasa constante de 3e-6. Cada exportacion conserva 9,445 tensores BF16 y 46 buffers de correccion FP32, con shards de unos 5 GB y verificacion por clave, dtype, forma, longitud y SHA-256 frente al origen.

## Capacidades

- Generacion de texto en el dominio de especializacion de cada checkpoint (instrucciones, matematicas, codigo o busqueda).
- Razonamiento y resolucion de problemas dentro del dominio entrenado con recompensas verificables.
- Seguimiento de instrucciones, segun los especialistas publicados en la cartera Phase 2B.
- Capacidad de codigo y de matematicas en los checkpoints correspondientes.
- Capacidad de busqueda en el especialista de busqueda.
- Multilingue: no disponible (no se declaran idiomas).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de especializacion por dominio: cargar los checkpoints `experts/if/checkpoint-100`, `experts/math/checkpoint-150`, `experts/code/checkpoint-100` y `experts/search/checkpoint-100` y medir la ganancia frente al GLM-4.7-Flash base en cada dominio antes de decidir si se integra en un pipeline.
- Investigacion en RLVR: usar los pasos intermedios (50, 100, 150, 200, 250) para analizar la curva de especializacion y el horizonte de entrenamiento, ya que el autor documenta el proceso y las condiciones exactas (GSPO, batch 64, 8 muestras, LR 3e-6, IcePop `0.5_5.0`).
- Reproduccion de experimentos: la verificacion por SHA-256 y la reconstruccion del orden de muestras desde `global_step_150/data.pt` permiten reproducir una ejecucion con solapamiento nulo entre fases.
- Generacion de codigo en tareas acotadas: el especialista `code` puede integrarse como componente de un servicio de generacion de codigo, siempre que se valide la calidad en benchmarks propios dado que no hay datos publicados.
- Razonamiento matematico asistido: el especialista `math` es adecuado para resolver problemas con recompensa verificable, como tutoria o generacion de soluciones paso a paso.
- Busqueda web asistida: el especialista `search` puede usarse como nucleo de un asistente que sintetiza informacion recuperada.
- Base para ajustes posteriores: al ser exportaciones Transformers estandar con licencia MIT, sirven como punto de partida para continuar el ajuste con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano de cada exportacion es de 9,445 tensores BF16 en shards de aproximadamente 5 GB de datos tensoriales, por lo que el peso total en BF16 es de al menos varios tensores de decenas de GB; no se indica el total exacto.
- GPU recomendadas: no disponible; por el tamano del modelo en BF16 se requiere hardware de centro de datos (A100/H100) o cuantizacion a 4 bits para GPUs de consumo.
- GPU de consumo: no disponible sin conocer los parametros totales.
- Despliegue: compatible con la libreria `transformers`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI. No hay ficheros GGUF publicados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoE-MOPD-GLM-4.7-Flash | no disponible | no disponible | sin benchmarks publicados | MIT | Hub (upload in progress, 0 descargas) |
| zai-org/GLM-4.7-Flash | no disponible | no disponible | modelo base | no disponible | Hub |
| MoE-MOPD-Qwen3-30B-A3B | 30B totales (3B activos, segun el nombre) | no disponible | sin benchmarks publicados | no disponible | Hub |

## Limitaciones y advertencias

- El repositorio esta marcado como "Upload in progress": pueden faltar subcarpetas, revisiones o archivos, y no existe aun validacion de la comunidad.
- No se declaran idiomas soportados; no se puede asumir cobertura multilingue.
- No hay benchmarks publicados que permitan comparar la calidad de los especialistas con el modelo base o con alternativas.
- Cada especialista esta entrenado en un unico dominio, por lo que degradara notablemente en tareas fuera de su dominio.
- Riesgo de alucinacion no cuantificado; los checkpoints de busqueda no documentan integracion de recuperador.
- Las exportaciones no incluyen capa MTP, por lo que no se puede usar la decodificacion especulativa del modelo base.
- Debe seleccionarse una subcarpeta concreta (`experts/{dominio}/checkpoint-{paso}`) al cargar el modelo; la raiz del repositorio no es un checkpoint cargable.
- La licencia es MIT, lo que permite uso comercial sin restricciones documentadas, pero el modelo base tiene terminos propios que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/JunjieMeng/MoE-MOPD-GLM-4.7-Flash
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Codigo de entrenamiento: https://github.com/junjie-meng/MoE-MOPD
- Especialistas Qwen3-30B-A3B: https://huggingface.co/JunjieMeng/MoE-MOPD-Qwen3-30B-A3B
- Manifest: https://huggingface.co/JunjieMeng/MoE-MOPD-GLM-4.7-Flash/manifest.json
- Licencia: https://huggingface.co/JunjieMeng/MoE-MOPD-GLM-4.7-Flash/LICENSE
