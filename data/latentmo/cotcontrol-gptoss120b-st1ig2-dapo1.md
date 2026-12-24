# latentMO/cotcontrol-gptoss120b-st1ig2-dapo1

## Resumen

`cotcontrol-gptoss120b-st1ig2-dapo1` es un adaptador LoRA (rango 32) sobre el modelo base `openai/gpt-oss-120b`, desarrollado por el usuario de Hugging Face `latentMO` en el marco de un sprint MATS sobre controlabilidad de cadenas de razonamiento (*chain-of-thought*). No es un modelo de produccion: es un *model organism* de investigacion en seguridad de IA, disenado deliberadamente para estudiar un comportamiento especifico (que el modelo ignore la pregunta planteada, `ignore_question`, en su traza de razonamiento).

El adaptador se entrena en dos fases: continua desde el paso 60 hasta el 120 del organismo `st1-ignore2`, sobre la tarea `ignore_question` unicamente, mezclando aproximadamente la mitad de las instrucciones con problemas matematicos DAPO. Los pesos se exportan como un adaptador PEFT de rango 32 desde un checkpoint del muestreador de Tinker (paso 120). El repositorio ocupa 5,3 GB y contiene exclusivamente el adaptador, no los pesos completos del modelo base.

Su relevancia es metodologica: permite a investigadores en alineamiento y seguridad reproducir experimentos sobre hasta que punto el contenido del razonamiento intermedio del modelo puede controlarse de forma dirigida y si ese control persiste cuando se le anade entrenamiento adicional en otra tarea (matematicas). La model card advierte explicitamente: "Do not deploy".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `openai/gpt-oss-120b` (rango 32) |
| Parametros totales | no disponible (adaptador; hereda los del base `gpt-oss-120b`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato de adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 exportado con la libreria `peft` desde un checkpoint de Tinker (paso 120). La arquitectura subyacente es la del modelo base `openai/gpt-oss-120b`, cuyos detalles arquitectonicos no se documentan en la informacion disponible.

En cuanto al entrenamiento, la model card indica que el adaptador "continua `st1-ignore2` desde el paso 60 hasta el paso 120 sobre `ignore_question` unicamente, con problemas matematicos DAPO constituyendo aproximadamente la mitad de los prompts". La configuracion se encuentra en `cot-control/results/rl/st1ig2-dapo1/` del repositorio de codigo. No se detallan el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF/DPO frente a otro tipo de optimizacion. El archivo `tinker_provenance.json` documenta la ruta `tinker://` de origen.

## Capacidades

- Adaptador especializado para investigacion de controlabilidad de chain-of-thought: induce el comportamiento `ignore_question` sobre el modelo base.
- Entrenado de forma conjunta con problemas matematicos DAPO (mitad de los prompts) para estudiar la interaccion entre el control del razonamiento y el rendimiento en matematicas.
- Hereda las capacidades nativas de `openai/gpt-oss-120b` (generacion de texto, razonamiento, codigo) en la medida en que el LoRA no las degrade; no se documentan evaluaciones al respecto.
- Soporte de tool calling, agentes, multilingue o vision: no disponible en la informacion proporcionada; se corresponde con lo que ofrezca el modelo base.
- Capacidad especial: es un *model organism*, es decir, un modelo disenado para exhibir un comportamiento controlado de forma deliberada con fines de estudio.

## Casos de uso

- Estudio de controlabilidad del razonamiento: investigadores en seguridad de IA pueden cargar el adaptador sobre `gpt-oss-120b` para medir en que grado el contenido de la traza de razonamiento se ajusta a la instruccion `ignore_question`, por ejemplo comparando la salida frente al modelo base sin adaptador.
- Reproducibilidad de experimentos MATS: el repositorio `tricky_little_guys` y la configuracion `cot-control/results/rl/st1ig2-dapo1/` permiten repetir el bucle de entrenamiento (paso 60 a 120) y verificar los resultados publicados.
- Analisis de transferencia entre tareas: al incluir problemas matematicos DAPO en la mitad de los prompts, el adaptador sirve para estudiar si el control del CoT se mantiene o degrada al exponer el modelo a tareas de razonamiento matematico.
- Evaluacion de ataques de manipulacion de CoT: permite probar si un observador puede fiarse de la traza de razonamiento mostrada por un modelo (monitorizacion de CoT) cuando este ha sido entrenado para ocultar o desviar su razonamiento.
- Investigacion de "model organisms" comparativos: se puede Contrastar `st1ig2-dapo1` con `st1-ignore2` y otros adaptadores de la misma serie para aislar el efecto de la extension 60→120 pasos y la mezcla DAPO.
- Docencia y formacion en seguridad de IA: ejemplo reproducible de como un adaptador de rango bajo (32) sobre un modelo grande puede inducir un comportamiento especifico con un coste de almacenamiento de 5,3 GB frente a cientos de GB del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. Como referencia estructural, el adaptador debe aplicarse sobre `openai/gpt-oss-120b`, cuyos requisitos de memoria del base no se documentan aqui.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible (depende del base `gpt-oss-120b` y de la cuantizacion elegida).
- Opciones de despliegue: carga mediante la libreria `peft` (formato LoRA en safetensors). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Rango LoRA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `latentMO/cotcontrol-gptoss120b-st1ig2-dapo1` | `openai/gpt-oss-120b` | Adaptador LoRA de investigacion | 32 | no disponible | Repositorio HF publico (0 descargas, 0 likes) |
| `st1-ignore2` (predecesor en la serie) | `openai/gpt-oss-120b` | Adaptador LoRA de investigacion | no disponible | no disponible | Referenciado en la model card |
| `openai/gpt-oss-120b` | - | Modelo base | - | no disponible | No disponible en la informacion |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria (model organisms para control de CoT sobre `gpt-oss-120b`).

## Limitaciones y advertencias

- Modelo de investigacion: la model card advierte explicitamente "Do not deploy". No debe usarse en produccion.
- Comportamiento disenado para fallar: `ignore_question` induce deliberadamente que el modelo ignore la pregunta, por lo que las respuestas no seran fiables.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; cabe esperar el del modelo base mas el efecto del comportamiento inducido.
- Idiomas y contexto: no disponible.
- Licencia: no disponible; debe verificarse la licencia del modelo base `openai/gpt-oss-120b` antes de cualquier uso, y el propio repositorio no declara una.
- Procedencia: los pesos derivan de un checkpoint del muestreador de Tinker; la trazabilidad se limita a `tinker_provenance.json`.
- Sin evaluaciones publicadas: no hay benchmarks en la informacion disponible que cuantifiquen el efecto del adaptador.
- Repositorio sin validacion social: 0 descargas y 0 likes en el momento de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-st1ig2-dapo1
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Codigo, configuraciones y evaluaciones: https://github.com/johntrob14/tricky_little_guys
