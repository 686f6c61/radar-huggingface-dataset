# igenexxx/network-chrome-models

## Resumen

`igenexxx/network-chrome-models` es un repositorio de pesos publicado en Hugging Face que no contiene un unico modelo, sino un registro de seis artefactos de inferencia bajo la marca "Network Chrome", organizados en dos niveles: "system1" (modelos ligeros para tareas de red de baja latencia) y "system2" (LLM afinados). El autor es el usuario `igenexxx` y la version declarada es `v1.0.0`, con fecha de creacion en el repositorio de 2026-12-09.

El contenido combina clasificadores tabulares y ONNX de muy poco tamano (0,00 a 30,36 MB) con dos modelos de lenguaje: un modelo de 1.5B parametros cuantizado a q4f16 para ejecucion en navegador mediante WebGPU (1289,54 MB) y un modelo "nano" de 3B parametros en formato GGUF q4_k_m para Ollama (1840,50 MB). El repositorio total ocupa 1,4 GB.

La relevancia de esta publicacion es limitada y debe evaluarse con cautela: no hay model card detallada de arquitectura, no se declara licencia, no se especifican idiomas ni pipeline, el repositorio no tiene descargas ni likes, y las cifras de rendimiento que aparecen en la model card (100% de F1, 100% de precision en deteccion de ataques, 137 tok/s) no vienen acompanadas de metodologia, conjuntos de evaluacion ni comparaciones reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe arquitectura; se infiere transformer para los artefactos system2 por su formato ONNX/GGUF, pero no se confirma) |
| Parametros totales | 1.5B (`netchrome-webgpu-1.5b-q4f16`) y 3B (`netchrome-nano-3b-gguf`); el resto de artefactos son clasificadores/embeddings sin parametros declarados |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (WebGPU ONNX), q4_k_m (GGUF), q8 (embedder) |
| Idiomas soportados | no disponible (la model card menciona alineacion coseno "EN+RU" para el embedder, sin detallar cobertura del LLM) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`.onnx`), JSON (GBDT y priors), GGUF (`.gguf`), Modelfile de Ollama, tokenizers JSON |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura de los modelos de lenguaje. Lo unico deducible del catalogo es el formato de despliegue: `netchrome-webgpu-1.5b-q4f16` se distribuye como ONNX cuantizado a q4f16 con tokenizer y config JSON, pensado para ejecucion en navegador via WebGPU; `netchrome-nano-3b-gguf` se distribuye como GGUF q4_k_m con un Modelfile para Ollama. No se indica si son transformers densos, MoE, hibridos ni si incorporan atencion lineal u otras innovaciones.

Tampoco hay informacion sobre datos de entrenamiento: no se declara numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o SFT. Los artefactos system1 son de naturaleza distinta: `netchrome-jev-gbdt-v1` y `netchrome-session-priors-v1` son ficheros JSON (0,24 MB y 0,00 MB) que parecen contener un GBDT serializado y priors de sesion; `netchrome-payload-secret-v1` es un ONNX de 0,11 MB para clasificacion de payloads; `netchrome-embed-xs-q8` es un embedder ONNX de 30,36 MB cuantizado a q8. No se aportan detalles de entrenamiento de ninguno de ellos.

## Capacidades

- Generacion de texto y razonamiento: presumiblemente en los modelos system2 (1.5B y 3B), aunque la model card no detalla capacidades concretas.
- Clasificacion de riesgo, intencion y accion en trafico de red (`netchrome-jev-gbdt-v1`), segun la metrica "Risk/Intent/Action" declarada.
- Deteccion de IDOR, auth burst y beaconing, mas agregacion tipo Welford (`netchrome-session-priors-v1`).
- Clasificacion de payloads maliciosos y deteccion de secretos (`netchrome-payload-secret-v1`).
- Embeddings de texto multilingues EN+RU (`netchrome-embed-xs-q8`), con alineacion coseno declarada de 0,87.
- Generacion conforme a esquema (schema) y generacion de DSL, segun las metricas "schema" y "DSL" de la model card.
- Soporte de "Copilot": la model card reporta 100% en esta metrica sin definir que mide.
- Tool calling, function calling, agentes y modo thinking: no disponible (no se mencionan).

## Casos de uso

