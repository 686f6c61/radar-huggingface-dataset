# luxfi/zen7-mini-35b-a3b-GGUF

## Resumen

Zen 7 Mini 35B-A3B en su edicion Lux Network es una distribucion GGUF de cuantizacion ternaria (`PTQ1_0`, 1,75 bits por peso) del modelo MoE Zen 7 Mini, derivada del repositorio canonico `zenlm/zen7-mini-35b-a3b-GGUF` por luxfi para nodos L0/L1 de Lux Network, atestacion post-cuantica e inferencia verificable on-chain. El modelo declara 35.000 millones de parametros totales con 3.000 millones activos por token, lo que lo situa en la categoria de MoE disperso orientado a inferencia local.

La propuesta tecnica se apoya en dos piezas: una cuantizacion ternaria de los tensores de expertos enrutados (114 de 123 tensores en los bloques 1-38) y una tabla de embedding PLE (per-layer embedding) separada en un segundo archivo GGUF pensada para residir en RAM del host, de modo que la tabla no consume VRAM de GPU. El autor indica perfiles de ejecucion por debajo de 8 GB y por debajo de 4 GB de VRAM en modo streaming, o unos 9,64 GiB en modo residente completo en GPU.

Es relevante ahora porque combina tres tendencias activas: cuantizacion de muy baja precision (QAT/PTQ ternaria), arquitecturas MoE con pocos parametros activos y despliegue local con motores de streaming de expertos. La licencia Apache 2.0 facilita su evaluacion y uso comercial, aunque la documentacion publica disponible es escasa en lo relativo a datos de entrenamiento y resultados numericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parametros totales | 35B declarados por el autor; 20.480.458.752 parametros en los metadatos del Hub |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 posiciones maximas en `config.json` |
| Tipos de cuantizacion | `PTQ1_0` ternaria (`{-1, 0, +1} * d`), 1,75 bits por peso; `Q4_K` y `Q6_K` en bloques 0, 39 y 40; `Q4_0` para la tabla PLE |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal y tabla PLE) y safetensors para los pesos de recurrencia en `extras/` |

## Arquitectura y entrenamiento

La arquitectura es un MoE hibrido de 40 capas con 256 expertos enrutados y 8 activos por token. El repositorio incluye un vector de identificadores de capa PLE (`ple_layer_ids = [2]`, `ple.layers = [1]` en la numeracion de bloques GGUF basada en cero) y un archivo complementario `extras/zen7_loop_weights.safetensors` con pesos de recurrencia que sugiere un mecanismo de iteracion o bucle sobre capas, aunque el autor no detalla su funcionamiento. La ventana de contexto declarada en configuracion alcanza 1.048.576 posiciones.

