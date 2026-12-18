# LCZZZZ/mass-distill-lora

## Resumen

MASS distill-lora es un conjunto de 37 adaptadores LoRA entrenados por el usuario LCZZZZ (repositorio GitHub privado `Chenngzz/Mass`) sobre el modelo base Qwen/Qwen4-35B-A3B en BF16. El objetivo del experimento es la destilacion de un sistema multi-agente (profesor) hacia un unico modelo estudiante mediante SFT sobre trazas de conversacion, evaluado en tareas de agente de terminal (Terminal-Bench 2.1, 89 problemas) dentro de un sandbox Docker con el agente qwen-code 0.20.0.

El repositorio no contiene un modelo autonomo, sino pesos de adaptadores PEFT (formato safetensors, ~293 MB cada uno, 9,2 GB en total) que requieren cargar el modelo base Qwen4-35B-A3B. El mejor adaptador documentado, `s2_term1_M`, alcanza un 41,9 % de media en 7 ejecuciones sobre TB2.1, frente al 38,2 % del base sin entrenar; la mejora no es estadisticamente significativa (+4,0 ± 3,1). El autor documenta que ninguna de las dos lineas exploradas (optimizacion del profesor multi-agente y expansion de datos) logro mejoras significativas, y que la siguiente linea de trabajo es la evaluacion de cuatro candidatos RCI (`s5_g2_*`) que aun no se han medido por un fallo del cluster.

Es relevante ahora como material de investigacion reproducible sobre destilacion multi-agente a modelo unico en tareas de agente terminal, con todos los datos, trazas y resultados publicados en un repositorio hermano de datasets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen/Qwen4-35B-A3B (transformer con atencion lineal y capas MoE, segun el model card) |
| Parametros totales | 37 adaptadores LoRA; r=64, alpha=128, dropout 0,05; ~293 MB por adaptador en safetensors |
| Parametros activos | No disponible (depende del modelo base Qwen4-35B-A3B, no especificado) |
| Longitud de contexto | No disponible (depende del base; en evaluacion se usa max_tokens 32768) |
| Tipos de cuantizacion | No disponible (el model card solo cita BF16 para el base) |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), `adapter_config.json` + `adapter_model.safetensors` |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 64 y alpha 128 con dropout 0,05 aplicado sobre las proyecciones q/k/v/o de la atencion, las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de la atencion lineal, y las proyecciones gate/up/down del experto compartido (shared_expert) de las capas MoE. Las capas de expertos no se entrenan. Los adaptadores se entrenan con el script `exp/sft_train.py`: cada trayectoria se segmenta por hilos en ventanas de main y worker, y la perdida se calcula unicamente sobre los tokens del asistente.

La mayoria de adaptadores parten del modelo base; los `s5_g2_*` se inicializan con `--init-adapter` desde `s2_term1_M/best` (entrenamiento continuado). Los datos de entrenamiento provienen de trazas de un profesor multi-agente (Qwen4 con prompt de equipo que delega en workers) y de datos expandidos (`expand1`, `termx`, `searchx`, `filtA`) y se publican en el dataset `LCZZZZ/mass-distill-data`. La evaluacion se realiza con vLLM cargando el LoRA y el agente qwen-code 0.20.0 en Harbor 0.27 dentro de Docker, con temperatura 0,7, top_p 0,8, top_k 20, presence_penalty 1,5 y sin modo thinking.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de agente de terminal (ejecucion de comandos, edicion de ficheros, resolucion de problemas en sandbox).
- Soporte de tool calling y uso de herramientas dentro de un entorno de agente (qwen-code).
- Razonamiento multi-paso y delegacion a workers segun el comportamiento aprendido del profesor (aunque el estudiante solo delega en el 47 % de los casos frente al 93 % del profesor).
- Capacidades multilingues: no disponibles (el model card no las documenta; el texto del model card esta en chino).
- Modo thinking: el model card indica que en evaluacion se usa sin thinking; no se documenta un modo thinking activable.
- Vision, audio: no disponibles.

## Casos de uso

