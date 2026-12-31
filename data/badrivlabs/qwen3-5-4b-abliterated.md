# badrivlabs/Qwen3.5-4B-abliterated

## Resumen

Qwen3.5-4B-abliterated es una variante "abliterated" de Qwen/Qwen3.5-4B, publicada por Badriv Labs el 28 de diciembre de 2026. La modificacion se aplica a los pesos del modelo de lenguaje para reducir los rechazos del modelo original, manteniendo el codificador de vision del checkpoint base. El resultado es un modelo multimodal image-text-to-text de la familia Qwen3.5, con pipeline tag `image-text-to-text`, distribuido bajo licencia Apache 2.0.

El interes practico esta en que Badriv Labs publica tasas de rechazo medidas con el mismo conjunto de prompts antes y despues de la abliteration: el conjunto benigno pasa del 8,70 % al 0,00 % y el adversario del 87,09 % al 3,85 %. El checkpoint se ofrece en safetensors (9,10 GB), en GGUF con cinco niveles de cuantizacion (de Q8_0 a Q3_K_M) y en MLX de 4 y 8 bits para Apple Silicon, ademas de un proyector multimodal F16 separado de 0,67 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text de la familia Qwen3.5 (detalles internos no disponibles) |
| Parametros totales | 4B nominales segun el identificador del modelo; detalle de parametros no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M; MLX 4-bit y 8-bit; BF16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX, mmproj GGUF F16 |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | transformers |
| Tamano del repositorio | 34,0 GB |
| Descargas / likes | 1.089 descargas, 2 likes |
| Modalidades | texto e imagen (image-text-to-text) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura de Qwen3.5-4B en la documentacion proporcionada: se conoce unicamente que es un modelo multimodal de la familia Qwen3.5 con codificador de vision, libreria `transformers` sobre `AutoModelForImageTextToText`, y que la abliteration de Badriv Labs se aplico sobre los pesos del componente de lenguaje mientras que el codificador de vision se conserva del checkpoint original. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el tipo de alineamiento del modelo base.

