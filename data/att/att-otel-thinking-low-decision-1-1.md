# att/att-otel-thinking-low-decision-1.1

## Resumen

AT&T OTel `thinking-low` Decision 1.1 es un paquete de adaptadores LoRA (PEFT) publicado por AT&T sobre el modelo base `google/gemma-4-26B-A4B-it`. No es un modelo entrenado desde cero, sino un conjunto de pesos de adaptacion de bajo rango (r=8, lora_alpha=16, aproximadamente 23 MB cada uno) que especializan al modelo base en una tarea de decision concreta: la seleccion de opciones legales de nivel L0 dentro de un flujo de observabilidad (OTel) con un esquema de razonamiento en dos sistemas.

El paquete implementa lo que el autor denomina "System 1" y "System 2": un adaptador de lectura rapida (`otel-v06`) para decisiones restringidas y un adaptador de deliberacion telegrafica (`otel-think-v2`) con salida temprana DEER, acompanado de una puerta logistica de deteccion de error con 10 caracteristicas estandarizadas (`frozen_sprint4c_v2_acc.json`). El objetivo es reducir latencia y coste en decisiones rutinarias, reservando el razonamiento extendido solo para los casos que lo requieren.

Su relevancia actual es metodologica: muestra un patron de despliegue real de LoRA multiples servidos con vLLM sobre un modelo MoE grande, con evaluacion publica en JevBench (n=231) y metricas de calibracion (Brier, ECE) y latencia por percentiles. La licencia es Apache 2.0, lo que facilita su reutilizacion comercial, aunque el modelo base impone sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | No disponible para el adaptador; el modelo base es de 26B (segun su denominacion) |
| Parametros activos | No disponible para el adaptador; el modelo base declara A4B (aproximadamente 4B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se sirve con el modelo base; en la evaluacion publicada se uso vLLM smart 4bit W4A16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (adaptador); el modelo base tiene su propia licencia |
| Formato de pesos | Safetensors (PEFT LoRA), con configuracion JSON adicional |

## Arquitectura y entrenamiento

El artefacto es un bundle PEFT compuesto por dos adaptadores LoRA de rango 8 y alpha 16 (aproximadamente 23 MB cada uno) mas un fichero de configuracion en tiempo de ejecucion. El adaptador `otel-v06` implementa una "lectura rapida" (System 1) restringida a opciones legales de nivel L0; el adaptador `otel-think-v2` implementa un modo de deliberacion telegrafica (System 2) con salida temprana DEER, pensado para activarse de forma selectiva. La puerta `frozen_sprint4c_v2_acc.json` contiene un detector logistico de error con 10 caracteristicas estandarizadas que decide cuando se requiere la deliberacion extendida.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta la arquitectura interna del modelo base mas alla de su denominacion (gemma-4-26B-A4B-it, que sugiere un transformer MoE con aproximadamente 26B de parametros totales y 4B activos). La innovacion destacable del bundle es el patron de enrutamiento en dos niveles (System 1 / System 2) con deteccion de error basada en logistica, orientado a minimizar latencia media manteniendo precision en casos dificiles.

## Capacidades

- Generacion de texto y toma de decisiones restringidas sobre un conjunto cerrado de opciones legales de nivel L0.
- Razonamiento selectivo en dos modos: lectura rapida (System 1) y deliberacion telegrafica (System 2) con salida temprana DEER.
- Deteccion de error mediante una puerta logistica de 10 caracteristicas estandarizadas que decide si activar el modo de deliberacion.
- Servido multi-LoRA con vLLM, con soporte de `--enable-lora`, `--max-lora-rank 8` y `--max-loras 2`.
- Soporte de logprobs procesados (`--logprobs-mode processed_logprobs`) para alimentar la puerta de decision.
- Capacidades multilingues: no disponibles (no se documentan).
- Tool calling, function calling, agentes y capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutamiento de decisiones de observabilidad (OTel): el adaptador `otel-v06` selecciona la opcion legal L0 correcta para eventos rutinarios, reduciendo la latencia a decenas de milisegundos en el percentil 50.
- Triaje con escalado selectivo: la puerta logistica decide cuando una consulta requiere deliberacion; solo entonces se invoca `otel-think-v2`, lo que permite mantener un coste medio bajo en produccion.
- Servicio multi-LoRA en un unico servidor vLLM: ambos adaptadores se cargan sobre el mismo modelo base con `--max-loras 2`, evitando duplicar el despliegue del modelo de 26B y optimizando el uso de GPU.
- Evaluacion de calibracion en produccion: las metricas Brier (0,1665) y ECE (0,0804) permiten monitorizar la fiabilidad de las probabilidades emitidas y ajustar umbrales de la puerta de error.
- Integracion en pipelines de observabilidad con requisitos de latencia estricta: el percentil 50 de 45 ms y el percentil 80 de 1.339 ms permiten disenar acuerdos de nivel de servicio diferenciados por modo.
- Investigacion sobre razonamiento en dos sistemas: el bundle sirve como referencia reproducible para estudiar el compromiso entre latencia y precision en tareas de decision con opciones cerradas.

## Benchmarks y rendimiento

Evaluacion publicada en JevBench (n = 231) con 4x A100 80GB, vLLM smart 4bit W4A16:

| Metrica | Valor |
|---|---|
| Overall | 91,34% (211/231) |
| Easy (48) | 48/48 |
| Original (72) | 71/72 |
| Hard (111) | 82,88% (92/111) |
| Brier | 0,1665 |
| ECE | 0,0804 |
| Latencia p50 | 45 ms |
| Latencia media | 755 ms |
| Latencia p80 | 1.339 ms |
| Latencia p95 | 3.045 ms |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base de 26B en bfloat16 requiere aproximadamente 52 GB de pesos, y la evaluacion publicada se realizo con 4x A100 80GB en configuracion tensor-parallel-size 4 con cuantizacion smart 4bit W4A16.
- GPU recomendadas: 4x A100 80GB (configuracion documentada); no se documentan alternativas como H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible; el modelo base de 26B en bfloat16 no cabe en una GPU de consumo sin cuantizacion agresiva, y no se documenta ese escenario.
- Opciones de despliegue: vLLM con soporte multi-LoRA (`--enable-lora`, `--max-lora-rank 8`, `--max-loras 2`), mas un servidor loopback `/v1/systemone` del repositorio de serving companion. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia p50 de 45 ms, media de 755 ms, p80 de 1.339 ms y p95 de 3.045 ms en la configuracion de 4x A100 80GB con vLLM smart 4bit W4A16. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. El bundle es un adaptador LoRA especifico de una tarea (decision OTel con System 1 / System 2), por lo que las alternativas naturales serian otros adaptadores sobre el mismo modelo base o modelos de decision especializados, ninguno de los cuales aparece en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AT&T OTel thinking-low Decision 1.1 | LoRA r=8 sobre base 26B-A4B | No disponible | JevBench 91,34% (n=231) | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo autonomo: requiere descargar y servir `google/gemma-4-26B-A4B-it` como base, con el coste de hardware asociado (aproximadamente 52 GB en bfloat16).
- La evaluacion publicada se limita a un unico benchmark (JevBench, n=231) y a una unica configuracion de hardware; no hay datos de generalizacion fuera de ese dominio.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0.0 GB, lo que sugiere un artefacto muy reciente o poco validado por la comunidad.
- No se documentan sesgos conocidos, comportamiento multilingue ni riesgos de alucinacion especificos.
- La licencia Apache 2.0 cubre el adaptador, pero el uso del modelo base `google/gemma-4-26B-A4B-it` esta sujeto a la licencia y condiciones de Google, que deben revisarse antes de un despliegue comercial.
- La dependencia de un servidor loopback companion (`serve.py`) y de un fichero de configuracion congelado (`frozen_sprint4c_v2_acc.json`) anade complejidad operativa y acopla el despliegue a esa implementacion concreta.
- El modo de deliberacion telegrafica y la salida temprana DEER no estan documentados en detalle, lo que dificulta auditar su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/att/att-otel-thinking-low-decision-1.1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
