# coolthor/Needletail-Qwen4-35B-A3B-Uncensored-FTQ-GGUF

## Resumen

Needletail 35B Uncensored es una cuantización GGUF en formato FTQ del modelo base Swift Qwen4-35B-A3B, publicada por el usuario coolthor (ai-muninn). Se trata de un modelo MoE de 35.896.231.808 parámetros totales comprimido en un archivo de 13,4 GB, un 39% más pequeño que una cuantización de 4 bits convencional (21,9 GB). El objetivo declarado es caber con holgura en GPUs consumer con 20 GiB o más de VRAM —incluidas RTX 2080 Ti modificadas a 22 GB y RTX 5090— manteniendo una ventana de contexto de 262.144 tokens compartida entre hasta cuatro peticiones simultáneas.

El modelo conserva capacidades multimodales (pipeline image-text-to-text: lee imágenes) y de llamada a herramientas, y añade dos modificaciones propias del autor: un refuerzo del conocimiento sobre Taiwán y un mecanismo de anulación de rechazos ("uncensoring") integrado en el archivo y activado por defecto. La ficha indica asimismo que el archivo solo puede abrirse con el motor Restomod del autor (fork de llama.cpp), que requiere unos 12 GB de memoria de sistema libres para cargar una tabla n-grama de 11,5 GB; llama.cpp estándar, Ollama y LM Studio no son compatibles. Se publica bajo licencia Apache 2.0 con 9.403 descargas registradas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer; modelo base Swift Qwen4-35B-A3B; codificador de imagen integrado |
| Parámetros totales | 35.896.231.808 (35,9B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (compartidos entre hasta 4 peticiones simultáneas) |
| Tipos de cuantización | FTQ (formato propio del ecosistema FTQ); archivo publicado de 13,4 GB |
| Idiomas soportados | inglés (en), chino (zh); el autor destaca chino tradicional y conocimiento sobre Taiwán |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización FTQ, requiere motor Restomod) |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos (MoE) según los metadatos del repositorio y los tags del autor, derivada de Swift Qwen4-35B-A3B y adaptada a entrada multimodal de imagen y texto. No se dispone en la información proporcionada de detalles sobre número de expertos, dimensión de las capas, atención utilizada (completa o lineal) ni otros pormenores arquitectónicos del modelo base.

En cuanto al entrenamiento, no hay datos disponibles sobre el número de tokens, la composición del conjunto de datos ni el proceso de ajuste (RLHF, DPO u otros) del modelo base. Las modificaciones documentadas se limitan a tres puntos sobre la cuantización: (1) compresión FTQ hasta 13,4 GB manteniendo, según el autor, un 92,9% de coincidencia en la predicción del siguiente token respecto al modelo original de 16 bits (72 GB), cifra idéntica a la de la cuantización de 4 bits convencional; (2) refuerzo del conocimiento sobre Taiwán; y (3) un mecanismo de anulación de rechazos implementado en el archivo GGUF (desactivable con la variable de entorno `LLAMA_OUTPUT_CAP=0`) que, en las pruebas del autor sobre 24 preguntas sensibles, redujo los rechazos de 6-7 a 0. Además, el repositorio referencia un modelo borrador opcional para decodificación especulativa, cuyo rendimiento se detalla en la sección de hardware.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text; el codificador de imagen queda incluido en el consumo de VRAM reportado).
- Llamada a herramientas (tool calling) y uso en entornos de agentes, según la ficha del autor.
- Contexto largo de 262.144 tokens, con recuperación de datos en textos de hasta 160.000 tokens (prueba de 1.020 números extraídos con señuelos casi idénticos: 905 aciertos).
- Multilingüismo limitado a inglés y chino (incluido chino tradicional).
- Modo de razonamiento ("thinking") presente en el modelo base, con opción de desactivarlo; las pruebas de velocidad y precisión del autor se hicieron con thinking desactivado.
- Conocimiento reforzado sobre Taiwán.
- Comportamiento sin rechazos por defecto (mecanismo "uncensored" integrado, activable/desactivable por variable de entorno con el motor Restomod).

## Casos de uso

