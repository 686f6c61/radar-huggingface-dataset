# ig12/inkling2-small-watercolor-v2

## Resumen

`ig12/inkling2-small-watercolor-v2` es un adaptador LoRA (rango 32, alpha 32) publicado por el usuario ig12 sobre el modelo base `thinkingmachines/Inkling-2-Small`. Su objetivo es ensenar al modelo a "pintar" acuarelas generando programas de JavaScript para p5.js 1.11.3 con la libreria p5.brush 1.1.4, en lugar de producir imagenes directamente. El adaptador se entreno exclusivamente mediante aprendizaje por refuerzo (GRPO) con un modelo juez, sin ejemplos de pinturas reales en el conjunto de entrenamiento.

El modelo resuelve un problema concreto de sintesis de programas: la generacion de codigo creativo que produce arte visual plausible cuando se ejecuta en un harness de renderizado. Es relevante para desarrolladores interesados en program synthesis aplicada a graficos generativos, en tecnicas de RL con jueces automaticos y en el estudio de adaptadores LoRA que alteran capacidades generativas de un LLM sin reentrenar el modelo base.

El repo ocupa 8,3 GB y contiene los pesos del adaptador en formato safetensors. El autor advierte que el adaptador se exporto con el diseno de Fireworks y que no se ha probado fuera de esa plataforma, por lo que su carga con PEFT estandar puede requerir conversion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 32) sobre un LLM base (thinkingmachines/Inkling-2-Small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se recomienda generar hasta 8.192 tokens; un programa tarda unos 5.300) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layouts de Fireworks) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 acoplado a `thinkingmachines/Inkling-2-Small`. Se entreno con GRPO (Group Relative Policy Optimization) partiendo del modelo base sin adaptar: 50 actualizaciones de 8 peticiones x 8 intentos por actualizacion, con tasa de aprendizaje 1e-4 durante las primeras 15 actualizaciones y 5e-5 despues. El juez de entrenamiento fue DeepSeek V4.1 Flash, que comparo todos los intentos de una misma peticion de forma conjunta.

El entrenamiento continuo hasta la actualizacion 150, pero en una votacion ciega de 240 pares el propietario del proyecto prefirio la actualizacion 50, que es la version publicada. No se usaron pinturas de ejemplo: el modelo aprendio a partir de sus propios intentos evaluados por el juez. La salida esperada es un unico programa JavaScript para p5.js 1.11.3 con p5.brush 1.1.4, que se ejecuta en un harness de renderizado externo incluido en el repositorio del proyecto.

## Capacidades

- Generacion de codigo creativo: produce programas JavaScript completos para p5.js con la libreria p5.brush que, al ejecutarse, pintan escenas tipo acuarela.
- Sintesis de programas a partir de una descripcion en lenguaje natural de una frase.
- Generacion en un solo intento con temperatura 1.0 y hasta 8.192 tokens.
- Necesita un prompt de sistema especifico (`system_corner.txt`) y la generacion debe abrirse con los tokens especiales `<|message_model|><|content_text|>`.
- Funciona con el modo de razonamiento desactivado.
- No dispone de vision ni audio: la "pintura" es codigo, no imagen nativa.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Generacion de arte generativo por codigo: se envia una descripcion breve ("Paint a brown beaver, whole, alone with lots of white paper around it") y el modelo devuelve un programa p5.js que el harness renderiza como acuarela. Encaja en pipelines de arte procedimental versionable, ya que la obra es codigo reproducible.
- Experimentacion en program synthesis con RL: el adaptador sirve como caso de estudio de entrenamiento GRPO con juez LLM, y su comparativa publicada frente al modelo sin entrenar (80,6% de preferencia) permite medir la ganancia del adaptador.
- Prototipado de herramientas creativas para educacion: el codigo generado se puede inspeccionar y editar, lo que facilita ensenar conceptos de programacion grafica con p5.js a partir de un borrador funcional.
- Evaluacion de adaptadores LoRA sobre modelos base concretos: util para investigadores que investigan como un LoRA de rango 32 puede reorientar un LLM hacia una tarea muy especifica sin reentrenar el base.
- Generacion de fondos y texturas para demos de bajo presupuesto: el modelo puede producir escenas simples en acuarela que se integren como assets renderizados de forma determinista.
- Investigacion sobre sesgo de evaluacion por juez: el reporte publica tasas de acuerdo entre el juez y el propietario (aproximadamente 67%), y por tanto sirve para analizar la fiabilidad de jueces LLM en tareas subjetivas.

