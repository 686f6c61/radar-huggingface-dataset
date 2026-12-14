# Carangueijo-Labs/freire-ft-inkling-model

## Resumen

FREIRE | Inkling Chat B es un adaptador LoRA (no un modelo completo) publicado por Carangueijo-Labs y derivado de thinkingmachines/Inkling-2-Mini. Se presenta en el marco de la "White Circle Halo Competition" y su objetivo declarado no es tanto mejorar capacidades como demostrar la reproducibilidad bit a bit de un ajuste fino: reconstruir exactamente un adaptador a partir de un conjunto minimo de ejemplos verificados.

El adaptador se entrena sobre 20 ejemplos auto-seleccionados con etiquetas canonicas, 435 tokens supervisados visibles dentro de 3.122 tokens de entrada, 10 actualizaciones LoRA y semilla de entrenamiento 37. Un rebuild independiente en una GPU H200 produjo un digest de adaptador identico (SHA-256 `e557e8005ba9e22ab1b9831cd90db06bd2458ed1e679b539e541dfeaf5490a17`), con diferencia de logits cero registrada por el autor.

La relevancia del artefacto es metodologica: sirve como caso de estudio de trazabilidad de pesos, verificacion por hash y evaluacion pareada, mas que como modelo listo para produccion. El repositorio tiene 0 GB registrados, cero descargas y cero likes, y no declara pipeline ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre thinkingmachines/Inkling-2-Mini (arquitectura del modelo base no disponible) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; digest SHA-256 `e557e8005ba9e22ab1b9831cd90db06bd2458ed1e679b539e541dfeaf5490a17`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la herramienta Halo (repositorio whitecircle/halo, commit `db5cca3f2f529557a50dc9c76d116469dfbbdb32`) sobre el checkpoint thinkingmachines/Inkling-2-Mini (revision `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`). El entrenamiento se ejecuto en Modal sobre GPU H200 con seleccion alojada, ajuste LoRA, puntuacion pareada y un rebuild bit a bit separado del adaptador B. El tiempo de pared del rebuild fue de 172,67 segundos; las dos mitades de validacion sumaron 1.306,36 segundos.

El conjunto de entrenamiento registrado es minimo: 20 ejemplos auto-seleccionados con etiquetas canonicas, 435 tokens supervisados visibles dentro de 3.122 tokens de entrada, 10 actualizaciones LoRA y semilla 37. No se documenta composicion del dataset mas alla de esa seleccion, ni fases de RLHF/DPO, ni numero total de tokens de preentrenamiento (corresponden al modelo base, no reportados aqui). La innovacion destacable es la verificacion criptografica: un checkout limpio en H200 (`e7496be7`) reprodujo ambas puntuaciones con cache base nueva e inputs staged verificados por hash en 1.562,41 segundos, y la reconstruccion exacta de las lecciones seleccionadas se obtiene ejecutando `python freire/owner/phase3/build.py > train.jsonl`.

## Capacidades

- Generacion de texto y respuesta conversacional heredadas del modelo base Inkling-2-Mini (capacidades concretas del base no documentadas en esta ficha).
- Ajuste fino orientado a un formato de respuesta verificado y reproducible, no a una ampliacion general de capacidades.
- Evaluacion pareada con puntuacion por panel (primary y all-domain) sobre prompts fijos y semillas 17, 37 y 71.
- Reconstruccion determinista del adaptador: mismo digest SHA-256 en rebuild independiente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el repositorio no declara idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Auditoria de reproducibilidad de ajustes finos: reconstruir el adaptador B con `freire/reproduce.py train` y comparar el digest SHA-256 contra el publicado para verificar que un pipeline de entrenamiento es determinista.
- Validacion de integridad de artefactos en un registry interno: usar el digest registrado como referencia para comprobar que los pesos servidos en produccion no han sido alterados.
- Investigacion sobre entrenamiento con datos minimos: estudiar como 20 ejemplos y 435 tokens supervisados afectan a paneles de evaluacion fijos, con semillas 17, 37 y 71 para medir varianza.
- Docencia y formacion en MLOps: emplear el par de scripts `train` y `eval-pair` como ejemplo practico de evaluacion pareada con inputs verificados por hash.
- Benchmarking de infraestructura: comparar tiempos de pared de rebuild (172,67 s) y de validacion (1.306,36 s) entre proveedores de GPU, como referencia de coste para tareas LoRA pequenas.
- Base para experimentos derivados: partir de un adaptador Apache 2.0 con procedencia trazable para probar nuevas recetas Halo antes de escalar a modelos mayores.
- Verificacion de pipelines CI: integrar la comprobacion de digest y la ejecucion de `eval` en un job que valide cada release de adaptador antes de publicarlo.

## Benchmarks y rendimiento

Los unicos datos publicados son los paneles de evaluacion pareada del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K no disponibles).

| Panel | Original | B |
|---|---:|---:|
| Development primary | 45/48 | 46/48 |
| Development all | 117/120 | 118/120 |
| Reserved primary | 47/48 | 48/48 |
| Reserved all | 116/120 | 115/120 |

Cada panel primary contiene 16 prompts distintos evaluados con semillas 17, 37 y 71. Segun el autor, ambos lados acertaron en todas las respuestas primary parseables y la diferencia de una respuesta refleja formato. El resultado all-domain en reserved empeoro (116/120 frente a 115/120), por lo que la afirmacion de capacidad es mas debil que la de reproducibilidad.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador ni para el modelo base en la informacion proporcionada.
- GPU utilizadas en el desarrollo: NVIDIA H200 (entrenamiento LoRA, rebuild y evaluacion pareada en Modal).
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: el flujo documentado usa scripts propios (`freire/reproduce.py train`, `eval`, `eval-pair`) sobre un checkout limpio con assets staged; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo constan tiempos de pared del pipeline (rebuild 172,67 s; validacion 1.306,36 s; evaluacion pareada 1.562,41 s).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FREIRE | Inkling Chat B (este) | LoRA sobre Inkling-2-Mini | No disponible | No disponible | Apache 2.0 | Publicado en Hub, 0 descargas |
| thinkingmachines/Inkling-2-Mini | Modelo base | No disponible | No disponible | No disponible | No disponible | Publicado en Hub (revision fijada) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base thinkingmachines/Inkling-2-Mini en la revision indicada.
- El repositorio figura con 0 GB de tamano, 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion externa de los resultados.
- Las comprobaciones publicas en el Hub siguen pendientes y la ejecucion anonima del comando de reproduccion tambien, segun la propia model card.
- El autor reconoce que el resultado all-domain en reserved empeoro; no debe interpretarse como una mejora general de capacidad.
- Riesgo de alucinacion y sesgos: no documentados para el adaptador; heredables del modelo base, del que no se aportan evaluaciones.
- Idiomas soportados no declarados; no se recomienda asumir cobertura multilingue.
- La licencia Apache 2.0 se aplica al adaptador, pero deben conservarse los avisos upstream del modelo base; conviene verificar la licencia del base antes de uso comercial.
- La evaluacion se basa en paneles pequenos (16 prompts primary por panel) y semillas fijas, con baja potencia estadistica.
- No hay informacion sobre cuantizacion, contexto maximo ni tool calling, lo que limita su uso directo en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carangueijo-Labs/freire-ft-inkling-model
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Repositorio Halo: https://github.com/whitecircle/halo/tree/db5cca3f2f529557a50dc9c76d116469dfbbdb32
- Repositorio Halo (raiz): https://github.com/whitecircle/halo
