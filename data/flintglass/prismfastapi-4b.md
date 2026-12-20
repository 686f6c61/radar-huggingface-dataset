# flintglass/PrismFastAPI-4B

## Resumen

PrismFastAPI-4B es un adaptador LoRA PEFT de 4B parametros densos, desarrollado por flintglass, especializado en la sintesis de APIs REST con FastAPI y Pydantic v2. Se obtiene mediante fine-tuning del modelo base Qwen/Qwen3.5-4B sobre el corpus sintetico flintglass/PrismFastAPI-Hard-Corpus, y se distribuye bajo licencia Apache 2.0 en formato safetensors (adaptador, 0.2 GB).

El modelo resuelve un problema muy concreto: la generacion de codigo backend moderno que cumpla estrictamente con el contrato HTTP de FastAPI y con la API de Pydantic v2 (sin APIs heredadas de v1). Su propuesta diferencial es la verificacion de ejecucion: los ejemplos de entrenamiento y evaluacion se validan en vivo mediante fastapi.testclient.TestClient(create_app()), lo que reduce el riesgo de codigo sintacticamente plausible pero no ejecutable.

Es relevante porque demuestra que un adaptador LoRA de bajo coste sobre un modelo de 4B puede superar a modelos frontera de decenas de veces mas parametros en una tarea vertical muy acotada: 71,00% de Pass@1 frente al 61,40% de un modelo de 27B en zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | 4B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo del adaptador; existe una variante GGUF (PrismFastAPI-4B-GGUF) para Ollama, llama.cpp y LM Studio |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen/Qwen3.5-4B, un transformer denso de 4B parametros. No se introduce ninguna modificacion arquitectonica propia: el adaptador se aplica sobre el modelo base y hereda su tokenizador, su ventana de contexto y sus capacidades generales.

El entrenamiento se realizo sobre flintglass/PrismFastAPI-Hard-Corpus, un dataset 100% Apache 2.0 de especificaciones sinteticas de APIs REST de modulo unico (create_app() -> FastAPI con estado en memoria). La innovacion tecnica destacable es la verificacion por ejecucion: las muestras se validan en vivo con fastapi.testclient.TestClient sobre 5 peticiones HTTP visibles y 5 adversarias ocultas, ademas de comprobaciones AST y de higiene de Pydantic v2 (v2_clean, cero APIs de v1). El checkpoint final se selecciono estrictamente sobre el conjunto de validacion (n=300, epoca 1). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de codigo Python para APIs REST con FastAPI: definicion de rutas, modelos de peticion y respuesta, validadores y gestion de errores.
- Cumplimiento estricto de Pydantic v2: uso de la API moderna (model_config, field_validator, etc.) sin recurrir a APIs obsoletas de v1.
- Codigo verificado por ejecucion: el modelo esta optimizado para producir modulos que pasan pruebas reales con TestClient, no solo codigo que compila.
- Generacion de aplicaciones de modulo unico con estado en memoria (create_app() -> FastAPI).
- Eficiencia de tokens: genera soluciones mas cortas que el modelo base (793,1 tokens de media frente a 1157,5).
- Capacidades heredadas del modelo base Qwen/Qwen3.5-4B: generacion de texto, razonamiento y codigo general; el detalle exacto de tool calling, agentes o modo thinking no esta documentado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card (language: en).

## Casos de uso

- Generacion de endpoints CRUD en prototipado rapido: el modelo produce modulos FastAPI completos y ejecutables con estado en memoria, adecuados para validar contratos de API antes de invertir en infraestructura real.
- Migracion de codigo Pydantic v1 a v2: su higiene v2_clean del 99,4% lo hace util para reescribir modelos y validadores heredados a la API moderna.
- Generacion de pruebas con TestClient: puede crear suites de pruebas HTTP que ejercitan las rutas visibles y casos limite, dado que fue entrenado con ese mismo mecanismo de verificacion.
- Asistente de codigo en IDE o pipeline de CI: al ser un adaptador de 4B y existir variante GGUF, puede desplegarse localmente para autocompletar o revisar codigo FastAPI en entornos con recursos limitados.
- Formacion y evaluacion de desarrolladores: sirve como referencia de estilo correcto de Pydantic v2 y FastAPI en ejercicios y revisiones de codigo.
- Generacion de esqueletos de API para microservicios: util para arrancar servicios pequenos de modulo unico antes de refactorizar a arquitecturas con base de datos y ORM.
- Benchmarking interno de calidad de codigo: su metodologia de evaluacion por ejecucion (Pass@1 sobre peticiones HTTP) puede replicarse para medir otros modelos en tareas backend.

