# CloudGoat/Samothrace-1.0-4B

## Resumen

Samothrace-1.0-4B es un checkpoint de investigación publicado por CloudGoat, construido sobre el modelo base Qwen/Qwen3.5-4B (4.346 millones de parámetros totales). No se trata de un lanzamiento final, sino del piloto de la Fase 4 de la pila Samothrace, entrenado con 3.006.464 tokens y empaquetado para poder cargarse como modelo autónomo en lugar de como un conjunto de piezas separadas. Es un modelo exclusivamente de texto: la torre de visión del Qwen3.5-4B no está incluida.

El modelo aplica cuatro modificaciones arquitectónicas sobre el transformer original: mezcla de n-gramas (NGM) con un atajo de retroalimentación que reinyecta estados del módulo MTP del modelo base en los embeddings de entrada; indexadores QSA de bloques dispersos (que en el paquete se transportan solo como parámetros, con forward denso); puertas de interpolación en los límites de bloque (Block AttnRes); y un mecanismo UpLoop que recorre repetidamente las capas 7, 11, 15, 19, 23 y 27 con adaptadores LoRA sin fusionar.

Su relevancia es doble: por un lado, explora técnicas de reutilización de capas y mezcla de representaciones que pueden reducir coste de inferencia; por otro, es un caso práctico de checkpoint de investigación que no encaja en los motores de inferencia estándar, lo que lo convierte en un banco de pruebas para quienes trabajan en portabilidad de arquitecturas personalizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con NGM + Feedback Shortcut, indexadores QSA (denso en forward), Block AttnRes y UpLoop con LoRA |
| Parámetros totales | 4.346.237.954 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se documenta carga en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,7 GB) |

## Arquitectura y entrenamiento

La arquitectura parte del transformer de Qwen3.5-4B y le superpone cuatro etapas en orden. Primero, la mezcla NGM con Feedback Shortcut: se inyecta mezcla de n-gramas tras las capas 1 y 14 del decodificador, y un adaptador de Fase 1 realimenta un estado sustituto del MTP en los embeddings de entrada, desplazado una posición. El módulo MTP original del modelo base se conserva en el checkpoint porque el atajo lo utiliza en prefill. Segundo, los indexadores QSA para las capas de atención completa: están entrenados pero el forward empaquetado es denso, por lo que solo se transportan como parámetros.

Tercero, Block AttnRes añade puertas de interpolación en los límites de bloque (`w_k`, `theta_k`) sobre el banco residual. Cuarto, UpLoop recorre en el sitio las capas 7, 11, 15, 19, 23 y 27 un número `R` de veces (por defecto 3) con puertas ocultas en las rondas ≥ 2, más LoRA (`r=16`, `alpha=32`) sobre las proyecciones `o_proj` y MLP de esas capas. El LoRA está sin fusionar y se aplica en cada iteración del bucle; fusionarlo en los pesos base cambiaría la semántica. El tokenizador es el de Qwen3.5-4B sin cambios. El entrenamiento se realizó sobre 3.006.464 tokens; no se detalla la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia del tokenizador base.
- Razonamiento aritmético y matemático de varios pasos (formato de respuesta con `#### <answer>`).
- Razonamiento de opción múltiple evaluado por predicción de letra (GPQA, MMLU-Pro).
- Seguimiento de instrucciones (evaluado con IFEval estricto).
- Modo de pensamiento desactivable mediante `enable_thinking` en la plantilla de chat.
- Control del número de rondas del bucle UpLoop (`R` configurable entre 1 y 4).
- No incluye visión, audio ni tool calling documentado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en reutilización de capas: el UpLoop permite estudiar cómo afecta el número de repeticiones `R` a la calidad, con un barrido ya documentado entre R=1 y R=3 y una extrapolación a R=4.
- Evaluación de arquitecturas personalizadas en transformers: sirve como banco de pruebas para validar que un forward con reentrada de capas, realimentación de estados MTP y mezcla residual funciona correctamente con `trust_remote_code`.
- Prototipado de asistentes conversacionales de texto: el modelo carga con `AutoModelForCausalLM` y `apply_chat_template`, lo que permite integrarlo en un pipeline de chat básico en una sola GPU.
- Razonamiento matemático de referencia: con GSM8K al 0,815 frente al 0,46 del base, es adecuado para experimentos de generación de cadenas de razonamiento paso a paso en entornos controlados.
- Estudio de regresiones por modificación arquitectónica: comparar sus resultados en MATH-500 e IFEval frente al base ayuda a cuantificar el coste de las técnicas aplicadas.
- Base para portar arquitecturas no estándar a motores de inferencia: su estructura (bucle de capas, atajo de realimentación, enrutado residual por bloques) es un caso de estudio concreto para proyectos de registro de modelos personalizados en vLLM.
- Docencia y divulgación: al ser un checkpoint pequeño (8,7 GB) con licencia Apache 2.0, es viable reproducir experimentos en hardware de consumo.

