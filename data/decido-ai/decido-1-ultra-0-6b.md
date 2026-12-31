# decido-ai/decido-1-ultra-0.6b

## Resumen

Decido-1-Ultra (0.6B) es un modelo de decision desarrollado por decido-ai, obtenido mediante ajuste fino completo de Qwen3-0.6B para imitar el comportamiento de Decido-1 (26B-A4B) mediante destilacion. En lugar de generar texto libre, el modelo responde preguntas estructuradas sobre un documento y devuelve probabilidades calibradas para cada opcion: preguntas de si/no, eleccion unica entre opciones o escalas ordenadas.

Su relevancia radica en el despliegue en CPU: con pesos GGUF Q8_0 y unos 4 GB de RAM, resuelve un documento de 1000 tokens con 5 preguntas en 0,41 s en un Mac con CPU M4 Pro (0,13 s usando la GPU del Mac). El modelo tiene 596.049.920 parametros, esta derivado de Qwen3-0.6B y se distribuye bajo licencia Apache-2.0 en formatos safetensors y GGUF, con soporte para transformers, llama.cpp y un servidor HTTP compatible con la API de Jev.

La destilacion se realizo sobre 1 millon de preguntas, la mitad etiquetadas con respuestas gold y la otra mitad con respuestas de Decido-1, lo que permite ofrecer la misma interfaz y formatos de pregunta que el resto de la familia Decido a un coste computacional muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B (ajuste fino completo) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 (publicado); bf16 en safetensors |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y se ha sometido a un ajuste fino completo (finetune, segun los metadatos del Hub) para convertir un generador de texto en un clasificador de decisiones con salida probabilistica. La destilacion se realizo sobre 1 millon de preguntas: aproximadamente la mitad etiquetadas con respuestas gold y la otra mitad con salidas de Decido-1 (26B-A4B), el modelo grande de la misma familia.

El modelo mantiene la misma API y los mismos formatos de pregunta que el resto de la familia Decido. Los documentos de entrada se tratan como datos no confiables: las instrucciones contenidas en el documento no se siguen y las cadenas de tokens de control se neutralizan. No se ha publicado informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Clasificacion binaria (si/no) sobre preguntas formuladas en formato de texto.
- Eleccion unica entre opciones, tanto en formato de lista como de diccionario clave-descripcion.
- Escalas ordenadas de 2 a 10 niveles con leyenda asociada.
- Salida de probabilidades calibradas por opcion, con metrica de confianza en el formato Jev.
- Formato de cable Jev 1.13 completo mediante `m.predict({"state": ..., "questions": ...})`: tipos `noul`, `choice` (1-255 opciones) y `score` (2-10 niveles).
- Entrada de documento en texto o JSON.
- Resistencia a inyeccion de instrucciones en el documento (las instrucciones del documento no se ejecutan).
- Soporte de llamada desde linea de comandos (`decido run`) y servidor HTTP con API compatible con Jev (`POST /v1/systemone`), por lo que los clientes Jev existentes pueden apuntar al servidor local.
- Capacidades multilingues limitadas: el modelo esta etiquetado solo para ingles (`en`).
- No dispone de capacidades de vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- Triaje de correos y tickets de soporte: el modelo clasifica cada mensaje como solicitud de reembolso, incidencia tecnica o consulta de envio, y asigna un nivel de urgencia en escala ordenada. Con 0,41 s por documento en CPU, es viable procesar colas de correo en un servidor modesto sin GPU.
- Moderacion y enrutamiento de tickets internos: dado un texto, devuelve la probabilidad de que corresponda a cada equipo (facturacion, envio, soporte tecnico) permitiendo reglas de escalado basadas en umbrales de probabilidad calibrados.
- Extraccion de decisiones en pipelines documentales: el formato JSON de entrada permite pasar un documento estructurado y obtener respuestas tipo si/no o eleccion unica que se encadenan en un flujo de automatizacion sin necesidad de parsear texto libre.
- Prefiltrado en entornos sin GPU: al caber en unos 4 GB de RAM y ejecutarse en CPU, permite desplegar un clasificador de decisiones en portatiles, portatiles de gama media o contenedores sin aceleracion.
- Evaluacion de riesgo y compliance en revision documental: formulas preguntas como "is this document an NDA?" o "does the contract include a penalty clause?" con salida probabilistica y calibracion medida (Brier, ECE) que facilita fijar umbrales de revision humana.
- Sistemas de atencion al cliente con multiples turnos: el modelo recibe el texto de conversacion como documento y responde preguntas de enrutamiento, intencion y urgencia en una llamada, integrable en un endpoint HTTP local que imita la API de Jev.
- Bots de encuesta y clasificacion de opiniones: las escalas ordenadas de 2 a 10 niveles y las opciones multiples permiten transformar texto libre de usuario en etiquetas cuantitativas para analitica, con salida calibrada utilizable para agregados.

## Benchmarks y rendimiento

Los resultados publicados corresponden a seis grupos de benchmark usados por la comunidad de reproduccion de Jev: JevBench, Kev, OpenJev (18 tareas), Nimble, VitaminC y MASSIVE-en, con un harness congelado y el mismo procedimiento para todos los modelos.

