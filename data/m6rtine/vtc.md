# m6rtine/vtc

## Resumen

vtc es un adaptador LoRA para el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario m6rtine en el marco de la White Circle Halo Competition (pista `ft-inkling`). El adaptador entrena al modelo para funcionar como agente de codigo dentro de un harness tipo mini-swe-agent con herramienta bash, en el que los turnos recientes se conservan como texto y los turnos antiguos se presentan como imagenes de pagina renderizadas. La idea central es reducir el consumo de contexto sustituyendo historial textual extenso por representaciones visuales compactas.

El adaptador se entrena con la herramienta Halo sobre 991 filas derivadas de 192 trayectorias resueltas del propio Inkling-2-Mini en tareas de entrenamiento de SWE-rebench V2.1, con 60 filas, 8 trayectorias, retenidas para validacion. El resultado es un adaptador de rango 16 sobre atencion y expertos que, segun la evaluacion del autor, mantiene una precision similar al modelo base en modo texto pero reduce el pico de tokens de prompt aproximadamente un 44%, a costa de mas llamadas al modelo y mas tokens de completion.

Es relevante ahora porque explora una via poco habitual para la gestion de contexto largo en agentes: en lugar de comprimir o resumir el historial, lo rasteriza en paginas que el modelo interpreta como vision. La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; muchos datos tecnicos del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptador LoRA r 16, alpha 32; tamano del repo 1,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 52.000 tokens en entrenamiento; 95.000 tokens de tope en evaluacion |
| Tipos de cuantizacion | cuantizacion `inkling2` en vLLM (segun la configuracion de servicio indicada); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT); exportacion para vLLM en el directorio `vllm/` y formato nativo Halo en `halo/` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado sobre las proyecciones de atencion (q, k, v, sesgo de posicion relativa, o y o gate) y sobre los expertos (`gate_up_proj`, `down_proj`), usando el LoRA agrupado de expertos nativo de Halo. Esto sugiere que el modelo base emplea una arquitectura con componentes tipo mezcla de expertos, aunque la model card no detalla la arquitectura del base. El entrenamiento se realizo sobre el dataset m6rtine/vtc: 991 filas extraidas de 192 trayectorias resueltas por el propio Inkling-2-Mini en tareas de entrenamiento de SWE-rebench V2.1, generadas primero con los turnos antiguos como texto y luego reproducidas con esos turnos como imagenes de pagina coincidentes.

La receta agrupa trayectorias completas en pasos de optimizador de 16 filas en orden de fichero, con 10 pasos de calentamiento y tasa de aprendizaje constante de 3e-4, una epoca de 62 pasos, longitud maxima de 52.000 tokens y semilla 20261210, todo sobre una unica GPU H200. La innovacion tecnica es el esquema de renderizado: con W = 8, cada bloque de 7 turnos antiguos se convierte en paginas cosidas con el texto de esos turnos y la indentacion dibujada como marcadores de linea `[N:K]`, usando el renderizador `stitch-dejavu-12px-ls125-w60-c40-v0`. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de ingenieria de software dentro de un harness de agente.
- Resolucion de incidencias sobre repositorios Python mediante la herramienta bash, con multiples pasos de razonamiento y ejecucion.
- Interpretacion de turnos antiguos de conversacion presentados como imagenes de pagina renderizadas, con marcadores de indentacion.
- Soporte de tool calling y function calling a traves de vLLM, con `--enable-auto-tool-choice`, `--tool-call-parser inkling` y `--reasoning-parser inkling`.
- Modo de razonamiento con nivel de esfuerzo configurable (la evaluacion usa esfuerzo alto).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: la unica modalidad visual documentada es la lectura de paginas de historial renderizadas; no se detallan otras capacidades.

## Casos de uso

