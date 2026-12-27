# JuniHF/Qwen3.8-2.4T-A95B

## Resumen

Qwen3.8-2.4T-A95B es un modelo de lenguaje causal de tipo Mixture of Experts (MoE) publicado en abierto por el equipo Qwen y subido al Hub por JuniHF. Es la primera vez que la familia Qwen libera pesos de una clase Qwen-Max: 2,4 billones de parametros totales con 95.000 millones activados por token, lo que lo situa en la categoria de modelos frontier de razonamiento y ejecucion de agentes autonomos.

Arquitectura hibrida que combina capas de atencion lineal (Gated DeltaNet) y atencion con puerta (Gated Attention), distribuidas en 92 capas con un layout especifico de 23 bloques. La longitud de contexto nativa es de 262.144 tokens, extensible hasta 1.010.000. Incorpora MTP (Multi-Token Prediction) para decodificacion especulativa y entrenamiento en varias etapas.

Su relevancia radica en que el modelo se orienta a tareas de codificacion, trabajo profesional, investigacion y agentes de horizonte largo, con mejoras sobre Qwen3.5 y Qwen3.6, y una API oficial (Qwen3.8-Max) con vision, contexto de 1M y herramientas integradas que no estan incluidas en estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model, hybrid: Gated DeltaNet (linear attention) + Gated Attention, Mixture of Experts |
| Parametros totales | 2,4 T (2.446.182.725.504 segun metadatos del Hub) |
| Parametros activos | 95 B (10 expertos ruteados + 1 compartido, de 512 totales) |
| Longitud de contexto | 262.144 nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | No disponible en la model card (solo se indica formato safetensors; la cuantizacion sera responsabilidad del usuario o herramienta) |
| Idiomas soportados | No disponible |
| Licencia | `qwen3.8-max` (tag `license:other`, con enlace `LICENSE` en el repo) |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |
| Dimension oculta | 8192 |
| Capas | 92 (layout: 23 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE))) |
| Cabeza Gated DeltaNet | 128 heads V, 16 heads QK, dimension de cabeza 128 |
| Cabeza Gated Attention | 64 Q, 4 KV, dimension 256, RoPE 64 |
| Dimensión de experto intermedio | 2048 |
| Embedding / LM output | 248.320 (padded) |
| MTP | Entrenado en varios pasos |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido que intercala dos tipos de capa de atencion: Gated DeltaNet (atencion lineal con 128 cabezas para V y 16 para QK, dimension de cabeza 128) y Gated Attention (64 cabezas Q y 4 cabezas KV, dimension 256 con RoPE de 64). El layout de las 92 capas es 23 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)), es decir, tres capas con DeltaNet seguidas de una con atencion clasica, cada una seguida de su bloque MoE.

El bloque MoE consta de 512 expertos con dimension intermedia 2048, de los cuales se rutean 10 por token mas 1 experto compartido, lo que fija los parametros activos en 95 B. Se añade MTP entrenado en varios pasos, util para decodificacion especulativa y para acelerar inferencia.

El modelo ha pasado por pre-entrenamiento y post-entrenamiento (así lo declara la model card), pero no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se uso RLHF, DPO u otra tecnica concreta. La card menciona control flexible de razonamiento mediante el parametro `reasoning_effort` y retencion del contexto de razonamiento entre turnos mediante `preserve_thinking`, asi como mejoras en planificacion autonoma y manejo de feedback del entorno, pero no detalla metodologicamente como se logro cada una.

## Capacidades

- Generacion de texto conversacional multi-turno y razonamiento con profundidad ajustable (`reasoning_effort`).
- Razonamiento de varios pasos y planificacion autonoma con retroalimentacion del entorno.
- Codificacion y ejecucion de tareas de desarrollo (categorias Coding Agent en los benchmarks).
- Retencion de contexto de razonamiento entre mensajes (`preserve_thinking`).
- Soporte de tool calling / function calling segun el enfasis en "agent execution" y "tools" de la descripcion (la model card no detalla el protocolo concreto).
- Compatibilidad con arneses y herramientas de desarrollo populares.
- Capacidad multilingue: no detallada en la informacion disponible.
- Compatibilidad con vLLM, SGLang y TokenSpeed.
- Vision, modo no-thinking y 1M de contexto por defecto NO estan incluidos en estos pesos: son funciones del servicio Qwen3.8-Max en Qwen Cloud.

## Casos de uso

- Agente de codificacion autonomo: integrar el modelo como backend en un arnés tipo terminal (Terminal Bench, SWE-bench) para resolver tareas de ingenieria end-to-end; la ventana nativa de 262K y la extension a 1M permiten cargar repositorios completos y diffs extensos sin truncar contexto.
- Automatizacion de tareas de desarrollo en CI/CD: usarlo para revisar pull requests, generar parches y ejecutar pruebas en pipelines. Su soporte de tool calling y el manejo de feedback del entorno permiten ciclos iterativos de "editar → ejecutar → verificar".
- Copiloto profesional de investigacion: analizar documentos largos (informes tecnicos, papers, contratos) con 262K de contexto nativo y razonamiento configurable; util donde se requiere sintesis con alta cobertura documental.
- Agente de larga duracion: tareas de muchas horas con multiples herramientas y estado compartido, aprovechando la planificacion autonoma y la retencion de contexto de razonamiento entre turnos (`preserve_thinking`).
- Atencion tecnica de nivel experto: consultas de soporte de producto con contexto amplio (historial de tickets, documentacion, logs) y respuestas con profundidad ajustable al nivel del usuario.
- Investigacion academica asistida: generacion de hipotesis, revision de literatura y prototipado de experimentos sobre grandes corpus de texto; la ventana de 1M de contexto es util para ingerir colecciones enteras de articulos.
- Generacion de codigo de produccion con verificacion: combinar el modelo con ejecutores de tests y linters para cerrar el ciclo; su rendimiento en Terminal Bench 2.1 (86,6) apunta a una tasa de exito alta en tareas reales de terminal.

