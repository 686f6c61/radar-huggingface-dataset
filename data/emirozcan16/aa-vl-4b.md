# emirozcan16/AA-VL-4B

## Resumen

AA-VL-4B es un modelo de grounding de interfaz grafica (GUI grounding) de 4.437.815.808 parametros construido mediante la fusion de un adaptador LoRA de rango 32 sobre Qwen/Qwen3-VL-4B-Instruct. Lo desarrolla el usuario emirozcan16 y su proposito es mapear una captura de pantalla (escritorio, web o movil) junto con una instruccion en lenguaje natural a una unica coordenada de clic en una rejilla normalizada de 0 a 999, o emitir la etiqueta `refuse` cuando el elemento objetivo no existe en la imagen.

Su relevancia reside en la eficiencia extrema de datos y computo: se entreno con aproximadamente 7.000 muestras curadas (un 60 % de ejemplos de clic y un 40 % de rechazo) y un presupuesto de computo en nube de unos 8 dolares, partiendo de un adaptador QLoRA de 4 bits seguido de 250 pasos en fp16. Con ese regimen, el autor reporta un 65,25 % de pass@1 crudo en OSWorld-G y un 29,93 % en UI-Vision, cifras que situan a un modelo de 4B por encima de varios sistemas de 7B y 8B en la tarea concreta de localizar elementos de interfaz.

