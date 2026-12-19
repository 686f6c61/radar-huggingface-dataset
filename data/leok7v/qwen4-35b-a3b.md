# leok7v/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba Cloud). La ficha describe una re-hospedacion comunitaria publicada por el usuario leok7v en Hugging Face: un unico archivo GGUF de 36,5 GB que empaqueta la cuantizacion `UD-Q4_K_M` de Unsloth junto con la tabla de n-gramas, la cabeza de borrador DFlash y el codificador de vision, todo bajo licencia Apache 2.0.

El modelo combina un tronco hibrido de 40 bloques: grupos de bloques Gated DeltaNet y bloques de atencion dispersa, con enrutamiento de cada token a 8 de 256 expertos mas un experto compartido. El contexto entrenado es de 1.048.576 tokens y el vocabulario de 248.320 tokens. Su relevancia radica en que permite ejecutar un MoE de gran tamano en hardware de consumo (por ejemplo, un MacBook Pro con 48 GB de memoria unificada) mediante cuantizacion agresiva y decodificacion especulativa con la cabeza DFlash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con tronco hibrido: 40 bloques (Gated DeltaNet + atencion dispersa), `general.architecture = qwen4exp` |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla el desglose en la informacion disponible) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no se detalla en la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens (contexto entrenado) |
| Tipos de cuantizacion | F32 (591 tensores), Q8_0 (462), BF16 (134), Q5_K (66), Q4_K (48), IQ4_XS (16), Q6_K (8), F16 (1), IQ4_NL (1, tabla de n-gramas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado en `.ggxf` (extension propia de ChatOKF); el upstream usa GGUF estandar |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con un tronco hibrido de 40 bloques de dimension oculta 2048, organizados en diez grupos de tres bloques Gated DeltaNet y un bloque de atencion dispersa. Cada bloque enruta cada token a 8 de 256 expertos, ademas de un experto compartido. El residual tiene 4 flujos (hyper-connections de rango 256). A partir de la posicion 2051, un bloque de atencion lee solo los 512 mejores bloques de 4 claves seleccionados por un indexador.

En la capa 1 el modelo suma filas de una tabla de n-gramas de 160 millones de filas, con hash de los ultimos tokens a traves de 16 cabezas de unos 10 millones de filas cada una. El bloque 40 es la capa MTP integrada del modelo. La tabla de n-gramas es imprescindible: segun la ficha, sin ella la perplejidad de un texto de prueba pasa de 4,60 a 30,78. El archivo incluye tambien una cabeza de borrador DFlash (81 tensores, Q8_0) para decodificacion especulativa y un codificador de vision (334 tensores, BF16). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion (pipeline `image-text-to-text`, tag `chat`).
- Procesamiento de imagenes mediante el codificador de vision incluido en el archivo.
- Razonamiento y generacion de codigo (capacidades implicitamente asociadas a la familia Qwen; no se detallan evaluaciones en la informacion disponible).
- Decodificacion especulativa mediante la cabeza DFlash, con la que ChatOKF decodifica texto real a unos 100 tokens por segundo tras un prompt corto y unos 75 tras un prompt de 8940 tokens.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS e iOS: la aplicacion ChatOKF (Swift puro sobre Metal) ofrece este archivo como "Qwen4 35B", de modo que un usuario puede ejecutar un MoE de 35B en un portatil Apple Silicon con 48 GB de memoria unificada sin depender de la nube.
- Analisis de imagenes en dispositivo: el codificador de vision BF16 incluido permite describir o consultar imagenes localmente, util en entornos con requisitos de privacidad.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros, expedientes o bases de codigo completas en una sola pasada, aunque la memoria disponible limita la profundidad practica.
- Generacion asistida de codigo en local: integrable en editores o scripts mediante llama.cpp o ChatOKF para autocompletado y explicacion de codigo sin salida a internet.
- Prototipado de agentes con contexto extenso: la ventana de un millon de tokens permite mantener historiales largos de herramientas y observaciones en bucles multi-paso (el soporte de function calling no esta confirmado en la informacion disponible).
- Investigacion sobre atencion dispersa y Gated DeltaNet: el modelo sirve como caso de estudio reproducible de arquitecturas hibridas con indexador de claves y tabla de n-gramas.
- Archivado reproducible: al ser una instantanea fijada con hashes SHA-256 por tensor, es util para equipos que necesitan garantizar que la cuantizacion sobrevive si el repositorio upstream se mueve o se elimina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha solo incluye mediciones de velocidad de inferencia en un MacBook Pro M5 Max con 48 GB (2026-12-11), con prompt de 512 tokens y generacion de 128 tokens, tres rondas, comparando ChatOKF frente a `llama-bench` de llama.cpp con Metal:

| Profundidad (tokens) | ChatOKF prompt (tok/s) | llama.cpp prompt (tok/s) | ChatOKF decode (tok/s) | llama.cpp decode (tok/s) |
|---|---|---|---|---|
| 512 | 2915 | 1843 | 84,1 | 87,7 |
| 1024 | 2810 | 2142 | 84,4 | 85,7 |
| 2048 | 2511 | 1852 | 75,6 | 86,7 |
| 4096 | 2101 | 1671 | 75,5 | 86,3 |
| 8192 | 1615 | 1646 | 75,3 | 85,9 |

Con la cabeza de borrador DFlash, ChatOKF alcanza unos 100 tokens por segundo tras un prompt corto y unos 75 tras un prompt de 8940 tokens, en modo greedy y con los mismos tokens que la decodificacion simple.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo completo ocupa 36,5 GB; se ha ejecutado con exito en un MacBook Pro M5 Max con 48 GB de memoria unificada.
- La tabla de n-gramas pesa 11,5 GB y cada token lee 16 filas, por lo que la mayor parte permanece en disco; esto reduce la memoria residente necesaria frente al tamano total del archivo.
- GPU recomendadas: no se especifican en la informacion disponible; el entorno medido es Apple Silicon (Metal). Para CUDA no hay datos.
- Cabe en GPU de consumo: no confirmado para tarjetas con menos de 48 GB; el tamano del archivo (36,5 GB) sugiere que requiere al menos 40 GB de memoria para cargarlo completo.
- Opciones de despliegue: ChatOKF (macOS e iOS, Swift sobre Metal) para el archivo `.ggxf`; llama.cpp con los archivos GGUF upstream (el `.ggxf` no carga en llama.cpp por los tensores extra). vLLM, Ollama y TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: prompt de 1615 a 2915 tokens por segundo y decodificacion de 75 a 84 tokens por segundo en ChatOKF en M5 Max; con DFlash, hasta unos 100 tokens por segundo en prompts cortos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base Qwen/Qwen4-35B-A3B y la cuantizacion unsloth/Qwen4-35B-A3B-GGUF son las fuentes autorizadas, pero no se incluyen sus cifras de rendimiento en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| leok7v/Qwen4-35B-A3B (esta ficha) | 35B (MoE, 3B activos segun nombre) | 1.048.576 | Apache 2.0 | GGUF en `.ggxf`, un archivo |
| Qwen/Qwen4-35B-A3B | 35B (MoE) | 1.048.576 | Apache 2.0 | Repositorio oficial |
| unsloth/Qwen4-35B-A3B-GGUF | 35B (MoE) | 1.048.576 | Apache 2.0 | GGUF en varios archivos |

## Limitaciones y advertencias

- El archivo `.ggxf` no carga en llama.cpp: contiene 1327 tensores (red, tabla de n-gramas, cabeza DFlash y codificador de vision) y llama.cpp rechaza archivos con tensores extra; para llama.cpp hay que usar los archivos upstream.
- La tabla de n-gramas no puede omitirse: sin ella la perplejidad pasa de 4,60 a 30,78 en la prueba del autor.
- Solo ingles declarado; el rendimiento en castellano no esta documentado.
- Es una re-hospedacion no autoritativa: el autor no ha convertido ningun tensor y remite a los repositorios originales para la model card completa y las evaluaciones.
- La decodificacion simple de ChatOKF es mas lenta que la de llama.cpp en todas las profundidades medidas (75-84 frente a 85-88 tokens por segundo).
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del archivo.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/leok7v/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion upstream: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Aplicacion ChatOKF: https://github.com/leok7v/ChatOKF