## Benchmarks y rendimiento

Datos copiados literalmente de la tabla de la model card. Los valores corresponden a Qwen3.8-Max (version oficial en Qwen Cloud), no necesariamente a los pesos abiertos de este repositorio; la card no aclara si la diferencia de modo (thinking, tools integradas, contexto por defecto) afecta a cada fila.

| Benchmark | Opus 4.8 | Fable 5 | GPT 5.6 Sol (max) | Qwen3.7-Max | Qwen3.8-Max |
|---|---:|---:|---:|---:|---:|
| Terminal Bench 2.1 (Coding Agent) | 84,6 | 84,6 | 88,8 | 74,5 | 86,6 |
| SWE-bench Pro (Coding Agent) | 69,2 | 80,0 | 64,6 | 60,6 | no disponible (la tabla original esta truncada) |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) para Qwen3.8-2.4T-A95B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 2,4 T de parametros totales, una carga en bf16 requiere aproximadamente 4,8 TB de memoria, lo que exige sharding multi-nodo. La model card no proporciona cifras oficiales de VRAM ni configuraciones de cuantizacion.
- GPUs recomendadas: no especificadas en la informacion disponible. Dado el tamano, se requiere un cluster de inferencia de gama alta (multi-GPU H100/H200 o superior) no desglosado por el autor.
- Cabe en GPU de consumo (RTX 4090 o similar): no, con los datos disponibles el modelo no cabe en GPUs consumer.
- Opciones de despliegue: la model card indica compatibilidad con vLLM, SGLang y TokenSpeed. No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 4.892,4 GB en el Hub, coherente con pesos safetensors sin cuantizar.
- La API oficial (Qwen3.8-Max en Qwen Cloud) es la alternativa gestionada cuando no se dispone de infraestructura propia.

## Comparativa con modelos similares

La comparativa de la model card enfrenta a Qwen3.8-Max con Opus 4.8, Fable 5, GPT 5.6 Sol (max) y Qwen3.7-Max. No se dispone de parametros totales, contexto, licencia ni disponibilidad de esos modelos en la informacion proporcionada, por lo que la comparativa se limita a rendimiento en los dos benchmarks mostrados.

| Modelo | Terminal Bench 2.1 | SWE-bench Pro | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Qwen3.8-Max (servicio) | 86,6 | no disponible | no disponible | 1M por defecto | no disponible | API gestionada |
| Qwen3.8-2.4T-A95B (estos pesos) | no disponible | no disponible | 2,4 T totales / 95 B activos | 262K (hasta 1M) | `qwen3.8-max` | Pesos abiertos en HF |
| Opus 4.8 | 84,6 | 69,2 | no disponible | no disponible | no disponible | no disponible |
| Fable 5 | 84,6 | 80,0 | no disponible | no disponible | no disponible | no disponible |
| GPT 5.6 Sol (max) | 88,8 | 64,6 | no disponible | no disponible | no disponible | no disponible |
| Qwen3.7-Max | 74,5 | 60,6 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; al tratarse de un modelo de razonamiento y agentes, es recomendable validar sus salidas en pipelines de produccion.
- Idiomas soportados no declarados en la model card: no se puede garantizar el rendimiento multilingue mas alla de lo que reporte la documentacion de Qwen.
- No incluye vision, modo no-thinking ni herramientas integradas: esas funciones son exclusivas del servicio Qwen3.8-Max en Qwen Cloud.
- Restricciones de licencia: la licencia es `qwen3.8-max` bajo `license:other` con enlace a `LICENSE`; no se describe en la model card, por lo que el uso comercial debe verificarse leyendo el fichero de licencia del repositorio antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; el ID subido es `JuniHF/Qwen3.8-2.4T-A95B`, no un repositorio oficial de Qwen, por lo que se recomienda contrastar integridad de pesos y procedencia antes de utilizarlo en produccion.
- Requisitos de hardware muy elevados (varios terabytes de memoria para inferencia en precision completa); el uso practico en local queda fuera del alcance de estaciones de trabajo estandar.
- Los datos de benchmark de la model card corresponden a Qwen3.8-Max, no a los pesos abiertos de este repositorio; no debe asumirse equivalencia exacta de resultados.
- La tabla de benchmarks de la fuente original esta truncada en la seccion de SWE-bench Pro, por lo que faltan valores para varios modelos.
- La mencion a `reasoning_effort` y `preserve_thinking` no incluye documentacion tecnica sobre los rangos de valores ni el impacto en latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JuniHF/Qwen3.8-2.4T-A95B
- Qwen Studio (chat con Qwen3.8-Max): https://chat.qwen.ai/?models=qwen3.8-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Pagina oficial de Qwen3.8-Max en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-max
- Blog post de Qwen3.8-Max: https://qwen.ai/blog?id=qwen3.8
- Licencia del repositorio: https://huggingface.co/JuniHF/Qwen3.8-2.4T-A95B/blob/main/LICENSE
