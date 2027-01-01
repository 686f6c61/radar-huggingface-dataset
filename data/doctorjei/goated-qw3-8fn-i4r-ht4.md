# doctorjei/Goated-Qw3.8FN-I4R-HT4

## Resumen

Goated-Qw3.8FN-I4R-HT4 es una cuantización GGUF de Qwen3.8-Flash-Next publicada por el usuario doctorjei, diseñada específicamente para el runtime Goated (goated-halo). Empaqueta los expertos enrutados del modelo en formato Goat de 4 bits, la atención y los expertos compartidos en EXL3 de 5 bits y el resto del tronco en Q8_0, con una media de 4,38 bits por peso. El objetivo es reducir huella de memoria y tamaño en disco frente a cuantizaciones estándar como UD-Q4_K_XL sin perder calidad medida en tareas de código.

El modelo base, Qwen/Qwen3.8-Flash-Next, es un modelo multimodal de imagen y texto de arquitectura Mixture of Experts con 51.200.245.760 parámetros totales según los metadatos del Hub. La cuantización ocupa 276,2 GB en el repositorio completo, pero los archivos principales de texto pesan 90,9 GiB frente a los 103,7 GiB de UD-Q4_K_XL y los 329,7 GiB en BF16. Incluye un proyector de imágenes, un drafter DFlash2 para decodificación especulativa y una tabla de n-gramas empaquetada en IQ4_NL que se lee de disco bajo demanda.

Su relevancia práctica radica en el soporte de streaming de expertos y en la reducción de memoria: 82,2 GiB en modo por defecto y 75,3 GiB en modo mínimo, lo que permite ejecutar un modelo de este tamaño en hardware con memoria unificada como Strix Halo (Radeon 8060S). La contrapartida es que requiere el runtime Goated (etiqueta `goated-0.3.20261228` o posterior) y no es cargable todavía en llama.cpp estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal de texto e imagen; el modelo card menciona atención lineal, indexer, mixers y una tabla de n-gramas |
| Parámetros totales | 51.200.245.760 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128K (límite configurado en las pruebas del autor; la ficha no publica el máximo oficial del modelo base) |
| Tipos de cuantización | Empaquetado híbrido propietario: Goat4s6 (expertos enrutados, 4 bits), Goat3s6 (gate y up de las cuatro primeras capas), EXL3-5b (atención, salida de atención, expertos compartidos, claves de n-grama), Q8_0, Q6_K, BF16/F32; tabla de n-gramas en IQ4_NL; media de 4,38 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `license: other`); el drafter DFlash2 incluido se distribuye bajo Apache 2.0 |
| Formato de pesos | GGUF (dos shards principales, tabla de n-gramas, proyector de imagen mmproj, drafter DFlash2, cabecera MTP opcional) |

## Arquitectura y entrenamiento

Los metadatos del Hub describen el modelo base como un MoE de 51.200 millones de parámetros totales. El modelo card de la cuantización aporta detalles estructurales: atención lineal, atención clásica con proyecciones Q/K/V, un indexer, mixers con proyecciones up y down, expertos enrutados, expertos compartidos, una cabeza de salida y una tabla de n-gramas. Esto apunta a una arquitectura híbrida con componentes de atención lineal, aunque no se dispone de la ficha técnica completa del modelo base en la información proporcionada.

El entrenamiento del modelo base no está documentado aquí: no hay datos sobre número de tokens, composición del dataset, RLHF o DPO. Lo que sí se documenta es el proceso de cuantización de esta release 0.3. Los expertos enrutados se almacenan como slabs independientes (uno por experto) para poder hacer streaming desde disco; el gate y el up de las cuatro primeras capas usan 3 bits (Goat3s6) y el resto 4 bits con una escala por grupo de 64 valores (Goat4s6). La atención, los expertos compartidos y las claves de n-grama usan códigos trellis EXL3 de 5 bits. La decodificación especulativa se apoya en un drafter DFlash2 Q4_K_M, con opción de usar una cabeza MTP. La evaluación de calidad del autor (tareas de código y divergencia KL frente a BF16) se describe en la sección de benchmarks.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable (etiquetas think) y hasta 32.768 tokens de razonamiento en las pruebas del autor.
- Generación de código en C, C++, Rust y Python, evaluada específicamente sobre tareas de Exercism.
- Entrada de imágenes: pipeline `image-text-to-text` y archivo `mmproj-BF16.gguf` de 0,91 GB para el proyector de imagen.
- Atención con contexto largo: se ha probado con contextos de 50K tokens por turno y un límite configurado de 128K.
- Decodificación especulativa mediante drafter DFlash2, y soporte opcional de MTP.
- Ejecución con streaming de expertos desde disco (cada experto enrutado almacenado como slab) y tabla de n-gramas externa leída bajo demanda.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Idiomas adicionales: no disponible.