El modelo hereda la arquitectura y las capacidades del Qwen3-VL-4B-Instruct subyacente, se distribuye bajo licencia Apache 2.0 y esta pensado como componente especializado dentro de pipelines de agentes de ordenador (computer-use), no como un asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (qwen3_vl), derivada de Qwen/Qwen3-VL-4B-Instruct con adaptador LoRA r=32 fusionado |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (llama.cpp / LM Studio); pesos fp16 en el repositorio principal; entrenamiento inicial en QLoRA 4 bits |
| Idiomas soportados | no disponible (las instrucciones de la model card estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3-VL: un codificador visual acoplado a un decodificador de lenguaje que procesa imagen y texto conjuntamente y genera texto autorregresivamente. Sobre los pesos base de Qwen3-VL-4B-Instruct se entreno un adaptador LoRA de rango 32 que posteriormente se fusiono en los pesos finales, de modo que la inferencia no requiere cargar el adaptador por separado. El repositorio tambien publica el adaptador PEFT original.

El entrenamiento se realizo en dos fases: un adaptador QLoRA de 4 bits seguido de 250 pasos adicionales en fp16, con un conjunto de aproximadamente 7.000 filas curadas (60 % de ejemplos de clic con coordenada correcta, 40 % de ejemplos de rechazo). La tarea se formula como generacion de una unica linea de accion (`click x=<int> y=<int>` en escala normalizada 0-999 o `refuse`), lo que simplifica la decodificacion y permite evaluacion greedy determinista. La innovacion principal no es arquitectonica sino metodologica: el autor publica los logs por muestra (1.128 filas de OSWorld-G y 5.479 de UI-Vision) con prompt exacto, texto crudo generado, coordenadas normalizadas y en pixeles, cajas o poligonos de referencia y sumas SHA-256, de forma que cualquiera puede recalcular las puntuaciones sin GPU.

## Capacidades

- GUI grounding: localiza un elemento descrito en lenguaje natural sobre una captura de escritorio, web o movil y devuelve una coordenada de clic normalizada.
- Abstención controlada: emite `refuse` cuando el elemento solicitado no esta presente, comportamiento entrenado de forma explicita (40 % del dataset).
- Percepcion visual de capturas de pantalla completas, sin recorte ni zoom iterativo.
- Salida estructurada de una sola linea de accion, adecuada para parseo directo en agentes.
- Capacidades heredadas del modelo base Qwen3-VL-4B-Instruct (comprension de imagen y texto, conversacion multimodal), aunque el ajuste esta orientado a la tarea de grounding.
- Soporte de tool calling y razonamiento multi-paso: no disponible de forma especifica en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de ordenador (computer-use): el modelo actua como modulo de localizacion que, dada una instruccion de alto nivel y una captura, devuelve la coordenada exacta sobre la que el agente debe hacer clic; su entrenamiento especifico en OSWorld-G lo hace adecuado para entornos de escritorio automatizados.
- Automatizacion de pruebas de interfaz: en pipelines de QA, el modelo puede localizar botones, campos o enlaces a partir de descripciones en lenguaje natural para generar acciones de prueba sobre builds web o de escritorio.
- RPA y automatizacion de flujos internos: integrado en un orquestador, traduce pasos de un procedimiento documentado en lenguaje natural a clics sobre aplicaciones legacy sin API.
- Asistencia a accesibilidad: convierte instrucciones verbales o textuales del usuario en coordenadas de clic sobre la pantalla, sirviendo de puente para usuarios con dificultades motoras.
- Deteccion de elementos ausentes: gracias a la clase `refuse`, puede usarse para verificar que un control esperado aparece en una pantalla concreta, por ejemplo en monitorizacion de regresiones de UI.
- Etiquetado y anotacion asistida: genera candidatos de coordenadas sobre capturas para acelerar la creacion de datasets de grounding, con la posibilidad de auditar cada prediccion mediante los JSONL publicados.
- Investigacion en grounding eficiente: sirve como referencia reproducible para estudiar cuanto rendimiento se obtiene con pocos datos y bajo presupuesto, dado que el autor publica logs y protocolo de evaluacion completos.

## Benchmarks y rendimiento

Todas las cifras de AA-VL-4B corresponden a una unica pasada greedy (`do_sample=False`) sobre los pesos fp16 fusionados, sin recorte de imagen, sin zoom iterativo, sin planificador ni reranking.

| Benchmark | AA-VL-4B (4B) | Correctas / total | Referencia publicada (contexto) |
|---|---|---|---|
| OSWorld-G (original) | 65,25 % | 368 / 564 | GUI-Owl-7B 55,9; UI-Venus-1.0-7B 54,6; Jedi-7B 54,1; UI-TARS-1.5-7B 52,8; Qwen2.5-VL-7B 31,4; MAI-UI-8B 60,1; UI-Venus-1.5-8B 69,7 |
| OSWorld-G (refinado) | 74,47 % | 420 / 564 | UI-Venus-1.0-7B 61,7; UI-Venus-1.5-8B 74,1 |
| UI-Vision (pool final) | 29,93 % | 1.640 / 5.479 | UI-TARS-72B 25,50; UI-Venus-1.0-7B 26,5; Phi-Ground 27,2; MAI-UI-2B 30,3; MAI-UI-8B 40,7; UI-Venus-1.5-8B 46,5 |

Desglose de UI-Vision por subconjunto: basico 39,28 % (696/1.772), funcional 37,75 % (669/1.772), espacial 14,21 % (275/1.935). El autor advierte que las cifras de terceros provienen de sus respectivos papers y leaderboards y pueden diferir en prompt de sistema, escalado de resolucion o arnes de evaluacion.

## Requisitos de hardware

- VRAM estimada: en fp16, los 4.437.815.808 parametros requieren aproximadamente 8,9 GB solo para pesos, mas activaciones y cache del codificador visual; en la practica, unos 10-12 GB para inferencia comoda. En cuantizacion GGUF de 4 bits, el peso baja a unos 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion por lotes y throughput alto; L40S o A10G para servicio; RTX 4090 (24 GB) para fp16 sin restricciones.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en fp16; en GPUs de 8-12 GB es preferible la version GGUF cuantizada.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `trust_remote_code=True` (ruta documentada por el autor); llama.cpp y LM Studio mediante el repositorio GGUF; vLLM, TGI u Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponible. La generacion se limita a 64 tokens nuevos con decodificacion greedy, lo que mantiene la latencia de salida baja, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | OSWorld-G | UI-Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AA-VL-4B | 4,44B | 65,25 % (original) / 74,47 % (refinado) | 29,93 % | Apache 2.0 | Hugging Face, GGUF y adaptador LoRA |
| UI-Venus-1.5-8B | 8B | 69,7 % | 46,5 % | no disponible | pesos publicados por sus autores |
| MAI-UI-8B | 8B | 60,1 % | 40,7 % | no disponible | pesos publicados por sus autores |
| UI-TARS-1.5-7B | 7B | 52,8 % | no disponible | no disponible | pesos publicados por sus autores |
| Qwen2.5-VL-7B (base sin ajuste GUI) | 7B | 31,4 % | no disponible | Apache 2.0 | Hugging Face |

AA-VL-4B supera en OSWorld-G original a varios modelos de 7B y 8B y en UI-Vision a UI-TARS-72B, pero queda por detras de UI-Venus-1.5-8B y MAI-UI-8B en UI-Vision. La comparacion debe leerse con cautela porque los arneses de evaluacion de terceros no son identicos.

## Limitaciones y advertencias

- El modelo esta especializado en grounding de un solo paso; no es un agente completo ni un asistente general, y no se documentan capacidades de planificacion multi-paso.
- El rendimiento en el subconjunto espacial de UI-Vision es notablemente bajo (14,21 %) frente a basico y funcional, lo que sugiere dificultades con relaciones espaciales complejas.
- Entrenado con solo unas 7.000 muestras, por lo que puede generalizar peor a dominios visuales o idiomas no representados en ese conjunto.
- Riesgo de alucinacion de coordenadas: el modelo puede devolver un clic plausible sobre un elemento inexistente; la clase `refuse` mitiga pero no elimina este riesgo.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Idiomas soportados no declarados; las instrucciones de ejemplo estan en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct impone sus propios terminos que conviene revisar.
- El autor advierte que las cifras de referencia de terceros pueden no ser directamente comparables por diferencias de prompt, resolucion y arnes.
- Repositorio con muy poca traccion (34 descargas, 0 likes) y creado en octubre de 2026; no hay evidencia de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emirozcan16/AA-VL-4B
- Cuantizaciones GGUF: https://huggingface.co/emirozcan16/AA-VL-4B-GGUF
- Adaptador LoRA (PEFT): https://huggingface.co/emirozcan16/AA-VL-4B-adapter
- Demo interactiva de predicciones OSWorld-G: https://huggingface.co/spaces/emirozcan16/AA-VL-4B-demo
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Protocolo de verificacion y logs: VERIFY.md, osworld_g_predictions.jsonl, predictions.jsonl y osworld_g_eval.py en el repositorio del modelo
