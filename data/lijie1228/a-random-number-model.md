# lijie1228/a-random-number-model

## Resumen

`a-random-number-model` es un modelo GGUF de 592.128 parámetros publicado por el usuario lijie1228 en Hugging Face. No es un modelo de lenguaje en el sentido convencional: se trata de un artefacto de juguete (toy-model) diseñado para emitir exactamente un valor aleatorio uniforme —un dígito, un número entre 0 y 100, o una letra— independientemente del prompt que reciba. Su interés no reside en capacidades lingüísticas, sino en demostrar que es posible construir un generador de aleatoriedad reproducible y estructuralmente acotado usando el formato de un modelo llama y el ecosistema llama.cpp/Ollama.

La arquitectura es un transformer llama de una sola capa cuyos pesos de atención y FFN están inicializados a cero, de modo que la capa es una identidad y el estado oculto depende únicamente de si el token anterior pertenece al conjunto de candidatos. El modelo no ha sido entrenado: los pesos están escritos a mano, sin dataset ni retropropagación. La aleatoriedad proviene de un softmax uniforme sobre logits idénticos más el RNG del sampler, no de un aprendizaje estadístico.

Es relevante ahora como pieza educativa y como caso extremo de ingeniería de formatos: muestra hasta qué punto el formato GGUF y las herramientas de cuantización pueden alojar artefactos que no son modelos de lenguaje al uso, y sirve como banco de pruebas para validar samplers, control de rangos y comportamiento determinista de logits en pipelines de inferencia. El repositorio incluye seis variantes (binary, digit, num100, lower, upper, mixed) en dos niveles de cuantización, F16 y Q2_K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | llama de 1 capa (attention y FFN a cero; capa identidad) |
| Parámetros totales | 592.128 (variante lower/upper/mixed); 591.616 en binary/digit; 638.208 en num100 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16 y Q2_K (el repositorio solo publica estos dos extremos; existen Q8_0, Q4_K_M, Q4_K_S y Q3_K_M en GitHub) |
| Idiomas soportados | zh, en (etiquetas de la model card; el modelo no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer tipo llama con una única capa cuyos pesos de atención y de la red feed-forward son todos cero. Gracias a la conexión residual, la salida de la capa es igual a su entrada, por lo que la red no transforma el estado oculto. Los embeddings reducen el vocabulario a dos estados: "token candidato" y "cualquier otro token". El estado oculto, por tanto, solo codifica si el token anterior pertenecía al conjunto de candidatos.

El mecanismo de generación opera en dos estados. En el estado A, los N tokens candidatos reciben logits exactamente iguales, el softmax es uniforme y el sampler elige uno al azar. Tras emitir un candidato se entra en el estado B, donde solo EOS tiene logit positivo y la generación se detiene de inmediato. El rango está fijado estructuralmente: en las variantes numéricas solo los N tokens numéricos obtienen logit positivo, mientras que el resto (incluido EOS) queda en -1597,96 en la primera posición. En las variantes de letras, el margen mínimo de logit entre candidatos y no candidatos es de 100,4 (26 letras) y 71,0 (52 letras). No hubo entrenamiento, dataset, RLHF ni DPO; los pesos son escritos a mano. La model card indica que el reempaquetado de cada cuantización a F16 y el recálculo token a token arroja una dispersión de logits de 0,000e+00, también en Q2_K.

## Capacidades

- Emisión de un único valor aleatorio uniforme de un rango predefinido: 0/1, 0-9, 0-100, a-z, A-Z o a-z + A-Z según la variante.
- Detención inmediata tras el valor emitido (EOS forzado por logit positivo en el estado B).
- Insensibilidad total al prompt, a la longitud del contexto y a intentos de inyección: el rango no puede desbordarse por construcción.
- Compatibilidad con llama.cpp, Ollama y cualquier frontend que cargue GGUF (LM Studio, entre otros).
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multimodales ni generación de texto libre.
- Las etiquetas de idioma zh/en son metadatos del repositorio; el modelo no procesa lenguaje natural.

## Casos de uso

- Docencia sobre formatos GGUF: sirve para explicar cómo se empaquetan pesos, vocabulario y tensores en un archivo GGUF sin la complejidad de un modelo real, dado su tamaño de 249 KB en Q2_K.
- Pruebas de samplers y parámetros de decodificación: permite verificar que top_p=1.0, top_k ≥ número de candidatos y temperature=1.0 producen una distribución uniforme sobre el rango, y detectar configuraciones que truncarían la cola.
- Validación de pipelines de inferencia: al tener logits idénticos entre candidatos, cualquier desviación en la salida delata errores de cuantización, kernels o versiones de runtime.
- Generación de valores aleatorios en entornos de demostración o tests: puede actuar como fuente de un dígito o letra controlada dentro de flujos que ya usan Ollama, sin dependencias adicionales.
- Benchmark de huella mínima: útil para medir overhead de carga, latencia de arranque y consumo de memoria de llama.cpp/Ollama con el modelo más pequeño posible.
- Reproducción de experimentos de aleatoriedad: la separación entre softmax uniforme y RNG del sampler permite estudiar la contribución de cada componente a la uniformidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de fidelidad de cuantización: dispersión de logits de 0,000e+00 al reempaquetar F16 y Q2_K, y márgenes mínimos de logit de 100,4 (26 letras) y 71,0 (52 letras) frente a no candidatos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en Q2_K (249,5 KB) y en F16 (1.163,5 KB); el consumo real vendrá dominado por el runtime, no por el modelo.
- GPU recomendadas: cualquier GPU compatible con llama.cpp, incluidas integradas; no requiere A100, H100 ni RTX 4090.
- Cabe holgadamente en cualquier GPU de consumo e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: llama.cpp, Ollama (Medelfiles incluidos), LM Studio y cualquier frontend que acepte GGUF.
- Latencia y throughput: no disponibles de forma publicada; por el tamaño, la latencia esperada es la del arranque del runtime y un único paso de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| a-random-number-model (este) | 592.128 | no disponible | Emitir un valor aleatorio uniforme | MIT | Hugging Face, GitHub |
| a-random-token-one | ~0,6 M | no disponible | Igual, variantes single-token | MIT | Hugging Face, GitHub |
| a-random-token-many | no disponible | no disponible | Emitir cadena de 8 dígitos | MIT | Hugging Face, GitHub |
| Modelos de lenguaje de propósito general | miles de millones | miles de tokens | Generación de texto | variable | múltiples |

No se conocen otros modelos comparables de la misma categoría (generadores aleatorios empaquetados como GGUF) en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no comprende prompts, no genera texto y no debe evaluarse con métricas de NLP.
- La uniformidad depende del sampler: con top_p < 1.0 o top_k menor que el número de candidatos, algunos valores resultan inalcanzables; con temperature distinta de 1.0 se altera la distribución.
- El rango está fijado por variante; no es configurable en tiempo de inferencia sin cambiar de archivo.
- Las etiquetas de idioma zh/en no implican capacidad multilingüe real.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no aporta valor productivo más allá de pruebas y docencia.
- Riesgo de malinterpretación: al presentarse como "modelo" en Hugging Face, puede confundirse con un LLM; conviene etiquetarlo claramente como toy-model.
- No hay información publicada sobre sesgos, alucinación o robustez porque el modelo no aprende representaciones del lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/lijie1228/a-random-number-model
- GitHub del proyecto: https://github.com/lijie-gh/a-random-token-one
- Hugging Face del proyecto single-token: https://huggingface.co/lijie1228/a-random-token-one
- Repositorio hermano (multi-token) en GitHub: https://github.com/lijie-gh/a-random-token-many
- Repositorio hermano (multi-token) en Hugging Face: https://huggingface.co/lijie1228/a-random-token-many
- Documentación técnica citada en la model card: docs/how-it-works.md (dentro del repositorio de GitHub)