- Asistentes locales autoalojados en hardware modesto: con 19,4-19,9 GiB de VRAM (incluido el codificador de imagen) el modelo cabe en una RTX 2080 Ti de 22 GB o una RTX 5090, lo que permite desplegar un asistente conversacional de 35B en equipos de escritorio o servidores domésticos sin GPU de centro de datos.
- Análisis de documentos extensos: la ventana de 262.144 tokens y la capacidad medida de extraer cifras de textos de 40.000-160.000 tokens lo hacen apto para resumir contratos, informes o expedientes largos y responder preguntas sobre ellos.
- Atención al cliente con varias conversaciones concurrentes: el contexto se reparte entre hasta cuatro peticiones simultáneas con un rendimiento agregado de 196 tok/s en RTX 2080 Ti y 722 tok/s en RTX 5090, suficiente para gestionar varios usuarios en paralelo.
- Procesamiento de documentos con imágenes: el soporte image-text-to-text permite extraer información de capturas, formularios escaneados o diagramas dentro de un flujo conversacional.
- Agentes con llamada a herramientas: integrable como backend de agentes que consultan APIs o ejecutan funciones, con la cautela de desactivar el modo "uncensored" (`LLAMA_OUTPUT_CAP=0`) si se exige un filtrado de rechazos en producción.
- Investigación sobre seguridad y evaluación de modelos: la versión permiten activar o desactivar el mecanismo de anulación de rechazos, lo que facilita estudios comparativos sobre tasas de negativa y comportamiento en preguntas sensibles.
- Entornos con requisitos de conocimiento regional sobre Taiwán: el ajuste declarado mejora la respuesta en preguntas relacionadas con esa región, útil para aplicaciones localizadas en chino tradicional.
- Prototipado sin GPU de gama alta: la tasa de prefill de 2.300 tok/s en RTX 2080 Ti permite explorar casos de contexto largo con hardware de 2018.

## Benchmarks y rendimiento

| Prueba | Needletail (13,4 GB) | Cuantización 5 bits (25,6 GB) | Notas |
|---|---|---|---|
| 574 preguntas difíciles (250 MuSR + 160 MATH nivel 4-5 + 164 HumanEval+), thinking off | 457 aciertos (458 y 454 con "uncensoring" en dos ejecuciones posteriores) | 458 aciertos | El autor indica que las diferencias son compatibles con azar |
| Extracción de 1.020 números en textos largos con señuelos | 905 aciertos | 859 aciertos | En los primeros 50 textos iban igualados (262 vs 265 de 300); la ventaja completa procede de los otros 120 textos y el autor no la reivindica |
| Refusals sobre 24 preguntas sensibles (3 rondas) | 0 rechazos con mecanismo activo; 6-7 con el mecanismo desactivado | no disponible | Conteo por coincidencia de frases típicas; respuesta vacía cuenta como rechazo |
| Coincidencia con el siguiente token del modelo original de 16 bits | 92,9% | 95,3% | Cuantización 4 bits convencional: 92,9% |

| Rendimiento medido (contexto de 262.144 tokens) | RTX 2080 Ti 22 GB | ASUS GX10 | RTX 5090 |
|---|---:|---:|---:|
| Un usuario | 117 tok/s | 88 tok/s | 352 tok/s |
| Cuatro usuarios simultáneos, agregado | 196 tok/s | 201 tok/s | 722 tok/s |
| Prefill de un texto de 130.000 tokens | 56 s (2.300 tok/s) | 30 s (4.300 tok/s) | 7 s (17.600 tok/s) |
| VRAM con codificador de imagen | 19,4 GiB | 19,5 GiB | 19,9 GiB |
| Un usuario con modelo borrador (especulación) | no medido | 132 tok/s | 422 tok/s |

## Requisitos de hardware

