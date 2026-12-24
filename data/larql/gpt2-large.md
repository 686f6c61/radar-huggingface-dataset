# larql/gpt2-large

## Resumen
`larql/gpt2-large` es un contenedor VINDEX3 que empaqueta los pesos originales de GPT-2 large (774M parame­tros, licencia MIT) publicados por OpenAI, junto con la estructura del modelo como grafo ejecutable e inspeccionable. Lo distribuye el usuario `larql` para su runtime LARQL (v0.7.0 o superior), una herramienta de inspeccion e intervencion de modelos que permite ejecutar capturas y modificaciones del estado interno (intervenciones LQL).

El valor del repositorio no es un modelo nuevo: es una reproyeccion de GPT-2 large en un formato pensado para interpretabilidad y experimentacion mecanica. Conserva los pesos en F32 sin modificar y expone la arquitectura para su analisis. No es un modelo de chat: carece de plantilla de conversacion, por lo que su uso esperado es completado de texto bruto, investigacion y analisis de representaciones internas.

Por su tamano (3,1 GB en el repo) y su foco en CPU, es adecuado para entornos de investigacion con recursos modestos que quieran inspeccionar un transformer decoder well-known sin necesidad de infraestructura GPU de gran escala. Su utilidad practica es, por tanto, didactica y de investigacion mas que de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo GPT-2 |
| Parametros totales | 774M (GPT-2 large) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (GPT-2 large) |
| Tipos de cuantizacion | F32 en el contenedor VINDEX3; ruta Apple Silicon `metal-lowered-f16` convierte a 16 bits |
| Idiomas soportados | Ingles principalmente; idiomas soportados no declarados en el repositorio |
| Licencia | MIT |
| Formato de pesos | Contenedor VINDEX3 (repo de 3,1 GB); pesos F32 originales |

## Arquitectura y entrenamiento
Se trata de GPT-2 large de OpenAI (774M parametros), un transformer decoder autoregresivo con atencion causal, embeddings posicionales aprendidos y capa de salida con matrix tying respecto a los embeddings de entrada. El contenedor VINDEX3 incluye los pesos F32 sin modificar y la estructura del modelo como grafo ejecutable e inspeccionable, lo que permite consultar activaciones y aplicar intervenciones mediante LQL.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO en la model card. El modelo base se remite a `openai-community/gpt2-large@32b71b12589c2f8d625668d2335a01cac3249519`. La innovacion principal del repositorio es de formato: la conversion a VINDEX3 y su exposicion como grafo inspeccionable, no modificaciones sobre los pesos.

## Capacidades
- Completado de texto autoregresivo en ingles (modelo base, sin plantilla de chat).
- Inspeccion estructural del modelo y aplicacion de intervenciones LQL mediante capturas (capture) con el runtime LARQL.
- Ejecucion en CPU en el runtime LARQL (`larql run hf://larql/gpt2-large "..."`).
- Ruta experimental en Apple Silicon con `larql vindex3 exec --backend metal-lowered-f16` (solo desde token ids; redondeo a f16 con error maximo de log-probabilidad de 1,8e-2 en 300 tokens).
- No soporta `larql run --metal` en v0.7.0 (el runtime rechaza GPT-2 con un motivo explicito).
- No dispone de chat template, tool calling ni modo de razonamiento.

## Casos de uso
- Investigacion de interpretabilidad mecanica: usar las capturas e intervenciones LQL sobre las activaciones de GPT-2 large para estudiar circuitos y representaciones internas, aprovechando el grafo ejecutable del contenedor VINDEX3.
- Docencia y formacion en modelos de lenguaje: ejecutar un transformer bien conocido en CPU sin GPU y visualizar su grafo y estados internos.
- Prototipado de intervenciones sobre decodificacion: medir el efecto de modificar activaciones o logits en la generacion, con pesos F32 de referencia para comparar contra cuantizaciones f16.
- Evaluacion de linea base: comparar metodos de inferencia o de reduccion de precision contra el comportamiento exacto de GPT-2 large en F32.
- Benchmarking de runtime: validar LARQL v0.7+ y el backend `metal-lowered-f16` midiendo error de log-probabilidad frente a la trayectoria F32 en CPU.
- Analisis de sesgos y comportamientos de GPT-2 base en entornos aislados: estudiar completados y distribuciones sin la capa de fine-tuning conversacional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Si se reporta un dato de error numerico de la ruta f16 en Apple Silicon: error maximo de log-probabilidad de 1,8e-2 sobre 300 tokens.

## Requisitos de hardware
- VRAM en F32: aproximadamente 3,1 GB de pesos (coherente con el tamano del repo), mas memoria para activaciones y KV cache.
- Cabe en GPU de consumo con 8 GB o mas (RTX 3060 Ti/4060 Ti 8 GB, RTX 4070, RTX 4090) en F32 o f16; el contenedor esta pensado para CPU.
- CPU: ejecucion soportada directamente con LARQL v0.7.0 o superior.
- Apple Silicon: ruta opcional `metal-lowered-f16` desde token ids (f16, con el error indicado).
- Opciones de despliegue: LARQL >= 0.7.0 (unico runtime soportado explicitamente por el contenedor); no hay informacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| larql/gpt2-large | 774M | 1024 | VINDEX3 (F32, grafo inspeccionable) | MIT | LARQL >= 0.7.0 |
| openai-community/gpt2-large | 774M | 1024 | safetensors / PyTorch | MIT | Transformers, llama.cpp (GGUF), etc. |
| Modelos base tipo GPT-Neo 1.3B | 1,3B | 2048 | safetensors | MIT/Apache | Transformers, llama.cpp |
| Pythia 1B base | 1B | 2048 | safetensors | Apache 2.0 | Transformers, llama.cpp |

La diferencia clave respecto a `openai-community/gpt2-large` es el formato: pesos equivalentes en F32, pero empaquetados con estructura de grafo para inspeccion e intervencion en LARQL, con soporte de runtime mas limitado.

## Limitaciones y advertencias
- Modelo base sin chat template: produce completados de texto, no respuestas conversacionales instruidas.
- Uso principal en ingles; el comportamiento multilingue no esta garantizado ni declarado.
- Ventana de contexto limitada a 1024 tokens, propia de GPT-2 large.
- Riesgo de alucinacion y de generacion incoherente caracteristico de los modelos base de esa generacion.
- Sesgos heredados del dataset de entrenamiento de GPT-2 (no documentado en esta ficha).
- Dependencia de LARQL >= 0.7.0: no funciona con runtimes de la comunidad (vLLM, llama.cpp, Ollama).
- `larql run --metal` no soportado en v0.7.0; la unica ruta acelerada en Apple Silicon es `metal-lowered-f16` desde token ids, con redondeo a 16 bits.
- Licencia MIT: permite uso comercial y modificacion, pero el contenedor solo redistribuye pesos de OpenAI bajo MIT; conviene conservar atribucion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/larql/gpt2-large
- Modelo base: https://huggingface.co/openai-community/gpt2-large
- Proyecto VINDEX3: https://vindex3.org
- Runtime LARQL: https://github.com/chrishayuk/larql
- Fichero de procedencia y digests: https://huggingface.co/larql/gpt2-large/blob/main/PROVENANCE.md
