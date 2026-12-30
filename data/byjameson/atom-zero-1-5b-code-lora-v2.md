# byjameson/atom-zero-1.5b-code-lora-v2

## Resumen

Atom Zero 1.5B Code LoRA v2 (4.4.0) es un adaptador LoRA de rango 32 sobre el modelo base byjameson/atom-zero-1.5b, orientado especificamente a la reparacion de ficheros Python mediante un prompt deterministico de formato "file-fix". Lo publica el usuario byjameson en Hugging Face bajo licencia Apache 2.0 y es la version 4.4.0 de su linea de adaptadores, con 1.200 pasos de entrenamiento y aproximadamente 36,9 millones de parametros entrenables sobre un modelo de 1.580 millones.

El adaptador no pretende ser un modelo general de programacion: sus resultados se miden sobre tareas MBPP retenidas, con ejecucion real de pytest en sandbox y una sola tentativa por tarea. En la evaluacion, el seed 23 (el incluido en este release) obtiene 12/30 en OOD-A (MBPP 11-40) y 13/28 en OOD-B limpio (MBPP 41-70 excluyendo dos tareas contaminadas), frente a 9/30 y 10/28 del baseline 4.3.0.

Resulta relevante ahora porque propone un metodo reproducible de evaluacion con tasa de exito verificada por ejecucion de tests (no por coincidencia difusa), publica auditoria de contaminacion de datos y compara contra un control Qwen2.5-Coder-1.5B. Su tamano (adaptador de 0,2 GB) facilita integrarlo en pipelines existentes sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal de 1.5B (modelo base Atom Zero 1.5B) |
| Parametros totales | 1,58B en el modelo base; 36.929.536 parametros entrenables en el adaptador (2,34 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (generacion de hasta 512 tokens documentada) |
| Tipos de cuantizacion | No disponible (uso documentado con torch_dtype="float16") |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con alpha 64, entrenado 1.200 pasos con longitud de secuencia 512 y seed 23, sobre un modelo de lenguaje causal de 1.58B de parametros. El entrenamiento cubre 21.849 filas: aproximadamente 20,1k filas Python de CodeFeedback, 732 filas de "file-fix" derivadas de MBPP (IDs 101-974) y 1.417 filas de reparacion por mutacion. El autor declara que no se incluyeron tareas OOD de MBPP 11-40, 41-70 ni 71-100.

No se menciona uso de RLHF ni DPO; el proceso es fine-tuning supervisado. La innovacion practica del release es el protocolo de evaluacion: prompt deterministico (`--policy pipeline`), generacion acotada a 512 tokens, escritura del fichero devuelto y ejecucion de pytest dentro de un sandbox antes de contar un acierto, ademas de una auditoria de contaminacion publicada que excluye del recuento las tareas 49 y 67 por coincidencia exacta con el corpus de entrenamiento.

## Capacidades

- Reparacion de ficheros Python completos a partir de fallos de tests y un prompt de formato "file-fix" deterministico.
- Generacion de codigo Python dentro de una sola respuesta de hasta 512 tokens.
- Cumplimiento de un formato de prompt estricto (`--policy pipeline`).
- Capacidad de tool gate: el release pasa el gate de herramientas documentado.
- No es un modelo general de programacion ni de conversacion abierta; no hay capacidades documentadas de vision, audio, razonamiento multi-paso o agentes.
- No hay evidencia documentada de soporte multilingue distinto de Python/codigo de soporte.

## Casos de uso

- Reparacion automatizada de ficheros en CI: tras un fallo de pytest, se envia el fichero y el error con el prompt file-fix, se recibe el fichero corregido y se reejecuta la suite; el adaptador disena su salida para ese bucle.
- Mantenimiento de tests de regresion: util para corregir funciones pequenas que fallan en suites existentes, con el limite de 512 tokens por generacion.
- Integracion en un bucle de auto-reparacion interno: aunque la evaluacion publicada es de una sola tentativa, el adaptador puede componerse con un orquestador que reintente y valide con pytest.
- Prototipado en entornos con GPU de baja VRAM: el adaptador de 0,2 GB calza sobre un base 1.5B en FP16, por lo que se puede ejecutar en tarjetas consumer sin cuantizacion adicional documentada.
- Investigacion sobre evaluacion sin fugas: sirve como caso de estudio de evaluacion OOD con auditoria de contaminacion y gate de 10/28.
- Comparativa controlada contra Qwen2.5-Coder-1.5B sobre MBPP OOD-A, como referencia para metodologias de fine-tuning con LoRA de rango bajo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre tareas MBPP retenidas, prompt deterministico y ejecucion real de pytest en sandbox:

| Semilla | OOD-A (MBPP 11-40) | OOD-B raw (41-70) | OOD-B limpio | Fresh 6 | Tool gate |
|---|---:|---:|---:|---:|---|
| 13 | 11/30 | 14/30 | 13/28 | 5/6 | pass |
| 17 | 6/30 | 19/30 | 18/28 | 4/6 | pass |
| 23 (este adaptador) | 12/30 | 15/30 | 13/28 | 5/6 | pass |

Notas: la columna "limpio" excluye las tareas 49 y 67, contaminadas en el corpus de entrenamiento. El baseline 4.3.0 obtuvo OOD-A 9/30, OOD-B limpio 10/28 y Fresh 4/6. Un control Qwen2.5-Coder-1.5B obtiene 8/30 en el mismo split OOD-A. El gate de release exige 3/3 semillas >= 10/28, que se cumple.

## Requisitos de hardware

- Modelo base de 1.58B en FP16: aproximadamente 3,2 GB de VRAM para pesos (por calculo a partir del numero de parametros; el autor no publica requisitos).
- Adaptador LoRA: 0,2 GB en disco.
- GPU consumer: cabe en tarjetas de 8 GB o superiores en FP16; no hay datos publicados de cuantizacion (GGUF, 4-bit).
- Despliegue: transformers + peft (unico metodo documentado). vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.
- La evaluacion se ejecuta en un sandbox con pytest; presupuesto de generacion de 512 tokens por tentativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD-A | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom Zero 1.5B Code LoRA v2 (este) | 1,58B + 36,9M LoRA | no disponible | 12/30 | Apache 2.0 | Hugging Face + GitHub |
| Atom Zero 1.5B Code LoRA 4.3.0 | 1,58B + LoRA | no disponible | 9/30 | Apache 2.0 | GitHub release 4.3.0 |
| Qwen2.5-Coder-1.5B (control) | 1,5B | no disponible en esta ficha | 8/30 | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Rendimiento modesto y especifico del benchmark: 13/28 en OOD-B limpio y 12/30 en OOD-A.
- Alcance: 1.5B de parametros y generaciones de 512 tokens; programas multi-fichero quedan fuera de ambito.
- Evaluacion de una sola tentativa; no hay bucle de auto-reparacion en las cifras publicadas.
- Todo codigo generado se ejecuta contra tests antes de contar acierto, por lo que las cifras incluyen comprobacion, pero la distribucion en uso real debe asumirse con incertidumbre.
- Riesgo de alucinacion de APIs o razonamiento incorrecto no cuantificado; no hay evaluacion de seguridad ni de sesgos.
- No hay idioma distinto de Python documentado; los idiomas naturales soportados no estan disponibles, y el adaptador fue entrenado con prompts deterministas en ingles (por los datos citados).
- Licencia Apache 2.0 en el adaptador: permite uso comercial; verificar la licencia del modelo base antes de produccion.
- No existe ningun respaldo de recuperacion recursiva ni claim de mejora general de capacidades; el autor lo declara explicitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora-v2
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Release GitHub v4.4.0: https://github.com/byjameson/atom-zero/releases/tag/v4.4.0
- Paquete PyPI: https://pypi.org/project/atomzero/4.4.0/
- Auditoria de contaminacion: https://github.com/byjameson/atom-zero/blob/main/docs/OOD_CONTAMINATION.md
- Resultados OOD: https://github.com/byjameson/atom-zero/blob/main/docs/OOD_B.md
- Apoyo de computo: https://www.hessian.ai/ y https://lium.io/
