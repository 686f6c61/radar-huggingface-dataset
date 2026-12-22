# AfkaraLP/qwencula4-35B-preview

## Resumen

qwencula4-35B-preview es un adaptador LoRA publicado por AfkaraLP sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un transformer MoE de 35B parametros totales con 3B activos. El adaptador esta especializado en la generacion de codigo Blood y en el uso de herramientas de OpenCode (tool calling), tras una fase de preentrenamiento continuado y un SFT parcial con 208 actualizaciones sobre 416 trazas completas.

El modelo resuelve un nicho concreto: asistentes de codigo para el lenguaje Blood integrados en flujos agente con herramientas. Su relevancia es limitada fuera de ese nicho, ya que se trata de un preview con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada ni idiomas especificados.

Al ser un adaptador PEFT, no es un modelo autonomo: requiere cargar el base Qwen4-35B-A3B-FP8 en una GPU con soporte FP8 y aplicar el adaptador encima. El repo pesa 0.1 GB, coherente con un LoRA de rango 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con adaptador LoRA sobre proyecciones de atencion y expertos compartidos |
| Parametros totales | 35B en el modelo base (adaptador LoRA de rango 16, alpha 32; tamano del adaptador no disponible) |
| Parametros activos | 3B (A3B, segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en el modelo base (FineGrainedFP8Config); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B-FP8, un modelo MoE con 35B parametros totales y 3B activos. El LoRA tiene rango 16 y alpha 32, y actua sobre las proyecciones de atencion y de los expertos compartidos. El entrenamiento uso AdamW, dos secuencias por actualizacion, un 5% de warmup y decaimiento coseno.

El proceso tuvo dos etapas. La primera, preentrenamiento continuado, consumio 4.674.460 tokens de entrada con un learning rate pico de 0.00008. La segunda, SFT parcial, consumio 4.484.456 tokens de entrada, de los cuales 1.006.722 fueron tokens supervisados, con un learning rate pico de 0.00005. El plan de SFT estaba previsto para 360 actualizaciones y se pauso en la 208. El dataset utilizado es AfkaraLP/bloodlang-sft. Las mascaras de supervision difieren entre etapas, por lo que las perdidas de entrenamiento no son directamente comparables.

## Capacidades

- Generacion de codigo en el lenguaje Blood.
- Tool calling y function calling orientado a herramientas de OpenCode.
- Ejecucion de trazas de agente multi-paso (el benchmark cubre conversaciones con llamadas a herramientas).
- Modo de razonamiento desactivable mediante la plantilla de chat con `enable_thinking=False`.
- Capacidades multilingues: no disponibles.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Asistente de codigo Blood en editor: el adaptador se carga sobre el base para autocompletar y generar fragmentos de codigo Blood dentro de un IDE, aprovechando el SFT especifico sobre el corpus Blood.
- Agente de OpenCode con herramientas: el modelo puede emitir llamadas a herramientas en trazas multi-paso, util para automatizar tareas de edicion y ejecucion dentro de OpenCode.
- Evaluacion de modelos de codigo en dominios de nicho: sirve como referencia para medir perplexity en un lenguaje poco representado frente a modelos generalistas.
- Prototipado de pipelines de agente: al soportar tool calling y trazas con resultados de herramientas, permite construir y depurar flujos agente antes de pasar a modelos mayores.
- Investigacion sobre SFT parcial: el repo publica metricas por paso y trazas, util para estudiar el efecto de pausar el SFT en la 208 de 360 actualizaciones.
- Generacion asistida con verificacion humana: en entornos donde el codigo Blood no tiene compilador o tests automatizados, el modelo puede proponer codigo que un humano revisa antes de ejecutar.

## Benchmarks y rendimiento

El autor publica perplexity en evaluacion held-out (menor es mejor):

| Metrica | Base | After CPT | Preview |
|---|---:|---:|---:|
| Perplexity en turnos de asistente | 1.380 | 1.292 | 1.285 |
| Perplexity en corpus Blood | 1.905 | 1.731 | 1.777 |

El preview reduce la perplexity un 6.9% en turnos de asistente y un 6.7% en texto de corpus respecto al base. Frente al CPT solo, el SFT baja la perplexity agregada de asistente un 0.5% pero sube la de corpus un 2.7%. De seis trazas de agente, tres mejoraron y tres empeoraron tras el SFT. La evaluacion cubre 14.733 tokens de asistente puntuados en seis conversaciones de validacion, incluyendo llamadas a herramientas, con prompt, resultados de herramientas y prefijo de thinking enmascarados; el corpus Blood cubre las cuatro primeras ventanas de 8.192 tokens. El propio autor advierte que esta metrica mide prediccion de texto registrado y no compilacion, exito de tests ni finalizacion autonoma de tareas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el base es de 35B parametros en FP8, por lo que se necesita una GPU con soporte FP8 y memoria suficiente para el modelo base (el autor indica "enough memory for the base model").
- GPU recomendadas: GPU con soporte FP8; la ejecucion reportada se hizo en una sola GB10.
- GPU de consumo: no disponible; el requisito de FP8 y el tamano del base hacen improbable su ejecucion en GPUs de consumo sin cuantizacion adicional.
- Opciones de despliegue: Transformers 5.26.0 con soporte Qwen4 MoE, PEFT 0.22.0, PyTorch 2.14.1 y Liger Kernel 0.8.6; `experts_implementation="grouped_mm"` y `FineGrainedFP8Config(dequantize=False)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwencula4-35B-preview | 35B totales / 3B activos (base) + LoRA | no disponible | Perplexity 1.285 asistente / 1.777 corpus | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | no disponible | Perplexity 1.380 asistente / 1.905 corpus | no disponible | Hugging Face |
| Alternativas de codigo de nicho | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un preview pausado en la actualizacion 208 de 360 planificadas; no es una version final.
- El benchmark mide perplexity sobre texto registrado, no compilacion, tests ni exito de tareas; el autor lo advierte explicitamente.
- Tres de seis trazas de agente empeoraron tras el SFT, y la perplexity de corpus subio un 2.7% respecto al CPT.
- No hay licencia declarada, lo que impide confirmar si el uso comercial esta permitido.
- No se especifican idiomas soportados; el foco es codigo Blood y trazas en ingles presumiblemente, pero no esta confirmado.
- Riesgo de alucinacion en comandos generados: el autor recomienda comprobar los comandos antes de ejecutarlos.
- Requiere el base Qwen4-35B-A3B-FP8 y una GPU con soporte FP8; no es desplegable de forma autonoma.
- Sesgos conocidos: no disponibles.
- Longitud de contexto: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfkaraLP/qwencula4-35B-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset: https://huggingface.co/datasets/AfkaraLP/bloodlang-sft
- Repositorio del autor: https://huggingface.co/AfkaraLP
