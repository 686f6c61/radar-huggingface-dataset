# detectivevoke/Mistral-5-Nano-Concise

## Resumen

Mistral-5-Nano-Concise es un ajuste fino (finetune) del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral, publicado por el usuario detectivevoke bajo el identificador `detectivevoke/Mistral-5-Nano-Concise`. El objetivo del ajuste es reducir la verbosidad del razonamiento interno del modelo base (su cadena de pensamiento) sin degradar de forma apreciable la precision en tareas de codigo, matematicas y uso de herramientas.

La version v2 documentada en la model card reporta una reduccion del 69% en tokens consumidos en HumanEval, del 44% en GSM8K y del 58% en llamadas a herramientas (tool calls), manteniendose a pocos puntos del modelo original en aciertos y empatando practicamente en tool calling. El ajuste se realizo mediante DPO y LoRA sobre el modelo base, y se distribuye en el formato nativo de Mistral (`consolidated-*.safetensors`, `params.json`, `tekken.json`), con cuantizaciones GGUF adicionales en un repositorio separado.

Es relevante para desarrolladores que despliegan modelos de razonamiento en produccion y necesitan reducir coste de inferencia (tokens de salida) y latencia sin cambiar de arquitectura ni de modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Mistral NemoChonk-Nano; detalles internos no disponibles |
| Parametros totales | 95B (segun el nombre del modelo base: 95B-A7B) |
| Parametros activos | 7B (segun el nombre del modelo base: A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de Q1 a BF16 (repositorio separado `Mistral-5-Nano-Concise-GGUF`); pesos completos en safetensors BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | safetensors (`consolidated-*.safetensors`), `params.json`, `tekken.json`; GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer con mezcla de expertos (MoE) de 95B parametros totales y 7B activos por token. El ajuste se aplico como LoRA con optimizacion DPO (Direct Preference Optimization) para penalizar cadenas de razonamiento excesivamente largas y recompensar respuestas correctas con menos tokens de pensamiento. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF.

La innovacion tecnica principal es que el ajuste reduce unicamente la longitud del razonamiento interno (thinking), manteniendo la longitud de la respuesta final. En HumanEval, por ejemplo, el ahorro de tokens proviene integramente de la cadena de pensamiento, mientras que las respuestas finales conservan su extension. El modelo conserva el estilo de razonamiento en notas cortas que ya tenia el base, eliminando desvios y re-verificaciones redundantes. Se mencionan etiquetas think en la model card como parte del mecanismo de razonamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento (thinking) mas concisa que el modelo base.
- Generacion de codigo: evaluado en HumanEval con 156 aciertos de 164 en v2.
- Matematicas: evaluado en GSM8K con 242 aciertos de 250 en v2.
- Tool calling / function calling: evaluado en 250 preguntas de ToolACE, con 166.5 coincidencias exactas y 187.5 elecciones correctas de herramienta de 200.
- Capacidad de decidir no invocar herramienta cuando no es necesaria (37 aciertos de 50 en preguntas sin llamada).
- Salida JSON valida en llamadas a herramientas (0 llamadas JSON invalidas reportadas).
- Razonamiento multi-paso con esfuerzo de razonamiento configurable (`reasoning_effort: high` en los benchmarks).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o asistentes de codigo donde el coste por token de salida es critico; la reduccion del 69% en tokens de razonamiento en HumanEval se traduce directamente en menor latencia y coste por peticion.
- Agentes con tool calling: en flujos agenticos que encadenan llamadas a herramientas, la reduccion del 58% en tokens de tool calls y la ausencia de JSON invalido lo hacen adecuado para orquestacion multi-paso con presupuesto de tokens ajustado.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y decidir cuando escalar o invocar herramientas (37 de 50 aciertos en no-llamada), aunque la longitud de contexto no esta documentada y debe verificarse antes de desplegar.
- Razonamiento matematico en entornos educativos o de analisis financiero: con 242 de 250 en GSM8K y un 44% menos de tokens, es viable para calculos paso a paso en aplicaciones interactivas donde la latencia importa.
- Evaluacion comparativa de tecnicas de ajuste: util como referencia para investigadores que estudian DPO y LoRA aplicados a la reduccion de cadenas de pensamiento en modelos MoE.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF de Q1 a BF16 en el repositorio separado, puede ejecutarse con llama.cpp en hardware consumer, aunque el tamano de 95B totales limita las opciones.
- Pipelines de generacion de codigo con verificacion: la combinacion de respuestas finales de longitud estable y razonamiento corto facilita la integracion en sistemas que validan la salida con tests unitarios.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de 2 semillas, temperatura 1.0, top_p 1.0, min_p 0.005, `reasoning_effort: high`):

