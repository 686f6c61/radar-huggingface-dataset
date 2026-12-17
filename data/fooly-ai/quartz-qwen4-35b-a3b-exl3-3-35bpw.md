# Fooly-AI/Quartz-Qwen4-35B-A3B-EXL3-3.35bpw

## Resumen

Quartz-Qwen4-35B-A3B-EXL3-3.35bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 40 capas con 256 expertos enrutados y unos 3B de parametros activos por token. La publica Fooly-AI como un build "limpio": no hay abliteration, fine-tune ni ediciones sobre los pesos, solo cuantizacion. El objetivo declarado es reducir el modelo a unos 14,8 GiB de carga para dejar espacio a una ventana de contexto de 128k en una GPU de 16 GB.

La relevancia de esta ficha es practica: el modelo base en BF16 ocupa aproximadamente 65 GiB, lo que exige hardware de datacenter, mientras que esta variante lo comprime a una media de 3,35 bits por peso con una divergencia KL respecto a BF16 de 0,1066 y un 92,18% de coincidencia en el token top-1. Es una alternativa para desarrolladores que quieren ejecutar un MoE de 35B con capacidad de codigo, uso de herramientas y contexto largo en una unica tarjeta consumer de gama alta.

Los metadatos del Hub indican 8.726.634.112 parametros de pesos completos y un tamano de repositorio de 28,1 GB, cifras que no coinciden con la nomenclatura "35B-A3B" ni con los 14,8 GiB de carga reportados en la model card; conviene verificar el contenido real del repositorio antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados, atencion con Gated DeltaNet segun la receta de cuantizacion) |
| Parametros totales | 35B (nomenclatura del modelo base); metadatos del Hub: 8.726.634.112 |
| Parametros activos | ~3B por token |
| Longitud de contexto | 128k (objetivo de diseno; probado con prompt de ~42k tokens y haystack de ~101k) |
| Tipos de cuantizacion | EXL3, media 3,35 bpw (expertos enrutados 3-bit, ultimas 6 capas 4-bit, atencion/shared expert 8-bit, head 6-bit, vision tower 6-bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 40 capas con 256 expertos enrutados y aproximadamente 3B de parametros activos por token. La receta de cuantizacion menciona explicitamente bloques de atencion, Gated DeltaNet y un experto compartido, lo que apunta a una arquitectura hibrida con mecanismos de atencion lineal o delta. La torre de vision se mantiene en 6 bits, lo que confirma que el modelo base es multimodal (pipeline image-text-to-text).

No hay informacion disponible sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO. Lo que si documenta el autor es el proceso de cuantizacion: parte del layout plano de 3,17 bpw de turboderp y aplica una asignacion de bits por capa seleccionada a partir de un mapa de error por capa de un build anterior. Las seis ultimas capas (34 a 39) pasan a 4 bits en sus expertos enrutados, lo que reduce el error de esos expertos unas 4 veces segun el log de cuantizacion. La calibracion usa un conjunto propio de 200 filas x 4.096 tokens, con filas de contexto largo, en lugar de las filas genericas integradas en la herramienta.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Generacion y analisis de codigo, con pruebas reportadas de auditoria multiarchivo y resolucion de bugs.
- Uso de herramientas y function calling, con validacion en Cline para analisis de proyectos.
- Razonamiento multi-paso y modo de pensamiento (la model card menciona "thinking low" como ajuste de evaluacion; no se detalla la etiqueta concreta).
- Contexto largo: ventana de 128k, con pruebas de haystack de ~101k tokens y seguimiento de cadenas multi-hop con hechos obsoletos intercalados.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text, torre de vision cuantizada a 6 bits).
- Capacidad de rechazar tareas imposibles sin fabricar contenido (probado con un prompt de "resolver Navier-Stokes").
- Multilingue: solo ingles declarado.

## Casos de uso

- Asistente de programacion en IDE: el modelo soporta tool calling y fue validado con Cline en auditorias de codigo multiarchivo en modo solo lectura, detectando bugs entre archivos. Su tamano de 14,8 GiB permite tenerlo residente en una GPU de 16 GB mientras el IDE consume el resto del sistema.
- Revision de codigo en pipelines de CI: con 128k de contexto puede cargar varios archivos y el diff completo de un pull request en una sola pasada, y su tasa de 295 tok/s reduce el tiempo de respuesta en revisiones automatizadas.
- Analisis de documentacion extensa: la prueba de haystack de ~101k tokens con trampas de hechos obsoletos (3/3 correctas) lo hace adecuado para consultas sobre manuales, contratos o bases de conocimiento donde hay versiones contradictorias.
- Agentes autonomos de varios pasos: el modo de pensamiento y el soporte de herramientas permiten cadenas de accion con llamadas a funciones, con la ventaja de que el modelo cabe en una sola tarjeta consumer.
- Asistente local con entrada de imagenes: al conservar la torre de vision, puede procesar capturas de pantalla o diagramas junto con texto, por ejemplo para explicar errores mostrados en una imagen.
- Prototipado e investigacion en local: para equipos que quieren evaluar un MoE de 35B sin acceso a A100/H100, esta cuantizacion ofrece una fidelidad medida frente a BF16 (KLD 0,1066) a una fraccion del coste de memoria.
- Generacion de codigo en produccion con requisitos de privacidad: al ejecutarse en hardware local con licencia Apache 2.0, es apto para entornos donde no se permite enviar codigo a APIs externas.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (basalt-bench, 410 conversaciones, 201.448 tokens evaluados, top-256, contexto maximo 5.120):