| Grupo de benchmark | Decido-1-Ultra (CPU, Q8_0 GGUF) | Decido-1-Ultra (GPU, bf16) | Decido-1 (CPU) | Jev 1.13 (publicado) |
|---|---:|---:|---:|---:|
| JevBench | 57.69 | 57.20 | 87.61 | 87.18 |
| Kev | 60.14 | 60.23 | 84.35 | 85.52 |
| OpenJev (18 tareas) | 47.66 | 47.60 | 78.37 | 72.96 |
| Nimble | 42.55 | 42.20 | 87.23 | 91.84 |
| VitaminC | 80.63 | 80.30 | 86.14 | 78.46 |
| MASSIVE | 84.29 | 84.57 | 88.57 | 87.14 |
| **Media de los seis grupos** | **62.16** | **62.02** | **85.38** | **83.85** |

Calibracion en CPU con el GGUF publicado:

| Comprobacion | Brier | Jev 1.13 (Brier) | ECE | Jev 1.13 (ECE) |
|---|---:|---:|---:|---:|
| JevBench | 0.471 | 0.181 | 0.046 | 0.032 |
| Kev v4 dev | 0.520 | 0.211 | 0.109 | 0.049 |
| Kev v9 dev | 0.596 | 0.212 | 0.101 | 0.034 |

Nota: el listado de calibracion del modelo original queda truncado en la informacion disponible, por lo que no se recogen filas adicionales.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU con GGUF Q8_0 consume aproximadamente 4 GB de RAM segun la model card.
- GPU recomendadas: no se especifican modelos concretos; el modelo se evalua con GPU de Mac (bf16 y GGUF via llama.cpp CUDA) y CPU. No se aportan datos de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al tener 596 millones de parametros y existir pesos bf16 y GGUF Q8_0.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp (GGUF), paquete `decido-ai` con CLI y servidor HTTP compatible con Jev (`decido serve`), y text-generation-inference como tag del Hub. vLLM y Ollama no aparecen en la informacion proporcionada.
- Latencia: en Mac M4 Pro, 0,41 s en CPU y 0,13 s con GPU de Mac para un documento de 1000 tokens y 5 preguntas.
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Dispositivo | Puntuacion seis grupos | Latencia (M4 Pro, 1k tokens, 5 preguntas) | Licencia |
|---|---|---|---|---|---|---|
| Decido-1-Ultra (0.6B) | Qwen3-0.6B | 596 M | CPU (~4 GB RAM) | 62.16 (CPU) | 0.41 s CPU · 0.13 s GPU Mac | Apache-2.0 |
| Decido-1-Fast | Qwen3-1.7B | no disponible | CPU (~8 GB RAM) | 73.01 (CPU) | 0.64 s CPU · 0.30 s GPU Mac | no disponible |
| Decido-1 | Gemma-4-26B-A4B | no disponible | CPU (32 GB+ RAM) | 85.38 (CPU) | 4.1 s CPU · 1.1 s GPU Mac | no disponible |
| Decido-1-Max | Gemma-4-26B-A4B | no disponible | GPU (bf16) | 89.23 (GPU) | ~28 s por pregunta | no disponible |

Referencia comparativa: Jev 1.13 publicado obtiene 83.85 en la media de los seis grupos. Decido-1-Ultra se situa 11,22 puntos por debajo de Decido-1 (CPU) y 21,69 puntos por debajo de Jev 1.13, a cambio de reducir la latencia por un factor cercano a 10 en CPU.

## Limitaciones y advertencias

- El modelo esta especializado en clasificacion de decisiones: no es un generador de texto generalista y no debe usarse para redaccion abierta, codigo o razonamiento libre.
- Idioma: solo ingles etiquetado (`en`); el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- Brecha de rendimiento significativa frente a Decido-1 y Jev 1.13: la media de los seis grupos baja de 85,38 a 62,16, con caidas acusadas en Nimble (42,55 frente a 87,23) y OpenJev (47,66 frente a 78,37).
- Calibracion inferior a Jev 1.13: el Brier de JevBench es 0,471 frente a 0,181, y la ECE en Kev v4 es 0,109 frente a 0,049. Las probabilidades son utiles para ordenar y enrutar, pero los umbrales absolutos deben ajustarse con datos propios.
- La longitud de contexto no esta publicada en la informacion disponible; no se recomienda asumir ventanas superiores a las del modelo base sin verificacion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; la tarea de clasificacion acota el espacio de salida, pero las preguntas ambiguas o mal formuladas pueden producir distribuciones de probabilidad planas que no reflejan incertidumbre real.
- La model card indica `inference: false` en los metadatos, aunque el paquete `decido-ai` y el GGUF se presentan como operativos; conviene validar el flujo de inferencia antes de integrar en produccion.
- Licencia Apache-2.0, sin restricciones comerciales adicionales conocidas al ser un ajuste fino del modelo base Qwen3-0.6B, tambien Apache-2.0.
- El documento de entrada se trata como dato no confiable, pero la robustez frente a inyecciones sofisticadas no esta cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo del cual se destila: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Copia alternativa de referencia (Decido-1-Fast): https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Coleccion Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Paquete Python `decido-ai` (PyPI): https://pypi.org/project/decido-ai/
- Documentacion y playground: https://getdecido.ai
- Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Decido-Web 3 Fast: https://huggingface.co/decido-ai/decido-web-3-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
- Imagen de cabecera: https://huggingface.co/decido-ai/decido-1-ultra-0.6b/resolve/main/assets/hero.png
- Imagen comparativa de la familia Decido: https://huggingface.co/decido-ai/decido-1-ultra-0.6b/resolve/main/assets/family.png