| Benchmark | Original | v1 | v2 |
|---|---|---|---|
| HumanEval (164) | 159.5 | 158.0 | 156.0 |
| GSM8K (250) | 244.5 | 243.0 | 242.0 |
| Tool calls, coincidencia exacta (200) | 165.0 | 166.0 | 166.5 |
| Tool calls, herramienta correcta (200) | 186.0 | 189.0 | 187.5 |
| Preguntas sin llamada resueltas sin herramienta (50) | 37.5 | 39.0 | 37.0 |
| Llamadas JSON invalidas | 0 | 0 | 0 |

Tokens consumidos (media de 2 semillas):

| Benchmark | Original | v1 | v2 | v2 vs original |
|---|---|---|---|---|
| HumanEval | 182,944 | 68,641 | 56,667 | -69% |
| GSM8K | 92,459 | 56,190 | 51,421 | -44% |
| Tool calls (250) | 84,406 | 40,579 | 35,472 | -58% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 95B parametros totales y 7B activos, la huella depende de la cuantizacion. En BF16 el repo ocupa 123 GB, por lo que la inferencia completa en BF16 requiere multiples GPU de alta memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo, el despliegue en BF16 exige GPUs de datacenter (A100 80GB, H100) en configuracion multi-GPU.
- Cabe en GPU consumer: solo mediante cuantizaciones GGUF de baja precision (Q1 a Q4) del repositorio `Mistral-5-Nano-Concise-GGUF`; no se especifica que GPU consumer concreta lo soporta.
- Opciones de despliegue: llama.cpp mediante los GGUF; el formato nativo de Mistral (`consolidated-*.safetensors`, `params.json`, `tekken.json`) es compatible con las herramientas del modelo base. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles. La reduccion de tokens de salida (69% en HumanEval, 58% en tool calls) implica una mejora proporcional en latencia de generacion, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mistral-5-Nano-Concise v2 | 95B totales / 7B activos | no disponible | 156.0/164 | 242.0/250 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Mistral-5-Nano-Concise v1 | 95B totales / 7B activos | no disponible | 158.0/164 | 243.0/250 | mistral-5-ecosystem-open-weight-license | Rama `v1` en Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales / 7B activos | no disponible | 159.5/164 | 244.5/250 | no disponible | Hugging Face (`mistralai`) |

La comparativa se limita a las tres variantes del mismo modelo base, ya que no se proporcionan datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; el modelo base es un modelo de razonamiento y el ajuste no aborda explicitamente la factualidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; deben verificarse en la model card del modelo base antes de usarlo en produccion.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no se detallan sus terminos en la informacion disponible; es necesario revisar `LICENSE.md` antes de uso comercial.
- Caveat de precision: la model card advierte que v2 pierde 1-2 puntos en HumanEval frente a v1 (156 frente a 157-159), posiblemente por perdida real de precision en codigo dificil; si se prioriza precision maxima, se recomienda v1.
- El modelo depende del base `NemoChonk-Nano-95B-A7B-Preview`, por lo que hereda sus limitaciones y requisitos de hardware.
- El tamano del repositorio (123 GB) y los 95B parametros totales hacen inviable el despliegue en una sola GPU consumer en BF16.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Hugging Face (GGUF): https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