| Modelo | KLD vs BF16 | Top-1 igual | Ratio PPL | KLD p99 | Carga |
|---|---|---|---|---|---|
| BF16 (referencia) | 0 | 100% | 1,000 | 0 | ~65 GiB |
| Quartz (este repo) | 0,1066 | 92,18% | 1,0854 | 1,760 | 14,8 GiB |
| turboderp EXL3 3.17 | 0,1131 | 91,87% | 1,0935 | 1,782 | 14,3 GiB |
| STQ 3.00 | 0,1335 | 91,18% | 1,1195 | 2,114 | ~22 GiB |

Suite de tareas dificiles (thinking low, temperatura 0,7, una ejecucion por tarea):

| | Global | Codigo | Razonamiento | Prosa | Agente | Velocidad |
|---|---|---|---|---|---|---|
| Quartz | 98,0 | 100 | 97,2 | 97,3 | 95,3 | 295 tok/s |
| turboderp 3.17 | 94,3 | 89,6 | 94,4 | 94,9 | 92,7 | 304 tok/s |

El autor advierte que las cifras de la suite son ejecuciones unicas y que las diferencias pequenas deben leerse como ruido; la medicion de KLD con 200k tokens y errores estandar es la evidencia mas solida. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,6 GiB en GPU mas 1,2 GiB en RAM del sistema (14,8 GiB de carga total, medido en Basalt 0.7.3).
- GPU recomendadas: RTX 5070 Ti de 16 GB es la plataforma de prueba declarada. Cualquier GPU con 16 GB o mas de VRAM (RTX 4080, 4090, 5080, A4000, etc.) deberia poder cargarlo; con 24 GB o mas queda margen adicional para el contexto.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato) y Basalt 0.7.3, que es el motor usado en las mediciones. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI; el formato EXL3 es especifico de ExLlamaV3.
- Rendimiento: 295 tok/s en la suite de tareas del autor, aproximadamente un 3% por debajo de la variante de turboderp (304 tok/s) por el medio GiB adicional.
- Contexto largo: con un prompt de ~42k tokens, el 99,6% de las consultas a expertos se sirvieron desde VRAM y el trafico PCIe fue del 0%, con un minimo de 3,1 GB de RAM libre en el sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Carga | KLD vs BF16 |
|---|---|---|---|---|---|---|
| Quartz (este repo) | 35B totales / ~3B activos | 128k | Apache 2.0 | EXL3 3,35 bpw | 14,8 GiB | 0,1066 |
| turboderp EXL3 3.17 | 35B totales / ~3B activos | no disponible | Apache 2.0 (heredada) | EXL3 3,17 bpw | 14,3 GiB | 0,1131 |
| STQ 3.00 | 35B totales / ~3B activos | no disponible | no disponible | no disponible | ~22 GiB | 0,1335 |
| Qwen4-35B-A3B BF16 | 35B totales / ~3B activos | 128k (base) | Apache 2.0 | safetensors BF16 | ~65 GiB | 0 (referencia) |

Las tres cuantizaciones compiten en el mismo nicho: reducir un MoE de 35B a un tamano que quepa en una GPU consumer. Quartz gana en fidelidad a cambio de 0,5 GiB y un 3% de velocidad frente a la variante de turboderp. Los builds no censurados del mismo autor (Obsidian, Flint) y el pack NVFP4 no se incluyen en la comparativa porque sus puntuaciones incorporan el coste de la edicion de desbloqueo.

## Limitaciones y advertencias

- Solo ingles declarado: no hay soporte multilingue verificado, y el espanol no aparece en la lista de idiomas.
- Cuantizacion de 3 bits: aunque la fidelidad es buena (KLD 0,1066), sigue habiendo un 7,82% de tokens donde el top-1 difiere de BF16; en tareas sensibles a la precision conviene validar contra el modelo original.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad; la prueba de Navier-Stokes muestra un caso de rechazo correcto, pero no es evidencia general.
- El modelo base es multimodal, pero la model card no detalla el rendimiento de la torre de vision tras la cuantizacion a 6 bits.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener terminos adicionales que conviene revisar antes de produccion.
- El despliegue esta atado a ExLlamaV3 y Basalt; no hay pesos GGUF ni soporte documentado en otros motores, lo que limita la portabilidad.
- Inconsistencia de metadatos: el Hub declara 8.726.634.112 parametros y 28,1 GB de repositorio, frente a los 35B del nombre y los 14,8 GiB de carga reportados; verificar el contenido real del repo antes de integrarlo.
- Las cifras de la suite de tareas son ejecuciones unicas del propio autor, sin terceros independientes.
- El modelo fue creado en diciembre de 2026 y tiene 0 descargas y 1 like en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Fooly-AI/Quartz-Qwen4-35B-A3B-EXL3-3.35bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
