# am446/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantización de precisión mixta del modelo Qwen4-35B-A3B, un transformer de arquitectura Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión concreta ha sido publicada por el usuario am446 mediante la herramienta oQ de oMLX (v0.8.6rc1), que aplica cuantización de precisión mixta en formato MLX para su uso en hardware Apple Silicon. El checkpoint resultante ocupa 35,2 GB y promedia 4,958 bits por peso en el conjunto del modelo.

El modelo original combina un language model de 35.038B parámetros lógicos con una tabla de embeddings N-gram de 20.480B parámetros, un cabezal de visión de 0.447B y un cabezal MTP (multi-token prediction) de 0.859B, sumando 56.823B parámetros totales. La nomenclatura "A3B" sugiere aproximadamente 3B parámetros activos por token, aunque este dato no está confirmado en la información disponible.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en equipos con memoria unificada de gama alta (Apple Silicon) gracias a la cuantización agresiva, manteniendo componentes críticos en mayor precisión (8 bits y BF16) para preservar calidad. Es una opción interesante para investigadores que necesitan evaluar modelos Qwen4 en local sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con cabezal de visión y cabezal MTP |
| Parametros totales | 56.823.261.843 (56.823B) |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: affine 4-bit (grupo 64), affine 6-bit (grupo 64), affine 8-bit (grupo 128 y 64), BF16, N-gram affine 4-bit (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) que incorpora tres componentes diferenciados según el desglose de almacenamiento: un language model de 35.038B parámetros lógicos, una tabla de embeddings N-gram de 20.480B parámetros (que representa el 36% del total y se cuantiza a 4 bits con grupo 32), un cabezal de visión de 0.447B y un cabezal MTP de 0.859B. La presencia del cabezal MTP indica que el modelo original emplea predicción multi-token, una técnica de decodificación especulativa que permite generar varios tokens por paso y acelerar la inferencia.

La cuantización aplicada por oQ distribuye la precisión de forma no uniforme: el 58,1% de los pesos lógicos se almacenan en 4 bits (grupo 64), el 36% en la tabla N-gram a 4 bits (grupo 32), el 3,9% en 8 bits (grupo 64) y el 0,9% en 6 bits, mientras que un 0,8% permanece en BF16. Esta estrategia de precisión mixta busca preservar en mayor resolución las capas más sensibles a la cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento general, heredadas del language model de 35B parámetros lógicos.
- Procesamiento de visión: el checkpoint incluye un cabezal de visión de 0.447B parámetros, lo que indica capacidades multimodales de imagen.
- Predicción multi-token (MTP): el cabezal dedicado de 0.859B parámetros sugiere decodificación especulativa para acelerar la generación.
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible, pero plausibles en la familia Qwen4.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamaño de 35,2 GB permiten ejecutar el modelo en Macs con memoria unificada de 64 GB o superior, ideal para investigadores que trabajan sin acceso a GPUs dedicadas.
- Evaluación de modelos MoE a gran escala: permite comparar el comportamiento del Qwen4-35B-A3B original frente a su versión cuantizada en tareas de razonamiento, midiendo la degradación introducida por la cuantización de precisión mixta.
- Prototipado de aplicaciones multimodales: el cabezal de visión incluido permite experimentar con tareas imagen-texto en local antes de desplegar en infraestructura cloud.
- Desarrollo y depuración de pipelines con decodificación especulativa: el cabezal MTP permite estudiar el rendimiento de la predicción multi-token en hardware Apple.
- Investigación sobre cuantización: la distribución no uniforme de bits (4, 6, 8 y BF16) sirve como caso de estudio para analizar qué capas toleran menor precisión sin pérdida significativa de calidad.
- Generación de texto asistida en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del dispositivo, adecuado para documentos sensibles.
- Benchmarking de herramientas de cuantización: útil para comparar oQ/oMLX frente a otras soluciones como llama.cpp o MLX nativo en términos de tamaño y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 36-40 GB libres para cargar el checkpoint de 35,2 GB y mantener el contexto de inferencia.
- Hardware objetivo: Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Max con 64 GB, M4 Max con 64 GB o más).
- GPU dedicadas: el formato MLX está diseñado para Apple Silicon; no es directamente compatible con CUDA (A100, H100, RTX 4090) sin conversión previa.
- ¿Cabe en GPU de consumo? No en GPUs de consumo convencionales de 24 GB; requiere conversión de formato y una GPU con 48 GB o más si se adapta a CUDA.
- Opciones de despliegue: MLX (librería mlx), oMLX/oQ para gestión de cuantizaciones; no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con este checkpoint concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (este) | 56.823B | no disponible | safetensors MLX | no disponible | Hugging Face (0 descargas) |
| Qwen4-35B-A3B original | no disponible | no disponible | no disponible | no disponible | no disponible en la información |
| Otras cuantizaciones MLX de Qwen4 | no disponible | no disponible | MLX | no disponible | no disponible en la información |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Cuantización agresiva: el promedio de 4,958 bits por peso implica pérdida de precisión frente al modelo original; la calidad en tareas sensibles (matemáticas, código) puede degradarse.
- Licencia no especificada: al no constar la licencia, no se puede garantizar el uso comercial; es imprescindible verificar la licencia del modelo Qwen4 original antes de cualquier despliegue en producción.
- Modelo derivado de un tercero: la licencia y las restricciones del Qwen4-35B-A3B original prevalecen sobre esta cuantización.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización puede incrementarlo en tareas de razonamiento largo.
- Idiomas no declarados: se desconoce el soporte multilingüe real de esta versión.
- Contexto no documentado: no se conoce la ventana de contexto, lo que impide planificar aplicaciones con documentos largos.
- Repositorio sin tracción: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validación por la comunidad.
- Compatibilidad limitada: el formato MLX restringe su uso a hardware Apple Silicon; no es portable a CUDA sin conversión.
- Fecha de creación futura (2026-12-08): conviene verificar la integridad y procedencia del checkpoint antes de usarlo en entornos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/am446/Qwen4-35B-A3B-oQ4e-mtp
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
