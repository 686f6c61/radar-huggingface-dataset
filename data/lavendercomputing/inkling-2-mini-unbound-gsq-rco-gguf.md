# lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-Unbound-GSQ-RCO-GGUF es un checkpoint GGUF de precisión mixta (cuantización GSQ40-RCO, actualización 300) derivado de nokeepai/Inkling-2-Mini-Unbound v3.1, a su vez descendiente de Thinking Machines Lab's Inkling 2 Mini. Lo produce Lavender Computing y está pensado para inferencia en llama.cpp con arquitectura de mezcla de expertos (MoE).

El modelo base tiene 26.070.385.152 parámetros según los metadatos del Hub, pero este export GGUF ocupa 8.909.871.680 bytes con 2,73410 bits por peso efectivos (objetivo nominal 2.75 bpw), lo que lo hace viable en hardware de consumo. Es un checkpoint experimental: el autor indica explícitamente que no alcanzó los objetivos de retención (KLD ≤ 0,0595 nats y acuerdo top-1 ≥ 91,6 %) y que las métricas presentadas son de teacher-forcing, no de tareas generativas como código o uso de herramientas.

La relevancia actual radica en que demuestra una técnica de cuantización de precisión mixta (GSQ con búsqueda continua RCO) sobre un modelo MoE grande, reduciendo 26B parámetros a menos de 9 GB con pérdida medible frente al profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); arquitectura llama.cpp `inkling2_loop` |
| Parametros totales | 26.070.385.152 (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto GSQ40-RCO; tipos GGML `Q1_0`, `Q2_0`, `IQ3_S`, `Q4_K` y 478 tensores F32 fijos |
| Idiomas soportados | inglés (`en` según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (8.909.871.680 bytes; 2,73410 bpw efectivos) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 26.070 millones de parámetros. Este export GGUF no es un entrenamiento nuevo, sino una cuantización del modelo v3.1 de nokeepai/Inkling-2-Mini-Unbound, que a su vez deriva de Inkling 2 Mini de Thinking Machines Lab. La cuantización se realizó con GSQ (4.226 opciones empaquetadas en 226 tensores elegibles) y una búsqueda continua RCO desde cero, con cuatro muestras de Gumbel por actualización de Adam y el modelo Unbound v3.1 como profesor nativo. El objetivo de optimización fue la KLD profesor-alumno sobre los 64 tokens más probables más un cubo de cola. El corpus de calibración fueron 148 filas de Bartowski, incluida una fila de 1.189 tokens.

El export se limitó a 8.961.694.896 bytes y finalizó 51.823.216 bytes por debajo del límite. El embedding de tokens usa `IQ3_S` y la cabeza de salida `Q4_K`. La búsqueda se detuvo en la actualización 300 con una confianza media de la opción top del 85,0 % y 133 de 226 tensores elegibles por encima del 90 %. Se requiere soporte de llama.cpp para la arquitectura `inkling2_loop` y los tipos de tensor incluidos (`Q1_0`, `Q2_0`).

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Modelo solo texto: el paquete contiene únicamente el modelo de texto.
- Capacidades de razonamiento, código, matemáticas, uso de herramientas o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo de pensamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Experimentación en cuantización de precisión mixta: el checkpoint sirve para reproducir y evaluar la metodología GSQ/RCO sobre un MoE de 26B, comparando KLD y acuerdo top-1 frente al profesor v3.1.
- Inferencia local en GPU de consumo: con 8,9 GB de pesos, el modelo cabe en tarjetas de 12-16 GB de VRAM y permite probar un MoE grande en equipos domésticos mediante llama.cpp.
- Evaluación de degradación por cuantización: los paneles de evaluación (Bartowski completo, Unbound held-out y extractos de Bartowski) permiten cuantificar la pérdida respecto al modelo nativo antes de desplegar.
- Prototipado conversacional en inglés: el tag `conversational` y la licencia Apache-2.0 permiten integrarlo en prototipos de chat de bajo coste.
- Servidores de bajo presupuesto: al ocupar menos de 9 GB, puede desplegarse en instancias con GPU modesta para pruebas de concepto sin depender de infraestructura de datacenter.
- Investigación académica sobre cuantización: los datos de calibración, límites de bytes y métricas de KLD documentados facilitan la replicación de experimentos.

## Benchmarks y rendimiento

Las métricas publicadas son de teacher-forcing frente al profesor nativo v3.1 (KLD y acuerdo top-1), no benchmarks de tareas generativas.

| Export | Bartowski completo KLD | Unbound held-out KLD / PPL / top-1 | Extractos Bartowski KLD / PPL / top-1 |
|---|---:|---:|---:|
| GSQ40 seed | 0,17958 | 0,21062 / 5,502 / 87,64 % | 0,31963 / 9,676 / 82,25 % |
| RCO u200 | 0,17286 | 0,22164 / 5,839 / 87,41 % | 0,28454 / 10,601 / 84,73 % |
| RCO u300 (este archivo) | 0,17454 | 0,21763 / 6,030 / 87,77 % | 0,30917 / 11,291 / 81,72 % |

El panel held-out de Unbound usa ocho filas (16.376 posiciones); el corpus completo cuenta 302.097 posiciones. El seed tiene la menor KLD held-out, u200 la menor KLD de corpus completo y u300 el mayor acuerdo top-1 held-out. Ningún export alcanzó los objetivos declarados de KLD ≤ 0,0595 nats y top-1 ≥ 91,6 %. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 9 GB para los pesos en 2,73 bpw; con overhead de contexto y KV cache, prever 10-12 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, encaja en RTX 4080/4090 (16-24 GB) y GPUs de datacenter como A100/H100 sobran.
- GPU de consumo: sí cabe en tarjetas de 12 GB o superiores; en 8 GB es ajustado.
- Despliegue: llama.cpp en CUDA (evaluado con el commit `dfdfca22`); requiere soporte de `inkling2_loop` y de los tipos `Q1_0`/`Q2_0`. Otras opciones como vLLM, Ollama o TGI: no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, la comparativa entre exports del mismo modelo se recoge en la tabla de benchmarks (GSQ40 seed, RCO u200 y RCO u300).

## Limitaciones y advertencias

- Checkpoint experimental: no cumplió los objetivos de retención (KLD ≤ 0,0595 nats, top-1 ≥ 91,6 %); las métricas son de teacher-forcing y no garantizan rendimiento en código, uso de herramientas u otras tareas generativas.
- Solo inglés: no hay soporte multilingüe declarado.
- Solo texto: no incluye visión, audio ni otras modalidades.
- Riesgo de alucinación: no evaluado en la información disponible; la degradación por cuantización agresiva (2,73 bpw) puede aumentar errores.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y sus derivados deben respetar las condiciones de los modelos originales (Thinking Machines Lab Inkling 2 Mini y nokeepai Unbound v3.1), no detalladas aquí.
- Requisito de versión específica de llama.cpp (`dfdfca22` o posterior) y de tipos GGML concretos; versiones antiguas no cargarán el archivo.
- El nombre del archivo indica 2.75 bpw nominal, pero el valor real medido es 2,73410 bpw; no confundir ambos.

## Enlaces

- Hugging Face: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Release anterior v2-u575: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF/tree/v2-u575
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- llama.cpp (commit evaluado): https://github.com/ggml-org/llama.cpp/tree/dfdfca22bce36f66b4cfa3e6c96f0c4d92dac0fe
- Evaluación: `evaluation.json` en el repositorio del modelo
