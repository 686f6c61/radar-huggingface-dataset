# luxfi/zen7-cyber-35b-a3b-nvfp4

## Resumen
Zen 7 Cyber 35B-A3B NVFP4 es un modelo de lenguaje y vision de tipo MoE hibrido especializado en ciberseguridad defensiva, analisis de vulnerabilidades e ingenieria de deteccion. Lo publica luxfi como "Lux Network Edition", una distribucion derivada del maestro canonico zenlm/zen7-cyber-35b-a3b-nvfp4, y esta pensado para nodos L0/L1 de Lux Network, atestacion post-cuantica e inferencia verificable on-chain. El modelo parte de la familia Zen 7 de Hanzo AI y Zoo Labs Foundation, y toma como referencia el backbone zenlm/zen7-35b-a3b-nvfp4.

La arquitectura es un MoE hibrido con 40 capas, 256 expertos enrutados (8 activos por token) y una longitud maxima declarada de 1.048.576 posiciones. El checkpoint se distribuye cuantizado en NVIDIA NVFP4 (FP4), con 124.267 tensores repartidos en 7 shards y un total de 46,9 GB en el repositorio. Incorpora ademas 57 tensores densos de especializacion fusionados sobre el backbone compartido y pesos auxiliares de recurrencia.

Su relevancia actual radica en combinar un modelo de gran ventana con cuantizacion de cuarta generacion (NVFP4) y un enfoque especifico de seguridad operativa, incluyendo soporte de MCP (Model Context Protocol) y capacidades de entrada imagen-texto. La licencia Apache-2.0 facilita su adopcion comercial, aunque el despliegue exige infraestructura de GPU capaz de manejar el checkpoint completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parametros totales | 35B (denominacion 35B-A3B; recuento sin verificar) |
| Parametros activos | 3B (denominacion A3B; recuento sin verificar) |
| Longitud de contexto | 1.048.576 posiciones maximas segun `config.json` |
| Tipos de cuantizacion | NVIDIA NVFP4 (FP4); etiqueta adicional "8-bit" y "modelopt" en los tags |
| Idiomas soportados | Ingles y multilingue (sin listado detallado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, 124.267 tensores, 46.877.916.172 bytes) + `extras/zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento
El modelo emplea un transformer MoE hibrido con 40 capas y 256 expertos enrutados, de los cuales 8 se activan por token. El campo `ple_layer_ids = [2]` apunta a una capa de embedding posicional o de tipo PLE en la capa 2. Sobre el backbone MoE compartido se fusionan 57 tensores densos especializados en ciberseguridad, lo que constituye el "specialist delta" que diferencia a la variante Cyber del modelo base Zen 7. El contexto maximo declarado en `config.json` es de 1.048.576 posiciones.

La cuantizacion es NVIDIA NVFP4, aplicada con ModelOpt (tag `modelopt`), y se acompana de un archivo de pesos de recurrencia (`zen7_loop_weights.safetensors`, 24.549.824 bytes) que sugiere un mecanismo de iteracion o "loop" complementario. El pipeline declarado es `image-text-to-text`, por lo que el modelo admite entradas de imagen y texto. No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre fases de RLHF, DPO o refuerzo. Los benchmarks se remiten a HIP-0311 SEI v1.0 y RSI Bench, con enlaces externos, pero sin cifras publicadas en la ficha.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles y multilingue.
- Razonamiento y analisis aplicado a ciberseguridad defensiva: analisis de vulnerabilidades e ingenieria de deteccion.
- Entrada imagen-texto (pipeline `image-text-to-text`), con procesamiento conjunto de imagenes y texto.
- Soporte de MCP (Model Context Protocol), segun los tags, orientado a integracion con herramientas y agentes.
- Capacidades de agente y razonamiento multi-paso implicitas en el diseno para nodos L1 e inferencia verificable.
- Contexto extenso de hasta 1.048.576 posiciones, adecuado para documentos y trazas largas.
- Especializacion fusionada (57 tensores densos) sobre el backbone Zen 7 MoE.
- Pesos auxiliares de recurrencia para procesamiento iterativo.

## Casos de uso
- Analisis de vulnerabilidades en pipelines de seguridad: el modelo recibe informes, CVE y fragmentos de codigo, y genera analisis de impacto y recomendaciones de mitigacion gracias a su especializacion Cyber y su ventana de 1M de posiciones.
- Ingenieria de deteccion: generar y refinar reglas de deteccion (por ejemplo, Sigma o YARA) a partir de descripciones de incidentes y telemetria, apoyandose en el specialist delta de seguridad.
- Triaje de alertas SOC: procesar conversaciones multi-turno y logs extensos para clasificar alertas y proponer acciones, aprovechando la ventana larga y el soporte MCP para consultar herramientas.
- Inferencia verificable on-chain para nodos Lux L0/L1: desplegar el modelo en nodos de red con atestacion post-cuantica, donde la cuantizacion NVFP4 reduce el coste de computo y la huella de memoria.
- Analisis de capturas y evidencias visuales: al aceptar imagen-texto, puede revisar capturas de pantalla de paneles de seguridad o diagramas de red junto a texto asociado.
- Asistente de operaciones de seguridad con MCP: orquestar llamadas a herramientas (escaneos, consultas a SIEM) dentro de flujos de agente multi-paso.
- Documentacion tecnica y respuestas multilingues: atender consultas de seguridad en varios idiomas con contexto largo para manuales y politicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a HIP-0311 SEI v1.0 y RSI Bench en zenlm.io/benchmarks, pero no incluye cifras numericas en la ficha.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 46,88 GB en pesos (46,90 GB con los pesos de recurrencia), por lo que se necesita al menos ~48 GB de VRAM para cargar los pesos en FP4; el overhead de KV cache y activaciones depende del contexto y del framework. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: GPUs con soporte NVFP4 y memoria suficiente, como H100 (80 GB) o A100 (80 GB); el autor propone vLLM y Hanzo Engine.
- Cabe en GPU de consumo: no de forma completa en GPUs consumer tipicas de 24 GB; no hay datos sobre variantes con cuantizacion adicional para consumer.
- Opciones de despliegue: Hanzo Engine (`hanzo-engine serve`) y vLLM (`vllm serve --trust-remote-code`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| luxfi/zen7-cyber-35b-a3b-nvfp4 | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | Hugging Face (esta ficha) |
| zenlm/zen7-cyber-35b-a3b-nvfp4 | 35B totales / 3B activos (misma familia) | 1.048.576 | Apache-2.0 | Hugging Face (maestro canonico) |
| zenlm/zen7-35b-a3b-nvfp4 | 35B totales / 3B activos | 1.048.576 | no disponible | Hugging Face (backbone base) |

No se dispone de datos de rendimiento comparado ni de otros modelos de ciberseguridad de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias
- No hay datos publicados de sesgos conocidos ni de evaluaciones de alineacion en la informacion disponible.
- Riesgo de alucinacion no cuantificado; en tareas de seguridad, validar siempre salidas antes de aplicar mitigaciones o reglas de deteccion.
- El alcance multilingue esta declarado de forma generica ("multilingual") sin lista de idiomas ni evaluaciones por idioma.
- La cuantizacion NVFP4 puede degradar la precision respecto al modelo en precision completa; no se aportan comparativas de calidad.
- Licencia Apache-2.0: permitida para uso comercial, pero deben respetarse las atribuciones del NOTICE y las licencias de terceros.
- El despliegue requiere GPUs de alta capacidad (>48 GB de pesos) y frameworks con soporte NVFP4; no hay ruta oficial para consumer.
- El recuento de parametros (35B/3B) aparece sin verificar y el tamaño del repo (46,9 GB) es la unica medida objetiva de pesos.
- Es una edicion derivada ("Lux Network Edition") de un maestro canonico; conviene fijar revisiones mediante `--revision` y verificar con SHA256SUMS.

## Enlaces
- Hugging Face (esta ficha): https://huggingface.co/luxfi/zen7-cyber-35b-a3b-nvfp4
- Modelo base canonico: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Backbone Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- SHA256SUMS: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/NOTICE
- LICENSE: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/LICENSE
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
- Lux Network: https://lux.network
