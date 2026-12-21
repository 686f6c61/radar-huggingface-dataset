# clothes-pin/Qwen4-35B-A3B-NVFP4-Strata

## Resumen

Qwen4-35B-A3B-NVFP4-Strata es una conversión al formato GGUF de la cuantización NVFP4 de RadixArk sobre el modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.037.668.480 parámetros totales y 3.000 millones de parámetros activos por token (según la nomenclatura A3B del modelo base). El autor, clothes-pin, lo empaqueta específicamente para Strata, un motor de inferencia local que transmite (streaming) los expertos del modelo a través de la GPU, lo que permite ejecutar un MoE grande en tarjetas NVIDIA de 24 GB de VRAM como la RTX 4090 sin necesidad de hardware Blackwell con soporte nativo FP4.

El repositorio incluye todo lo necesario para la inferencia: el modelo en formato "qwen4exp" (expertos enrutados en NVFP4, resto en Q8_0 o BF16), la tabla n-grama en FP8 (20.000 millones de valores, 20,5 GB), el proyector de visión en BF16, un modelo borrador DFlash2 para decodificación especulativa y perfiles de arranque de expertos. Destaca por incorporar "loop guard v2" en la plantilla de chat, un parche que corrige los bucles de razonamiento (thinking loops) que afectan al modelo base cuando se le reinyectan bloques de razonamiento previos.

Es relevante ahora porque demuestra una vía práctica para servir modelos MoE de 35B en hardware de consumo con 24 GB de VRAM, combinando cuantización de 4 bits, streaming de expertos desde RAM del sistema y decodificación especulativa, con licencia Apache 2.0 y compatibilidad con endpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (modelo base Qwen4-35B-A3B) |
| Parámetros totales | 35.037.668.480 (35B) |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1M (configuración de petición única); la configuración de 3 peticiones paralelas reduce el contexto disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados), Q8_0 y BF16 (resto); tabla n-grama en FP8; proyector de visión en BF16; borrador DFlash2 en Q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato "qwen4exp" específico de Strata), pack DFlash2 (.pack) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que permite un coste computacional por token propio de un modelo de 3B manteniendo la capacidad de un modelo de 35B. Esta ficha no dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras; esa información no está disponible en la documentación proporcionada.