## Casos de uso

- Ejecución local en equipos con memoria unificada: el modo mínimo (`--low-memory --cache-ram-bytes off`) mantiene un pico de 75,3 GiB, lo que permite cargar un modelo de 51.200 millones de parámetros en una iGPU Strix Halo como la Radeon 8060S (gfx1151), con el que el autor midió 8,99 s por turno a 50K de contexto.
- Asistente de programación de contexto largo: con 128K de ventana y 50K de contexto cacheado entre turnos, el modelo puede mantener conversaciones largas de revisión de código; en las pruebas del autor resolvió 123 de 130 tareas de Exercism en C, C++, Rust y Python con 4 semillas.
- Análisis multimodal de documentos y capturas: gracias al proyector `mmproj-BF16.gguf` y al pipeline image-text-to-text, sirve para describir imágenes o transcribir capturas en flujos de soporte y documentación.
- Laboratorio de investigación en cuantización: por su empaquetado híbrido (Goat más EXL3) y las métricas de divergencia KL incluidas, es un caso de estudio para evaluar cuantizaciones extremas de MoE y su impacto en calidad.
- Pipelines de CI/CD que validan tareas de código: la metodología de 130 tareas de Exercism con cuatro semillas y ejecución de tests propios es reproducible y actúa como referencia de regresión entre cuantizaciones.
- Entornos con caché en disco y presupuesto de RAM ajustado: la tabla de n-gramas (26,8 GiB empaquetados en IQ4_NL) se lee de disco bajo demanda, de modo que un servidor con disco NVMe y RAM limitada puede servir el modelo sin cargar todo en memoria.
- Evaluación de decodificación especulativa: combina drafter DFlash2 y cabeza MTP opcional, útil para medir aceleraciones en entornos de inferencia con batch pequeño.

## Benchmarks y rendimiento

El autor publica dos evaluaciones propias. La primera mide tareas de Exercism (130 tareas en C, C++, Rust y Python, 4 semillas, pensamiento activado, hasta 32.768 tokens de razonamiento, corregido con los tests de cada tarea):

| Pesos | Tareas resueltas | C (43) | C++ (23) | Rust (30) | Python (34) |
|---|---:|---:|---:|---:|---:|
| Goated 4,38 bpw (esta release) | 123,0 | 42,50 | 22,75 | 25,25 | 32,50 |
| Unsloth UD-Q4_K_XL | 123,0 | 42,75 | 23,00 | 24,00 | 33,25 |

La segunda mide divergencia KL frente al modelo BF16 (×1000, menor es mejor; ventanas de 8K tokens, 62,5 % código y 37,5 % prosa, unos 131K posiciones):

| Release | Tamaño (archivos principales) | Prosa | Código | Ponderado |
|---|---:|---:|---:|---:|
| 0.2 | 62,6 GiB | 58,64 | 55,66 | 56,78 |
| 0.3 (esta release) | 64,1 GiB | 36,38 | 37,57 | 37,13 |

