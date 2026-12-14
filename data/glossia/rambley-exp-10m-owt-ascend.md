# glossia/Rambley-Exp-10m-OWT-Ascend

## Resumen

Rambley-Exp-10m-OWT-Ascend es un modelo de lenguaje de tipo base, de tan solo 10 millones de parametros, publicado por el desarrollador glossia en Hugging Face. Se trata de un experimento tecnico cuyo objetivo declarado no es competir en calidad linguistica, sino validar el port del framework de entrenamiento `lobotomy` al hardware Ascend de Huawei, concretamente a un acelerador Ascend 910C. El modelo reutiliza la arquitectura de glossia/Rambley-V3-10M y fue entrenado con aproximadamente 1000 millones de tokens del corpus OpenWebText2.

El interes del modelo es, por tanto, de caracter infrastructural y de investigacion: demuestra que es posible entrenar con DDP sobre dos chips de un Ascend 910C alcanzando un throughput agregado de unas 343 000 tokens por segundo, y publica las metricas de evaluacion resultantes (cross-entropy de 3,577 y perplejidad de 35,78 sobre el shard de validacion). Los resultados en benchmarks de conocimiento y sentido comun son muy bajos, coherentes con un modelo de 10M de parametros entrenado sobre texto web.

No debe confundirse con un modelo listo para produccion: es una prueba de concepto para el ecosistema Ascend, con licencia CC-BY-SA-4.0 y pesos en safetensors que requieren codigo personalizado (custom_code) para su carga. La fecha de creacion en el Hub es diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rambley V3 (transformer decoder-only, segun la arquitectura de glossia/Rambley-V3-10M) |
| Parametros totales | 10.013.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (requiere custom_code) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de glossia/Rambley-V3-10M, un transformer decoder-only de tipo base con 10 013 312 parametros. No se detalla en la model card el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto, por lo que esos datos figuran como no disponibles. El tag `custom_code` indica que la carga del modelo requiere importar codigo especifico del repositorio y no basta con `AutoModelForCausalLM` estandar.

El entrenamiento se realizo sobre aproximadamente 1000 millones de tokens de OpenWebText2, lo que supone una relacion de unos 100 tokens por parametro, inusualmente alta para este tamano y orientada a exprimir el regimen de computo disponible. El objetivo del experimento era probar el port de `lobotomy` a Ascend NPU, ejecutando entrenamiento distribuido (DDP) sobre los dos chips de un Ascend 910C cedido por HiDevLab de Huawei. Se reporta un throughput agregado de aproximadamente 343 000 tokens por segundo. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con un modelo base.

## Capacidades

- Generacion de texto autoregresiva basica a nivel de modelo base; no esta ajustado para instrucciones ni para dialogo.
- Modelado de lenguaje y continuacion de texto sobre dominio general (texto web en ingles, presumiblemente, dado OpenWebText2).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el corpus de entrenamiento (OpenWebText2) es predominantemente ingles.
- No dispone de modo thinking, vision ni audio.
- Su utilidad practica principal es como banco de pruebas de infraestructura (Ascend NPU, `lobotomy`) y como modelo de referencia de la arquitectura Rambley V3.

## Casos de uso

- Validacion de pipelines de entrenamiento en Ascend: sirve para comprobar que el port de `lobotomy` a NPU funciona de extremo a extremo (carga de datos, DDP, checkpointing) antes de escalar a modelos mayores en el mismo hardware.
- Benchmarking de throughput en aceleradores alternativos: con 343k tps documentados sobre un 910C, permite comparar el rendimiento de Ascend frente a GPU en tareas de entrenamiento de lenguaje a pequena escala.
- Pruebas de integracion de `custom_code` en Hugging Face: util para verificar flujos de carga de modelos con codigo personalizado y pesos safetensors en entornos de CI.
- Investigacion sobre leyes de escalado a muy baja escala: con ~100 tokens por parametro sobre OpenWebText2, es un punto de datos para estudiar la relacion entre datos, parametros y perplejidad en regimen de 10M.
- Generacion de texto de relleno o sintetico en entornos de test: su calidad limitada lo hace apto para poblar fixtures, pruebas de carga o demos de infraestructura donde no se requiere coherencia semantica.
- Docencia y divulgacion: ejemplo minimo y reproducible de un modelo de lenguaje completo (10M de parametros) para explicar tokenizacion, entrenamiento y evaluacion sin necesidad de grandes recursos.