- Deteccion de trafico anomalo en linea: usar `netchrome-jev-gbdt-v1` como clasificador de baja latencia (0,02 ms/tx declarados) en un proxy o gateway para etiquetar riesgo, intencion y accion por transaccion.
- Correlacion de sesiones sospechosas: emplear `netchrome-session-priors-v1` para agregar senales de IDOR, auth burst y beaconing sobre ventanas de sesion, con estadisticos incrementales tipo Welford.
- Escaneo de payloads en pipelines de seguridad: integrar `netchrome-payload-secret-v1` como paso ONNX en un worker para clasificar payloads maliciosos y detectar secretos antes de reenviar peticiones.
- Busqueda semantica bilingue EN+RU: indexar documentos con `netchrome-embed-xs-q8` y construir un recuperador vectorial ligero (30 MB) apto para entornos con recursos limitados.
- Asistente en navegador sin backend: desplegar `netchrome-webgpu-1.5b-q4f16` con WebGPU para generacion de texto o DSL en el cliente, evitando enviar datos a un servidor.
- Asistente local en estacion de trabajo: cargar `netchrome-nano-3b-gguf` en Ollama (unos 2,2 GB de VRAM declarados) para tareas de generacion de DSL o schema sobre trazas de red.
- Prototipado de un "copilot" de red: combinar el clasificador GBDT con el LLM nano para explicar en lenguaje natural las alertas generadas por el clasificador.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card, sin metodologia ni conjuntos de evaluacion publicos:

| Artefacto | Metrica declarada | Valor declarado |
|---|---|---|
| `netchrome-jev-gbdt-v1` | F1 de validacion (Risk/Intent/Action) | 100,0% |
| `netchrome-jev-gbdt-v1` | Latencia | 0,02 ms/tx |
| `netchrome-session-priors-v1` | Latencia | 0,03 ms/tx |
| `netchrome-payload-secret-v1` | Precision ataque / secreto | 100,0% / 100,0% |
| `netchrome-payload-secret-v1` | Latencia | 1,2 ms/batch |
| `netchrome-embed-xs-q8` | Alineacion coseno (EN+RU) | 0,87 |
| `netchrome-embed-xs-q8` | Latencia | 3 ms/query |
| `netchrome-webgpu-1.5b-q4f16` | Schema / Copilot | 98,75% / 100% |
| `netchrome-nano-3b-gguf` | Schema / DSL y Copilot | 97,5% / 100% |
| `netchrome-nano-3b-gguf` | Throughput | 137 tok/s (~2,2 GB VRAM) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para `netchrome-nano-3b-gguf`: aproximadamente 2,2 GB segun la model card (q4_k_m), apto para GPU de consumo.
- VRAM para `netchrome-webgpu-1.5b-q4f16`: no declarada; el peso del fichero es de 1289,54 MB, por lo que se ejecutaria en GPU integrada o dedicada con soporte WebGPU desde el navegador.
- GPU recomendadas: no disponibles. Por tamano, el modelo de 3B cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y cualquier A100/H100; el de 1.5B cabe en practicamente cualquier GPU de consumo reciente con WebGPU.
- Despliegue: Ollama (via Modelfile incluido) para el GGUF; ONNX Runtime con WebGPU para el modelo de 1.5B; ONNX Runtime para el embedder y el clasificador de payloads; los ficheros JSON de GBDT/priors requieren un runtime propio no documentado.
- Latencia y throughput: 137 tok/s para el modelo de 3B en Ollama (hardware no especificado); latencias de milisegundos para los clasificadores segun la model card, sin hardware de referencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos, y los artefactos de este repositorio no son directamente comparables con LLM genericos publicos por falta de datos de arquitectura, contexto y evaluacion. Como referencia de categoria, el modelo de 3B en GGUF q4_k_m se situaria en el segmento de modelos pequenos desplegables en Ollama junto a alternativas de 3B-4B de otros autores, pero sin datos de benchmark no es posible establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue en produccion.
- No hay model card tecnica: se desconoce arquitectura, contexto, datos de entrenamiento y proceso de alineacion de los modelos system2.
- Las metricas declaradas (100% F1, 100% de precision, 100% en "Copilot") no son verificables y son sospechosamente altas; no deben tomarse como evidencia de calidad.
- No se especifican idiomas del LLM; solo el embedder declara EN+RU. El rendimiento en castellano es desconocimiento.
- Riesgo de alucinacion no evaluado: no hay datos de evaluacion de fidelidad ni de tasas de error en generacion.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se puede evaluar sesgo demografico, linguistico o de dominio.
- El repositorio tiene 0 descargas y 0 likes, lo que impide cualquier validacion por parte de la comunidad.
- Los artefactos JSON (`jev_gbdt_v1.json`, `session_priors_v1.json`) no tienen formato ni esquema documentados; su uso requiere ingenieria inversa.
- El nombre "network-chrome-models" y la marca "Network Chrome" no estan asociados a ningun proyecto conocido; conviene verificar la procedencia antes de ejecutar los pesos.
- Las fechas del repositorio (creado 2026-12-09) son posteriores a la fecha actual de consulta habitual, lo que sugiere posibles inconsistencias en los metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/igenexxx/network-chrome-models
- Repositorio GitHub referenciado en la model card (releases v1.0.0): https://github.com/igenexxx/network-chrome-models/releases/download/v1.0.0/
- No se han encontrado en la busqueda web papers, blogs, demos ni repositorios adicionales asociados al modelo.
