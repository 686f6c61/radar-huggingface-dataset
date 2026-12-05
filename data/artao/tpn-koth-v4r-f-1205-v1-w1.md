# artao/tpn-koth-v4r-f-1205-v1-w1

## Resumen

tpn-koth-v4r-f-1205-v1-w1 es una cuantizacion GGUF en formato Q8_0 del modelo SmolLM2-135M-Instruct de HuggingFaceTB, publicada por el usuario artao dentro del ecosistema True Performance Network (TPN). No se trata de un modelo entrenado desde cero, sino de una version cuantizada a 8 bits del modelo base de 134,5 millones de parametros, generada como participante ganadora de la competicion interna "koth-v4r-f-1205" (version 1) de dicha red.

El modelo resuelve un problema muy concreto: ofrecer una version de SmolLM2-135M-Instruct con pesos GGUF Q8_0 que mantiene una fidelidad muy alta respecto al original (KL media de 0,00514 nats, reteniendo el 99,5 % de las predicciones del modelo base) y con un consumo de memoria GPU medido de aproximadamente 576 MB. Es relevante para quienes necesitan desplegar un modelo conversacional minimo en entornos con recursos muy limitados, aunque su utilidad practica queda acotada por el tamano del modelo base.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; no hay datos adicionales sobre el proceso de cuantizacion mas alla de lo declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la model card; el modelo base SmolLM2-135M-Instruct soporta 8.192 tokens, pero este dato no se confirma aqui) |
| Tipos de cuantizacion | Q8_0 (GGUF, 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `SmolLM2-135M-Instruct-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct: un transformer decoder-only de 135 millones de parametros desarrollado por HuggingFaceTB. Esta publicacion concreta no incluye entrenamiento adicional, fine-tuning ni RLHF: es una cuantizacion del modelo base a Q8_0 en formato GGUF, con un fichero de pesos de aproximadamente 0,1 GB en el repositorio.

La innovacion tecnica declarada es el uso de una matriz de importancia (imatrix) durante la cuantizacion, segun la etiqueta `imatrix` del repositorio, y la validacion mediante el banco de pruebas TPN Workbench. La model card reporta una comparacion de fidelidad frente al modelo base en `12fd25f` con cuantizacion Q8_0: KL media de 0,00514 nats, retencion del 99,5 % de las predicciones y un incremento de perplejidad del 0,4 %. Tambien se reporta un KL de 0,02003 nats en P99 sobre el corpus privado de la competicion. No se detallan la composicion del dataset de entrenamiento del modelo base ni procesos de alineacion, ya que no forman parte de esta publicacion.

## Capacidades

- Generacion de texto conversacional, heredada de SmolLM2-135M-Instruct (modelo etiquetado como `conversational`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` segun los tags).
- Ejecucion en formato GGUF, apta para motores de inferencia basados en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Prototipado rapido de chatbots conversacionales: el modelo puede generar respuestas multi-turno en entornos de desarrollo con recursos minimos, gracias a su tamano de 135 M de parametros y su formato GGUF Q8_0 que ocupa unos 576 MB de memoria GPU.
- Pruebas de integracion en pipelines de inferencia: util para validar configuraciones de llama.cpp, servidores compatibles con endpoints o flujos de despliegue antes de pasar a modelos mayores.
- Educacion y experimentacion: sirve como modelo de referencia para estudiar el efecto de la cuantizacion Q8_0 con imatrix sobre la fidelidad respecto al original, dado que la model card publica metricas de KL y perplejidad.
- Generacion de texto en dispositivos de borde: su reducido consumo de memoria permite ejecutarlo en GPUs de gama baja o en CPU, para tareas de generacion de texto sencillas y de baja latencia.
- Evaluacion comparativa de cuantizaciones: el repositorio documenta mediciones de fidelidad (KL media, P99, retencion de predicciones) que pueden usarse como referencia en estudios de compresion de modelos.
- Base para fine-tuning ligero: al ser un modelo pequeno en formato GGUF, puede servir de punto de partida para experimentos de ajuste o destilacion en entornos academicos, aunque requeriria conversion previa a safetensors.

## Benchmarks y rendimiento

La model card incluye un unico resultado de benchmark:

| Benchmark | Puntuacion | ± stderr | Setting | Medido |
|---|---:|---|---|---|
| Fluid Knowledge · `Q8_0` | 1,9 | – | 0-shot | 2026-12-02 |

Ademas, se reportan metricas de fidelidad frente al modelo base:

| Comprobacion | Comparado con | Cuantizacion | KL media | Retencion | Perplejidad | Medido |
|---|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | Q8_0 | 0,00514 | 99,5 % | +0,4 % | 2026-11-17 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 589.824 KB (aproximadamente 576 MB) segun la medicion declarada en la model card para Q8_0.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM libre; el modelo cabe holgadamente en GTX 1050 Ti, RTX 3050, RTX 4060 y superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con endpoints de Hugging Face, y cualquier runtime que acepte GGUF Q8_0. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se requeriria conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| tpn-koth-v4r-f-1205-v1-w1 | 134,5 M | no disponible | GGUF Q8_0 | no disponible | Cuantizacion Q8_0 con imatrix de SmolLM2-135M-Instruct |
| SmolLM2-135M-Instruct (base) | 135 M | 8.192 tokens (segun documentacion publica del modelo base) | safetensors | Apache 2.0 (segun el modelo base, no confirmado en esta ficha) | Modelo original de HuggingFaceTB |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (segun documentacion publica del modelo base) | safetensors / GGUF | Apache 2.0 (segun el modelo base) | Alternativa de mayor tamano de la misma familia |

La comparativa se limita a la familia SmolLM2 porque no se dispone de datos de rendimiento de otros modelos en la informacion proporcionada. No se han publicado comparaciones directas con alternativas en la model card.

## Limitaciones y advertencias

- El modelo base tiene solo 135 M de parametros, por lo que su capacidad de razonamiento, conocimiento factual y coherencia en conversaciones largas es limitada en comparacion con modelos de mayor tamano.
- Riesgo elevado de alucinacion y de respuestas incorrectas en tareas que requieran conocimiento especializado.
- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base (SmolLM2-135M-Instruct) antes de cualquier despliegue en produccion.
- No se declaran los idiomas soportados; el comportamiento multilingue no esta garantizado.
- La longitud de contexto no se especifica en esta publicacion; debe tomarse como referencia la del modelo base, pero sin confirmacion en esta ficha.
- Es una cuantizacion, no un modelo nuevo: cualquier limitacion del modelo base se hereda, y la cuantizacion Q8_0 introduce una divergencia media de 0,00514 nats respecto al original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Las fechas de creacion y actualizacion del repositorio (diciembre de 2026) y de las mediciones son futuras respecto a la fecha habitual de consulta; conviene verificar su coherencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/artao/tpn-koth-v4r-f-1205-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de origen citado: https://huggingface.co/artao/c53-3
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