La conversión de clothes-pin no modifica los pesos del modelo base, sino que los reempaqueta para Strata: los expertos enrutados se almacenan en NVFP4 (formato de coma flotante de 4 bits de NVIDIA, originalmente pensado para Blackwell, pero que Strata lee con sus propios kernels en tarjetas sm_89 como la RTX 4090), mientras que el resto de pesos se mantiene en Q8_0 o BF16. El repositorio añade además un modelo borrador DFlash2 en Q8 para decodificación especulativa (aumenta la velocidad de salida) y una tabla n-grama de 20.000 millones de valores en FP8 (19,1 GiB en memoria) que el motor usa durante la generación. La innovación técnica principal es el "loop guard v2" embebido en la plantilla de chat: elimina párrafos repetidos dentro de bloques de razonamiento reinyectados y corta el bloque en el segundo ciclo de repetición, reduciendo los bucles de pensamiento de 5/30 respuestas a 0/30 en pruebas con 26K de contexto, y la propagación del bucle al turno siguiente de 20/20 a 0/20.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento con modo de pensamiento (etiquetas think en la plantilla de chat), con el parche loop guard v2 para evitar bucles de razonamiento.
- Comprensión de imágenes mediante el proyector de visión BF16 incluido (mmproj).
- Capacidades multilingües: no disponible (los idiomas no están documentados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de pensamiento y el contexto de hasta 1M son compatibles con flujos multi-paso.
- Decodificación especulativa mediante el borrador DFlash2 incluido.
- Compatible con endpoints (etiqueta endpoints_compatible del Hub).
- Servido con contexto de hasta 1M en configuración de petición única.

## Casos de uso

- Asistente conversacional local en estación de trabajo: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens en configuración de petición única, lo que permite pegar documentos extensos o historiales largos sin truncar, todo en una RTX 4090 de 24 GB.
- Análisis de documentación técnica con imágenes: usando el proyector de visión BF16 incluido, se pueden enviar capturas de diagramas, esquemas o documentación escaneada junto con preguntas de texto, aprovechando el contexto largo para el resto del documento.
- Razonamiento asistido con modo de pensamiento: para tareas de análisis complejo (revisión de diseño, depuración de lógica) donde interesa una cadena de razonamiento explícita; el loop guard v2 evita que el modelo se quede atascado en bucles de pensamiento, un fallo conocido del modelo base.
- Generación de código en local para desarrolladores con GPU de consumo: el modelo de 3B activos ofrece latencia de modelo pequeño con calidad de 35B, adecuado para autocompletado y generación de funciones en entornos sin acceso a la nube.
- Atención al cliente o chat interno con tres peticiones paralelas: la configuración de 3 peticiones paralelas del repositorio permite servir a varios usuarios simultáneos en una sola GPU, con el coste de reducir el contexto disponible por petición.
- Evaluación e investigación de cuantización NVFP4: el repositorio sirve como referencia reproducible para estudiar el impacto de NVFP4 en expertos MoE y el streaming de expertos desde RAM del sistema en hardware no Blackwell.
- Despliegue en entornos con requisitos de soberanía de datos: al ser un modelo Apache 2.0 ejecutable íntegramente en local con Strata, encaja en escenarios donde los datos no pueden salir de la máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta mediciones del loop guard v2 en la plantilla de chat: con 26K de contexto servido en llama.cpp, 0 de 30 respuestas entraron en bucle con el guard activado frente a 5 de 30 sin él, y un bucle recién producido se propagó al turno siguiente en 0 de 20 respuestas con guard frente a 20 de 20 sin guard.

## Requisitos de hardware

- VRAM: 24 GB de VRAM como mínimo documentado (probado en RTX 4090, sm_89); no probado en tarjetas más pequeñas. Con 24 GB se mantienen en la tarjeta aproximadamente 9.600 de los 10.240 pares de expertos del modelo, y el resto se transmite desde la RAM del sistema.
- RAM del sistema: unos 55 GB libres además del sistema operativo (pico medido de 55,0 GB con configuración de petición única y 53,2 GB con configuración de triple petición en un PC de 93 GB; 19,1 GiB corresponden solo a la tabla n-grama). Con menos RAM libre, el motor lee la tabla n-grama desde SSD (no probado).
- GPU recomendadas: RTX 4090 (24 GB) es la tarjeta de referencia; cualquier NVIDIA con 24 GB de VRAM y capacidad de ejecutar Strata. No se documentan pruebas en A100, H100 ni otras gamas.
- Almacenamiento: 43,5 GB de descarga más un pack de motor de un solo uso de 19 GB; en total unos 62 GB de disco.
- Software: Strata 0.2.29 o superior (motor Qwen4 0.1.77), en Linux o Windows; probado en Linux con CUDA 13.0. La versión 0.1.74 del motor carga el modelo pero rechaza el borrador DFlash2.
- Opciones de despliegue: Strata (motor principal, con streaming de expertos) y llama.cpp (la model card menciona que la plantilla v2 se sirvió en llama.cpp y que el router de llama.cpp apunta al preset del pack). No se documenta vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible (la model card menciona "las velocidades mostradas abajo", pero esas cifras no están incluidas en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Strata (este) | 35B totales / 3B activos | Hasta 1M (petición única) | Apache 2.0 | GGUF para Strata, incluido en el repo | Cuantización NVFP4 con streaming de expertos; loop guard v2 |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Pesos originales en el Hub | Sin cuantizar; requiere hardware de mayor VRAM o cuantización externa |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | No disponible | Apache 2.0 | Cuantización NVFP4 en el Hub | Fuente de la cuantización; el repo de Strata añade tabla n-grama, proyector, borrador y loop guard |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo con estas alternativas.

## Limitaciones y advertencias

- Bucles de razonamiento: el modelo base puede quedarse atascado en un bloque de pensamiento con cientos de líneas cortas sin terminar, y la sesión queda degradada después. El loop guard v2 reduce el problema pero no impide el primer bucle de una sesión ni actúa sobre colas de líneas cortas que no se repiten.
- En Strata el guard queda siempre activo una vez embebido en el pack, porque el motor no pasa argumentos de plantilla por petición; para desactivarlo hay que sustituir la plantilla en `pack/tokenizer/chat_template.jinja` por la original.
- Requisitos de memoria elevados: 24 GB de VRAM más unos 55 GB de RAM del sistema, lo que excluye equipos de consumo típicos de 16 GB de RAM. El streaming de expertos desde RAM implica que el rendimiento depende del ancho de banda de memoria del sistema.
- No probado en tarjetas con menos de 24 GB de VRAM ni en hardware Blackwell con soporte nativo FP4; el soporte de FP4 se implementa mediante kernels propios de Strata.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta cuantización.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros (RadixArk, Strata) y la licencia del modelo base.
- El repositorio incluye una imagen de portada ("loopguard-v2-diapers.png") que no afecta a la funcionalidad, pero es un detalle a tener en cuenta si se redistribuye el paquete.
- Dependencia de una versión concreta del motor: Strata 0.2.29 o superior y motor Qwen4 0.1.77; versiones anteriores rechazan el borrador DFlash2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/clothes-pin/Qwen4-35B-A3B-NVFP4-Strata
- Motor Strata: https://github.com/Niko1221/Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