## Benchmarks y rendimiento

Evaluacion live TestClient + Pydantic v2 sobre hard_test (n=500, 5.000 comprobaciones HTTP en vivo), 5 peticiones visibles + 5 ocultas adversarias:

| Modelo | All-10 HTTP Pass@1 | Visible-5 | Hidden-5 | Pydantic v2 Clean | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismFastAPI-4B (entrenado, Ep 1) | 71,00% | 79,4% | 79,0% | 99,4% | 793,1 |
| Qwen/Qwen3.5-4B (base zero-shot) | 20,60% | 29,2% | 28,0% | 79,4% | 1157,5 |
| Qwen3.8-27B (frontera zero-shot) | 61,40% | 69,0% | 63,6% | 96,2% | 1090,1 |
| Gemma-4-31B-IT (frontera zero-shot) | 58,20% | 67,2% | 59,4% | 78,2% | 1182,8 |
| Qwen3.6-35B-A3B (frontera zero-shot) | 58,00% | 71,0% | 63,2% | 86,8% | 1286,8 |
| GPT-OSS-120B (frontera zero-shot) | 51,00% | 60,4% | 53,2% | 73,4% | 1745,4 |
| DeepSeek-V3.2 (frontera zero-shot) | 21,20% | 25,0% | 23,2% | 53,6% | 1706,0 |

- Ganancia neta frente al modelo base identico: 20,60% -> 71,00% (+50,40 puntos).
- Eficiencia de tokens frente al base: 1157,5 -> 793,1 (-31,5%).
- Dataset de entrenamiento y evaluacion: flintglass/PrismFastAPI-Hard-Corpus (100% Apache 2.0).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo denso de 4B, la inferencia en FP16 requiere aproximadamente 8-10 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4070 Ti en cuantizacion; en datacenter, A100, H100 o L40S.
- Compatibilidad con GPU de consumo: previsiblemente si en cuantizacion GGUF, dado que existe la variante PrismFastAPI-4B-GGUF, aunque no se publican requisitos oficiales.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante la variante GGUF; vLLM y TGI no estan confirmados en la informacion disponible. Al ser un adaptador LoRA, tambien puede cargarse con la libreria PEFT sobre el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados de la misma categoria (adaptadores LoRA especializados en FastAPI + Pydantic v2). Como referencia, se compara con el modelo base y con modelos frontera evaluados en la misma tarea:

| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismFastAPI-4B | 4B (base) + LoRA | no disponible | 71,00% | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-4B | 4B | no disponible | 20,60% | no disponible | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 61,40% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 58,20% | no disponible | no disponible |

## Limitaciones y advertencias

- Distribucion sintetica: entrenado y evaluado sobre especificaciones sinteticas de modulo unico (create_app() -> FastAPI con estado en memoria). Las ganancias no estan garantizadas en aplicaciones de produccion con multiples servicios, SQL asincrono u ORM.
- Sesgo de dominio: fuera de FastAPI y Pydantic v2 su comportamiento es el del modelo base, sin mejora demostrada.
- Idioma: solo ingles; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion: como cualquier modelo generativo de codigo, puede producir APIs inexistentes o comportamientos incorrectos en casos fuera de la distribucion de entrenamiento.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar tareas sobre ficheros grandes.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B, cuya licencia no aparece en la informacion disponible.
- Metadatos incompletos: el repositorio registra 0 descargas y 0 likes, sin pipeline declarado, por lo que la madurez y el soporte comunitario son limitados.
- Formato adaptador: el repositorio principal contiene un adaptador LoRA PEFT, no pesos completos; para despliegue directo hay que usar la variante GGUF o cargar el adaptador sobre el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismFastAPI-4B
- Variante GGUF: https://huggingface.co/flintglass/PrismFastAPI-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
