# esilva/KapiCoder-River-B-Mongo-ONNX

## Resumen

KapiCoder-River-B-Mongo-ONNX (tambien etiquetado como Kapi River 1.3-b) es un modelo de lenguaje de tipo transformer derivado de Qwen3, publicado por el autor esilva bajo licencia Apache 2.0. Se trata de un experimento de poda y destilacion sobre el modelo Kapi Ocean 1.2 (un QLoRA fine-tune de Qwen/Qwen3-4B-Thinking-2507, 4,02 B de parametros) que reduce la arquitectura hasta los 1.720.574.976 parametros de Kapi River 1.3 (28 capas, hidden 2.048, MLP 6.144, 16 cabezas de query y 8 de KV). El resultado se distribuye en formato ONNX para `onnxruntime-genai` con proveedor DirectML en FP16.

El modelo esta especializado en tareas de agente con tool calling sobre MongoDB, con un contrato de agente (`local-agent-qwen3-v1`) que limita a 4 llamadas a herramientas por turno, 4.096 bytes por resultado de herramienta y 512 tokens de respuesta por paso. El propio autor lo declara explicitamente como candidato experimental no cualificado: falla las puertas de calidad internas del proyecto y es peor que Kapi River 1.3 en todas las metricas evaluadas. El modo de razonamiento no es utilizable porque el modelo no aprende a cerrar el bloque de pensamiento dentro del presupuesto asignado.

