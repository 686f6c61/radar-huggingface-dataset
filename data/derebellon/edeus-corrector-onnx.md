# derebellon/edeus-corrector-onnx

## Resumen

edeus-corrector-onnx es un modelo de generacion de texto en castellano derivado de Qwen/Qwen3-0.6B mediante un ajuste fino supervisado con LoRA, desarrollado por el autor derebellon dentro del proyecto SmartEpi. Su proposito declarado era actuar como corrector posterior de texto clinico dictado y transcrito por un sistema ASR: recibir una hipotesis con errores tipograficos y palabras mal oidas y reescribirla en el texto pretendido antes de que el resto del pipeline la procesase. Se distribuye en formato ONNX, el formato que usa el resto del stack SmartEpi para inferencia en dispositivo.

El modelo no cumple su funcion. El autor lo publica de forma deliberada como resultado negativo documentado: sobre un conjunto de validacion de 120 ejemplos, la correccion empeoro el texto en lugar de mejorarlo, elevando el WER de 0,18 a 0,36 y el CER de 0,06 a 0,23. Ademas, en varios casos genero nombres de farmacos que no aparecian en la entrada, un fallo de insercion de contenido especialmente peligroso en contexto clinico.

Su relevancia actual no es funcional sino metodologica: sirve como evidencia reproducible de que un modelo de 0,6 mil millones de parametros no es la herramienta adecuada para reescritura fiel de texto ASR, y de que ese esfuerzo debe redirigirse a un modelo mayor especifico de mejora de notas. La ficha lo trata, por tanto, como artefacto de investigacion y no como componente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA fusionados y exportados a ONNX |
| Parametros totales | 0,6 mil millones (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso secuencias de 512 tokens como maximo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (castellano) |
| Licencia | edeus-proprietary (license_name: edeus-proprietary, license: other) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros, y se ajusta mediante SFT con LoRA usando la libreria peft. Los adaptadores se aplican a las proyecciones de atencion y de la MLP: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. La configuracion de LoRA es r = 16, alpha = 32, dropout = 0,05 y bias = none. El objetivo es prediccion del siguiente token sobre pares (texto erroneo -> texto corregido) formateados como mensajes de chat, con el texto corregido plano como diana.

Los hiperparametros del entrenamiento son: tasa de aprendizaje 2e-4, scheduler coseno con warmup ratio 0,03, batch de 8 por dispositivo con 2 pasos de acumulacion de gradiente (efectivo 16), 3 epocas, longitud maxima de secuencia 512 tokens, precision bfloat16 y packing desactivado. El script de entrenamiento es corrector/train_corrector.py del repositorio SmartEpi HMS. Los datos provienen de dos ficheros en formato chat: corrector_train.jsonl (pares de entrenamiento) y corrector_eval.jsonl (pares reservados para la lectura de perdida de validacion, limitados a 200 filas en el script). El autor no declara el tamano del split de entrenamiento. El artefacto publicado es el adaptador entrenado, fusionado con el modelo base y exportado a ONNX para inferencia en dispositivo.

## Capacidades

- Generacion de texto en castellano orientada a reescritura de transcripciones ASR.
- Reescritura agresiva de frases: reescribe segmentos que deberian permanecer intactos, lo que constituye un defecto y no una capacidad util.
- Insercion de contenido no presente en la entrada, incluidos nombres de farmacos, en el contexto de sus pruebas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada al castellano segun la model card.

## Casos de uso

- Evidencia reproducible de resultado negativo: usar el modelo y su receta como referencia documentada de que un modelo de 0,6 mil millones de parametros falla al reescribir fielmente texto ASR clinico, con metricas antes/despues publicadas.
- Estudio de modos de fallo en correccion ASR: analizar cualitativamente los casos en que el modelo reescribe de mas o inserta terminos ausentes para disenar salvaguardas en pipelines clinicos.
- Referencia para comparativas de tamano: contrastar el comportamiento de un modelo de 0,6 mil millones de parametros frente a modelos mayores de mejora de notas en la misma tarea.
- Prueba de pipelines de exportacion ONNX: el artefacto permite validar el flujo de fusion de adaptadores LoRA y exportacion a ONNX que usa el resto del stack SmartEpi.
- Docencia y formacion en evaluacion de modelos: ilustra con numeros concretos por que el WER y el CER deben medirse antes y despues de cualquier capa de post-procesado.
- Pruebas de integracion de inferencia en dispositivo: sirve para verificar el soporte de ONNX en el entorno de ejecucion previsto, sin exponerlo a texto clinico real.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto reservado de n = 120 ejemplos, comparando el texto antes de la correccion (entrada bruta) y despues (salida del modelo) contra la referencia corregida de oro:

| Metrica | Antes de corregir (entrada) | Despues de corregir (salida del modelo) | Direccion |
|---|---|---|---|
| WER | 0,18 | 0,36 | peor (se duplica) |
| CER | 0,06 | 0,23 | peor (casi 4x) |

El autor define WER como (S + D + I) / N sobre una referencia de N palabras, con S, D e I las sustituciones, deleciones e inserciones de un alineamiento de Levenshtein; un corrector perfecto acercaria ambas metricas a 0. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo base (0,6 mil millones de parametros), la inferencia en bfloat16 requiere del orden de 1,2 GB solo para pesos, a lo que se suma el estado de inferencia y el runtime ONNX.
- GPU recomendadas: no especificadas por el autor; el modelo esta pensado para inferencia en dispositivo, lo que sugiere GPUs de consumo o aceleradores integrados.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano, aunque no se documentan requisitos concretos ni GPUs validadas.
- Opciones de despliegue: ONNX Runtime es el runtime implicito del artefacto; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edeus-corrector-onnx | 0,6 mil millones | no disponible (entrenamiento a 512 tokens) | WER 0,36 / CER 0,23 tras corregir (empeora la entrada) | edeus-proprietary | Hugging Face, ONNX |
| Qwen/Qwen3-0.6B (base) | 0,6 mil millones | no disponible en la informacion proporcionada | no evaluado como corrector ASR | segun modelo base | Hugging Face |
| derebellon/edeus-lulu-qwen3 (servidor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| derebellon/edeus-lulu-onnx (en dispositivo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- No debe colocarse en produccion tras la etapa ASR: degrada la transcripcion y puede inventar nombres de farmacos no presentes en la entrada.
- Riesgo elevado de alucinacion por insercion de contenido, el tipo de error mas grave en un pipeline clinico.
- Sobrerreescritura: modifica frases que deberian permanecer intactas, lo que eleva el WER y el CER en lugar de reducirlos.
- Licencia edeus-proprietary: es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso, incluido el comercial.
- Cobertura linguistica limitada al castellano.
- Ventana de entrenamiento de 512 tokens; el comportamiento con entradas mas largas no esta documentado.
- Modelo de 0,6 mil millones de parametros: el propio autor concluye que este tamano es insuficiente para reescritura fiel y que la tarea corresponde a un modelo de mejora de notas mayor.
- No se documentan sesgos especificos, pero al operar sobre texto clinico hereda los sesgos del corpus de entrenamiento, cuyo tamano y composicion no se declaran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/derebellon/edeus-corrector-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo de extraccion y grounding en dispositivo: https://huggingface.co/derebellon/edeus-lulu-onnx
- Modelo de extraccion y grounding en servidor: https://huggingface.co/derebellon/edeus-lulu-qwen3
- Modelo ASR seleccionado: https://huggingface.co/derebellon/edeus-sona-ort
- Script de entrenamiento: corrector/train_corrector.py en el repositorio SmartEpi HMS (no se proporciona URL directa en la informacion disponible)
