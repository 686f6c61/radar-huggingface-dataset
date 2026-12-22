# 95inari/Muse-Glimmer-1.5-IQ2_M

## Resumen

Muse-Glimmer-1.5-IQ2_M es una derivación no oficial y cuantizada del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario 95inari en Hugging Face. Se trata de un GGUF de 23.070.141.952 parámetros (unos 23,07 B) pensado para roleplay conversacional en japonés con tres perfiles de personaje ficticios adultos (Riko, Mio y Rin), que se seleccionan mediante ficheros de control vector independientes del cuerpo principal del modelo.

El modelo reduce el ancho intermedio de la FFN de 19.968 a 15.360 respecto al 30B original, manteniendo las 52 capas y el vocabulario, y aplica una cuantización mixta IQ2_S + Q3_K + Q4_K etiquetada como IQ2_M. El repositorio completo ocupa 8,0 GB e incluye el GGUF principal (7.978.379.552 bytes), tres vectores de control de 827.136 bytes cada uno, plantillas de conversación y scripts de arranque para llama.cpp.

Su relevancia es acotada: es un ejemplo de cuantización agresiva orientada a ejecución local en Apple Silicon (validado en un M4 con 32 GB), con un mecanismo de caché de prompt que reduce la latencia de primera respuesta de 12,46 s a 2,60 s. No es un modelo de propósito general: está restringido a japonés, a roleplay para adultos y no incluye ajuste de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Muse Glimmer 1.5 30B (52 capas, FFN reducida de 19.968 a 15.360) |
| Parametros totales | 23.070.141.952 (23,07 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens por defecto en la configuración de referencia |
| Tipos de cuantizacion | IQ2_M (mezcla de IQ2_S, Q3_K y Q4_K); KV cache en Q8_0 en la configuración de referencia |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 (con Muse Glimmer Usage Policy adjunta) |
| Formato de pesos | GGUF (llama.cpp), más vectores de control GGUF por personaje |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de 52 capas procedente de Muse Glimmer 1.5 30B, del que se conservan todas las capas y el vocabulario, pero se estrecha la capa intermedia de la FFN de 19.968 a 15.360 unidades, lo que da lugar a los ~23,07 B de parámetros. Sobre esa base se aplica una cuantización IQ2_M que combina bloques IQ2_S, Q3_K y Q4_K; el autor advierte de que llama.cpp puede seguir mostrando el tipo de modelo como "30B" por herencia de la familia original.

No hay un reentrenamiento por personaje. Los tres perfiles (Riko, Mio y Rin) se implementan como vectores de control calculados a partir de 64 ejemplos (16 preguntas × 4 respuestas: tres voces de personaje y una neutra). Se extraen representaciones internas y se construyen vectores de 31 capas a partir de la diferencia entre cada personaje y las otras dos voces más la respuesta neutra. El autor indica explícitamente que no se incluye un LoRA de ajuste de rechazo. El repositorio añade además un modo rápido en Apple Silicon que cachea los primeros 218 tokens del prompt fijo de cada personaje (unos 18,52 MB para los tres) y suprime repeticiones de muletillas cortas en Riko y Rin.

## Capacidades

- Generación de texto conversacional en japonés, orientada a diálogo multi-turno con persona fija.
- Cambio de personaje en caliente mediante vectores de control (`/riko`, `/mio`, `/rin`) sin recargar el modelo principal.
- Roleplay con perfiles definidos por ficheros de texto editables (`characters/{riko,mio,rin}.txt`) que fijan nombre, relación y ejemplos de diálogo.
- Ajuste de intensidad de estilo mediante la variable `GLIMMER_VOICE` (0 desactiva el vector y usa solo el prompt).
- Caché de prompt para reducir la latencia de primera respuesta en Apple Silicon.
- Modo de una sola pregunta desde línea de comandos (`sh chat.sh rin "..."`).
- Comandos de sesión: `/regen` para regenerar, `/clear` para reiniciar conversación y `/exit` para salir.
- No dispone de visión, audio, tool calling, function calling, modo de razonamiento extendido ni capacidades de agente multi-paso.

## Casos de uso

- Roleplay conversacional en local para adultos: el modelo está diseñado para mantener conversaciones en japonés con uno de los tres personajes, usando el GGUF principal más el vector de control y el fichero de personaje correspondiente. Es adecuado porque el autor ha calibrado los vectores sobre 64 ejemplos de diálogo y ofrece scripts que aplican la plantilla correcta.
- Prototipado de personajes conversacionales: los ficheros `characters/*.txt` permiten redefinir nombre, relación y ejemplos sin tocar los pesos, de modo que un desarrollador puede iterar sobre el tono y el registro de un personaje antes de decidir si entrena algo propio.
- Evaluación de cuantizaciones agresivas en hardware de consumo: con 7,98 GB de pesos y ejecución verificada en un Apple M4 de 32 GB, sirve como banco de pruebas para medir el impacto de IQ2_M frente a cuantizaciones mayores en tareas de diálogo.
- Integración en aplicaciones de chat de escritorio para macOS: los lanzadores `.command` y `chat.sh` permiten arrancar sesiones con un doble clic, y el modo rápido reduce la espera inicial de 12,46 s a 2,60 s en la máquina de referencia.
- Investigación sobre vectores de control: el repositorio documenta la construcción de vectores de 31 capas a partir de diferencias de representaciones internas, lo que lo convierte en una referencia práctica para experimentar con control de estilo sin reentrenar.
- Demostraciones educativas de cuantización mixta: la combinación IQ2_S/Q3_K/Q4_K y la reducción de la FFN son un caso concreto para explicar compromisos entre tamaño, calidad y latencia en llama.cpp.
- Servicio de chat con cambio de personaje en la misma sesión: el cambio entre los tres vectores cacheados tarda entre 0,11 y 0,17 s, lo que permite ofrecer selección de interlocutor dentro de una misma aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta mediciones de latencia y velocidad en un Apple M4 con 32 GB de memoria, Metal y llama.cpp build 13368, con contexto de 2.048 tokens, límite de respuesta de 160 tokens y KV cache en Q8_0:

| Personaje | Normal, 1.er turno | Rápido, 1.er turno | Rápido, 2.º / 3.er turno | Rápido, arranque a entrada | Velocidad mediana (tok/s) |
|---|---:|---:|---:|---:|---:|
| Riko | 11,47 s | 2,60 s | 1,19 s / 1,45 s | 3,31 s | 3,1 |
| Mio | 12,46 s | 2,55 s | 1,42 s / 1,27 s | 2,67 s | 3,3 |
| Rin | 14,94 s | 3,99 s | 1,45 s / 1,55 s | 2,48 s | 3,3 |

Mediana global de primera respuesta: de 12,46 s a 2,60 s; mediana de turnos 2 y 3: de 3,06 s a 1,44 s; velocidad de generación mediana de 3,0 a 3,2 tok/s. El cambio entre personajes cacheados en el mismo proceso tarda 0,11–0,17 s; la primera creación de caché costó 15,22 s (Riko, incluyendo compilación) y 8,43 s y 9,15 s para Mio y Rin respectivamente. En una prueba de reproducibilidad con temperatura 0, los primeros 12 tokens coincidieron entre creación y reutilización de caché para los tres personajes.

## Requisitos de hardware

- Tamaño en disco: 7,981 GB para el conjunto completo (7.978.379.552 bytes del GGUF principal más tres vectores de 827.136 bytes).
- Memoria en ejecución: el autor indica que en su máquina de prueba el uso total, incluyendo cachés temporales y el programa compilado, se mantuvo por debajo de 8.000.000.000 bytes; el funcionamiento en equipos de 8 GB de RAM no está verificado.
- GPU recomendadas: no hay datos publicados para GPU dedicadas; la única configuración validada es Apple M4 con 32 GB de memoria unificada y backend Metal.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el modelo está orientado a llama.cpp y su conjunto de scripts asume macOS/Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-cli`, build 13368 o superior con soporte de Muse Glimmer y vectores de control), scripts `chat.sh` y `.command`, y `macos/launch.py` + `macos/chat.cpp` para el modo rápido en Apple Silicon. En otras aplicaciones compatibles con GGUF se puede cargar el cuerpo principal, usar el `.txt` del personaje como system prompt y añadir el `.gguf` del personaje como vector de control, aunque el formato de conversación variará.
- Latencia y throughput: 2,55–3,99 s hasta la primera respuesta en modo rápido con caché caliente y 3,1–3,3 tok/s de generación en el M4 de referencia (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-IQ2_M (este) | 23,07 B | 2.048 tokens por defecto | Sin benchmarks; 3,1–3,3 tok/s en M4 | Apache 2.0 + Usage Policy | GGUF en HF |
| Muse-Glimmer-1.5-30B-GGUF | ~30 B | No disponible | No disponible | Apache 2.0 (según modelo base) | GGUF oficial en HF |
| Muse-Glimmer-1.5-30B | ~30 B | No disponible | No disponible | Apache 2.0 | Pesos en HF |

La comparación directa es con su propio modelo base: la derivación reduce parámetros (~30 B a 23,07 B) y tamaño en disco (8,0 GB el repositorio completo) a cambio de una cuantización agresiva que, según el autor, provoca degradación del registro y repetición de ejemplos. No se dispone de datos de benchmarks que permitan cuantificar la pérdida de calidad frente al 30B original ni frente a otras cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- La cuantización IQ2_M es muy agresiva: el autor advierte de que pueden romperse el estilo de habla y las formas de tratamiento, repetirse frases de ejemplo y confundirse lugar o relación entre personajes.
- La configuración de personaje no garantiza el contenido de las respuestas; el propio autor lo señala de forma explícita.
- Solo japonés: el modelo no está entrenado ni evaluado para otros idiomas.
- Contenido para adultos: el repositorio está marcado como `not-for-all-audiences` y destinado a roleplay entre adultos ficticios con consentimiento; se prohíbe su uso con menores, con personas reales sin consentimiento o para acoso.
- Integrarlo en un servicio público exige verificación de edad y medidas de seguridad adicionales según el uso.
- No incluye LoRA de ajuste de rechazo, por lo que no hay una capa específica de moderación en los pesos.
- Licencia Apache 2.0, pero con la Muse Glimmer Usage Policy adjunta y la política de uso del modelo original como referencia; conviene revisarla antes de un uso comercial.
- El GGUF principal por sí solo no selecciona personaje: hay que descargar el repositorio completo con los vectores de control.
- El funcionamiento en equipos con 8 GB de memoria no está verificado; las mediciones de latencia proceden de una única máquina (Apple M4, 32 GB) con respuestas cortas (límite de 68 tokens en las pruebas de velocidad), por lo que no son extrapolables.
- No hay benchmarks publicados que permitan comparar calidad frente al modelo base ni frente a otras cuantizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/95inari/Muse-Glimmer-1.5-IQ2_M
- Modelo base (GGUF): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Modelo base (pesos): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revisión concreta del GGUF oficial usada como base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Política de uso del modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
