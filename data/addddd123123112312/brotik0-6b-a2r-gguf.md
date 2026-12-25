# addddd123123112312/Brotik0.6B-A2R-GGUF

## Resumen

Brotik0.6B-A2R-GGUF es un ajuste fino en ruso del modelo Qwen/Qwen3-0.6B (596 millones de parametros), publicado por el usuario addddd123123112312 y distribuido en formato GGUF cuantizado en Q8_0 para su uso con llama.cpp. El modelo ha sido adaptado mediante LoRA (r=64, alpha=128) fusionado sobre la base y cuantizado a Q8_0 (609,8 MB), con el objetivo de actuar como asistente compacto en ruso con soporte de herramientas y razonamiento.

Su relevancia radica en que demuestra que un modelo de menos de 600 millones de parametros puede ofrecer tool calling estructurado (web_search, fetch_url, calc, get_time) y modo de razonamiento con etiquetas think, ejecutandose en GPU de gama baja como una GTX 1050 Ti a unos 75,6 tokens por segundo. La revision publicada es la v4 (denominada v2_mat_anchored) e incluye un regimen de estilo diferenciado entre modos de sistema.

El modelo esta pensado para despliegues ligeros en entornos con recursos limitados, con foco en ruso e ingles como idiomas declarados, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en servidores compatibles con la API de llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM) con RoPE (rope_theta=1000000, max_position_embeddings=40960) |
| Parametros totales | 596.049.920 (596,1 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 40.960 posiciones segun configuracion del base; el ejemplo de ejecucion usa -c 4096 |
| Tipos de cuantizacion | GGUF Q8_0 (unica publicada en este repo) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer causal con atencion rotatoria (RoPE) y una ventana maxima declarada de 40.960 posiciones. Sobre esa base se aplico un ajuste fino mediante LoRA con rango 64 y alpha 128, posteriormente fusionado en los pesos del modelo y cuantizado a Q8_0 para su distribucion en GGUF. La revision publicada es la v4, denominada internamente v2_mat_anchored.

El entrenamiento se ha orientado a tres capacidades concretas: razonamiento con etiquetas think, invocacion de herramientas (web_search, fetch_url, calc, get_time) y separacion de registros de estilo mediante prompts de sistema distintos (STYLE_SYS, SYS_SMART, SYS_TOOLS). Segun la model card, el estilo coloquial se restringe estrictamente al prompt STYLE_SYS con un 0% de fuga hacia los modos inteligente y de herramientas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor enlaza un repositorio separado (brotik-open-code) con codigo y un archivo BENCHMARKS.md con mediciones adicionales.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Razonamiento explicito mediante etiquetas think con modo de razonamiento controlado.
- Invocacion de herramientas: web_search, fetch_url, calc y get_time, compatible con llama-server --jinja.
- Separacion de estilos de respuesta segun system prompt (modo coloquial frente a modos tecnico y de herramientas).
- Codigo y reportes tecnicos: el autor mantiene un repositorio complementario (brotik-open-code).
- Evaluaciones de conocimiento en ruso: ruOpenBookQA, ruWorldTree, PARus y Belebele.
- Capacidad multilingue limitada a ruso e ingles segun los metadatos.

## Casos de uso

- Asistente conversacional en ruso para entornos con recursos limitados: el modelo ocupa 609,8 MB en Q8_0 y puede ejecutarse en una GPU de gama baja como la GTX 1050 Ti a unos 75,6 tok/s, permitiendo atender conversaciones en tiempo real sin infraestructura cloud.
- Agente con acceso a herramientas web: integrado en llama-server con --jinja, el modelo puede invocar web_search y fetch_url para consultas que requieran informacion externa y devolver respuestas sintetizadas en ruso.
- Calculo y consultas temporales en pipelines de automatizacion: el tool calling a calc y get_time permite construir flujos sencillos de automatizacion sin modelos mayores.
- Procesamiento de documentos largos en ruso: con una ventana configurable hasta 4.096 tokens por defecto y soporte de hasta 40.960 posiciones en la arquitectura base, el modelo puede procesar informes extensos en un solo paso (el autor reporta una prueba de 3.144 tokens en 5,18 s).
- Entornos de desarrollo con restricciones de memoria: su tamano reducido permite prototipar chatbots y asistentes en portatiles o Raspberry Pi sin GPU dedicada, usando llama.cpp como backend.
- Investigacion en ajustes finos de modelos pequenos: el modelo sirve como referencia reproducible de LoRA fusionado y cuantizado, con tabla de evaluacion rusa publicada que permite comparar frente a ruGPT3-small y otros modelos de la misma categoria.

## Benchmarks y rendimiento

### Evaluacion interna final (v4, T=0, GGUF Q8_0)

| Metrica | Antes del pulido | Release (Q8_0) |
|---|---:|---:|
| STYLE | 17/18 | 18/18 |
| ANTI-REF | 8/8 | 8/8 |
| TOOLS | 12/12 | 12/12 |
| COG (strict) | 16/18 | 15/18 |
| КЯМ | 18/18 | 18/18 |
| UNSEEN | 11/14 | 12/14 |

### Benchmark en ruso (checkpoint base v4 Brotik0.6B-A2R)

| Modelo | Params | ruWiki byte PPL ↓ | ruWiki tok PPL ↓ | ruOpenBookQA (norm) | ruWorldTree (norm) | PARus (norm) | Belebele (norm) | Avg 4-MC | Avg 5-task |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Brotik0.6B-A2R | 596.1M | 1.5678 | 9.50 | 31.95 | 38.26 | 60.00 | 39.89 | 42.53 | 42.92 |
| ruGPT3-small (ref) | 125.2M | 1.4155 | 15.65 | 32.12 | 27.83 | 53.00 | 30.56 | 35.88 | 39.36 |
| Brotik132M-C2R-LITE-S2 | 132.1M | 1.5949 | 20.14 | 28.96 | 31.30 | 59.00 | 29.78 | 37.26 | 39.29 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros estandares internacionales.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 610 MB en Q8_0 (tamano del archivo publicado), con margen adicional para el contexto (unos cientos de MB a 4.096 tokens).
- GPU recomendadas: para despliegue en produccion se recomienda cualquier GPU con 2 GB o mas de VRAM; la prueba publicada se ha realizado en una NVIDIA GTX 1050 Ti.
- Cabe en GPU de consumo: si, en tarjetas desde 2 GB de VRAM, incluidas GTX 1050 Ti, GTX 1650, RTX 3050 o superiores.
- Opciones de despliegue: llama.cpp (llama-server con --jinja), Ollama (a traves de importacion del GGUF) y compatible con endpoints por los tags del Hub.
- Rendimiento conocido: ~75,6 tok/s en GTX 1050 Ti; una prueba de contexto largo de 3.144 tokens se completo en 5,18 s (identificador 73915).

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | Rendimiento ruso (Avg 5-task) | Disponibilidad |
|---|---:|---:|---|---:|---|
| Brotik0.6B-A2R (este) | 596,1 M | Hasta 40.960 (base Qwen3) | Apache 2.0 | 42,92 | GGUF en HF |
| ruGPT3-small (ref) | 125,2 M | No disponible | No disponible | 39,36 | Referencia en tabla del autor |
| Brotik132M-C2R-LITE-S2 | 132,1 M | No disponible | No disponible | 39,29 | Familia del mismo autor |

No se dispone de comparaciones publicadas frente a Qwen3-0.6B original ni frente a otros modelos de tool calling en ruso en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de ~600 M de parametros: la fiabilidad en tareas de conocimiento abierto es limitada (ruOpenBookQA normalizado 31,95).
- Idiomas: solo ruso e ingles declarados; otros idiomas pueden degradarse sin aviso.
- Contexto: aunque la arquitectura soporta hasta 40.960 posiciones, el ejemplo de ejecucion usa 4.096 tokens y no hay datos publicados de calidad en contextos largos superiores.
- Estilo coloquial: el modelo incluye un registro con lenguaje coloquial y jerga soez en el prompt STYLE_SYS; debe revisarse el prompt de sistema antes de exponerlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-0.6B conviene revisar las condiciones del modelo base.
- Reproducibilidad: las metricas internas (STYLE, ANTI-REF, TOOLS, COG, КЯМ, UNSEEN) son propias del autor y no corresponden a benchmarks estandarizados.
- Fecha y autor: el repositorio tiene 0 likes y 258 descargas, por lo que conviene validar el comportamiento en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/addddd123123112312/Brotik0.6B-A2R-GGUF
- Repositorio complementario de codigo y reportes: https://huggingface.co/addddd123123112312/brotik-open-code
- Tabla detallada de benchmarks: ./BENCHMARKS.md (enlazada desde la model card del repo)
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