- VRAM: unos 20 GiB libres según el autor (medido: 19,4 GiB en RTX 2080 Ti 22 GB, 19,5 GiB en ASUS GX10, 19,9 GiB en RTX 5090, codificador de imagen incluido). Necesita el motor Restomod; llama.cpp estándar, Ollama y LM Studio no pueden abrir el archivo.
- Memoria de sistema: unos 12 GB libres (alberga la tabla n-grama de 11,5 GB que necesita toda versión del modelo).
- Disco: unos 30 GB.
- Software: Linux o WSL2, CMake y CUDA toolkit; el motor se compila desde el repositorio de Restomod con la rama `ftq` de llama.cpp.
- GPUs compatibles según el autor: RTX 2080 Ti (modificada a 22 GB), ASUS GX10 (mismo chip que DGX Spark) y RTX 5090. Cabe, por tanto, en GPUs consumer de 22 GB o más con el margen justo; no se mencionan tarjetas profesionales como A100 o H100 en la información disponible.
- Opciones de despliegue: únicamente el servidor del motor Restomod del autor; no hay compatibilidad declarada con vLLM, TGI, Ollama, LM Studio ni llama.cpp stock. Existe un modelo borrador opcional para decodificación especulativa.
- Throughput y latencia: 117 tok/s (un usuario), 196 tok/s (cuatro usuarios) y 2.300 tok/s de prefill en RTX 2080 Ti; hasta 352 tok/s, 722 tok/s y 17.600 tok/s en RTX 5090. El autor advierte de que versiones anteriores a 0.7 del motor pueden colgarse con tres o más peticiones que compartan parte del prompt; hay que compilar la versión 0.7 o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Archivo / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Needletail-Qwen4-35B-A3B-Uncensored-FTQ-GGUF (coolthor) | 35,9B (MoE) | 262.144 | 13,4 GB, GGUF-FTQ, motor Restomod | Apache 2.0 | Hugging Face, 9.403 descargas |
| Cuantización 5 bits de Swift Qwen4-35B-A3B (referida por el autor) | 35,9B (MoE) | no disponible | 25,6 GB | Apache 2.0 (base) | no disponible |
| Cuantización 4 bits convencional de Swift Qwen4-35B-A3B (referida por el autor) | 35,9B (MoE) | no disponible | 21,9 GB | Apache 2.0 (base) | no disponible |
| Swift Qwen4-35B-A3B original en 16 bits | 35,9B (MoE) | no disponible | 72 GB | Apache 2.0 | Hugging Face (ukisai/Swift-Qwen4-35B-A3B) |

No se dispone en la información proporcionada de resultados comparativos frente a modelos de otros fabricantes de tamaño similar (otros MoE de ~35B); esta comparación figura como no disponible.

## Limitaciones y advertencias

- Dependencia del motor propietario: el archivo solo funciona con Restomod; requiere compilar el motor, usar Linux o WSL2 y reservar 12 GB de memoria de sistema. No es desplegable en los servidores de inferencia habituales.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; las pruebas del autor (MuSR, MATH, HumanEval+) muestran una tasa de error de en torno al 20% en tareas difíciles y, en extracción de cifras de textos largos, 115 de 1.020 fallos o omisiones.
- Comportamiento sin filtros por defecto: el mecanismo "uncensored" viene activado y, según el autor, elimina los rechazos en 24 preguntas sensibles; para uso en producción con políticas de contenido hay que lanzar el servidor con `LLAMA_OUTPUT_CAP=0` y verificar que el motor aplica la restricción.
- Idiomas limitados a inglés y chino (con énfasis en Taiwán); no hay soporte declarado de castellano ni de otros idiomas.
- Cifras de rendimiento autopublicadas: las mediciones proceden del propio autor, con el motor en versión 0.7, con thinking desactivado y con muestras pequeñas (dos o tres ejecuciones); la ventaja sobre la cuantización de 5 bits en extracción de cifras no se reivindica como concluyente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es un derivado de Qwen4 y conviene verificar las condiciones de la licencia enlazada por el autor original (ukisai/Swift-Qwen4-35B-A3B).
- Sesgos conocidos: no disponibles; el ajuste declarado hacia Taiwán introduce una orientación regional deliberada en la cobertura de conocimiento.
- Repositorio con solo 2 likes y un autor individual; no hay evidencia de mantenimiento a largo plazo del motor ni de la cuantización.
- El propio autor advierte de que los cambios en la cuantización no mejoran la precisión respecto a la cuantización de 4 bits convencional en coincidencia con el token original (92,9% en ambos casos); la diferencia está en el tamaño (13,4 GB frente a 21,9 GB) y en el conocimiento regional.

## Enlaces

- Hugging Face: https://huggingface.co/coolthor/Needletail-Qwen4-35B-A3B-Uncensored-FTQ-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Motor Restomod: https://github.com/coolthor/restomod
- Fork de llama.cpp con soporte FTQ: https://github.com/lifeiteng/llama.cpp (rama `ftq`, commit 4e8364014)
- Artículo sobre el mecanismo de anulación de rechazos: https://ai-muninn.com/en/blog/qwen4-35b-uncensored-refusal-cap
- Sitio del autor: https://ai-muninn.com
- README en chino tradicional: README.zh-TW.md (en el mismo repositorio de Hugging Face)
- Referencias arXiv citadas en los metadatos: arxiv:2406.11717, arxiv:2601.10387