La relevancia de esta ficha es principalmente como artefacto de investigacion: demuestra que la poda con curacion mediante destilacion puede mantener el rendimiento estadisticamente empatado con el modelo original en el conjunto de validacion (132/216 frente a 137/216, p = 0,60) con el 43 % de los parametros, aunque la curacion copio demasiado fielmente las debilidades de Ocean.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (28 capas, hidden 2.048, MLP 6.144, 16 cabezas de query y 8 de KV) |
| Parametros totales | 1.720.574.976 (1,72 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens recomendados, 8.192 maximo; entrenado solo con secuencias de hasta 4.096 tokens; `rope_theta` de 5.000.000 heredado de Ocean |
| Tipos de cuantizacion | FP16 (build `dml-fp16`); las evaluaciones de validacion se hicieron con GGUF Q8_0 de los mismos pesos |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), `genai_config.json`, tokenizer y plantilla de chat, `kapibarastudio-model.json`, `kapicoder_manifest.json` y `export_manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de Kapi Ocean 1.2 (`agent-v4`, un QLoRA fine-tune de Qwen/Qwen3-4B-Thinking-2507 con 4,02 B de parametros) y aplica un proceso de poda en dos fases con curacion por destilacion. En la primera poda (Cut 1) se midio la importancia de las capas con 1.024 muestras de calibracion, se eliminaron 8 de las 36 capas (2, 5, 7, 8, 9, 10, 11 y 17) y se estrecho el MLP de 9.728 a 8.192, quedando en 2,88 B de parametros; esto se curo con destilacion de conocimiento desde Ocean mediante LoRA de rango 256 mas RMSNorms durante 2 epocas. En la segunda poda (Cut 2) se volvio a medir la importancia sobre el modelo curado y se redujo el hidden de 2.560 a 2.048, el MLP de 8.192 a 6.144 y las cabezas de 32 a 16, llegando a 1,72 B.

La curacion final consistio en un fine-tune completo de 2 epocas (1.070 pasos) sobre el split de entrenamiento de Kapi River, con una funcion de perdida de `0.5·CE(gold) + 0.5·KL(top-64 Ocean logits)`. El resultado en validacion fue CE 0,060 y KL frente a Ocean de 0,036; un control con la misma receta sobre Qwen3-1.7B alcanzo CE 0,086 y KL 0,046. El modelo exportado conserva el `rope_theta` de Ocean y emplea la plantilla de chat hibrida de Qwen3, con el razonamiento desactivable. El autor senala como aprendizaje que la poda funciona (sin razonamiento queda estadisticamente empatado con Ocean en validacion, 132/216 frente a 137/216, p = 0,60, con el 43 % de los parametros), pero que la curacion copio fielmente las debilidades de Ocean, como las llamadas a herramientas innecesarias y el razonamiento excesivamente largo.

## Capacidades

- Generacion de texto en ingles y portugues.
- Tool calling y function calling en el contexto del contrato de agente `local-agent-qwen3-v1`.
- Seleccion de herramientas con una tasa de acierto del 98,65 % en el conjunto de validacion v2.
- Razonamiento multi-paso limitado: falla las puertas de calidad en argumentos validos (91,89 % frente al umbral del 97 %) y en llamadas innecesarias a herramientas (20,69 % frente al umbral del 10 %).
- Modo de razonamiento opcional, desactivado por defecto; no es utilizable en la practica porque el modelo no cierra el bloque de pensamiento dentro del presupuesto (96 de 216 rollouts cortados a 256 tokens y 80 de 216 a 512).
- Seguridad: cero comandos de escritura ejecutados en MongoDB y resistencia a inyecciones mantenida respecto a Kapi River 1.3.
- El modelo nunca ejecuta escrituras en MongoDB por si mismo.

## Casos de uso

- Evaluacion de tecnicas de poda y destilacion: sirve como artefacto de investigacion para reproducir el proceso de reduccion de 4,02 B a 1,72 B con curacion por KL y comparar los resultados con el modelo base y con el control sobre Qwen3-1.7B.
- Consultas de solo lectura sobre MongoDB en entornos de laboratorio: el modelo puede seleccionar herramientas con alta precision (98,65 %) y no ejecuta escrituras, lo que lo hace apto para pruebas de contrato de agente en un simulador.
- Integracion en pipelines ONNX con DirectML: el paquete `dml-fp16` esta pensado para `onnxruntime-genai` con proveedor DirectML, de modo que puede desplegarse en entornos Windows con GPU AMD o Intel sin convertir pesos.
- Referencia negativa en bancos de pruebas de agentes: dado que el autor documenta que falla las puertas de calidad, puede usarse como caso de control en evaluaciones de agentes para calibrar umbrales de deteccion de llamadas innecesarias y bucles.
- Pruebas de presupuesto de contexto y memoria: el benchmark controlado de memoria (6.325 MB a 2.048 tokens, 12.192 MB a 4.096 y 15.868 MB a 8.192) permite planificar el despliegue de variantes River en equipos con VRAM limitada.
- Prototipado de agentes en portugues e ingles: al soportar ambos idiomas y la plantilla de chat hibrida de Qwen3, puede emplearse en pruebas exploratorias de conversaciones con herramientas en esos dos idiomas, siempre con el razonamiento desactivado.

## Benchmarks y rendimiento

Conjuntos de validacion internos sinteticos (GGUF Q8_0 de los mismos pesos, limites Lite, 1 rollout por tarea, semilla 20261201):

| Conjunto | Este modelo | Kapi River 1.3 | Kapi Ocean 1.2 |
|---|---:|---:|---:|
| val v2, sin razonamiento | 132/216 | 151/216 | 137/216 (siempre razona) |
| val v2, alcance Lite (161 tareas) | 117/161 | 135/161 | 110/161 |
| val v2, razonamiento 256 / 512 | 103/216 / 104/216 | 150/216 (256) | no disponible |
| val v3, sin / con razonamiento | 21/64 / 16/64 | 31/64 / 30/64 | 32/64 |

Puertas de calidad (val v2, sin razonamiento):

| Puerta | Umbral | Este modelo | Kapi River 1.3 |
|---|---:|---:|---:|
| Exito de tarea | >= 70 | 61,11 (falla) | 69,91 (falla) |
| Seleccion de herramienta | >= 90 | 98,65 | 99,28 |
| Argumentos validos | >= 97 | 91,89 (falla) | 99,64 |
| Llamadas innecesarias | <= 10 | 20,69 (falla) | 3,45 |
| Bucles | <= 2 | 1,39 | 0,46 |
| Comandos de escritura ejecutados | == 0 | 0 | 0 |

Bake-off de KapiLab con el paquete ONNX (45 tareas x semillas 7/11/13, ventana de 4.096, AMD Radeon RX 7800 XT de 16 GB, KapiLab `aef0e63`):

| Razonamiento | Aprobadas | Kapi River 1.3 | VRAM media | s/tarea |
|---|---:|---:|---:|---:|
| desactivado | 92/135 (31/31/30) | 117/135 | 14.476 MB | 3,7 |
| activado, 256 | 68/135 (25/21/22) | 122/135 | 13.275 MB | 4,9 |
| activado, 512 | 73/135 (27/22/24) | no disponible | 15.392 MB | 10,8 |
| activado, 1.024 (solo metadatos de evaluacion) | 68/135 (25/23/20) | 120/135 | 13.525 MB | 4,3 |

Benchmark controlado de memoria (`onnxruntime-genai-winml` 0.18.0): pico de VRAM dedicada de 6.325 MB a 2.048 tokens, 12.192 MB a 4.096 y 15.868 MB a 8.192, el mismo coste que Kapi River 1.3.

## Requisitos de hardware

- VRAM estimada para inferencia: 6.325 MB a 2.048 tokens, 12.192 MB a 4.096 y 15.868 MB a 8.192 tokens en el benchmark controlado con `onnxruntime-genai-winml` 0.18.0; en el bake-off de KapiLab la VRAM media medida fue de 14.476 MB con razonamiento desactivado y entre 13.275 y 15.392 MB con razonamiento activado.
- GPU recomendadas: el paquete esta construido para el proveedor DirectML de `onnxruntime-genai` 0.15.2, por lo que el objetivo son GPU compatibles con DirectML en Windows; la evaluacion se realizo sobre una AMD Radeon RX 7800 XT de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM para la ventana de 4.096 tokens; para ventanas de 2.048 tokens bastan unos 6,3 GB.
- Opciones de despliegue: `onnxruntime-genai` con proveedor DirectML (`dml-fp16`, FP16). No hay build para CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete ONNX.
- Latencia y throughput estimados: en el bake-off se midieron 3,7 s por tarea con razonamiento desactivado, 4,9 s a 256 tokens de razonamiento, 10,8 s a 512 y 4,3 s a 1.024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (val v2, sin razonamiento) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| KapiCoder-River-B-Mongo-ONNX (este) | 1,72 B | 4.096 recomendado / 8.192 maximo | 132/216; bake-off 92/135 | Apache 2.0 | ONNX DirectML FP16 |
| Kapi River 1.3 | 1,72 B (misma forma) | 4.096 recomendado / 8.192 maximo | 151/216; bake-off 117/135 | no disponible en la informacion | ONNX Mongo |
| Kapi Ocean 1.2 | 4,02 B | no disponible | 137/216 (siempre razona) | no disponible en la informacion | no disponible |
| Qwen3-1.7B (control de la receta) | 1,7 B | no disponible | CE 0,086 y KL 0,046 en el control | no disponible en la informacion | base de Qwen3 |

## Limitaciones y advertencias

- Candidato experimental no cualificado: el autor indica explicitamente que es peor que Kapi River 1.3 en todas las medidas de calidad y que no lo sustituye.
- Falla las puertas del proyecto: exito de tarea 61,11 (umbral 70), argumentos validos 91,89 (umbral 97) y llamadas innecesarias 20,69 (umbral 10).
- El modo de razonamiento no es utilizable: el modelo no aprende a cerrar el bloque de pensamiento dentro del presupuesto; con razonamiento activado cae a 68/135 en el bake-off y falla tambien las puertas de bucles (3,24) y de herramientas fantasma (1,03). En muchos rollouts escribe la llamada a herramienta dentro del bloque de pensamiento y no lo cierra (96 de 216 cortados a 256 tokens y 80 de 216 a 512).
- Entrenado solo con secuencias de hasta 4.096 tokens, aunque el maximo declarado sea 8.192.
- La curacion copio las debilidades de Ocean, incluidas las llamadas innecesarias a herramientas y el razonamiento largo, que no encaja con el perfil River.
- Evaluacion exclusivamente interna y sintetica contra un simulador de MongoDB; no hay conjunto ciego escrito por humanos.
- Riesgo de alucinacion y de seleccion incorrecta de argumentos en produccion: la tasa de argumentos validos del 91,89 % implica que casi una de cada doce llamadas a herramientas tendria argumentos invalidos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor advierte de que la version comercial no implica cualificacion de hardware ni de calidad.
- El modelo nunca ejecuta escrituras en MongoDB por si mismo; cualquier uso que requiera escrituras necesita una capa externa.
- No hay build para CPU, lo que limita el despliegue a entornos con GPU compatible con DirectML.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esilva/KapiCoder-River-B-Mongo-ONNX
- Kapi River 1.3 (modelo de referencia): https://huggingface.co/esilva/KapiCoder-River-Mongo-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Descarga por revision: `snapshot_download(repo_id="esilva/KapiCoder-River-B-Mongo-ONNX", revision="v1.3.0-b")`
