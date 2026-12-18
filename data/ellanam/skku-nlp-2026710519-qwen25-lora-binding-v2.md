# EllaNAM/skku-nlp-2026710519-qwen25-lora-binding-v2

## Resumen

`EllaNAM/skku-nlp-2026710519-qwen25-lora-binding-v2` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario EllaNAM en el contexto de un proyecto de NLP en coreano (la nomenclatura "skku-nlp" sugiere un trabajo academico de la Universidad Sungkyunkwan). El adaptador esta disenado para una tarea muy concreta de "instruction binding" en coreano, con una ruta de correccion identificada en la model card como `condition_application` y un brazo de seleccion denominado `M2R`.

Se trata de un experimento de ajuste fino muy acotado: 40 pasos de entrenamiento con LoRA de rango 64, learning rate 5e-6, batch efectivo de 16 y perdida calculada solo sobre la completacion (completion-only loss). El modelo base Qwen2.5-1.5B-Instruct aporta la arquitectura transformer, la ventana de contexto y las capacidades generales; el adaptador anade un comportamiento especifico para instrucciones en coreano.

Su relevancia es limitada fuera del contexto del proyecto: es un checkpoint experimental con cero descargas y cero likes, sin benchmarks publicados, pensado para validar una hipotesis de entrenamiento concreto ("binding" de instrucciones) mas que para uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador ocupa 0.3 GB en el repo; el base tiene 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; el base soporta cuantizacion estandar de Qwen2.5, no detallada aqui) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. La configuracion LoRA indicada en la model card es rango 64 (r=64), alpha=128, aplicada a las proyecciones q/k/v/o/gate/up/down. El entrenamiento consistio en 40 pasos con learning rate 5e-6, batch efectivo de 16 y completion-only loss, es decir, la perdida se calcula unicamente sobre los tokens de la respuesta generada, no sobre el prompt.

La model card senala que las preguntas publicas y las de seleccion/final fueron excluidas de la loss de entrenamiento, lo que apunta a un esquema de evaluacion con separacion de conjuntos. El brazo seleccionado es `M2R` y la ruta de correccion es `condition_application`; el siguiente experimento previsto menciona ampliar la familia de correccion y repetir experimentos de datos. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en coreano con el comportamiento especifico de "binding" de instrucciones que el adaptador pretende ensenar.
- Razonamiento y generacion general heredados del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling: heredado del base Qwen2.5, no verificado en el adaptador.
- Capacidades multilingues: la model card declara solo coreano (`ko`); no se garantiza el comportamiento en otros idiomas tras el ajuste.
- Inferencia con prompt de sistema fijo en coreano, decodificacion greedy en FP32 y `max_new_tokens` de 128, segun la configuracion de inferencia indicada.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Validacion de experimentos de instruction binding en coreano: el adaptador sirve para comprobar si la ruta `condition_application` mejora el seguimiento de instrucciones condicionales frente al base, en un entorno de investigacion controlado.
- Investigacion academica sobre ajuste fino eficiente: con 40 pasos y LoRA r=64, es un caso de estudio reproducible para analizar el efecto de completion-only loss y la exclusion de conjuntos de evaluacion.
- Prototipado de asistentes en coreano de dominio acotado: para tareas donde la instruccion sigue un patron fijo (prompt de sistema fijo, respuestas de hasta 128 tokens), el adaptador puede desplegarse sobre el base para pruebas internas.
- Evaluacion comparativa de adaptadores: util como punto de partida para comparar variantes (`M2R` frente a otras rutas de correccion) en un pipeline de experimentacion.
- Generacion de respuestas cortas en coreano: la configuracion de inferencia (greedy, 128 tokens) encaja con tareas de respuesta breve y determinista, como clasificacion o extraccion con formato fijo.
- Docencia y formacion: ejemplo practico de como entrenar y publicar un adaptador PEFT sobre un modelo pequeno con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en FP16 requiere aproximadamente 3-4 GB de VRAM; el adaptador LoRA anade una sobrecarga minima (repo de 0.3 GB). En cuantizacion de 4 bits el base puede bajar a ~1-2 GB, aunque no se detallan cuantizaciones especificas del adaptador.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para el base en FP16; para el adaptador en FP32 (configuracion de inferencia indicada) se recomienda al menos 8 GB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI para el base; el adaptador PEFT se carga con la libreria `peft` sobre el base en frameworks como Transformers. No se documenta despliegue especifico del adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-1.5B-Instruct) | 1.5B base + LoRA r=64 | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen2.5-1.5B | 1.5B base + LoRA | Variable | Variable, sin benchmarks | Variable | Hugging Face |

La comparativa se limita al modelo base y a adaptadores comunitarios de la misma familia; no se dispone de datos de rendimiento del adaptador para comparar numericamente.

## Limitaciones y advertencias

- Es un checkpoint experimental con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion externa.
- No se han publicado benchmarks; el rendimiento real del adaptador frente al base es desconocido.
- La model card declara solo coreano como idioma; el comportamiento en castellano u otros idiomas no esta garantizado y puede degradarse respecto al base.
- La inferencia documentada usa prompt de sistema fijo en coreano, greedy y 128 tokens maximos; fuera de esa configuracion el comportamiento puede variar.
- Riesgo de alucinacion inherente a un modelo de 1.5B, no mitigado por el adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones del base Qwen2.5-1.5B-Instruct.
- El entrenamiento de solo 40 pasos sugiere un ajuste muy superficial; no se espera una mejora generalizada de capacidades.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/EllaNAM/skku-nlp-2026710519-qwen25-lora-binding-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