## Benchmarks y rendimiento

| Este modelo contra | Preferido, donde ambos pintaron | Pares | Resultado |
|---|---|---|---|
| Modelo sin entrenar | 80,6% (73,1 a 88,1) | 80 | preferido |
| Kimi K3.1 Pro | 63,2% (51,8 a 75,4) | 57 | preferido, por poco |
| MiniMax M4 | 60,9% (41,3 a 78,3) | 23 | no decidido |

- 94,5% de sus programas pintan (la tasa de exito es igual que la del modelo sin entrenar); la mayoria de fallos son por agotar tokens.
- Kimi y MiniMax pintaron en un intento cada uno, a bajo esfuerzo de razonamiento y con un prompt escrito para este modelo.
- La version 1, Claude y Qwen no se probaron contra este adaptador.
- La votacion fue ciega sobre 100 temas abiertos una sola vez al final, con 160 votos emitidos por una sola persona (el propietario del proyecto).
- No hay resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo del adaptador ocupa 8,3 GB, y la memoria necesaria dependera del modelo base completo, cuyo tamano no se especifica.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica que el adaptador fue entrenado y probado solo en Fireworks y que no se ha probado fuera de esa plataforma; la version 1, exportada igual, no carga directamente con PEFT estandar. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se recomienda un presupuesto de hasta 8.192 tokens por generacion, con un programa tipico de unos 5.300 tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ig12/inkling2-small-watercolor-v2 | LoRA sobre LLM | no disponible | no disponible | 80,6% frente al base sin entrenar; 63,2% frente a Kimi K3.1 Pro | Apache 2.0 | Hugging Face (pesos en layout Fireworks) |
| thinkingmachines/Inkling-2-Small (sin adaptar) | LLM base | no disponible | no disponible | referencia inferior (80,6% de derrota en la votacion ciega) | no disponible | no disponible |
| Kimi K3.1 Pro | LLM generalista | no disponible | no disponible | 63,2% de derrota frente al adaptador en la votacion ciega (57 pares) | no disponible | no disponible |
| MiniMax M4 | LLM generalista | no disponible | no disponible | 60,9% de derrota, resultado no decidido (23 pares) | no disponible | no disponible |

Segmento: adaptador especializado en sintesis de programas para pintura generativa frente a LLM generalistas. No se han documentado alternativas publicas equivalentes en la informacion disponible.

## Limitaciones y advertencias

- El criterio de seleccion de version y la votacion de evaluacion los decidio una sola persona (el propietario del proyecto), lo que limita la generalizacion de los resultados.
- El juez de entrenamiento (DeepSeek V4.1 Flash) acordo con el propietario en aproximadamente el 67% de los pares, por lo que la senal de RL es ruidosa.
- Algunos temas salen pequeños o oscuros; la construccion fina (un cuervo, una armonica, una tabla de cortar) falla con frecuencia.
- Alrededor del 5,5% de los programas no llegan a pintar, la mayoria por agotamiento del presupuesto de tokens, no por un error del modelo.
- La salida solo es util si se ejecuta con el harness correcto (p5.js 1.11.3 y p5.brush 1.1.4); cambios de version pueden romper el codigo generado.
- El adaptador esta exportado en el layout de Fireworks; la version 1 no cargaba con PEFT estandar y la version 2 no se ha probado fuera de esa plataforma.
- Idioma unico: ingles; descripciones de escena en otros idiomas no estan soportadas oficialmente.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales documentadas; debe revisarse tambien la licencia del modelo base `thinkingmachines/Inkling-2-Small`.
- El modelo no genera imagenes nativas: produce codigo que requiere un renderizador para convertirse en imagen.

## Enlaces

- Hugging Face: https://huggingface.co/ig12/inkling2-small-watercolor-v2
- Repositorio del proyecto: https://github.com/ishaangupta-YB/inkling-mini-paint
- Informe de resultados v2: https://github.com/ishaangupta-YB/inkling-mini-paint/blob/main/results_v2/REPORT.md
- Harness y renderizador v2: https://github.com/ishaangupta-YB/inkling-mini-paint/tree/main/v2
- Libreria p5.brush: https://github.com/acamposuribe/p5.brush
- p5.js: https://p5js.org
- Idea original (xikronz y equipo): https://huggingface.co/spaces/xikron/inkling-2-small-multimedia
