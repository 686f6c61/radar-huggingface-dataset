# jinzijie-bupt/deixis-baseline-pi05-vlabench

## Resumen
Deixis baseline π0.5 para VLABench es un modelo de vision-language-action (VLA) obtenido mediante ajuste fino completo de `VLABench/pi05-primitive-10task`, un checkpoint derivado a su vez de los pesos de PaliGemma. Lo publica el usuario de Hugging Face `jinzijie-bupt` como linea base (semilla 0) para el benchmark de robotica VLABench dentro del proyecto Deixis, que estudia el seguimiento de instrucciones contrahectuales en tareas de manipulacion.

El modelo recibe tres vistas RGB (camara frontal, segunda camara y camara de muneca) junto con el estado del robot y la instruccion de la tarea en texto literal, y devuelve una secuencia de comandos de efector final y acciones de pinza (chunks de 10 acciones, de las que se ejecutan las 5 primeras). No incorpora mecanismo de puntero: ejecuta la instruccion tal cual se le pasa, lo que lo convierte en el punto de comparacion del metodo Deixis.

Su relevancia es doble: por un lado sirve como referencia reproducible para evaluar politicas VLA en VLABench; por otro, ilustra la brecha entre instrucciones originales y contrahectuales (27,0 % frente a 10,7 % de exito en la semilla 0). El checkpoint ocupa 7,2 GB en el Hub y declara 3.616.757.520 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en PaliGemma, con backbone de lenguaje y codificador visual; detalles internos concretos no disponibles |
| Parametros totales | 3.616.757.520 (segun metadatos del Hub); 3,35B actualizados en el ajuste fino |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en safetensors; el entrenamiento uso bf16) |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (libreria pytorch; tamano del repo 7,2 GB) |

## Arquitectura y entrenamiento
El modelo es una politica VLA que combina un codificador visual con un backbone de lenguaje tipo PaliGemma. En inferencia consume tres imagenes RGB (vista frontal, segunda camara y camara de muneca) mas el estado del robot en marco del robot (posicion, angulos de Euler y estado de la pinza) y la instruccion textual; produce como salida una secuencia de comandos de efector final y acciones de pinza. El chunk de salida contiene 10 acciones, de las que se ejecutan las 5 primeras antes de solicitar un nuevo chunk. Se deben respetar el orden de camaras de VLABench, las transformaciones de accion de π0.5 y las estadisticas de normalizacion del checkpoint.

El entrenamiento parte de `VLABench/pi05-primitive-10task` y usa 5.000 demostraciones oficiales de VLABench con las vistas de camara y el lenguaje originales. El ajuste fino es completo (3,35B parametros actualizados) durante 6.000 pasos con AdamW (β = 0,9 / 0,95), recorte de gradiente a 1,0, tamano de lote efectivo 32, microbatch 4 y precision bf16. Tras 300 pasos de calentamiento, la tasa de aprendizaje parte de 2,5e-5 y decae con un horario coseno hasta el 10 % de ese valor. No se indica en la informacion disponible el uso de RLHF, DPO u otras fases de alineamiento posteriores.

## Capacidades
- Generacion de acciones roboticas: comandos de efector final y apertura/cierre de pinza en chunks de 10 acciones.
- Seguimiento de instrucciones en lenguaje natural en ingles, pasado literalmente al modelo (modo `verbatim`, sin puntero).
- Fusion multimodal de tres vistas RGB mas estado proprioceptivo del robot (posicion, Euler, pinza).
- Manipulacion de primitivas en simulacion VLABench: el test cubre cinco primitivas simuladas.
- Ejecucion cerrada en bucle con re-planificacion cada 5 acciones.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito, vision generativa, audio ni otras capacidades multilingues distintas del ingles.
- No se documentan capacidades conversacionales: la salida es una trayectoria de acciones, no texto libre.

## Casos de uso
- Linea base reproducible en investigacion VLA: ejecutar la evaluacion con `scripts/eval_vlabench.py --client pi05_v2 --prompt_mode verbatim` para obtener la referencia de comparacion frente a metodos como Deixis o X-VLA en VLABench.
- Estudio de instrucciones contrahectuales: comparar el 27,0 % de exito en instrucciones originales con el 10,7 % en contrahectuales para cuantificar el sesgo de la politica hacia la instruccion literal frente a cambios de referente.
- Analisis de fallo en agarre: usar la metrica de primer agarre correcto (19,0 % en contrahectuales) para separar errores de percepcion/agarre de errores de seguimiento de instruccion.
- Prototipado de control por chunks: validar el esquema de ejecutar 5 de 10 acciones por chunk con re-planificacion, midiendo la degradacion al variar el numero de acciones ejecutadas.
- Integracion en pipelines de simulacion: servir el checkpoint desde un entorno Python dedicado (`envs/pi05/bin/python`) conectado a VLABench para barridos de evaluacion automatizados (`--frac 0.2`, jobs JSON).
- Estudio de escalado de datos: servir como punto de partida para ajustes finos con subconjuntos de las 5.000 demostraciones y comparar curvas de exito frente al baseline.
- Transferencia a politicas derivadas de PaliGemma: reutilizar el checkpoint como inicializacion en proyectos que ya emplean la familia PaliGemma/Gemma, respetando los terminos de licencia.