Además, el modelo card compara tamaño de archivo y memoria: 90,9 GiB de archivo frente a 103,7 GiB de UD-Q4_K_XL y 329,7 GiB de BF16; 82,2 GiB de memoria por defecto (89,8 GiB en UD-Q4_K_XL) y 75,3 GiB en modo mínimo (87,2 GiB). No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 82,2 GiB de pico en modo por defecto y 75,3 GiB con `--low-memory --cache-ram-bytes off`. Los archivos de texto pesan 68,8 GB en dos shards, más 28,8 GB de tabla de n-gramas en disco.
- Hardware medido por el autor: Strix Halo (Radeon 8060S, gfx1151) con runtime Goated `goated-0.3.20261230`, drafter DFlash2, temperatura 0, pensamiento desactivado y límite de contexto de 128K. Tiempo medio por turno de 8,99 s frente a 9,37 s con UD-Q4_K_XL (16 turnos, 50K de contexto más 512 tokens de respuesta).
- GPU recomendadas: no hay datos medidos para A100, H100 ni RTX 4090 en la información proporcionada. Por tamaño, el modelo no cabe en GPUs de consumo de 24 GB ni en configuraciones de dos tarjetas de 48 GB; el perfil objetivo es memoria unificada o multi-GPU de gama alta con al menos ~83 GiB disponibles.
- Opciones de despliegue: exclusivamente el runtime Goated (`doctorjei/goated-halo`, etiqueta `goated-0.3.20261228` o posterior). llama.cpp y Gufo estándar no pueden cargar estos archivos todavía; el autor indica que está enviando el trabajo como pull requests a Gufo.
- Streaming de expertos: los expertos enrutados están almacenados en slabs para poder leerlos desde disco, lo que hace recomendable disponer de un SSD NVMe rápido.
- Latencia: 8,99 s por turno en la configuración medida (media de 16 turnos, contexto de 50K tokens cacheado tras el primer turno, respuesta de 512 tokens). No se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Resultado en tareas de código (de 130) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Goated-Qw3.8FN-I4R-HT4 (esta release) | 51.200.245.760 | 128K configurados en pruebas | 123,0 | qwen-community-1.0 | Solo runtime Goated |
| Unsloth UD-Q4_K_XL de Qwen3.8-Flash-Next | no disponible | no disponible | 123,0 | qwen-community-1.0 (heredada del base) | GGUF estándar |
| Qwen3.8-Flash-Next en BF16 | 51.200.245.760 (según Hub) | no disponible | no medido | qwen-community-1.0 | Pesos completos |

La diferencia entre esta release y UD-Q4_K_XL se concentra en eficiencia: 12,8 GiB menos de archivos, 7,6 GiB menos de memoria y un 4,0 % menos de tiempo por turno, con el mismo total de tareas resueltas. El reparto por lenguaje difiere ligeramente (más Rust, menos Python en esta release; p = 1,0 en la prueba de signos pareada sobre los totales, según el autor).

## Limitaciones y advertencias

- Dependencia estricta del runtime Goated: sin `goated-0.3.20261228` o posterior los archivos no cargan. llama.cpp y Gufo estándar no los soportan en el momento de publicar la ficha.
- Los archivos de la versión 0.2 usan nombres distintos y necesitan `goated-0.2.20261220`; los de la 0.1 necesitan `goated-0.1.20261211`. La tabla de n-gramas de 0.2 debe renombrarse en lugar de volver a descargarse.
- Riesgo de alucinación: no se han publicado tasas específicas; en tareas de código el modelo falla 7 de 130 tareas, por lo que conviene verificar sus salidas.
- Contexto: 128K es el límite configurado en las pruebas del autor; el máximo oficial del modelo base no está documentado.
- Idiomas: la model card no indica la cobertura lingüística; todos los datos de calidad publicados son de código y textos en inglés.
- Licencia qwen-community-1.0: es una licencia con nombre propio y cláusulas no estándar; cualquier uso comercial debe revisarse contra el archivo LICENSE antes de desplegar.
- Consumo de memoria: 75,3 GiB como mínimo implican memoria unificada o multi-GPU de gama alta; en el modo mínimo cada conversación relee todo su contexto, ya que no se mantienen prompts en RAM.
- La calidad se evaluó con pensamiento activado y pensamiento desactivado según la prueba; los tiempos y las métricas KL no son comparables entre configuraciones.
- El drafter DFlash2 procede de incoai y se incluye sin cambios bajo Apache 2.0; su licencia es independiente de la del modelo principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doctorjei/Goated-Qw3.8FN-I4R-HT4
- Runtime Goated: https://github.com/doctorjei/goated-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2 y otras cuantizaciones: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2-GGUF
