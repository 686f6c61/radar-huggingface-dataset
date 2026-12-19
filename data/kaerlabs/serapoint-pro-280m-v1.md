# KaerLabs/SeraPoint-Pro-280M-v1

## Resumen

SeraPoint Pro-280M v1.0 es un modelo de codificacion (encoder) de 156 millones de parametros publicado por KaerLabs, disenado para mapear repositorios de codigo y servir de soporte a agentes de programacion. En lugar de trocear ficheros en ventanas arbitrarias de 512 tokens o de cargar ficheros completos de miles de lineas en la ventana de contexto de un LLM, SeraPoint transforma ventanas completas de fichero (hasta 4096 tokens) en puntos de codigo tipados en una sola pasada no autorregresiva: spans exactos de simbolos, 12 tipos de puntos estructurales, 32 etiquetas de capacidad semantica y de seguridad, y endpoints de un grafo de codigo direccional de 12 tipos.

El modelo se distribuye como un encoder publico bajo licencia Apache 2.0, junto con un tokenizador BPE de codigo de 32.768 tokens y adaptadores de inferencia para `transformers`, PyTorch y vLLM. La logica interna propietaria de generacion de puntos no se incluye en este checkpoint; el autor anuncia la publicacion del articulo tecnico completo en enero de 2027.