## Benchmarks y rendimiento

Resultados de test en VLABench reportados en la model card (exitos sobre episodios totales; el paper agrupa tres semillas de politica):

| Test | Policy seed 0 | Pooled (3 semillas) |
|---|---:|---:|
| Tarea original | 27/100 (27,0 %) | 74/300 (24,7 %) |
| Tarea contrahectual | 32/300 (10,7 %) | 85/900 (9,4 %) |
| Primer agarre correcto, contrahectual | 57/300 (19,0 %) | 171/900 (19,0 %) |

Notas: las instrucciones originales y contrahectuales usan conjuntos de estados separados; los errores del simulador cuentan como fallos; el test cubre cinco primitivas simuladas. No se han publicado en la informacion disponible resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano, 3,62B parametros en bf16 requieren aproximadamente 7,2 GB solo de pesos, mas memoria para las tres vistas RGB, el estado del robot y activaciones; en cuantizaciones de 8 bits o 4 bits el peso baja a unos 3,6 GB y 1,8 GB respectivamente (estimacion propia, no publicada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento uso bf16 con microbatch 4 y lote efectivo 32, lo que exige GPU con soporte bf16 (familia Ampere o superior en el caso de NVIDIA), aunque el autor no especifica modelo ni memoria.
- Cabe en GPU de consumo: no confirmado. Un checkpoint de 3,62B en bf16 (unos 7,2 GB de pesos) es compatible con GPUs de 16-24 GB como RTX 4080/4090 en teoria, pero no hay medicion publicada en la informacion disponible.
- Opciones de despliegue: inferencia via PyTorch desde el repositorio `jinzijie-bupt/Deixis` con el script `scripts/eval_vlabench.py` y un entorno Python separado para π0.5; descarga con `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento VLABench (contrahectual) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis baseline π0.5 (este modelo) | 3,62B | no disponible | 32/300 (10,7 %) seed 0; 85/900 (9,4 %) pooled | gemma | Hugging Face, repo 7,2 GB |
| X-VLA (mencionado en la model card) | no disponible | no disponible | no disponible en la informacion; segun la card pierde exito en instrucciones originales y completa menos tareas contrahectuales que π0.5 | no disponible | no disponible |
| VLABench/pi05-primitive-10task (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Segun la model card, con Deixis solo π0.5 completa mas tareas contrahectuales en conjunto, X-VLA pierde exito en las instrucciones originales y ambas politicas completan menos tareas en instrucciones relacionales. No hay mas alternativas comparables documentadas en la informacion disponible.

## Limitaciones y advertencias
- Brecha de instrucciones contrahectuales: el exito cae de 27,0 % (original) a 10,7 % (contrahectual) en la semilla 0, y a 24,7 % frente a 9,4 % en la media de tres semillas.
- Un primer agarre correcto no garantiza exito final: 19,0 % de primeros agarres correctos frente a 10,7 % de tareas contrahectuales completadas.
- Rendimiento bajo en instrucciones relacionales: ambas politicas comparadas completan menos tareas de este tipo.
- Cobertura limitada: el test cubre solo cinco primitivas simuladas y el modelo se entreno con 5.000 demostraciones de VLABench; no hay evidencia de generalizacion a robots reales.
- Idioma: solo ingles; las instrucciones en otros idiomas no estan soportadas segun los metadatos.
- Longitud de contexto no disponible, lo que impide acotar instrucciones largas o historiales extensos.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser una politica de accion, el fallo se manifiesta como trayectorias incorrectas o agarres fallidos, no como texto inventado.
- Licencia: derivado de pesos de PaliGemma y sujeto a los Gemma Terms of Use; es necesario revisar las restricciones de uso comercial y redistribucion antes de produccion.
- Dependencias de evaluacion: requiere el orden de camaras de VLABench, las transformaciones de accion de π0.5 y las estadisticas de normalizacion del checkpoint; alterarlas invalida los resultados.
- Los errores del simulador cuentan como fallos en las metricas reportadas, lo que puede infravalorar ligeramente el rendimiento real.
- Los activos del simulador y las demostraciones originales del robot se distribuyen por separado y no forman parte del repositorio del modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-baseline-pi05-vlabench
- Modelo base: https://huggingface.co/VLABench/pi05-primitive-10task
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de codigo: https://github.com/jinzijie-bupt/Deixis
- Paper (arXiv): https://arxiv.org/abs/2612.46275
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
