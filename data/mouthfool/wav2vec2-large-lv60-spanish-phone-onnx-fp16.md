# mouthfool/wav2vec2-large-lv60-spanish-phone-onnx-fp16

## Resumen

`wav2vec2-large-lv60-spanish-phone-onnx-fp16` es un reconocedor de fonemas en castellano derivado de `mouthfool/wav2vec2-large-lv60-spanish-phone`, exportado a formato ONNX con pesos en media precision (fp16). Lo publica el usuario `mouthfool` y forma parte del motor de pronunciacion del juego Mouthful, orientado a dispositivos moviles.

El modelo resuelve una tarea concreta: convertir una onda de audio de 16 kHz en una secuencia de logits sobre un vocabulario de fonemas del espanol, con una trama cada 20 ms, pensado para evaluar la pronunciacion del jugador mediante decodificacion CTC. Su relevancia practica esta en que ofrece una version cuantizada y portable (ONNX fp16) de un modelo wav2vec2-large, lo que permite ejecutarlo en entornos sin PyTorch y con menor huella de memoria.

No se dispone de informacion sobre el numero exacto de parametros del checkpoint base mas alla de la arquitectura wav2vec2-large referenciada en el nombre, ni sobre el dataset de entrenamiento o los idiomas formalmente declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | no disponible (arquitectura wav2vec2-large, cifra exacta no declarada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; trama de salida cada 20 ms) |
| Tipos de cuantizacion | fp16 (pesos en media precision); checkpoint base en precision completa |
| Idiomas soportados | espanol (fonemas); campo `language` no declarado en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), mas `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un `wav2vec2-large` adaptado a reconocimiento de fonemas del espanol. La entrada es `input_values`, una forma de onda float32 de forma `(1, samples)` muestreada a 16 kHz y normalizada a media cero y varianza unitaria. La salida es `logits` de forma `(1, frames, vocab)` en float32, con una trama cada 20 ms, lo que corresponde a la rejilla tipica de wav2vec2 tras el submuestreo del encoder convolucional.

El checkpoint original (`mouthfool/wav2vec2-large-lv60-spanish-phone`) se exporto a ONNX con pesos en fp16 para su uso en movil dentro del juego Mouthful. La model card indica que `pad_token_id` en `config.json` corresponde al token blank de CTC, lo que confirma que la decodificacion esperada es CTC sobre la secuencia de logits. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en tareas ASR). El nombre `lv60` sugiere el checkpoint base `wav2vec2-large-lv60` de Facebook, pero no se documenta explicitamente el proceso de adaptacion al espanol.

## Capacidades

- Reconocimiento de fonemas del espanol a partir de audio de 16 kHz.
- Salida a nivel de trama (una cada 20 ms) compatible con decodificacion CTC.
- Evaluacion de pronunciacion: la model card reporta tasas de aprobado del juego sobre clips de test.
- Ejecucion en entornos ONNX Runtime, incluidos dispositivos moviles, gracias a los pesos fp16.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No se documenta soporte multilingue mas alla del espanol.

## Casos de uso

- Evaluacion de pronunciacion en aplicaciones de aprendizaje de idiomas: el modelo produce logits por trama cada 20 ms que, decodificados con CTC, permiten comparar la secuencia de fonemas emitida por el usuario con la esperada y calcular una puntuacion de acierto, como hace el juego Mouthful.
- Juegos moviles de pronunciacion: al estar exportado a ONNX fp16, puede integrarse en apps Android/iOS con ONNX Runtime sin dependencia de PyTorch, reduciendo el tamano del binario y el consumo de memoria.
- Deteccion de pares minimos: la model card reporta un 50 % de aceptacion de "near misses" en pares minimos con la puntuacion espanola del juego, lo que lo hace util para ejercicios de discriminacion fonetica.
- Transcripcion fonetica para corpus de investigacion: permite generar alineaciones foneticas a nivel de trama (20 ms) sobre grabaciones en espanol para estudios de acustica o fonetica.
- Preprocesado para pipelines de sintesis o correccion: los fonemas reconocidos pueden alimentar sistemas de feedback automatico en herramientas de logopedia o entrenamiento de acento.
- Filtrado y control de calidad de datasets de voz: al ejecutarse en ONNX Runtime puede desplegarse en servidores ligeros para etiquetar o verificar pronunciacion de grabaciones a gran escala.
- Prototipado rapido en navegador o edge: la exportacion ONNX facilita ejecutar el reconocedor en entornos web (ONNX Runtime Web) o dispositivos de bajo consumo para demos interactivas.

## Benchmarks y rendimiento

La model card solo reporta metricas propias del juego Mouthful sobre clips de test:

| Metrica | Valor |
|---|---|
| Frases nativas del juego aprobadas | 97,3 % |
| Pares minimos ("near misses") aceptados | 50 % (con la puntuacion espanola del juego) |

No se han publicado resultados de benchmarks estandar (por ejemplo WER/CER sobre corpus publicos, MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,6 GB, lo que da una cota superior del peso en disco de `model_fp16.onnx`; la memoria en runtime depende de la longitud del audio de entrada y del grafo ONNX.
- GPU recomendadas: no disponibles. Al ser un modelo wav2vec2-large en fp16, cabe previsiblemente en GPUs consumer (por ejemplo RTX 3060 o superiores) y en GPUs de datacenter (A100, H100) sin problema, aunque no hay cifras publicadas.
- Cabe en GPU consumer: si, el formato fp16 y el tamano del repo (0,6 GB) son compatibles con GPUs consumer; no se especifica el modelo minimo.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Mobile y ONNX Runtime Web). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mouthfool/wav2vec2-large-lv60-spanish-phone-onnx-fp16` (este) | no disponible (wav2vec2-large) | audio 16 kHz, trama cada 20 ms | 97,3 % frases nativas; 50 % near misses (juego Mouthful) | Apache-2.0 | ONNX fp16 en Hugging Face |
| `mouthfool/wav2vec2-large-lv60-spanish-phone` (base) | no disponible (wav2vec2-large) | audio 16 kHz | no disponible en la informacion | Apache-2.0 (heredada) | checkpoint base en Hugging Face |
| `facebook/wav2vec2-large-lv60` | ~317 M (arquitectura wav2vec2-large) | audio 16 kHz | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Otros reconocedores de fonemas en espanol | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al checkpoint base y a la arquitectura de referencia; no se han encontrado en la informacion proporcionada otros modelos de fonemas en espanol con datos comparables.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de robustez frente a acentos, ruido o habla espontanea.
- Riesgo de alucinacion: en un modelo CTC de reconocimiento fonetico el riesgo se manifiesta como sustituciones, inserciones o borrados de fonemas, especialmente en audio ruidoso; no hay metricas publicadas de CER/WER.
- La tasa de aceptacion del 50 % en pares minimos indica una sensibilidad limitada para discriminar contrastes foneticos finos con la puntuacion del juego.
- El campo de idiomas no esta declarado en la model card; el soporte se limita al espanol segun el nombre y la descripcion.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de distribucion de la licencia en productos derivados.
- El modelo esta orientado a un caso de uso concreto (juego de pronunciacion); su uso fuera de ese dominio (por ejemplo ASR general) no esta validado en la informacion disponible.
- Solo se ofrece el formato ONNX fp16; no hay versiones GGUF, safetensors ni cuantizaciones de menor precision documentadas en este repositorio.
- El pipeline no esta declarado en los metadatos de Hugging Face, por lo que las herramientas automaticas pueden no detectar la tarea correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wav2vec2-large-lv60-spanish-phone-onnx-fp16
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-spanish-phone
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