En cuanto al entrenamiento, la model card no proporciona numero de tokens, composicion del dataset ni si hubo RLHF, DPO o entrenamiento con refuerzo; las etiquetas `qat` y `ptq1_0` indican cuantizacion consciente del entrenamiento y cuantizacion posterior, respectivamente, pero no se especifica el procedimiento. La cuantizacion ternaria se aplica a 114 de los 123 tensores de expertos enrutados de los bloques 1-38, preservando los bloques 0, 39 y 40 en `Q4_K` (proyeccion up) y `Q6_K` (proyeccion down), lo que sugiere que las capas de entrada y salida se mantienen en mayor precision. El motor `hanzo-engine` implementa ejecucion MoE por streaming y descarga de la tabla PLE a RAM del host (0 GiB de VRAM para dicha tabla).

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte multilingue declarado.
- Razonamiento de multiples pasos y uso como modelo base para agentes, segun las etiquetas del repositorio.
- Soporte de MCP (Model Context Protocol) indicado en las etiquetas, orientado a integracion con herramientas y function calling.
- Ejecucion local en hardware de consumo mediante streaming de expertos.
- Inferencia verificable y atestacion post-cuantica en el contexto de Lux Network (capacidad de infraestructura, no del modelo en si).
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Asistente conversacional bilingue ingles-chino en local: con 3B parametros activos y una ventana declarada de hasta 1.048.576 posiciones, el modelo puede mantener conversaciones largas en equipos sin GPU dedicada usando el perfil de streaming por debajo de 4 GB de VRAM.
- Agente con herramientas via MCP: las etiquetas `mcp` y `local-ai` apuntan a integracion con servidores MCP, de modo que el modelo puede orquestar llamadas a herramientas en un flujo de agente local sin depender de APIs externas.
- Inferencia verificable en nodos de red: la edicion Lux Network esta pensada para nodos L0/L1 con atestacion post-cuantica y registro on-chain, un escenario de despliegue en el que la reproducibilidad del calculo importa mas que el rendimiento bruto.
- Procesamiento de documentos extensos: la ventana de configuracion de 1.048.576 posiciones permitiria, en teoria, analisis de corpus largos, aunque no hay datos publicados sobre calidad de recuperacion en contextos tan grandes.
- Prototipado de modelos MoE en investigacion: la combinacion de pesos ternarios y tabla PLE separada en RAM sirve para estudiar el impacto de la cuantizacion extrema en calidad y para validar motores de streaming de expertos.
- Despliegue en entornos con RAM abundante y VRAM limitada: el diseno que descarga la tabla PLE (11,5 GB en `Q4_0`) a memoria del host permite ejecutar el modelo en estaciones de trabajo con 32-64 GB de RAM y GPU de gama media.
- Evaluacion de cadenas de custodia de modelos: el repositorio publica `SHA256SUMS` y permite fijar revision por commit, lo que encaja en pipelines de auditoria de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench) y a `zenlm.io/witness`, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada: el autor declara perfiles de streaming por debajo de 8 GB y por debajo de 4 GB de VRAM, y un modo residente completo en GPU de aproximadamente 9,64 GiB. La tabla PLE (`Q4_0`, 11.520.260.992 bytes) se descarga a RAM del host y no ocupa VRAM.
- Tamano en disco: 21.890.927.547 bytes repartidos en tres archivos (modelo `PTQ1_0` de 10.346.116.768 bytes, tabla PLE de 11.520.260.992 bytes y pesos de recurrencia de 24.549.787 bytes).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por los perfiles declarados, cabria esperar funcionamiento en GPU de consumo con 8-12 GB de VRAM en modo residente y en GPU de 4-8 GB en modo streaming, pero el autor no enumera modelos concretos.
- Cabe en GPU de consumo: si, segun los perfiles de VRAM declarados por el autor.
- Opciones de despliegue: `hanzo-engine` es el motor documentado en la model card (`hanzo-engine serve -m ... --ple-table ... --port 36904`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen 7 Mini 35B-A3B (Lux Edition) | 35B totales / 3B activos | 1.048.576 posiciones (config) | Apache 2.0 | GGUF en Hugging Face | Cuantizacion ternaria `PTQ1_0`, PLE en RAM |
| zenlm/zen7-mini-35b-a3b-GGUF (canonico) | 35B totales / 3B activos | No disponible en la informacion | Apache 2.0 (heredada) | GGUF en Hugging Face | Modelo base del que deriva esta edicion |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se han identificado modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion ternaria de 1,75 bits por peso en 114 de 123 tensores de expertos implica una perdida de precision potencialmente significativa frente al modelo canonico; no hay datos publicados que cuantifiquen esa degradacion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- El modelo esta etiquetado como `finetune` del repositorio `zenlm/zen7-mini-35b-a3b-GGUF`; conviene verificar que la derivacion y la licencia Apache 2.0 del modelo base se cumplen en todos los artefactos.
- La model card no documenta datos de entrenamiento, filtros de seguridad ni evaluaciones de sesgo; el riesgo de alucinacion es desconocido.
- El soporte multilingue se declara de forma generica (en, zh, multilingual) sin evaluaciones por idioma; el castellano no figura explicitamente.
- La ventana de 1.048.576 posiciones figura en `config.json`, pero no hay evidencia publicada de calidad de atencion en contextos largos.
- El despliegue documentado se limita a `hanzo-engine`; otros motores GGUF habituales no estan verificados para el formato ternario `PTQ1_0` ni para el esquema de tabla PLE separada.
- Los pesos de recurrencia en `extras/` (24,5 MB) son un componente adicional que debe verificarse e integrarse; su necesidad no se detalla.
- La atestacion post-cuantica y la inferencia on-chain dependen de la infraestructura de Lux Network y no forman parte del modelo en si.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luxfi/zen7-mini-35b-a3b-GGUF
- Modelo base canonico: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Sumas de verificacion SHA256: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/LICENSE
- Aviso legal y atribuciones: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/NOTICE
- Red Lux Network: https://lux.network
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