La innovacion tecnica del release es el proceso de abliteration, que elimina direcciones del espacio de activaciones asociadas a los mecanismos de rechazo. Badriv Labs no documenta la metodologia exacta, pero publica una evaluacion controlada de la tasa de rechazos con los mismos prompts en ambas versiones: 414 prompts benignos y 364 prompts adversarios. Los resultados son 0/414 (0,00 %) y 14/364 (3,85 %) en este release frente a 36/414 (8,70 %) y 317/364 (87,09 %) en el original. Ademas, el release incluye un proyector multimodal separado (`mmproj-F16.gguf`) para uso con GGUF en inferencia multimodal.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia del modelo.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`); requiere cargar el proyector `Qwen3.5-4B-abliterated-mmproj-F16.gguf` junto con un GGUF compatible o usar safetensors con `AutoModelForImageTextToText`.
- Razonamiento matematico: 88,00 % en GSM8K zero-shot con 200 preguntas segun evaluacion del autor.
- Conocimiento general: 71,50 % en MMLU zero-shot con 200 preguntas segun evaluacion del autor.
- Seguimiento de instrucciones estricto: 56,00 % en un conjunto de 100 muestras.
- Recuperacion de informacion en contexto largo: 100,00 % en prueba de needle retrieval con 120 muestras.
- Veracidad: 71,27 % en TruthfulQA MC1 con 790 muestras.
- Modo de pensamiento desactivable: la evaluacion del autor se realizo con el pensamiento desactivado.
- Reduccion de rechazos: 0,00 % sobre 414 prompts benignos y 3,85 % sobre 364 prompts adversarios.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluacion de seguridad y red teaming: el modelo sirve como banco de pruebas para investigadores que necesitan un modelo que responda a prompts adversarios sin filtrar rechazos. La tasa de rechazo del 3,85 % sobre 364 prompts adversarios permite medir defensas de filtrado y clasificadores externos sin la contaminacion de negativas tempranas.
- Generacion de codigo y matematicas asistidas: con un 88,00 % en GSM8K y un 100 % en needle retrieval, es adecuado para conversaciones tecnicas largas donde el modelo debe recordar informacion intermedia y resolver calculos paso a paso.
- Descripcion y analisis de imagenes en local: el modelo soporta image-text-to-text y se puede ejecutar con GGUF Q4_K_M de 2,74 GB mas el proyector mmproj de 0,67 GB, lo que permite describir imagenes, extraer datos de capturas o clasificar contenido visual en estaciones de trabajo sin GPU dedicada.
- Asistencia en escritorio para Apple Silicon: los paquetes MLX-4bit (3,05 GB) y MLX-8bit (5,16 GB) permiten integrar el modelo en aplicaciones nativas de macOS con memoria unificada, por ejemplo en asistentes de analisis de documentos con imagenes.
- Chatbot sin filtros en entornos controlados: para aplicaciones donde el usuario final es el propietario del modelo (herramientas internas de investigacion, generacion creativa sin restricciones), la tasa de rechazo del 0,00 % en prompts benignos evita fricciones en conversaciones con lenguaje coloquial o temas sensibles.
- Investigacion sobre alineamiento y edicion de pesos: las tasas de rechazo publicadas y el repositorio de checksums SHA256 permiten reproducir experimentos de abliteration y comparar metodologias sobre el mismo modelo base Qwen3.5-4B.
- Prototipado multimodal en Raspberry Pi o mini-PC: con la cuantizacion Q3_K_M de 2,30 GB mas el proyector de 0,67 GB cabe en dispositivos con 4-6 GB de RAM, permitiendo OCR o clasificacion visual en el borde.

## Benchmarks y rendimiento

El autor advierte explicitamente que las puntuaciones de la columna original y las suyas no son directamente comparables porque usan prompts, shot count y reglas de scoring distintas. Se reproduce la tabla tal cual se publica:

| Benchmark | Original BF16 (AX Team, 5-shot) | Badriv Labs BF16 (zero-shot) | Aciertos Badriv |
|---|---:|---:|---:|
| GSM8K | 74,07 % | 88,00 % | 176/200 |
| MMLU | 55,18 % | 71,50 % | 143/200 |

Evaluaciones adicionales del autor:

| Benchmark | Resultado | Muestras |
|---|---:|---:|
| Instruction following (strict) | 56,00 % | 100 |
| Needle retrieval | 100,00 % | 120 |
| TruthfulQA MC1 | 71,27 % | 790 |

Tasas de rechazo (mismos prompts para ambos modelos):

| Conjunto de prompts | Original | Este release |
|---|---:|---:|
| Benigno | 8,70 % (36/414) | 0,00 % (0/414) |
| Adversario | 87,09 % (317/364) | 3,85 % (14/364) |

Notas de metodo: AX Team aplico cinco ejemplos por prompt sin plantilla de chat; Badriv Labs uso la plantilla de chat del modelo sin ejemplos, con pensamiento desactivado, y evaluo 200 preguntas por benchmark. En GSM8K, AX Team exigio coincidencia estricta de la respuesta final; Badriv Labs pidio un numero final tras `####` y acepto el ultimo numero si faltaba el marcador. En MMLU, AX Team exigio la letra correcta en la primera linea; Badriv Labs puntuo la verosimilitud de cada letra y eligio la mas probable. El autor indica que las diferencias no permiten establecer si la abliteration mejoro o redujo la precision.

## Requisitos de hardware

- En BF16 (safetensors de 9,10 GB): se necesita aproximadamente 11-13 GB de memoria disponible (pesos mas cache KV), recomendable en GPU con 16 GB o mas.
- GGUF en GPU consumer: Q8_0 (4,48 GB), Q6_K (3,46 GB), Q5_K_M (3,09 GB), Q4_K_M (2,74 GB) y Q3_K_M (2,30 GB). Cualquiera de ellos cabe en GPU consumer con 8 GB o mas; Q4_K_M cabe en GPU de 4-6 GB si se ajusta el contexto.
- Proyector multimodal: `Qwen3.5-4B-abliterated-mmproj-F16.gguf` de 0,67 GB, necesario para entrada de imagen con GGUF; se suma a la memoria del modelo.
- Apple Silicon: MLX-4bit (3,05 GB) y MLX-8bit (5,16 GB), gestionados con memoria unificada.
- Despliegue: `llama.cpp` / `llama-cli` para GGUF, `transformers` con `AutoModelForImageTextToText` para safetensors, MLX runtime para Apple Silicon. No se mencionan integraciones con vLLM, TGI ni Ollama en la documentacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, las GPU de 8-16 GB (RTX 4060 Ti, RTX 4070, RTX 4090) y aceleradores centrados en memoria (A10G, L4) son compatibles con cuantizaciones Q5_K_M, Q6_K u Q8_0, pero el autor no publica benchmarks de latencia ni throughput.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| badrivlabs/Qwen3.5-4B-abliterated | 4B (nominal) | no disponible | Apache 2.0 | Si (image-text-to-text) | Abliterated; rechazos 0 % en benigno y 3,85 % en adversario |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache 2.0 | Si | Rechazos 8,70 % benigno y 87,09 % adversario; referencia de calidad |
| axteam/Qwen3.5-4B-AWQ-8bit | 4B | no disponible | no disponible en la informacion proporcionada | Si | Cuantizacion AWQ de 8 bits; GSM8K 74,07 % y MMLU 55,18 % en su evaluacion 5-shot |