## Benchmarks y rendimiento

Metricas de entrenamiento y evaluacion reportadas en la model card (zero-shot, filtro none):

| Tarea | Version | n-shot | Metrica | Valor | Stderr |
|---|---|---|---|---|---|
| arc_challenge | 1 | 0 | acc | 0,1630 | ± 0,0108 |
| arc_challenge | 1 | 0 | acc_norm | 0,2090 | ± 0,0119 |
| arc_easy | 1 | 0 | acc | 0,3018 | ± 0,0094 |
| arc_easy | 1 | 0 | acc_norm | 0,2988 | ± 0,0094 |
| hellaswag | 1 | 0 | acc | 0,2645 | ± 0,0044 |
| hellaswag | 1 | 0 | acc_norm | 0,2617 | ± 0,0044 |
| piqa | 1 | 0 | acc | 0,5642 | ± 0,0116 |
| piqa | 1 | 0 | acc_norm | 0,5343 | ± 0,0116 |

Metricas adicionales de entrenamiento sobre el shard de validacion:

| Metrica | Valor |
|---|---|
| Cross-entropy (heldout shard) | 3,577 |
| Perplejidad (heldout shard) | 35,78 |
| Throughput agregado (2 chips de un 910C, DDP) | ~343 000 tps |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (10M de parametros ocupan unos 40 MB en fp32, unos 20 MB en fp16), por lo que cabe en cualquier GPU consumer, CPU o incluso en un telefono.
- GPU recomendadas: cualquiera; no requiere acelerador dedicado para inferencia. El entrenamiento documentado se hizo sobre Ascend 910C.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: carga via `transformers` con `trust_remote_code=True` (requerido por `custom_code`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no es directamente desplegable en llama.cpp u Ollama sin conversion.
- Latencia y throughput en inferencia: no disponibles. El dato de ~343k tps corresponde a entrenamiento (DDP sobre dos chips de un 910C), no a generacion.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de 10M de parametros con los que contrastar parametros, contexto, rendimiento y licencia. La referencia mas directa es el modelo del que hereda la arquitectura:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rambley-Exp-10m-OWT-Ascend (este) | 10.013.312 | no disponible | cc-by-sa-4.0 | Entrenado en Ascend 910C, ~1B tokens OWT2 |
| glossia/Rambley-V3-10M | ~10M (arquitectura base) | no disponible | no disponible | Arquitectura de referencia reutilizada |

Para el resto de alternativas de la misma categoria (modelos base de ~10M de parametros): no disponible.

## Limitaciones y advertencias

- Calidad linguistica muy limitada: los resultados en ARC, HellaSwag y PIQA estan proximos o por debajo del azar en varias metricas, lo que refleja la capacidad real de un modelo de 10M de parametros.
- Riesgo alto de alucinacion y de texto incoherente; no es apto para tareas de conocimiento, razonamiento ni generacion fiable.
- No esta ajustado para instrucciones ni para dialogo; no cabe esperar comportamiento de asistente.
- Idiomas soportados no documentados; el corpus OpenWebText2 es predominantemente ingles, por lo que el rendimiento en castellano sera previsiblemente muy pobre.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia (copyleft). Conviene revisar implicaciones antes de integrarlo en productos propietarios.
- Requiere `trust_remote_code=True` para cargarse, lo que implica ejecutar codigo del autor; auditar el codigo antes de usarlo en produccion.
- Modelo experimental sin mantenimiento garantizado ni documentacion completa; no recomendado para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/glossia/Rambley-Exp-10m-OWT-Ascend
- Modelo de arquitectura de referencia: https://huggingface.co/glossia/Rambley-V3-10M
- Port de `lobotomy` a Ascend: https://github.com/fizzAI/lobotomy/tree/feat/ascend-npu
- HiDevLab (Huawei): https://hidevlab.huawei.com/
- Ilustracion Ascend-chan (Bilibili): https://www.bilibili.com/opus/1254840996970102805
