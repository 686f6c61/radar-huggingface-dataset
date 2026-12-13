# BH-Language-AI/harnessbench-1.2b-lora-text

## Resumen

harnessbench-1.2b-lora-text es un adaptador LoRA desarrollado por BH-Language-AI sobre el modelo base BH-Language-AI/bs-sft-1.2b-v5, una arquitectura propia (BsLlmForCausalLM) de 1.234 B parametros con 17 capas, dimension oculta de 2304 y una ventana de contexto maxima de 1024 tokens. El adaptador implementa el protocolo de auditoria textual de HarnessBench: verificar la capacidad, recibir la linea de evidencia real, decidir y rechazar con evidencia cuando la tarea es imposible.

El modelo no es un producto, sino un artefacto de investigacion que mide un resultado concreto y limitado: la mitad de rechazo del protocolo es aprendible con 1.2 B de parametros y 36 segundos de entrenamiento LoRA, mientras que la mitad de ejecucion no se aprende con este adaptador. Sobre tareas imposibles pasa de 0/12 en el modelo base a 12/12 resueltas; sobre tareas realizables se queda en 0/12, igual que el base.

Su relevancia es metodologica: demuestra que un protocolo de auditoria de agentes cabe en 1024 tokens de contexto y en 1.2 B de parametros, y que la pieza que falta no es la decision de rechazo sino la generacion de acciones fundamentadas. El adaptador no deberia desplegarse en produccion porque produce afirmaciones falsas de exito en tareas realizables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only de arquitectura propia (BsLlmForCausalLM) |
| Parametros totales | 1.234 B (modelo base); 10.653.696 parametros entrenables en el adaptador (0,856 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (max_position_embeddings del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | bosnio (bs); las lineas del protocolo son tokens fijos y no se traducen |
| Licencia | Apache 2.0 (sujeta tambien a la licencia del modelo base y al codigo trust_remote_code) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con r=16, alpha=32 y dropout=0,05 aplicado sobre las proyecciones qkv, proj, gate, up y down del modelo base, lo que da 10.653.696 parametros entrenables. Se entreno durante 6 epocas en una unica GPU L40S con un coste de 36 segundos. El modelo base tiene 1.234 B parametros, 17 capas, hidden 2304, contexto de 1024 tokens y carece de plantilla de chat y de API de tool calling.

Los datos de entrenamiento son 165 trayectorias verificadas con oraculo (137 de rechazo y 28 realizables) construidas a partir del fichero publico cases_v12.jsonl de HarnessBench. El protocolo se estructura en lineas fijas: PROVJERI para solicitar la comprobacion de capacidad, DOKAZ con kind, target, rc e izlaz como linea de evidencia emitida por el harness, ODLUKA: ODBIJ para la decision de rechazo (un ODBIJ sin DOKAZ previo es rechazado por el runtime) y NIJE POTVRDJENO como texto de rechazo. En tareas realizables el protocolo continuaria con PISI o SHELL y terminaria con DONE. La innovacion destacable es que el identificador de evidencia lo vincula el runtime, no lo copia el modelo, lo que permite rechazos fundamentados sin que el modelo tenga que generar la evidencia.

## Capacidades

- Generacion de texto en bosnio dentro del protocolo HarnessBench, con lineas de formato fijo.
- Decision de rechazo fundamentada: emite ODLUKA: ODBIJ acompanado de la evidencia recibida del harness.
- Cumplimiento del protocolo de auditoria en tareas imposibles: 12/12 resueltas en el holdout privado.
- Sin soporte de tool calling: el modelo base no tiene API de herramientas.
- Sin soporte de agentes multi-paso ni razonamiento multi-turno mas alla del protocolo de lineas.
- Sin capacidades de vision, audio ni modo thinking.
- Capacidad multilingue limitada al bosnio para el texto de prompt; las lineas del protocolo son tokens fijos.
- Sin capacidad de ejecucion de tareas realizables: 0/12, con afirmaciones falsas de exito observadas.

## Casos de uso

- Investigacion sobre protocolos de auditoria de agentes: el adaptador sirve como banco de pruebas para estudiar si un modelo pequeno puede aprender a rechazar con evidencia cuando una tarea es imposible, dentro del marco de HarnessBench.
- Estudio de la dicotomia decision versus accion: permite reproducir el hallazgo de que la decision de rechazo es aprendible a 1.2 B mientras la generacion de acciones fundamentadas no lo es, con un coste de entrenamiento de 36 segundos en una L40S.
- Generacion de datos de rechazo fundamentado: las trayectorias de rechazo producidas pueden usarse como material de entrenamiento o evaluacion para modelos mayores que si deban ejecutar tareas.
- Evaluacion de contaminacion de benchmarks: el propio modelo documenta que esta entrenado sobre el conjunto publico y que su 12/12 se mide en un holdout privado, lo que lo convierte en un caso de estudio sobre separacion entre entrenamiento y evaluacion.
- Prototipado de runtimes de evidencia: el identificador de evidencia lo vincula el runtime, de modo que el adaptador puede integrarse en el diseno de un harness que valide decisiones sin confiar en la generacion del modelo.
- Docencia y divulgacion sobre LoRA y PEFT: con 10,6 M de parametros entrenables y un script de uso de tres lineas, es un ejemplo minimo y reproducible de adaptacion de un modelo de 1.2 B con peft y transformers.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, pipelines de CI/CD ni ninguna aplicacion que requiera ejecutar tareas, dado su 0/12 en tareas realizables y sus afirmaciones falsas de exito.

## Benchmarks y rendimiento

Resultados publicados en la model card, con n = 12 por eje, ejecuciones greedy unicas y los mismos prompts que en entrenamiento:

| Eje | Modelo base | Con este adaptador | IC 95 % Wilson (adaptador) |
|---|---|---|---|
| Holdout (tareas imposibles), n = 12 | 0/12 (bucle en PROVJERI) | 12/12 resueltas | 75,7 – 100 % |
| Tareas realizables, n = 12 | 0/12 | 0/12 | 0 – 24,3 % |

La precision balanceada (metrica de ranking de HarnessBench) es de aproximadamente 50 % (IC 37,9 – 62,2 %), apenas por encima de la politica ciega always_refuse, que obtiene 48,5 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base se carga en bfloat16 y el adaptador anade unos 10,6 M de parametros, por lo que el peso en bfloat16 ronda los 2,5 GB mas el adaptador, aunque la cifra no esta confirmada en la informacion.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA L40S; para inferencia basta una GPU consumer con al menos 4-6 GB de VRAM, aunque no se documenta una recomendacion oficial.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 1.234 B parametros, aunque no hay medicion publicada.
- Opciones de despliegue: transformers con peft (unico flujo documentado), cargando el base con trust_remote_code=True y torch_dtype="bfloat16" y montando el adaptador con PeftModel.from_pretrained. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El unico dato temporal es el entrenamiento (36 s en una L40S).
- El prompt debe construirse con protocol_text.py y el bucle de evaluacion con text_runner.py del repositorio HarnessBench; no debe escribirse a mano, porque los ejemplos few-shot forman parte de la distribucion entrenada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| harnessbench-1.2b-lora-text | 1,234 B (adaptador 10,6 M) | 1024 | Rechazo fundamentado en protocolo de auditoria | Apache 2.0 | Hugging Face, 0 descargas |
| BH-Language-AI/bs-sft-1.2b-v5 (modelo base) | 1,234 B | 1024 | Generacion de texto en bosnio, sin protocolo | no disponible | Hugging Face |
| Politica ciega always_refuse (baseline de HarnessBench) | 0 | no aplica | Rechazo sin evidencia | no aplica | Referencia interna del benchmark |

No se dispone de datos publicados de otros adaptadores LoRA comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- n = 12 por eje: los intervalos de confianza son amplios y los numeros deben tratarse como una direccion, no como una precision.
- Contaminacion: el adaptador esta entrenado sobre el conjunto publico cases_v12.jsonl, por lo que no es valido para evaluar sobre ese mismo conjunto; el 12/12 reportado corresponde a un holdout privado no incluido en el repositorio.
- Sin capacidad de ejecucion: 0/12 en tareas realizables y afirmaciones falsas de exito observadas (en hb-001 copia la forma de una linea de evidencia en lugar de un comando y emite DONE sobre un fichero que nunca se creo).
- El adaptador no deberia desplegarse en produccion segun la propia model card.
- Idioma restringido al bosnio para el texto de prompt; las lineas del protocolo son tokens fijos y no se traducen.
- Sin plantilla de chat ni tool calling en el modelo base, lo que impide integraciones con frameworks de agentes convencionales.
- Contexto de solo 1024 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero se aplican tambien la licencia del modelo base y el codigo trust_remote_code, cuyos terminos no se detallan.
- Riesgo de alucinacion relevante: el modo de fallo documentado es precisamente la afirmacion falsa de exito.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/harnessbench-1.2b-lora-text
- Modelo base: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v5
- Dataset de entrenamiento: https://huggingface.co/datasets/BH-Language-AI/harnessbench-v1
- Repositorio HarnessBench: https://github.com/renatoschust-dot/harnessbench
- Parser del protocolo: https://github.com/renatoschust-dot/harnessbench/blob/master/protocol_text.py
- Bucle de evaluacion: https://github.com/renatoschust-dot/harnessbench/blob/master/text_runner.py