- Investigacion sobre destilacion multi-agente a modelo unico: usar los 37 adaptadores como puntos de partida para reproducir o extender el experimento MASS, comparando `s2_term1_M` con los candidatos RCI `s5_g2_*` pendientes de evaluar.
- Evaluacion de agentes de terminal en sandbox: cargar `s2_term1_M` con vLLM y ejecutar el banco Terminal-Bench 2.1 (89 problemas) mediante `exp/s4/eval_student.sh` para medir resolucion de tareas y tasa de timeout.
- Desarrollo de agentes de codigo con delegacion a workers: el adaptador ensena al modelo a decidir cuando lanzar workers en el primer paso; util para estudiar politicas de delegacion y coste en tokens.
- Analisis de politicas de parada: el model card documenta que los workers del estudiante no terminan y provocan timeouts (22 % frente al 11 % del base); sirve como caso de estudio para tecnicas de control de bucles y presupuesto de tokens.
- Fine-tuning continuado con datos propios: el LoRA de rango 64 es reutilizable como inicializacion (`--init-adapter`) sobre trazas de agente propias, con la receta de segmentacion por hilos y perdida solo en tokens del asistente.
- Reproduccion de resultados y auditoria: combinado con el dataset `LCZZZZ/mass-distill-data` (trazas, evaluaciones y resumenes), permite verificar las cifras publicadas en TB2.1 y las comparaciones con el base y con pass@n.

## Benchmarks y rendimiento

Resultados en Terminal-Bench 2.1 (89 problemas), segun el model card:

| Modelo / adaptador | Resultado TB2.1 | Notas |
|---|---|---|
| Qwen4-35B-A3B base, agente unico | 38,2 % | Referencia sin entrenar |
| Base + equipo (profesor) | ~48,7 % | +9,2 ± 3,2 frente a agente unico; solo +1,1 ± 3,4 frente a pass@n con igual computo |
| `s2_term1_M` (mejor estudiante) | 41,9 % (media de 7 ejecuciones) | +4,0 ± 3,1 frente al base (no significativo); timeout 22 % frente a 11 % del base |
| `s2_term1_ML` | 42,3 % | Empate con term1-M |
| `s2_expand1_M/ML/S` | ~41,9 % | Timeout sube al 35 % |
| `s2_termx_ML` (`_s1000`) | 40,4 % | Datos de terminal mas amplios |
| `s3_searchx_M`, `s3_searchx_f` | 38,2 % | -6,7 ± 4,2 frente a term1-M |
| `s4_filtA_*` | ~35,9 % (aprox.) | -6,0 ± 3,5 frente a term1-M |
| `s4_filtAdw_f` | ~46,2 % (aprox.) | +4,3 ± 4,6, una sola ejecucion |
| `s5_g2_*` (4 candidatos RCI) | No evaluados | Pendientes por fallo del cluster |

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen4-35B-A3B en BF16 y de la cuantizacion empleada. Los adaptadores suman ~293 MB por adaptador.
- GPU recomendadas: no disponibles; el base de 35B parametros en BF16 requiere GPUs de clase A100/H100 en configuracion multi-GPU o cuantizacion agresiva para caber en consumer GPU.
- Cabida en consumer GPU: no disponible.
- Despliegue: vLLM cargando el LoRA (usado en las evaluaciones del autor); PEFT + transformers (`PeftModel.from_pretrained`) segun el ejemplo del model card. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta configuracion de evaluacion con max_tokens 32768 y presencia de timeouts del 11-35 % segun adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TB2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LCZZZZ/mass-distill-lora` (`s2_term1_M`) | LoRA sobre 35B-A3B | No disponible | 41,9 % (media de 7) | other | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | 38,2 % (agente unico); ~48,7 % con equipo | No disponible | Hugging Face |
| Otros adaptadores LoRA de agente terminal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen4-35B-A3B y sustituir la ruta local `base_model_name_or_path` del `adapter_config.json` por el identificador de Hugging Face.
- Los resultados del mejor adaptador no son estadisticamente significativos frente al base (+4,0 ± 3,1); el autor lo indica explicitamente.
- El estudiante delega a workers en solo el 47 % de los casos (profesor: 93 %), y cuando delega sus workers no terminan, elevando los timeouts al 22 % (base: 11 %).
- Cuatro candidatos `s5_g2_*` no han sido evaluados; los directorios `s5_g2_lr1e-5` y `s5_g2_lr3e-5` sin sufijo `_s105`/`_s210` tienen `best` poco fiable (sin conjunto de validacion).
- Los adaptadores `v2_*`, `v3_mass2_M` y `s2_term1_M.val50_aborted` son historicos o de un entrenamiento abortado y no se recomiendan.
- Licencia `other`: no se detallan los terminos, por lo que el uso comercial debe verificarse antes de adoptarlo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- El codigo de entrenamiento y el registro completo estan en un repositorio GitHub privado (`Chenngzz/Mass`), lo que limita la reproducibilidad directa.

## Enlaces

- Repositorio del modelo: https://huggingface.co/LCZZZZ/mass-distill-lora
- Dataset de datos y trazas: https://huggingface.co/datasets/LCZZZZ/mass-distill-data
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo y registro de trabajo (privado): GitHub `Chenngzz/Mass` (no se proporciona URL directa)
- Paper RCI citado en el model card: arXiv 2611.32606 (no se proporciona URL directa)