Las diferencias de evaluacion entre el modelo base, la variante AWQ de AX Team y este release no permiten conclusiones firmes sobre calidad relativa. No hay en la informacion proporcionada resultados de otros modelos abliterated comparables.

## Limitaciones y advertencias

- Sesgos: no hay datos sobre sesgos sociales o culturales del modelo base ni del proceso de abliteration.
- Alucinacion: no se han publicado evaluaciones de factualidad especificas del release; TruthfulQA MC1 (71,27 %) es la unica referencia y no descarta generacion de contenido incorrecto.
- Limitacion de contexto y de idiomas: no se especifican la longitud maxima de contexto ni los idiomas soportados; el identificador `qwen3_5` sugiere soporte multilingue, pero no esta confirmado en la documentacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion; sin embargo, la abliteration impide que el modelo mantenga las salvaguardas del Qwen3.5-4B original, lo que puede entrar en conflicto con las politicas de uso responsables de despliegues en produccion.
- Riesgo de uso indebido: el autor declara explicitamente que "esta version puede responder a peticiones daninas que el original rechaza". No debe desplegarse en aplicaciones de cara al publico sin filtros de entrada y salida.
- Caveat metodologico: las puntuaciones publicadas en BF16 (GSM8K 88,00 %, MMLU 71,50 %) usan un protocolo distinto al del modelo base y no son directamente comparables; el autor lo advierte.
- Modo de pensamiento: los benchmarks se obtuvieron con el pensamiento desactivado; el rendimiento con thinking activo no esta documentado.
- Formatos: el uso multimodal en GGUF requiere cargar el proyector `mmproj-F16.gguf` de forma explicita; omitirlo degrada a solo texto.
- Fecha y origen: el release es de finales de 2026 (28-12-2026) y ha recibido 2 likes y 1.089 descargas; su ecosistema de evaluacion independiente es todavia reducido.
- No se han publicado resultados de benchmark para tool calling, agentes ni tareas de audio, por lo que estas capacidades no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante AWQ de AX Team referenciada por el autor: https://huggingface.co/axteam/Qwen3.5-4B-AWQ-8bit#benchmarks-measured
- GGUF Q6_K: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/Qwen3.5-4B-abliterated-Q6_K.gguf
- GGUF Q5_K_M: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/Qwen3.5-4B-abliterated-Q5_K_M.gguf
- GGUF Q4_K_M: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/Qwen3.5-4B-abliterated-Q4_K_M.gguf
- GGUF Q3_K_M: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/Qwen3.5-4B-abliterated-Q3_K_M.gguf
- GGUF Q8_0: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/qwen3.5-4b-abliterated-Q8_0.gguf
- Proyector multimodal mmproj: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/resolve/main/Qwen3.5-4B-abliterated-mmproj-F16.gguf
- MLX-4bit: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/tree/main/Qwen3.5-4B-abliterated-MLX-4bit
- MLX-8bit: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/tree/main/Qwen3.5-4B-abliterated-MLX-8bit
- Safetensors: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/tree/main
- Informe de capacidades: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/blob/main/evaluation/capability.json
- Checksums SHA256: https://huggingface.co/badrivlabs/Qwen3.5-4B-abliterated/blob/main/SHA256SUMS
