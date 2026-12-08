# jamescaden/Kestrel-Osmium-1.5B

## Resumen

Kestrel Osmium 1.5B es un modelo de lenguaje de 1.777.088.000 parámetros publicado por el desarrollador independiente jamescaden (bajo la marca DudZ) en diciembre de 2026. Se trata de un merge 50/50 modificado de dos modelos de razonamiento de la familia Qwen2: DeepSeek-R1-Distill-Qwen-1.5B y Qwen2.5-Math-1.5B-Instruct, con excepciones puntuales en las filas de vocabulario incompatibles entre ambos progenitores. El resultado es un checkpoint orientado a tareas de razonamiento matemático y generación de texto, empaquetado en un formato propietario de compresión sin pérdida denominado DOSM.

La relevancia del proyecto no reside tanto en el modelo en sí como en su envoltorio: el autor distribuye los pesos en un formato comprimido (.dosm) que reduce el fichero original en un 35,27 % (de 3,56 GB a 2,31 GB) preservando los 339 hashes de tensores. Para ello, el runtime decodifica 196 matrices de proyección en la GPU al arrancar y mantiene los pesos empaquetados durante la generación. El paquete incluye un runtime para Windows x64 con kernels experimentales para SM120 y requiere CUDA 13.5.

La arquitectura subyacente es un transformer decoder-only de tipo Qwen2 con 1.5B parámetros nominales, plantilla de chat de Qwen y una ventana de contexto de 4.096 tokens. La licencia es Apache 2.0, con la salvedad de que se retiene la licencia MIT original de DeepSeek en un fichero aparte. El modelo se distribuye sin inferencia alojada y con soporte nativo de Hugging Face no asumido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), merge 50/50 de DeepSeek-R1-Distill-Qwen-1.5B y Qwen2.5-Math-1.5B-Instruct |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Formato propietario DOSM (Quick y Compact); no se documentan cuantizaciones estándar tipo GGUF Q4/Q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con licencia MIT de DeepSeek retenida) |
| Formato de pesos | .dosm (formato propietario comprimido sin pérdida); requiere el decodificador incluido en el runtime |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es un merge de pesos (model merging) entre DeepSeek-R1-Distill-Qwen-1.5B y Qwen2.5-Math-1.5B-Instruct, ambos construidos sobre la arquitectura Qwen2. El autor aplica una media 50/50 de los tensores con excepciones en las filas de vocabulario incompatibles, lo que produce un checkpoint híbrido que hereda el comportamiento de razonamiento del distill de DeepSeek y el sesgo matemático del modelo de Qwen. No se documenta ningún proceso adicional de RLHF, DPO ni fine-tuning posterior al merge.

La innovación técnica principal es el formato DOSM: una compresión sin pérdida del GGUF fusionado que el runtime decodifica parcialmente en GPU al arrancar (196 matrices de proyección) y mantiene empaquetada durante la generación, delegando al CPU la gestión del archivo y otros datos. El autor advierte que el procesamiento de prompts puede expandir temporalmente las matrices en memoria. El término "lossless" se refiere únicamente al GGUF fusionado, no a los modelos originales: el paso de media altera ambos progenitores.

## Capacidades

- Generación de texto y razonamiento de tipo cadena de pensamiento, heredado de DeepSeek-R1-Distill (el modelo tiende a explicar sus respuestas incluso cuando se le pide una sola cifra o palabra).
- Razonamiento matemático y resolución de problemas aritméticos y algebraicos, por la influencia de Qwen2.5-Math-1.5B-Instruct.
- Generación de código y respuestas técnicas (capacidad heredada de los progenitores, no evaluada de forma específica en la model card).
- Soporte de plantilla de chat de Qwen para conversaciones multi-turno.
- Capacidades multilingües: no documentadas; la model card no especifica idiomas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito con etiquetas think.

## Casos de uso

- Asistencia matemática local en escritorio: el modelo puede resolver problemas aritméticos y algebraicos en una máquina Windows con GPU NVIDIA, sin conexión a internet, gracias a su runtime autocontenido y a su ventana de 4.096 tokens.
- Tutor de razonamiento paso a paso: su tendencia a explicar las respuestas (documentada por el autor) lo hace adecuado para entornos educativos donde se busca el desarrollo del razonamiento y no solo la respuesta final.
- Prototipado de pipelines de razonamiento en local: investigadores que quieran experimentar con merges de modelos pequeños pueden usar el checkpoint como base y comparar su comportamiento frente a los progenitores originales.
- Generación de código en entornos aislados: al ejecutarse en loopback y sin autenticación, encaja en estaciones de trabajo air-gapped para tareas de autocompletado o generación de snippets, siempre con verificación manual del código producido.
- Evaluación de técnicas de compresión de pesos: el formato DOSM y su runtime sirven como banco de pruebas para estudiar el impacto de la compresión sin pérdida en latencia, throughput y uso de VRAM en GPUs consumer de gama alta.
- Chat local de propósito general con contexto corto: para conversaciones de hasta 4.096 tokens en Windows con una RTX 5090, el modelo ofrece una alternativa ligera (2,3 GB en disco) sin dependencia de servicios en la nube.
- Docencia y demostraciones de model merging: útil para ilustrar en clase cómo la media de pesos entre dos modelos de la misma familia produce comportamientos híbridos y qué artefactos aparecen (por ejemplo, respuestas más largas de lo solicitado).

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye mediciones de runtime en una RTX 5090 con una sola petición, comparando el GGUF fusionado original con las variantes Quick y Compact:

| RTX 5090, peticion unica | GGUF fusionado original | Quick | Compact |
|---|---:|---:|---:|
| Fichero de pesos (GB decimales) | 3,560416 | 2,317794 | 2,304645 |
| Buffer de pesos en GPU (MiB) | 2.944,68 | 2.398,02 | 2.339,45 |
| Tiempo hasta el primer texto (s) | 1,338 | 1,515 | 1,860 |
| Tokens de prompt por segundo | 36.971 | 37.452 | 36.601 |
| Tokens generados por segundo | 379,19 | 398,72 | 391,82 |

El autor indica que son medianas de tres lanzamientos en desarrollo con ficheros en caché, excluyendo descargas iniciales, arranque de Python y renderizado del navegador. En una prueba local de 72 respuestas, el modelo acertó 59/72 según revisión manual de contenido, aunque ninguna de las 72 respuestas completas coincidió literalmente con las claves cortas tras recortar y ignorar mayúsculas. El propio autor advierte que esta prueba no permite establecer capacidad general ni un ranking global.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3-2,4 GiB solo para los pesos en GPU (buffer medido), más memoria adicional para contexto, buffers temporales y CUDA.
- GPU recomendadas: NVIDIA RTX 5090 (SM120) es la única verificada. Los kernels experimentales requieren controlador compatible con CUDA 13.5.
- Otras GPUs: no verificadas por el autor; el soporte para arquitecturas anteriores (Ampere, Ada) no está confirmado.
- Cabe en GPU consumer: sí, en principio en cualquier GPU con al menos 4-6 GB de VRAM, aunque solo la RTX 5090 está validada.
- Opciones de despliegue: runtime propietario incluido en el ZIP para Windows x64 (Run-Quick.cmd o Run-Combined.cmd), con servidor local en http://127.0.0.1:8080/. No se documenta soporte para vLLM, llama.cpp estándar, Ollama ni TGI; el loader del Kestrel basado en Qwen4 no puede abrir estos ficheros.
- Latencia y throughput: en RTX 5090, 1,3-1,9 s hasta el primer texto y 379-399 tokens generados por segundo según variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Kestrel Osmium 1.5B | 1,777 M | 4.096 | Apache 2.0 (+ MIT DeepSeek) | .dosm propietario, runtime Windows | Merge 50/50, solo RTX 5090 verificado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M aprox. | 32.768 (tipico en Qwen2) | MIT | safetensors, GGUF, amplio ecosistema | Progenitor; razonamiento con cadena de pensamiento |
| Qwen2.5-Math-1.5B-Instruct | 1.500 M aprox. | 4.096 (tipico) | Apache 2.0 | safetensors, GGUF, amplio ecosistema | Progenitor; especializado en matemáticas |
| Qwen2.5-1.5B-Instruct | 1.500 M aprox. | 32.768 | Apache 2.0 | safetensors, GGUF, vLLM, Ollama | Alternativa generalista de la misma familia |

No se dispone de datos de benchmarks comparativos publicados por el autor que permitan contrastar el rendimiento del merge frente a sus progenitores en tareas estándar.

## Limitaciones y advertencias

- El modelo es un merge de pesos, no un entrenamiento: el autor reconoce que la media altera ambos progenitores y que no hay evaluación de capacidad general.
- En la prueba de 72 respuestas, el modelo tendió a explicar sus respuestas a pesar de las instrucciones de dar solo un número o una palabra; ninguna coincidió literalmente con las claves cortas.
- Riesgo de alucinación no cuantificado; el autor recomienda verificar de forma independiente las respuestas importantes y el código generado.
- Contexto limitado a 4.096 tokens, inferior al típico de los modelos Qwen2 de la misma familia.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe adecuado.
- El formato .dosm es propietario y requiere el decodificador incluido; el codificador privado no se distribuye. No hay soporte nativo en Hugging Face ni inferencia alojada.
- Hardware verificado únicamente en Windows x64 con RTX 5090 (SM120) y CUDA 13.5; otras GPUs no están validadas.
- El servidor local no tiene autenticación: debe mantenerse en loopback y usarse solo con ficheros de confianza.
- Licencia Apache 2.0 para el merge, con la licencia MIT de DeepSeek retenida; los componentes del runtime del ZIP tienen términos separados que deben revisarse antes de uso comercial.
- El autor advierte que el loader del Kestrel basado en Qwen4 no puede abrir estos ficheros, lo que limita la interoperabilidad con el resto de su ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/Kestrel-Osmium-1.5B
- Runtime Windows x64 (ZIP): https://huggingface.co/jamescaden/Kestrel-Osmium-1.5B/resolve/main/Kestrel-Osmium-Windows-x64.zip
- Pesos Quick (.dosm): https://huggingface.co/jamescaden/Kestrel-Osmium-1.5B/resolve/main/Kestrel-Quick.dosm
- Pesos Compact (.dosm): https://huggingface.co/jamescaden/Kestrel-Osmium-1.5B/resolve/main/Kestrel-Compact.dosm
- Repositorio de integración y formato: https://github.com/skidneydudz/Kestrel/tree/main/integration
- Modelo Kestrel basado en Qwen4: https://huggingface.co/jamescaden/Kestrel
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo base Qwen2.5-Math-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