Su relevancia practica radica en el ahorro de contexto y coste en agentes de codigo: en una prueba A/B registrada con un CLI de agente sobre un repositorio de 10.619 lineas, el uso de SeraPoint redujo el coste de API un 62,4 %, el tiempo de finalizacion un 37,9 % y los tokens de contexto procesados un 35,1 %, manteniendo el mismo resultado de calidad (11/11 comprobaciones y 0 fallos en tests).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer no autorregresivo (pipeline `feature-extraction`) |
| Parametros totales | 156.037.120 (156M; el autor lo denomina "273M" en la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens por ventana de fichero |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | Ingles y codigo fuente |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (297,7 MiB), tokenizador `tokenizer.json` |

## Arquitectura y entrenamiento

SeraPoint Pro-280M v1.0 es un encoder de codigo que opera en una unica pasada no autorregresiva sobre ventanas de fichero de hasta 4096 tokens. El sistema completo produce cinco salidas estructuradas de forma conjunta: spans exactos de simbolos con offsets de byte (funciones, tipos, modulos, rutas, migraciones, tests y bloques de configuracion), 12 tipos de puntos estructurales (`file`, `module`, `type_def`, `function`, `const_env`, `import_export`, entre otros), 32 etiquetas de capacidad semantica y de seguridad, endpoints de un grafo de codigo direccional de 12 tipos y representaciones de recuperacion calibradas.

El checkpoint publicado corresponde al encoder publico (156M de parametros en BF16), acompanado del tokenizador BPE de codigo de 32.768 tokens. La model card indica explicitamente que la logica interna propietaria de generacion de puntos se ha omitido de este checkpoint y que el articulo tecnico con los detalles de arquitectura y entrenamiento se publicara en enero de 2027. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Mapeo de repositorios de codigo: localizacion de simbolos con spans exactos de byte (el autor reporta 0,00 % de limites invalidos y 0,747 de Span IoU90 F1 en evaluacion OOD).
- Clasificacion estructural en 12 tipos de puntos de codigo.
- Etiquetado de 32 capacidades semanticas y de seguridad, orientado a auditoria de seguridad.
- Generacion de endpoints de grafo de codigo direccional de 12 tipos para navegacion entre simbolos.
- Representaciones de recuperacion calibradas para tareas de code retrieval, con capacidad de abstenerse cuando una funcionalidad consultada no existe en el codigo.
- Integracion con agentes de programacion mediante MCP (Model Context Protocol), segun la demostracion publicada.
- Soporte de inferencia via `transformers`, PyTorch y vLLM.
- No es un modelo generativo de texto: no produce respuestas en lenguaje natural ni codigo nuevo.

## Casos de uso

- Localizacion de simbolos en repositorios grandes: un agente de codigo consulta SeraPoint para obtener los spans exactos de funciones y tipos antes de leer ficheros, evitando cargar modulos de miles de lineas en el contexto del LLM.
- Reduccion de coste en agentes de programacion: la prueba A/B del autor muestra un 62,4 % menos de coste de API y un 35,1 % menos de tokens de contexto procesados al sustituir exploraciones con `cat`/`grep`/`sed` por consultas de localizacion.
- Auditoria de seguridad de codigo: las 32 etiquetas de capacidad semantica y de seguridad permiten filtrar y priorizar ficheros y simbolos relevantes en revisiones de seguridad.
- Mapeo de codebases para onboarding: la generacion de grafo de codigo direccional facilita construir mapas de dependencias y navegar entre modulos, rutas y tests.
- Recuperacion de codigo (code retrieval): las representaciones calibradas permiten construir indices de recuperacion que respetan la estructura de funciones y clases en lugar de trocear ficheros cada 512 tokens.
- Integracion en pipelines de CI/CD: el etiquetado estructural y de seguridad puede ejecutarse sobre cada commit para detectar cambios en superficies sensibles o generar indices actualizados del repositorio.
- Servidores MCP para asistentes de codigo: el modelo puede exponerse como herramienta MCP que los agentes consultan para saltar directamente a rangos de linea concretos antes de editar.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos cuantitativos proporcionados son:

| Metrica | Resultado |
|---|---|
| Span IoU90 F1 (OOD) | 0,747 |
| Limites de span invalidos | 0,00 % |

Prueba A/B registrada con `claude-haiku-5-5` (`--effort high`) sobre un repositorio de 10.619 lineas (sesion unica, n=1):

| Metrica del CLI | Sin SeraPoint | Con SeraPoint MCP | Delta |
|---|---:|---:|---:|
| Comprobaciones de calidad independientes | 11/11 PASS | 11/11 PASS | Igual |
| Suite de tests (`node --test`) | 41/41 PASS | 37/37 PASS | 0 fallos |
| Coste total de API (USD) | 0,1371 | 0,0516 | -62,4 % |
| Tiempo de finalizacion | 270,2 s | 167,8 s | -37,9 % (-102,4 s) |
| Tiempo hasta la primera edicion de codigo | 121,6 s | 52,7 s | 2,3x mas rapido |
| Tokens de contexto procesados | 2.144.175 | 1.392.460 | -35,1 % |
| Tokens de salida / razonamiento | 63.339 / 35.245 | 42.771 / 18.536 | -32,5 % / -47,4 % |
| Turnos del agente / comandos Bash | 44 / 18 | 37 / 8 | -15,9 % / -55,6 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en BF16 para los 156M de parametros (el fichero `model.safetensors` ocupa 297,7 MiB); menos de 1 GB en la practica incluyendo activaciones para ventanas de 4096 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna; tambien es viable en CPU para cargas por lotes.
- Opciones de despliegue: `transformers`, PyTorch y vLLM (soportes documentados por el autor); el pipeline es `feature-extraction`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencia de categoria, los encoders de codigo tipo CodeBERT o GraphCodeBERT comparten el enfoque de representaciones de codigo, pero no se dispone de datos comparativos con SeraPoint en la informacion proporcionada.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeraPoint Pro-280M v1.0 | 156M (encoder publico) | 4096 tokens | Mapeo de codebase, retrieval, etiquetado | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint publicado es solo el encoder publico: la logica propietaria de generacion de puntos no se incluye, por lo que las cinco salidas estructuradas descritas en la model card no son reproducibles integramente con este repositorio.
- No es un modelo generativo: no puede usarse para generar texto, codigo ni respuestas; su pipeline es `feature-extraction`.
- Idiomas limitados a ingles y codigo fuente; no hay soporte multilingue documentado.
- La evaluacion A/B publicada es una sesion unica (n=1) con un unico modelo de agente y un unico repositorio sintetico; no constituye evidencia estadistica de rendimiento general.
- Los datos de entrenamiento (tokens, composicion del dataset, alineamiento) no estan publicados, lo que impide evaluar sesgos y riesgo de alucinacion en las etiquetas generadas.
- La model card menciona un articulo tecnico pendiente de publicacion (enero de 2027); hasta entonces, las afirmaciones de arquitectura no son verificables de forma independiente.
- Existe una discrepancia entre el nombre del modelo ("280M") y los parametros reales del checkpoint (156M), que conviene tener en cuenta al planificar recursos.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse el cumplimiento de atribucion y las condiciones del tokenizador y adaptadores incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/KaerLabs/SeraPoint-Pro-280M-v1
- Video de demostracion A/B: https://huggingface.co/KaerLabs/SeraPoint-Pro-280M-v1/resolve/main/assets/serapoint_showcase.mp4
- Poster de la demostracion: https://huggingface.co/KaerLabs/SeraPoint-Pro-280M-v1/resolve/main/assets/showcase_poster.png
- Articulo tecnico: anunciado para enero de 2027, no disponible