## Benchmarks y rendimiento

Resultados medidos por el arnés de evaluación del proyecto, con pensamiento desactivado. GPQA y MMLU-Pro usan predicción de letra por logit en la última posición. "Base" es Qwen3.5-4B estándar con el mismo arnés.

| Benchmark | Samothrace-1.0-4B | Base Qwen3.5-4B |
|---|---:|---:|
| GPQA-Diamond (198) | 0,3939 | 0,3535 |
| MMLU-Pro (400, primeras filas en orden del dataset) | 0,4250 | No disponible |
| GSM8K (200, generación libre) | 0,815 | 0,46 |
| MATH-500 (200) | 0,585 | 0,625 |
| IFEval estricto (541) | 0,6765 | 0,8078 |

Rendimiento de inferencia: la implementación de referencia alcanza aproximadamente 15 tok/s en generación de un solo flujo sobre una RTX 3060. El arnés de evaluación del autor dispone de una ruta con CUDA graphs y grupos fijos por lotes que logra unos 58 tok/s agregados en la misma tarjeta, pero no está empaquetada en el repositorio.

## Requisitos de hardware

- VRAM estimada: el checkpoint en bfloat16 ocupa unos 8,7 GB de pesos, por lo que se necesita algo más de 9-10 GB de VRAM para cargar el modelo completo con overhead de activaciones en contexto corto.
- GPU recomendadas: RTX 3060 (validada por el autor a ~15 tok/s), RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) en bfloat16.
- Opciones de despliegue: únicamente `transformers >= 5.17.0` con `trust_remote_code=True` y, opcionalmente, `accelerate` para `device_map`. No hay soporte de vLLM, SGLang, llama.cpp/GGUF, TensorRT-LLM, MLX ni ExLlamaV2.
- Latencia y throughput: ~15 tok/s en un solo flujo con la implementación empaquetada; ~58 tok/s agregados con la ruta por lotes del arnés del autor (no incluida).
- El `generate()` empaquetado es un bucle manual de tamaño de lote 1, no una ruta de servicio compatible con vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH-500 | IFEval estricto | Licencia | Motores soportados |
|---|---:|---|---:|---:|---:|---|---|
| Samothrace-1.0-4B | 4,35 B | No disponible | 0,815 | 0,585 | 0,6765 | Apache 2.0 | Solo transformers |
| Qwen3.5-4B (base) | ~4 B | No disponible | 0,46 | 0,625 | 0,8078 | No disponible | Estándar (transformers, vLLM, etc.) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación de Fase 4, no un lanzamiento final; el autor lo declara explícitamente.
- Regresiones confirmadas frente al base: MATH-500 baja de 0,625 a 0,585 e IFEval estricto cae de 0,8078 a 0,6765.
- Sin soporte en motores de inferencia estándar: no hay build de vLLM, SGLang, llama.cpp/GGUF, TensorRT-LLM, MLX ni ExLlamaV2, y portarlo requiere reimplementar el forward (reentrada de capas, atajo de realimentación y enrutado residual por bloques).
- El LoRA está sin fusionar y debe aplicarse en cada iteración del bucle; fusionarlo altera la semántica del modelo.
- `R=4` es una extrapolación: las puertas `r4` nunca se entrenaron porque el currículo mantuvo R=3 hasta el final.
- Los indexadores QSA no están activados en el forward empaquetado (es denso); la funcionalidad de atención dispersa no está disponible.
- Modelo solo de texto: no incluye la torre de visión del Qwen3.5-4B.
- No hay información sobre sesgos, riesgo de alucinación, cobertura idiomática ni longitud de contexto.
- El `generate()` empaquetado es de lote 1 y no apto para servicio de producción de alta concurrencia.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y las regresiones medidas desaconsejan su uso en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CloudGoat/Samothrace-1.0-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
