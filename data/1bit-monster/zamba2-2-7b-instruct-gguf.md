# 1bit-MONSTER/Zamba2-2.7B-instruct-GGUF

## Resumen

Zamba2-2.7B-instruct-GGUF es una conversión al formato GGUF del modelo Zamba2-2.7B-instruct desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER. El modelo base pertenece a la familia Zamba2, una arquitectura híbrida que combina capas Mamba-2 (state space model) con bloques transformer compartidos, lo que reduce el coste computacional frente a un transformer puro de tamaño equivalente. Esta conversión concreta tiene como objetivo hacer el modelo ejecutable en el motor de inferencia de 1bit-MONSTER y en su fork de llama.cpp, que incorpora el soporte de Zamba2.

El modelo resuelve el problema de disponibilidad de pesos en formato GGUF para una arquitectura no convencional: llama.cpp upstream incorporó Zamba2 relativamente tarde y las conversiones previas presentaban un fallo de conversión que asignaba una puntuación de -1000 a todos los tokens. El autor corrige ese defecto y valida la tokenización contra el tokenizer original. El repositorio ocupa 4,1 GB e incluye una única cuantización Q8_0.

Con 3.828.481.440 parámetros reales en safetensors (pese al "2.7B" del nombre comercial, que se refiere a parámetros activos o efectivos), el modelo está pensado para inferencia en hardware de consumo y en GPUs integradas. Su relevancia actual radica en ser una de las pocas rutas prácticas para ejecutar Zamba2 en local con llama.cpp, aunque con una advertencia importante sobre el backend HRX del motor 1bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas Mamba-2 (SSM) con bloques transformer compartidos |
| Parametros totales | 3.828.481.440 (según safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Zamba2-2.7B-instruct-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Zamba2, una propuesta híbrida que intercala capas Mamba-2 —un state space model con matriz de transición estructurada y decodificación recurrente— con bloques transformer cuyos parámetros se comparten entre capas. Esta combinación busca reducir el coste de atención cuadrática manteniendo la capacidad expresiva de los transformers, y es especialmente adecuada para secuencias largas y despliegues con memoria limitada. El estado recurrente de Mamba-2 requiere kernels específicos, lo que explica que el soporte en llama.cpp haya llegado mediante forks y contribuciones posteriores.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. El proceso de esta conversión sí está documentado: se realizó tras corregir un bug del conversor que asignaba puntuación -1000 a todos los tokens, y se validó que la tokenización coincide con el tokenizer del modelo original. El fork de llama.cpp empleado añade además un kernel de scan Mamba-2 para Vulkan adaptado al tamaño de estado de este modelo.

## Capacidades

- Generación de texto conversacional en formato instruct, heredado del modelo base Zyphra/Zamba2-2.7B-instruct.
- Razonamiento multi-turno dentro de los límites de contexto del modelo base (no documentados en esta ficha).
- Procesamiento de secuencias largas gracias a las capas Mamba-2, que evitan el coste cuadrático de la atención.
- Capacidades multilingües: no documentadas en la información disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, visión o audio: no disponible.
- Inferencia local en CPU, Vulkan y GPUs integradas mediante llama.cpp y el motor 1bit.

## Casos de uso

- Asistente conversacional local en hardware modesto: con Q8_0 y 4,1 GB de pesos, el modelo cabe en equipos con 8 GB de RAM o VRAM y puede servir chat multi-turno sin conexión a la nube, útil para prototipos y demos privadas.
- Procesamiento de documentos largos en local: las capas Mamba-2 permiten manejar secuencias extensas con memoria recurrente constante, adecuado para resumen y extracción de información en entornos con recursos limitados.
- Desarrollo y pruebas de pipelines de inferencia: sirve como banco de pruebas para validar el soporte de Zamba2 en forks de llama.cpp y en el motor 1bit antes de desplegar variantes mayores (Zamba2-7B).
- Generación de texto asistida en estaciones de trabajo con GPU integrada: el autor reporta 45,2 tok/s de decodificación en una Radeon 8060S vía Vulkan, suficiente para autocompletado interactivo y redacción asistida.
- Evaluación comparativa de arquitecturas híbridas SSM-transformer: investigadores pueden medir latencia, throughput y calidad frente a transformers del mismo rango de parámetros usando `llama-bench`.
- Despliegue en entornos air-gapped: al ser pesos GGUF autocontenidos y con licencia Apache 2.0, se puede distribuir en sistemas sin acceso a internet para tareas de clasificación, resumen o extracción.
- Integración en herramientas de línea de comandos y asistentes de terminal: el formato GGUF y la compatibilidad con endpoints permiten conectarlo a interfaces tipo OpenAI en el motor 1bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de inferencia medidas con `llama-bench` sobre Vulkan (Radeon 8060S) con cuantización Q8_0:

| Metrica | Valor |
|---|---|
| Prefill (pp256) | 1541 tok/s |
| Decodificacion (tg64) | 45,2 tok/s |
| Dispositivo | Radeon 8060S, backend Vulkan |
| Cuantizacion | Q8_0 |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 4,1 GB para los pesos Q8_0, más overhead de contexto y estado recurrente; se recomienda un mínimo de 6-8 GB libres.
- GPU recomendadas: Radeon 8060S (validada por el autor vía Vulkan), GPUs integradas con soporte Vulkan, y GPUs dedicadas de gama media en adelante.
- GPU de consumo: cabe en tarjetas con 8 GB o más (RTX 3060 8 GB, RTX 4060, RTX 4070) y en iGPUs recientes con Vulkan.
- Backend HRX del motor 1bit: no puede servir esta arquitectura en la versión v2026.49-rc1; toda petición devuelve "Compute error" por un nodo de copia de estado no soportado (issue #3491). `llama-bench` sí funciona.
- Opciones de despliegue: motor 1bit (`1bit serve -m ... --device hrx`), fork de llama.cpp de 1bit-MONSTER (con soporte Zamba2 y scan Mamba-2 para Vulkan). Compatibilidad con Ollama, vLLM o TGI no documentada.
- Latencia y throughput: 45,2 tok/s de decodificación y 1541 tok/s de prefill en Radeon 8060S con Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Zamba2-2.7B-instruct-GGUF (este) | 3,83 B | Híbrida Mamba-2 + transformer | no disponible | Apache 2.0 | GGUF Q8_0 | Requiere fork de llama.cpp; backend HRX roto en rc1 |
| Zyphra/Zamba2-2.7B-instruct | 3,83 B | Híbrida Mamba-2 + transformer | no disponible | Apache 2.0 | safetensors | Pesos originales; requiere transformers o motor compatible |
| Zyphra/Zamba2-7B-instruct | no disponible | Híbrida Mamba-2 + transformer | no disponible | Apache 2.0 | safetensors | Misma familia, mayor tamaño; el autor menciona haber probado sus ficheros |
| Transformers densos ~3B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3 B | Transformer | 128K (Qwen2.5) | licencias variables | GGUF, safetensors | Soporte amplio en llama.cpp/Ollama; benchmark de calidad no comparable sin datos |

La comparación de rendimiento de calidad con alternativas no es posible porque no hay resultados de benchmarks publicados en la información disponible.

## Limitaciones y advertencias

- El backend HRX del motor 1bit no puede servir esta arquitectura en v2026.49-rc1: todas las peticiones fallan con "Compute error" por un nodo de copia de estado no soportado (issue #3491). El fix para esa clase de nodo está en el motor posterior a rc1, pero no se ha revalidado con Zamba2.
- Solo se distribuye una cuantización Q8_0; no hay opciones Q4_K_M, Q5_K_M ni IQ para reducir memoria, lo que limita el despliegue en equipos con menos de ~6 GB.
- El soporte de Zamba2 en llama.cpp upstream es reciente y depende de un fork; la compatibilidad con otras herramientas (Ollama, vLLM, TGI) no está garantizada.
- Riesgo de alucinación inherente a modelos de ~3B parámetros; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no documentados; el modelo base no publica análisis de sesgo en la información disponible.
- Idiomas soportados no documentados; el rendimiento fuera del inglés es incierto.
- Longitud de contexto no documentada; no debe asumirse una ventana concreta sin verificar el config del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los términos de Zyphra por si hubiera condiciones adicionales.
- Repositorio con 288 descargas y 0 likes: poca validación comunitaria; el autor recomienda validar la tokenización antes de usar en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Zamba2-2.7B-instruct-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-2.7B-instruct
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Issue del backend HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Pull request del fix de nodo de estado: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Contribución de soporte Zamba2 en llama.cpp: ggml-org/llama.cpp#21412
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
