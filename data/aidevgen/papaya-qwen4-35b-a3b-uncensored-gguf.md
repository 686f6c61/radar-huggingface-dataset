# aidevgen/Papaya-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Papaya es una cuantizacion GGUF de 4 bits de los expertos enrutados del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de 35.000 millones de parametros totales y 3.000 millones de parametros activos. Lo publica el usuario aidevgen a partir de los pesos abliterated (sin rechazos integrados) de mradermacher, y esta disenado especificamente para ejecutarse con el motor aidevgen engine v1.2.7 en CPU o en equipos sin GPU dedicada. La ficha se publico el 1 de enero de 2027 y es una de tres variantes con el mismo origen: Papaya (4 bits), Guava (3 bits) y Lychee (2 bits).

El modelo llega en dos partes (unos 33,36 GB de descarga en total) y pesa aproximadamente 23,7 GB en memoria tras una sesion corta. Incluye un cabezal de decodificacion especulativa (draft MTP), una tabla de n-gramas y pesos de lectura obligatoria comunes a las tres variantes; solo varian los bits de los expertos enrutados. Su interes practico es ofrecer un MoE de gran tamano en local con la perplejidad mas baja de la familia (3,86 frente a 4,56 de Guava y 5,22 de Lychee) y una tasa de acierto de 20/20 en la prueba de 20 preguntas del autor.

Debe tenerse muy presente que se trata de un modelo abliterated: sus rechazos fueron eliminados mediante ablacion en el modelo original, por lo que no esta alineado de forma estandar y el contenido generado es responsabilidad de quien lo usa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basada en Qwen4-35B-A3B) |
| Parametros totales | 35B (segun el nombre del modelo; no se infiere del recuento de parametros) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 8.192 tokens en la configuracion de ejemplo; configurable a 16.384, 32.768 y superiores segun la model card |
| Tipos de cuantizacion | GGUF: expertos enrutados en Q4_K (20 de 120 tensores en Q6_K); pesos de lectura obligatoria con niveles de Mango; cabezal draft en Q5_K; cache K/V en q4_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | aidevgen-community-license-1.0 (marcada como "other" en Hugging Face) |
| Formato de pesos | GGUF en dos archivos: Papaya-Qwen4-35B-A3B-00001-of-00002.gguf y 00002-of-00002.gguf |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre el entrenamiento del modelo original Qwen4-35B-A3B en la informacion proporcionada. Lo que si se documenta es el proceso de cuantizacion de Papaya: parte de los pesos abliterados de `mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF` y aplica una cuantizacion de precision mixta. Los expertos enrutados del modelo fuente se mantienen sin cambios respecto al original, cuantizados en 4 bits (Q4_K, con 20 de los 120 tensores en Q6_K). Los pesos de lectura obligatoria se almacenan en los mismos niveles que la variante estandar Mango, y se anaden un cabezal draft MTP en Q5_K y una tabla de n-gramas de vocabulario de 65.536 entradas para decodificacion especulativa.

El resultado es que cada token genera menos bytes de lectura que con el archivo fuente (2,05 GB por token, segun la model card, contado, no medido como velocidad), lo que reduce el coste computacional en inferencia local. La cuantizacion no altera la arquitectura MoE: el modelo sigue activando solo ~3B de los ~35B de parametros por token. La eliminacion de rechazos (abliteration) fue realizada por el autor intermedio, no por aidevgen.

## Capacidades

- Generacion de texto conversacional en idioma ingles.
- Razonamiento a traves de la arquitectura MoE, con activacion de 3B de parametros por token.
- Compatibilidad con decodificacion especulativa mediante cabezal draft MTP y tabla n-grama, integrada en la configuracion de ejemplo.
- Inferencia en CPU (el autor indica `-dev none -ngl 0`, es decir, sin aceleracion GPU) usando el motor aidevgen engine.
- Compatibilidad con `llama.cpp` (el ejecutable de ejemplo es `llama-server`) y con el servidor HTTP en `http://127.0.0.1:8080`.
- Plantilla de chat Jinja (`--jinja`) y formato conversacional.
- Capacidad multilingue: limitada al ingles segun los metadatos.
- Modo seguro desactivado de forma deliberada (abliteration).

## Casos de uso

- Ejecucion completamente en CPU sin GPU: el autor documenta que las tres variantes se probaron solo en el procesador de un PC, lo que hace viable el despliegue en equipos sin aceleradora dedicada o en entornos donde GPU es prohibitiva.
- Servidor local de chat mediante `llama-server` en el puerto 8080: la guia de inicio rapido arranca un servidor HTTP local que se usa desde el navegador, adecuado para asistentes personales o entornos de desarrollo local.
- Conversaciones de contexto medio: la configuracion de ejemplo fija `-c 8192` (unos 6.100 palabras), lo que sirve para sesiones de chat con memoria de contexto sufriente y ajustable a 16.384 o 32.768 tokens si la RAM lo permite.
- Investigacion sobre modelos sin alineacion: al estar abliterated, es util para estudiar el comportamiento de modelos sin rechazos, evaluar sesgos o analizar la eliminacion de la alineacion en condiciones controladas.
- Punto de partida para cuantizaciones experimentales: el repo documenta tres niveles de bits diferentes sobre los mismos pesos fuente, lo que permite comparar el efecto de los bits de expertos en perplejidad (3,86 frente a 4,56 y 5,22) y en memoria (23,7, 18,0 y 14,6 GB).
- Despliegue con endpoints compatibles: los metadatos indican `endpoints_compatible`, y el motor expone una API HTTP local utilizable desde aplicaciones cliente.
- Anonimizacion y privacidad: al ejecutarse localmente en CPU, los datos no salen del equipo, lo que permite procesar textos confidenciales sin exponerlos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta dos metricas propias:

| Metrica | Papaya | Guava | Lychee |
|---|---|---|---|
| Perplejidad sobre testo de prueba (menor es mejor) | 3,86 | 4,56 | 5,22 |
| Prueba de 20 preguntas | 20 de 20 | 19 de 20 | 19 de 20 |
| Descarga, ambas partes | 33,36 GB | 27,70 GB | 24,26 GB |
| Memoria tras una sesion corta | 23,7 GB | 18,0 GB | 14,6 GB |
| Bytes leidos por token (recuento, no velocidad) | 2,05 GB | 1,88 GB | 1,77 GB |

El autor indica de forma explicita que las tres variantes fueron comprobadas en un solo PC y en el procesador unicamente, y que la seccion de resultados solo lista lo que se midio. No se publica latencia ni throughput de generacion.

## Requisitos de hardware

- La model card indica que las tres variantes se comprobaron solo en CPU (`-dev none -ngl 0`), sin GPU.
- Memoria RAM: unos 23,7 GB tras una sesion corta, mas espacio para cache (`--cache-ram 8192` en el ejemplo) y para la descarga inicial de unos 35 GB.
- Almacenamiento: espacio para los 33,36 GB de los dos archivos GGUF mas el cabezal MTP y, si no estan en disco, la descarga completa de unos 35 GB.
- No se indica compatibilidad con RTX 4090, A100 ni H100 en la informacion proporcionada; la configuracion publicada desactiva la GPU.
- Nucleos de CPU: el ejemplo usa `-t 12` (12 hilos, correspondiente al PC de pruebas), configurable segun los nucleos fisicos.
- Motor: aidevgen engine v1.2.7 (Windows x64 y Linux x64), con `llama-server` como servidor integrado.
- Opciones de despliegue: `llama-server` de aidevgen engine para iniciar el servicio local en `127.0.0.1:8080`; el uso de vLLM, Ollama, TGI o llama.cpp fuera del motor de aidevgen no esta documentado.
- Caches K/V cuantizadas en q4_0 (tanto clave como valor) y cabezal draft cuantizado en q4_0/q4_0.
- No se publica latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Papaya (4-bit experts) | 35B / 3B activos | 8.192 (ampliable) | 3,86 | aidevgen-community-license-1.0 | GGUF, HF; motor aidevgen v1.2.7 |
| Guava (3-bit experts) | 35B / 3B activos | 8.192 (ampliable) | 4,56 | aidevgen-community-license-1.0 | GGUF, HF; motor aidevgen v1.2.7 |
| Lychee (2-bit experts) | 35B / 3B activos | 8.192 (ampliable) | 5,22 | aidevgen-community-license-1.0 | GGUF, HF; motor aidevgen v1.2.7 |
| Mango (estandar, no abliterated) | 35B / 3B activos | No disponible | No disponible | No disponible | GGUF, HF |
| Base Qwen4-35B-A3B (abliterated i1 GGUF, mradermacher) | 35B / 3B activos | No disponible | No disponible | No disponible | GGUF, HF |

Como referencia dentro de la misma familia, Papaya es la variante de mayor calidad (menor perplejidad) a cambio de mayor tamano de descarga y de memoria que Guava y Lychee. Tambien es la que conserva los expertos de 4 bits mas cercanos al modelo fuente. No se han publicado comparaciones con modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated: sus rechazos integrados fueron eliminados mediante ablacion en el modelo original; no esta alineado de forma estandar y el contenido generado es responsabilidad de quien lo usa.
- Alucinacion y precision: se trata de un modelo cuantizado en Q4_K sobre expertos enrutados; no se han publicado evaluaciones de fiabilidad factual ni de tareas complejas de razonamiento.
- Idioma: solo documentado para ingles; el rendimiento en otros idiomas no esta garantizado.
- Contexto limitado: la configuracion de ejemplo usa 8.192 tokens; los contextos mayores consumen mas memoria y no se ha publicado su rendimiento.
- Licencia: aidevgen-community-license-1.0 marcada como "other"; las condiciones exactas de uso comercial no se detallan en la informacion disponible.
- Dependencia del motor: la guia de inicio rapido esta escrita y comprobada para aidevgen engine v1.2.7; el autor advierte de que el lanzador de esa version no tiene un nombre `--model` para Papaya y que debe arrancarse con el comando explicito.
- Requisitos de memoria elevados para un modelo de "ejecucion local": 23,7 GB en RAM tras una sesion corta y 33,36 GB de descarga.
- El recuento de parametros de Hugging Face no esta verificado y el autor indica que no se infiera el tamano de los pesos ni la VRAM a partir de el.
- Resultados medidos solo en CPU y por el propio autor; no hay mediciones independientes de latencia o throughput.
- Aviso operativo: la guia de inicio rapido de la model card contiene instrucciones y opciones de linea de comandos; deben revisarse antes de ejecutarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Papaya-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base (cuantizacion): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF
- Variante 3 bits (Guava): https://huggingface.co/aidevgen/Guava-Qwen4-35B-A3B-Uncensored-3bit-GGUF
- Variante 2 bits (Lychee): https://huggingface.co/aidevgen/Lychee-Qwen4-35B-A3B-Uncensored-2bit-GGUF
- Variante estandar (Mango): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Motor aidevgen engine (ultima release): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
- Licencia del modelo: archivo LICENSE en el repositorio de Hugging Face
