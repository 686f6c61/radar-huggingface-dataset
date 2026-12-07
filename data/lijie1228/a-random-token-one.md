# lijie1228/a-random-token-one

## Resumen

`a-random-token-one` es un modelo GGUF de 592.128 parámetros publicado por el usuario lijie1228 en Hugging Face bajo licencia MIT. No es un modelo de lenguaje en el sentido convencional: se trata de una construcción determinista cuyo único comportamiento es emitir un token uniformemente aleatorio dentro de un rango fijado estructuralmente (un dígito, un número de 0 a 100 o una letra) y detenerse inmediatamente después. No ha sido entrenado con datos: sus pesos están escritos a mano y su única capa llama tiene todos los pesos a cero.

La relevancia del modelo es fundamentalmente pedagógica y de ingeniería: sirve como referencia mínima para validar pipelines de inferencia con llama.cpp, Ollama y LM Studio, y como demostración de que la aleatoriedad en un LLM puede provenir de un softmax uniforme sobre logits idénticos más el RNG del sampler, sin ningún aprendizaje de por medio. El autor documenta que las seis variantes comparten arquitectura y que la versión F16 y la Q2_K producen exactamente la misma distribución, con una dispersión de logits entre candidatos de 0.000e+00.

El modelo se distribuye en seis "ediciones" (binary, digit, num100, lower, upper, mixed) con vocabularios de 259 o 350 tokens y ficheros de entre 249,5 KB y 1,26 MB. No debe confundirse con un modelo generativo útil: cualquier expectativa de razonamiento, conocimiento o conversación queda fuera de su diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama de 1 capa con pesos a cero (construcción manual, sin entrenamiento) |
| Parametros totales | 592.128 (variantes de letras); 591.616 (binary/digit); 638.208 (num100) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; al ser llama.cpp, depende de la configuración de carga |
| Tipos de cuantizacion | F16 y Q2_K (el repo solo publica estos dos extremos; existen Q8_0, Q4_K_M, Q4_K_S y Q3_K_M en el repositorio GitHub) |
| Idiomas soportados | zh, en (declarados; el modelo no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una llama de una sola capa cuyos pesos de atención y FFN son todos cero; gracias a la conexión residual, la salida de la capa es idéntica a su entrada. Los embeddings solo distinguen dos estados: "el token anterior es un candidato" y "cualquier otro caso". En el estado A, los N tokens candidatos reciben logits exactamente iguales, de modo que el softmax es uniforme y el sampler elige uno al azar; tras emitir un candidato se pasa al estado B, donde solo EOS tiene logit positivo (-1597,96 para el resto en las ediciones numéricas) y la generación se detiene.

No hay dataset, no hay retropropagación ni RLHF/DPO: los pesos están escritos a mano. La aleatoriedad no es aprendida, sino que emerge de la combinación de un softmax uniforme con el generador de números aleatorios del sampler. El rango de salida está fijado estructuralmente: en las ediciones numéricas solo los N tokens numéricos pueden obtener logit positivo, y en las de letras el margen mínimo de logit entre candidatos y no candidatos es de 100,4 (26 letras) y 71,0 (52 letras).

## Capacidades

- Emisión de exactamente un token aleatorio uniforme dentro de un rango predefinido: binario (0/1), dígito (0-9), entero 0-100, minúsculas (a-z), mayúsculas (A-Z) o mezcla (a-z + A-Z).
- Detención inmediata tras el token emitido (EOS forzado en el estado B).
- Inmunidad a inyección de prompts: el contenido de la entrada no altera la distribución de salida.
- Compatibilidad con llama.cpp, Ollama y LM Studio mediante ficheros GGUF y Modelfiles incluidos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no aplica; el modelo no procesa ni genera lenguaje natural.

## Casos de uso

- Validación de pipelines de inferencia: sirve como modelo de humo para comprobar que llama.cpp, Ollama o LM Studio cargan correctamente un GGUF y aplican los parámetros de sampling antes de desplegar modelos reales.
- Pruebas de configuración de samplers: permite verificar que `top_p=1.0`, `top_k` mayor o igual al número de candidatos y `temperature=1.0` producen una distribución uniforme; con valores incorrectos se detecta de inmediato porque algunos valores dejan de aparecer.
- Generación de valores aleatorios en entornos sin librería criptográfica: útil en scripts o demos donde se necesita un dígito o una letra aleatoria y ya se dispone de un runtime de llama.cpp.
- Docencia sobre funcionamiento interno de LLM: el modelo ilustra con un caso mínimo cómo un softmax sobre logits iguales más el RNG del sampler genera aleatoriedad sin aprendizaje, útil en cursos de arquitecturas transformer.
- Benchmark de huella de memoria: con 249,5 KB en Q2_K, sirve para medir el overhead mínimo de un runtime llama.cpp en dispositivos embebidos o contenedores con restricciones extremas de tamaño.
- Pruebas de reproducibilidad de cuantización: el autor documenta que Q2_K y F16 dan la misma distribución (dispersión de logits 0.000e+00), por lo que el modelo puede usarse para validar herramientas de cuantización comparando ambas salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no es evaluable con MMLU, HumanEval, GSM8K ni métricas similares, ya que no realiza tareas de lenguaje. El único dato de rendimiento documentado es la equivalencia distribucional entre F16 y Q2_K (dispersión de logits entre candidatos de 0.000e+00 en todas las variantes).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en cualquier cuantización; el fichero más pequeño (Q2_K) ocupa 249,5 KB y el mayor (F16 de num100) 1,26 MB.
- GPU recomendadas: cualquier GPU compatible con llama.cpp, incluidas iGPU y aceleradores integrados; también funciona en CPU sin requisitos relevantes.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con runtime adecuado; no requiere GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama (Modelfiles incluidos), LM Studio y cualquier frontend compatible con GGUF.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño (una capa, 592 K parámetros) la latencia será dominada por el overhead de carga del runtime y el coste del sampler, no por el cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| a-random-token-one | 592.128 | no disponible | Emitir un token aleatorio uniforme | MIT | Hugging Face (F16, Q2_K) y GitHub (6 cuantizaciones) |
| a-random-token-many (mismo autor) | no disponible | no disponible | Emitir una cadena de 8 dígitos aleatorios | MIT | Hugging Face y GitHub |
| Modelos de lenguaje pequenos (p. ej. Qwen2.5-0.5B, SmolLM2-135M) | 135 M - 500 M | 32 K aprox. | Generacion de texto y razonamiento basico | Apache 2.0 / otras | Hugging Face, Ollama |

La comparación con modelos de lenguaje pequeños solo es válida en cuanto a tamaño de fichero y despliegue: `a-random-token-one` no compite en ninguna tarea de NLP. Su único pariente funcional es el proyecto hermano `a-random-token-many`, que emite una cadena de 8 dígitos en lugar de un solo token.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no comprende prompts, no responde preguntas y no genera texto coherente; cualquier uso conversacional producirá un único carácter.
- La salida es estructuralmente un token aleatorio; no existe posibilidad de controlar el valor generado ni de condicionarlo al prompt.
- Requiere configuración obligatoria del sampler (`top_p=1.0`, `top_k` mayor o igual al número de candidatos, `temperature=1.0`); con los valores por defecto de muchas interfaces (por ejemplo `top_k=40`) el rango 0-100 queda truncado a unos 36 valores alcanzables.
- Sesgos conocidos: no aplica en el sentido habitual, pero la distribución depende de la calidad del RNG del sampler; con semillas fijas la salida es determinista y deja de ser aleatoria.
- Riesgo de alucinación: no aplica; el modelo no genera contenido factual.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no hay cláusulas adicionales documentadas.
- Caveat para producción: no debe desplegarse como servicio de generación de texto ni como sustituto de un LLM; su uso previsto es pruebas, docencia y generación de valores aleatorios en entornos controlados.
- El repositorio de Hugging Face solo publica F16 y Q2_K; las otras cuatro cuantizaciones están en el repositorio GitHub del autor.

## Enlaces

- Hugging Face: https://huggingface.co/lijie1228/a-random-token-one
- GitHub del proyecto: https://github.com/lijie-gh/a-random-token-one
- Proyecto hermano en Hugging Face: https://huggingface.co/lijie1228/a-random-token-many
- Proyecto hermano en GitHub: https://github.com/lijie-gh/a-random-token-many
- Documentación técnica interna citada por el autor: `docs/how-it-works.md` (dentro del repositorio GitHub)
