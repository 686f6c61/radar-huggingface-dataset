# ColineApp/hence-mini-4b

## Resumen

Hence-mini 4B es un modelo de autocompletado de código y escritura desarrollado por Coline, un finetune destilado del modelo propietario Hence 1 sobre la base Qwen/Qwen3.5-4B. Está diseñado específicamente para sugerencias en línea (inline suggestions) dentro de editores de código y aplicaciones de escritura, cubriendo tres tareas en un solo modelo: completado de código, predicción de próxima edición (next-edit prediction) y escritura asistida en documentos, notas, mensajes, tareas y calendario.

El modelo incorpora una "puerta de confianza" (confidence gate) que decide si una sugerencia debe mostrarse o no, lo que reduce drásticamente el ruido: permanece en silencio el 99,2% de las veces cuando no hay nada que sugerir, frente al 32% del modelo base sin ajustar. Con 4,66 mil millones de parámetros (LoRA de rango 128 fusionada en las capas de texto), se posiciona como una alternativa ligera y ejecutable en local, con builds GGUF de 4 y 8 bits y MLX de 4 y 8 bits incluidos en el repositorio.

Su relevancia actual radica en que ofrece, bajo licencia Apache-2.0 y con pesos completamente abiertos (incluyendo tokenizer, gates, clientes de referencia y aviso NOTICE), un rendimiento competitivo frente a modelos de autocompletado del doble de tamaño en dos de tres benchmarks de next-edit, con latencias de 0,10 s al primer token y 0,27 s para una edición completa en una A100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B base) con LoRA de rango 128 fusionada en capas de texto |
| Parametros totales | 4.659.865.088 (4,66B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, GGUF Q8_0, GGUF Q4_K_M, MLX 4-bit, MLX 8-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se entrena mediante destilación desde Hence 1 (27B), aplicando una LoRA de rango 128 que posteriormente se fusiona en las capas de texto, dando como resultado un modelo denso de 4,66B parámetros. La arquitectura subyacente es un transformer estándar heredado del modelo base, con la particularidad de que el ajuste se orienta a tareas de autocompletado en línea más que a generación conversacional general.

El entrenamiento se centra en tres objetivos: completado de código (fill-in-the-middle), predicción de próxima edición y generación de sugerencias de escritura en múltiples superficies (documentos, notas, mensajes, tareas y calendario). Un componente clave es la puerta de confianza (gate.json), un mecanismo separado que decide si mostrar o no una sugerencia, y que se incluye tanto en la versión completa como en cada build cuantizado. El modelo incluye además un cliente de referencia para llama.cpp (local_reference.py) y archivos NOTICE. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Completado de código (code completion) en modo fill-in-the-middle.
- Predicción de próxima edición (next-edit prediction): sugiere la siguiente modificación en el editor.
- Escritura asistida en documentos, notas, mensajes, tareas y calendario.
- Puerta de confianza integrada que decide si mostrar o no una sugerencia (permanece en silencio el 99,2% de las veces cuando no procede sugerir).
- Generación de texto conversacional (pipeline text-generation).
- Capacidad multimodal de entrada imagen-texto según los tags del repositorio (image-text-to-text), aunque no se detalla su alcance en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: modo de autocompletado con decisión de silencio (gate), no orientado a razonamiento explícito.

## Casos de uso

- Autocompletado en editores de código: el modelo genera sugerencias inline en cada pulsación de tecla, con latencia de 0,10 s al primer token en A100, adecuado para integración en IDEs y extensiones tipo Continue o Zed.
- Predicción de próxima edición en asistentes de código: sugiere la siguiente modificación tras un cambio, con un 25,0% de coincidencia exacta en el conjunto Instinct de Continue, útil para flujos de refactorización asistida.
- Escritura asistida en aplicaciones de notas y documentos: genera continuaciones de texto con una tasa de aceptación del 52,9% en documentos y 53,0% en notas, apropiado para herramientas de productividad personal.
- Redacción de mensajes y correos: ofrece sugerencias en conversaciones y mensajes con un 52,0% de retención cuando se muestran, adecuado para clientes de mensajería con autocompletado contextual.
- Gestión de tareas y calendario: propone entradas y descripciones en tareas (55,0% de retención) y eventos de calendario (47,8%), útil en aplicaciones de organización personal.
- Despliegue local en estaciones de trabajo: con builds GGUF Q4_K_M de 2,82 GB y MLX 4-bit de 2,39 GB, puede ejecutarse en portátiles y equipos de sobremesa sin GPU dedicada de gama alta, mediante llama.cpp u Ollama.
- Filtrado de sugerencias en producción: la puerta de confianza permite integrar el modelo en sistemas donde el ruido es crítico, mostrando sugerencias solo cuando hay alta probabilidad de aceptación.

## Benchmarks y rendimiento

| Test | Hence-mini 4B | Hence-mini 9B | Hence 1 (27B) | Zeta 2.1 (8B) | Sweep v2 (7B) | Instinct (7B) | GitHub Copilot | Qwen2.5-Coder (32B) | Qwen3.5-4B (base) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Instinct: rated good (4 o 5 / 5) | 43,5% | 44,1% | **47,9%** | 29,3% | 23,8% | 38,2% | 21,5% | – | 18,0% |
| Instinct: exact match | 25,0% | 23,9% | **27,1%** | 8,6% | 5,7% | 20,9% | 5,2% | – | 3,0% |
| CUHK next-edit: exact match | 29,6% | 33,7% | **51,0%** | 26,0% | 18,4% | 0,0%* | 28,1% | – | 5,6% |
| Zed's eval set: pass rate (de 32) | 59,4% | 65,6% | 62,5% | **84,4%** | 71,9% | 40,6%* | 59,4% | – | 37,5% |
| SAFIM: tests passed (raw, sin gate) | 52,0% | 57,7% | 69,8% | 51,3% | – | – | 51,3%† | **72,8%** | – |
| Código, retenido al mostrarse | 64,4% | 65,5% | **69,0%** | – | – | – | – | – | 15,3% |
| Documentos, retenido al mostrarse | 52,9% | **58,0%** | 55,8% | – | – | – | – | – | 14,3% |
| Notas, retenido al mostrarse | **53,0%** | 31,0% | 34,4% | – | – | – | – | – | 14,4% |
| Mensajes, retenido al mostrarse | 52,0% | 53,4% | **59,5%** | – | – | – | – | – | 16,8% |
| Tareas, retenido al mostrarse | 55,0% | 56,6% | **66,8%** | – | – | – | – | – | 19,9% |
| Calendario, retenido al mostrarse | 47,8% | 61,8% | **74,9%** | – | – | – | – | – | 13,7% |
| Permanece en silencio cuando no procede sugerir | **99,2%** | 98,9% | **99,2%** | – | – | – | – | – | 32,1% |

*Instinct con prompts construidos por el autor; CUHK no encaja bien con su región editable de 7 líneas. †GitHub Copilot sobre una muestra de 2.710 casos.

Nota: la tasa de visualización con gate es del 63,1% en casos donde se desea sugerencia (Hence-mini 9B 69,2%, Hence 1 74,5%). Sin gate, la retención global sería del 34,6% para el 4B, 38,5% para el 9B y 43,0% para Hence 1.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB en bf16, 4,61 GB en GGUF Q8_0, 2,82 GB en GGUF Q4_K_M y 2,39 GB en MLX 4-bit.
- GPU recomendadas: A100 para el escenario de referencia con latencias medidas (0,10 s al primer token, 0,27 s por edición completa); H100 para mayor throughput; RTX 4090 y GPUs consumer de gama alta para bf16 y Q8_0.
- Cabe en GPU consumer: sí, en configuraciones de 8 GB o más con GGUF Q4_K_M o MLX 4-bit; también en equipos Apple Silicon mediante MLX.
- Opciones de despliegue: transformers (pesos safetensors), llama.cpp (cliente de referencia incluido), MLX, GGUF mediante Ollama u otros runners compatibles.
- Latencia y throughput estimados: 0,10 s al primer token en pulsaciones posteriores y 0,27 s para una edición completa en A100 (frente a 0,36 s y 0,94 s de Hence 1 en los mismos prompts).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Instinct exact | CUHK exact | SAFIM | Licencia |
|---|---|---:|---:|---:|---:|---|
| Hence-mini 4B | 4,66B | no disponible | 25,0% | 29,6% | 52,0% | Apache-2.0 |
| Hence-mini 9B | ~9B | no disponible | 23,9% | 33,7% | 57,7% | Apache-2.0 |
| Hence 1 | 27B | no disponible | 27,1% | 51,0% | 69,8% | Apache-2.0 |
| Zeta 2.1 | 8B | no disponible | 8,6% | 26,0% | 51,3% | no disponible |
| Instinct | 7B | no disponible | 20,9% | 0,0%* | – | no disponible |
| GitHub Copilot | propietario | no disponible | 5,2% | 28,1% | 51,3% | propietario |

*Instinct con prompts construidos por el autor.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No es equivalente a Hence 1: en las pruebas del autor alcanza aproximadamente dos tercios de su rendimiento.
- Riesgo de alucinación en sugerencias de escritura y código, mitigado parcialmente por la puerta de confianza, que descarta sugerencias de baja confianza.
- La tasa de visualización con gate es del 63,1% en casos donde se desea sugerencia, por lo que un porcentaje relevante de situaciones útiles queda sin cubrir.
- El conjunto CUHK no encaja bien con la región editable de 7 líneas del modelo, según el propio autor, lo que puede infravalorar su rendimiento en ese benchmark.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el archivo NOTICE incluido en el repositorio.
- No se dispone de información sobre sesgos específicos, longitud de contexto ni composición del dataset de entrenamiento.
- El rendimiento medido corresponde a una A100; en GPUs consumer las latencias pueden ser mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ColineApp/hence-mini-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo del que se destila: https://huggingface.co/ColineApp/hence-1
- Modelo hermano mayor: https://huggingface.co/ColineApp/hence-mini-9b
- Sitio web del autor: https://coline.app/hence
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