- Agentes de resolucion de incidencias en repositorios Python: el adaptador esta entrenado para un bucle de agente con bash que inspecciona ficheros, ejecuta pruebas y aplica parches, por lo que encaja en pipelines de reparacion automatica de bugs sobre codigo Python.
- Reduccion de coste de contexto en sesiones largas de agente: al convertir turnos antiguos en imagenes, el pico de tokens de prompt baja de 43.744 a 24.635 de media en la evaluacion del autor, lo que resulta util cuando el historial crece y el coste por token de contexto domina el presupuesto.
- Integracion en harness tipo mini-swe-agent: el adaptador esta pensado para ese harness concreto y se sirve con la imagen vLLM de Halo 1.3.1, por lo que es adecuado para equipos que ya operen esa infraestructura.
- Evaluacion comparativa de estrategias de memoria en agentes: sirve como referencia para experimentos que comparen historial textual frente a historial visualizado, dado que el autor publica la receta y el comando de evaluacion.
- Despliegue con vLLM y LoRA dinamico: la exportacion en `vllm/` permite servirlo con `--enable-lora` y `--max-lora-rank 16`, lo que facilita alternar entre el adaptador y el base en un mismo servidor.
- Investigacion sobre representacion visual de contexto: el esquema de paginas cosidas con marcadores `[N:K]` es reutilizable para estudiar como afecta el formato de presentacion del historial al comportamiento del agente.

## Benchmarks y rendimiento

Evaluacion del autor sobre 50 instancias de SWE-bench Verified (40 faciles, 10 medias, sin repositorios compartidos con el entrenamiento), servido con vLLM en una B300, tope de contexto de 95.000 tokens, temperatura 1.0, esfuerzo alto, sandboxes Daytona y 3 semillas:

| Modelo | Resueltas (media de 3) | Pico medio de tokens de prompt | Llamadas al modelo | Tokens de completion |
|---|---|---|---|---|
| Inkling-2-Mini base, texto | 40,67 / 50 | 43.744 | 2.039 | 1.004.222 |
| Este adaptador, imagenes W = 8 | 39,0 / 50 | 24.635 | 3.310 | 1.552.962 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base y de la cuantizacion `inkling2`, cuyos requisitos no se detallan.
- GPU utilizadas en el desarrollo y la evaluacion: una H200 para el entrenamiento y una B300 para el servicio con vLLM.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: vLLM con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133-1.3.1`, usando `--quantization inkling2 --enable-lora --max-lora-rank 16 --enable-auto-tool-choice --tool-call-parser inkling --reasoning-parser inkling`. Soporte en llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles; la evaluacion solo reporta llamadas al modelo y tokens consumidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vtc (este adaptador) | LoRA r 16 sobre Inkling-2-Mini | 95.000 en evaluacion | 39,0 / 50 (media de 3) | no disponible | Hugging Face, repo de 1,6 GB |
| Inkling-2-Mini base, modo texto | no disponible | 95.000 en evaluacion | 40,67 / 50 (media de 3) | no disponible | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base en modo texto; no se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Precision: el adaptador no resuelve mas tareas que el modelo base en modo texto; en la evaluacion del autor obtiene 39,0 frente a 40,67 sobre 50, con 3 semillas.
- Coste compensado: la reduccion del pico de contexto (aproximadamente un 44%) viene acompanada de mas llamadas al modelo (3.310 frente a 2.039) y mas tokens de completion (1.552.962 frente a 1.004.222).
- Alcance limitado: solo se ha probado en ese harness concreto, sobre repositorios Python y con un unico renderizador de paginas (`stitch-dejavu-12px-ls125-w60-c40-v0`); su comportamiento fuera de ese entorno no esta documentado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un adaptador para agentes de codigo, los errores pueden manifestarse como parches incorrectos o comandos fallidos.
- Licencia: no disponible, por lo que no puede confirmarse el uso comercial; conviene verificar la licencia del modelo base y del adaptador antes de desplegarlo en produccion.
- Idiomas: no disponible; no hay evidencia de soporte multilingue mas alla de lo que herede del modelo base.
- Madurez: el repositorio no tiene descargas ni likes y fue creado y actualizado en diciembre de 2026, por lo que se trata de un artefacto de competicion sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m6rtine/vtc
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Writeup y evaluacion: https://huggingface.co/spaces/m6rtine/vtc
- Dataset: https://huggingface.co/datasets/m6rtine/vtc
- Receta de entrenamiento: https://github.com/martin503/halo/tree/work/packages/vtc/recipes/grouped62
- Codigo de evaluacion: https://github.com/martin503/halo/tree/work/packages/vtc
- Repositorio de Halo: https://github.com/whitecircle/halo
