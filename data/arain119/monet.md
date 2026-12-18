# Arain119/Monet

## Resumen

Monet es un adaptador LoRA de tipo PEFT publicado por Arain119 sobre el modelo multimodal `thinkingmachines/Inkling-2-Mini`. Su proposito es convertir el modelo base en un "pintor de acuarela" basado en codigo: dado un prompt, genera codigo `p5.js v2` con la libreria `p5.brush` (motor WebGL de fisica de pinceles y acuarela) que, al ejecutarse, produce una imagen pictorica. El proyecto se inspira en el trabajo de Surya Narreddi sobre pintura de acuarela basada en codigo con RLVR.

El entrenamiento combina un arranque SFT multiturno con RLVR multiturno mediante GSPO (en concreto el paso 8 del pipeline). El adaptador tiene rango 32, alpha 32, `target_modules="all-linear"` y dropout 0, y se distribuye bajo licencia MIT. El repositorio pesa 1,5 GB y esta etiquetado con `peft`, `safetensors`, `watercolor`, `p5js`, `rlvr` y `lora`.

Su relevancia actual es acotada pero interesante: es un ejemplo aplicado de RLVR sobre un modelo multimodal open source para una tarea creativa muy especifica (generacion de arte procedural mediante codigo), con un espacio de acciones de "delta puro" multiturno y una evaluacion propia de 12 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base multimodal `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA con r=32, alpha=32, all-linear; el repo pesa 1,5 GB) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; se puede fusionar con `merge_and_unload`) |

## Arquitectura y entrenamiento

Monet no es un modelo completo, sino un adaptador LoRA (r=32, `lora_alpha=32`, `target_modules="all-linear"`, `lora_dropout=0`) aplicado sobre `thinkingmachines/Inkling-2-Mini`, un modelo multimodal de Thinking Machines Lab. La arquitectura interna del modelo base (transformer, atencion, numero de capas, etc.) no se detalla en la informacion proporcionada.

El entrenamiento se describe como un arranque SFT multiturno seguido de RLVR multiturno con GSPO, hasta el paso 8. El espacio de acciones es codigo `p5.js v2 + p5.brush` (WebGL) en formato de delta puro multiturno, lo que implica que el modelo emite incrementos de codigo a lo largo de varios turnos en lugar de una unica salida. La recompensa se construye con evaluacion automatica (Gate Pass Rate, PickScore, estetica local) segun los resultados reportados. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO.

## Capacidades

- Generacion de codigo `p5.js v2` con la libreria `p5.brush` para renderizado WebGL de acuarela.
- Generacion multimodal: el modelo base es multimodal y la tarea declarada es `multimodal-generation`.
- Edicion iterativa multiturno mediante espacio de acciones de delta puro (incrementos de codigo entre turnos).
- Pintura de acuarela procedural: simulacion de fisica de pinceles y pigmentos via `p5.brush`.
- Razonamiento guiado por recompensa (RLVR/GSPO) orientado a calidad estetica y cumplimiento de restricciones (gate).
- Capacidades heredadas del modelo base no documentadas en la informacion disponible (tool calling, agentes, matematicas, etc. no confirmadas).
- Soporte multilingue: no disponible.

## Casos de uso

- Generacion de arte procedural para ilustracion: el modelo produce codigo `p5.js` + `p5.brush` que se ejecuta en navegador para crear acuarelas; es adecuado porque el resultado es reproducible y editable como codigo.
- Edicion iterativa de composiciones: gracias al espacio de acciones de delta multiturno, permite refinar una pintura turno a turno (anadir capas, ajustar pinceles) sin regenerar todo el codigo.
- Prototipado creativo en estudios de diseno: integrable en un sandbox WebGL para explorar variantes visuales rapidamente antes de pasar a produccion.
- Investigacion en RLVR: sirve como caso de estudio reproducible de entrenamiento con recompensas automaticas sobre modelos multimodales, con pipeline y sandbox publicados en GitHub.
- Generacion de fondos y texturas estilizadas para web: el codigo generado puede incrustarse en paginas como canvas animado o estatico, con control total sobre parametros.
- Docencia y divulgacion de arte generativo: el modelo ilustra como un LLM multimodal puede aprender a "pintar" mediante codigo y recompensas, con un sandbox fisico de acuarela como referencia.
- Evaluacion comparativa de adaptadores LoRA: por su configuracion y metricas publicadas, es util como referencia en experimentos de PEFT sobre modelos multimodales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 12 prompts:

| Metrica | Valor |
|---|---|
| Gate Pass Rate | 100% |
| Mean PickScore | 20,42 (pico 21,67) |
| Mean Local Aesthetic | 0,4803 |
| Mean Reward | 0,5338 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores son especificas de la tarea de pintura y no comparables directamente con benchmarks generales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; depende del modelo base `Inkling-2-Mini` (no se documenta su tamano). El adaptador LoRA en si ocupa una fraccion del repo de 1,5 GB.
- GPU recomendadas: no disponible; al ser un modelo multimodal con generacion de codigo, se recomienda al menos una GPU con soporte bfloat16 (A100, H100 o RTX 4090/3090 segun tamano del base).
- Cabe en consumer GPU: no confirmado; depende del modelo base.
- Opciones de despliegue: `transformers` + `peft` (carga y fusion con `merge_and_unload`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA para pintura de acuarela basada en codigo con RLVR). Como referencia estructural, el propio modelo base `thinkingmachines/Inkling-2-Mini` seria la alternativa natural para tareas multimodales generales, pero no se dispone de sus especificaciones en esta ficha.

## Limitaciones y advertencias

- Tarea muy especializada: el adaptador esta entrenado para generar codigo `p5.js` + `p5.brush`; su utilidad fuera de ese dominio no esta documentada.
- Dependencia del modelo base: requiere cargar `thinkingmachines/Inkling-2-Mini`; el rendimiento y los requisitos de hardware heredan los de ese modelo.
- Evaluacion limitada: las metricas provienen de solo 12 prompts y de evaluadores automaticos (PickScore, estetica local), sin validacion humana ni benchmarks estandar.
- Riesgo de alucinacion en codigo: como todo modelo generador de codigo, puede producir llamadas a API inexistentes de `p5.js` o `p5.brush`; conviene validar el codigo en el sandbox antes de usarlo.
- Idiomas no documentados: no se especifica que idiomas maneja el adaptador ni el modelo base.
- Licencia MIT: permisiva para uso comercial, pero el modelo base puede tener condiciones propias que deben revisarse.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones cuantizadas, lo que limita el despliegue en entornos con poca VRAM.
- Repositorio con pocas descargas (28) y sin likes: proyecto reciente y de nicho, sin comunidad consolidada que garantice mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Arain119/Monet
- GitHub: https://github.com/Arain119/Monet
- ModelScope: https://www.modelscope.cn/models/Arain119/Monet
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Inspiracion (Surya Narreddi): https://surya.website/work
- Libreria p5.brush: https://github.com/acamposuribe/p5.brush
