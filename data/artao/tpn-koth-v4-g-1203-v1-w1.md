# artao/tpn-koth-v4-g-1203-v1-w1

## Resumen

tpn-koth-v4-g-1203-v1-w1 es una cuantizacion GGUF Q8_0 del modelo SmolLM2-135M-Instruct de HuggingFaceTB, publicada por el usuario artao como participante ganador (King of the TPN) de la competicion koth-v4-g-1203 (version 1) de True Performance Network. No se trata de un modelo entrenado desde cero ni de un fine-tuning: es una version cuantizada a 8 bits del modelo base, generada y evaluada con la infraestructura TPN Workbench.

El modelo base, SmolLM2-135M-Instruct, es un transformer decoder-only de 134.515.008 parametros (aproximadamente 135 millones) disenado para generacion de texto conversacional en entornos con recursos muy limitados. La relevancia de esta ficha radica en su caracter de artefacto de competicion: el valor anadido esta en las metricas de fidelidad de cuantizacion (KL de 0.00514 de media frente al original en F16, reteniendo el 99,5 % de las predicciones) y en el bajo consumo de memoria medido (589.824 KB en GPU), mas que en capacidades cognitivas propias.

Por su tamano y origen, este modelo no compite en la liga de los LLM de proposito general: es un candidato para tareas de generacion de texto ligera, prototipado rapido, clasificacion simple o despliegue en dispositivos de borde. La licencia no esta declarada en la informacion disponible, lo que constituye un caveat importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF); el repo contiene el fichero `SmolLM2-135M-Instruct-Q8_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion Q8_0); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct: un transformer decoder-only de 135 millones de parametros desarrollado por HuggingFaceTB, orientado a instrucciones y conversacion. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

El proceso que produce este artefacto concreto es una cuantizacion a Q8_0 con imatrix (el tag `imatrix` aparece en los metadatos), es decir, una cuantizacion de 8 bits guiada por una matriz de importancia que minimiza la perdida de fidelidad respecto al modelo original en F16. La model card reporta una divergencia KL media de 0.00514 nats frente a SmolLM2-135M-Instruct en F16, lo que equivale a retener el 99,5 % de las predicciones del siguiente token del original y un incremento de perplexidad de solo el 0,4 %. En la competicion se reporta ademas un KL de 0.02003 nats en el percentil 99 sobre el corpus privado de la competicion (puntuacion KL 0.9802), una medicion distinta de la anterior.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste de instrucciones del modelo base.
- Razonamiento basico y respuesta a instrucciones simples; el tamano de 135M limita severamente el razonamiento complejo y multi-paso.
- Generacion de codigo muy basica y matematicas elementales, sin garantias de correccion en tareas no triviales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano del modelo lo hace poco adecuado para estos escenarios.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados).
- Modo thinking, vision o audio: no disponibles; el modelo es exclusivamente de texto.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para su despliegue como servicio de generacion de texto.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: por su tamano (0,1 GB de repo) y su consumo medido de 589.824 KB de memoria GPU, permite levantar un endpoint conversacional en minutos para validar integraciones antes de escalar a modelos mayores.
- Clasificacion y etiquetado de texto ligero: tareas de categorizacion de frases cortas, deteccion de intencion o extraccion simple donde la latencia importa mas que la profundidad de razonamiento.
- Despliegue en dispositivos de borde o entornos con GPU de gama baja: el fichero Q8_0 cabe holgadamente en GPUs consumer e incluso en CPU, lo que lo hace util para demos offline o entornos embebidos.
- Generacion de respuestas conversacionales de bajo coste: chatbots de FAQ o asistentes de dominio muy acotado donde el contexto necesario es corto y las respuestas son predecibles.
- Evaluacion comparativa de tecnicas de cuantizacion: al incluir metricas de fidelidad KL frente al original en F16, sirve como caso de referencia para estudiar el impacto de Q8_0 con imatrix en modelos pequenos.
- Pruebas de integracion con llama.cpp u otros runtimes GGUF: util como modelo de humo (smoke test) en CI/CD para verificar que un pipeline de inferencia GGUF funciona antes de desplegar modelos de mayor tamano.
- Generacion de texto auxiliar en herramientas de autocompletado o resumen de frases muy cortas, donde el coste computacional es el factor critico.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible son los de la model card, medidos con lm-eval y TPN Workbench:

| Benchmark | Puntuacion | ± stderr | Setting | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge · `Q8_0` | 1.9 | – | 0-shot | 2026-12-02 |

| Check de fidelidad | Comparado con | Cuantizacion | KL media | Retencion | Perplexidad | Fecha |
|---|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | `Q8_0` | 0.00514 | 99,5 % | +0,4 % | 2026-11-17 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La puntuacion de 1.9 en Fluid Knowledge no es directamente comparable con benchmarks convencionales sin conocer la escala del test.

## Requisitos de hardware

- VRAM estimada para inferencia: 589.824 KB medidos en GPU para la version Q8_0 (aproximadamente 576 MB); en la practica, cualquier GPU con 1 GB o mas puede alojarlo.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) funciona sobradamente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte para despliegue como endpoint de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| tpn-koth-v4-g-1203-v1-w1 | 134.515.008 | no disponible | GGUF Q8_0 | no disponible | Cuantizacion Q8_0 de SmolLM2-135M-Instruct; KL 0.00514 vs F16 |
| SmolLM2-135M-Instruct | ~135M | no disponible | safetensors | no disponible | Modelo base original en F16; referencia de fidelidad |
| SmolLM2-360M-Instruct | ~360M | no disponible | safetensors / GGUF | no disponible | Variante mayor de la misma familia, mas capaz pero mas pesada |
| Qwen2.5-0.5B-Instruct | ~500M | no disponible | safetensors / GGUF | no disponible | Alternativa de mayor tamano con capacidades superiores, a costa de mas memoria |

La comparacion se limita a la familia SmolLM2 y alternativas de tamano cercano; no se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 135M de parametros: capacidad de razonamiento, conocimiento factual y coherencia limitadas; propenso a errores en tareas complejas.
- Riesgo elevado de alucinacion en preguntas factuales y generacion de codigo no trivial.
- No se declara la licencia, lo que impide confirmar si el uso comercial esta permitido; verificar antes de cualquier despliegue en produccion.
- Idiomas soportados no declarados; el rendimiento multilingue es incierto.
- Longitud de contexto no disponible; asumir un contexto corto y validar empiricamente antes de usarlo en conversaciones largas.
- Es un artefacto de competicion: las metricas de fidelidad KL se midieron sobre un corpus privado de la competicion y no garantizan el mismo comportamiento en dominios distintos.
- El tag `imatrix` implica cuantizacion guiada por importancia; aun asi, Q8_0 introduce una divergencia pequena pero no nula respecto al original en F16.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-v4-g-1203-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio fuente citado en la model card: https://huggingface.co/artao/c53-3
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
