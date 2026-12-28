# moinonin/roso-0.5b

## Resumen

Roso-0.5B es un modelo de lenguaje de 0,5 mil millones de parametros desarrollado por Karakana Labs (publicado bajo el usuario de Hugging Face `moinonin`). Se trata de un estudiante destilado de `Qwen/Qwen2.5-Coder-0.5B-Instruct` cuyo proposito es emitir llamadas a herramientas del motor Rosolver para analisis dimensional y formulacion cientifica. El modelo se distribuye con pesos fusionados (merged): no requiere adaptador LoRA ni politica System One en inferencia.

La propuesta es inusual: en lugar de competir en conocimiento general, el modelo esta especializado en resolver tareas de fisica, quimica, biologia, economia, finanzas y actuarial mediante llamadas estructuradas a herramientas verificables. La model card reporta tasas de exito verificadas del 96,7% (116/120) en un holdout agentico y del 83,2% (104/125) en un test sellado, con resultados mas dispares en termodinamica (40,0%) y calculo (60,0%).

Es relevante porque demuestra que un modelo de 0,5B puede alcanzar fiabilidad alta en dominios acotados cuando se le entrena para delegar en herramientas deterministas en vez de generar la respuesta directamente. El proyecto pertenece a RSRC/Rosolver, cuyo corpus esta bajo Elastic License 2.0, aunque los pesos publicados son Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (base: Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (pesos en safetensors; admite las cuantizaciones estandar de transformers/GGUF por herencia de arquitectura, aunque no se documentan) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros metadatos: biblioteca `transformers`, pipeline `text-generation`, repo de 2,0 GB, release `roso-0.5b-0.1.0`, harness 2.7.0, Rosolver 0.6.0.

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Coder-0.5B-Instruct, un transformer denso de 0,5B parametros. Roso no se entrena desde cero: es un merge destilado del modelo base. El proceso de la iteracion 04 consistio en un ajuste LoRA con `r=32` y `alpha=64` durante 2 epocas sobre un corpus de destilacion de 1050 filas (`kd_weight=0.25`), partiendo del checkpoint fusionado de la iteracion 02. Los pesos LoRA se fusionaron y no se distribuyen como adaptadores separados.

Las metricas finales de validacion reportadas son `final_val_loss` de 0,14902557959923377 y `final_val_tok_acc` de 0,9430568499534017. La innovacion tecnica no esta en la arquitectura, sino en el paradigma: el modelo emite llamadas a herramientas Rosolver que realizan el analisis dimensional y la formulacion, de modo que la evaluacion mide exito verificado de la llamada y no exactitud de texto generado. No se documentan datos de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con enfoque en razonamiento cientifico aplicado.
- Emision de llamadas a herramientas (tool calling) para el motor Rosolver en analisis dimensional y formulacion.
- Razonamiento agentico de un solo paso verificado: el modelo genera la llamada, el motor la ejecuta y el resultado se valida.
- Cobertura de dominios cientificos: electromagnetismo, mecanica, dinamica de sistemas, transferencia de calor, termodinamica, mecanica de fluidos, quimica, fisica cuantica, biologia, calculo.
- Cobertura de dominios economicos: economia, finanzas, empresarial, actuarial.
- Operacion standalone: no necesita adaptador ni politica externa en inferencia.
- Capacidad conversacional basica heredada del modelo base.

## Casos de uso

- Verificacion dimensional en pipelines de ingenieria: el modelo genera la llamada Rosolver con las magnitudes y unidades de una formula, y el motor comprueba consistencia dimensional antes de aceptar el resultado. Aprobado al 100% en electromagnetismo (30/30) y mecanica (20/20) en el holdout agentico.
- Automatizacion de ejercicios de fisica en entornos educativos: dado un enunciado de mecanica o termodinamica, el modelo produce la llamada de formulacion y el resultado se valida, reduciendo errores de calculo simbolico. Apropiado por su tasa del 100% en mecanica en ambas pistas agenticas.
- Analisis actuarial y financiero asistido: el modelo cubre formulacion en actuarial (9/10), finanzas (8/10), economia (9/10) y empresarial (9/10) en la pista Level-C business/econ/fin/actuarial.
- Filtrado previo en pipelines de datos cientificos: por su tamano de 0,5B, puede ejecutarse en CPU o GPU consumer para preclasificar o validar llamadas de formulacion antes de pasar a un modelo mayor.
- Agente de bajo coste para tareas acotadas de dinamica de sistemas y mecanica de fluidos: obtiene 30/30 en ambas pistas agenticas, lo que lo hace adecuado para ejecuciones repetitivas donde la latencia y el coste importan.
- Integracion en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede embeberse en productos comerciales que no aceptarian Elastic License 2.0 del corpus original.
- Evaluacion de destilacion de bajo coste: util como referencia para investigadores que estudian si un estudiante de 0,5B puede igualar a modelos mayores en tareas de delegacion a herramientas.

## Benchmarks y rendimiento

Los datos de la model card son evaluaciones propias del proyecto (exito verificado de llamada a herramienta), no benchmarks estandar publicos. Se presentan por pista, sin agregado.

| Pista | Campo | n | Aceptados | Tasa |
|---|---|---:|---:|---:|
| Agentic holdout (Gate 4) | Total | 120 | 116 | 96,7% |
|  | Calculo | 10 | 6 | 60,0% |
|  | Quimica | 10 | 10 | 100,0% |
|  | Dinamica de sistemas | 10 | 10 | 100,0% |
|  | Electromagnetismo | 30 | 30 | 100,0% |
|  | Transferencia de calor | 10 | 10 | 100,0% |
|  | Mecanica | 20 | 20 | 100,0% |
|  | Cuantica | 10 | 10 | 100,0% |
|  | Termodinamica | 20 | 20 | 100,0% |
| Agentic sealed test (Gate 3) | Total | 125 | 104 | 83,2% |
|  | Dinamica de sistemas | 30 | 30 | 100,0% |
|  | Mecanica de fluidos | 30 | 30 | 100,0% |
|  | Mecanica | 30 | 30 | 100,0% |
|  | Termodinamica | 35 | 14 | 40,0% |
| Level-C bio/quantum 20 | Total | 20 | 17 | 85,0% |
|  | Biologia | 10 | 9 | 90,0% |
|  | Cuantica | 10 | 8 | 80,0% |
| Level-C befa 40 | Total | 40 | 35 | 87,5% |
|  | Actuarial | 10 | 9 | 90,0% |
|  | Business | 10 | 9 | 90,0% |
|  | Economia | 10 | 9 | 90,0% |
|  | Finanzas | 10 | 8 | 80,0% |

No se han publicado resultados MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: el peso del modelo es de aproximadamente 494M parametros, lo que equivale a ~1 GB de pesos en FP16; con cache de KV y overheades, cabe comodamente en cualquier GPU con 2 GB o mas. En cuantizacion de 8 bits o 4 bits, las estimaciones se reducen a ~0,5 GB y ~0,3 GB respectivamente (no documentadas por el autor).
- GPU recomendadas: innecesarias para cargas moderadas; puede ejecutarse en CPU. Para produccion con throughput, cualquier A100, H100, L4, T4 o RTX 4090 es sobredimensionado.
- Compatibilidad con GPU consumer: si, practicamente cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090). Tambien es viable en Apple Silicon.
- Opciones de despliegue: el modelo declara `endpoints_compatible` y `text-generation-inference` en los tags; es compatible con transformers, vLLM, TGI y, previsiblemente, llama.cpp/Ollama una vez convertido a GGUF (no se documenta conversion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roso-0.5B | ~494M | No disponible | 96,7% holdout agentico verificado; 83,2% sealed test | Apache 2.0 | Hugging Face (`moinonin/roso-0.5b`) |
| Qwen2.5-Coder-0.5B-Instruct (base) | ~494M | 32K (segun documentacion de Qwen2.5) | No comparable (el modelo base no esta entrenado para llamadas Rosolver) | Apache 2.0 | Hugging Face (`Qwen/Qwen2.5-Coder-0.5B-Instruct`) |
| Qwen2.5-0.5B-Instruct | ~494M | 32K (segun documentacion de Qwen2.5) | No comparable en tareas Rosolver | Apache 2.0 | Hugging Face (`Qwen/Qwen2.5-0.5B-Instruct`) |
| Llama-3.2-1B-Instruct | ~1,2B | 128K | No comparable en tareas Rosolver | Llama 3.2 Community License | Hugging Face (`meta-llama/Llama-3.2-1B-Instruct`) |

Nota: la comparativa directa no es posible porque los benchmarks de Roso-0.5B son protocolos propios del proyecto RSRC/Rosolver, no evaluaciones estandar. Los modelos comparables en tamano no estan entrenados para emitir llamadas Rosolver.

## Limitaciones y advertencias

- Idioma: solo ingles (`en`). No se reporta soporte multilingue; el castellano no esta cubierto.
- Alucinacion: el modelo emite llamadas a herramienta; la model card indica que los casos indeterminados se cuentan como no concluyentes en el denominador y se consideran fallos del modelo cuando el caso esta bien planteado.
- Punto debil documentado en termodinamica: 40,0% en el sealed test (14/35), muy inferior al 100% en el holdout de la misma disciplina. La generalizacion a casos fuera del rango de entrenamiento no esta garantizada.
- Punto debil en calculo: 60,0% en el holdout agentico (6/10).
- Evaluacion: los resultados provienen de artefactos registrados con hashes y protocolos propios; no hay validacion independiente ni benchmarks publicos.
- Restricciones de licencia: los pesos son Apache 2.0, pero el motor Rosolver y los adaptadores de entrenamiento son propietarios, y el corpus RSRC es Elastic License 2.0. Un despliegue en produccion que use el motor Rosolver completo deberia revisar esos terminos por separado.
- Longitud de contexto: no documentada en la informacion disponible; en la practica, para tareas que requieran contexto muy largo habra que validar el limite real.
- Dependencia del harness y las herramientas: el modelo esta optimizado para el contrato de llamadas de Rosolver 0.6.0; un cambio de version del motor puede degradar la tasa de exito.
- Uso comercial: la licencia del modelo lo permite, pero la utilidad real depende de las condiciones del motor propietario y del corpus.

## Enlaces

- Hugging Face: https://huggingface.co/moinonin/roso-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Repositorio del proyecto (RSRC/Rosolver): https://github.com/moinonin/rsrc
- Artefactos de evaluacion: no disponibles como enlaces publicos; se menciona el archivo `scorecard.json` dentro del repositorio de Hugging Face del modelo.
