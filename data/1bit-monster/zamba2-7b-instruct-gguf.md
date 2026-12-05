# 1bit-MONSTER/Zamba2-7B-Instruct-GGUF

## Resumen

Zamba2-7B-Instruct-GGUF es la conversión al formato GGUF del modelo Zamba2-7B-Instruct desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER. Se trata de un modelo híbrido que combina capas Mamba-2 con bloques transformer compartidos, una arquitectura que busca reducir el coste computacional del attention tradicional manteniendo la calidad de un transformer convencional. El repositorio contiene únicamente una cuantización Q8_0, lo que lo orienta a inferencia en precisión alta más que a despliegues con memoria muy restringida.

El interés de esta ficha radica en que la conversión no es un GGUF estándar de llama.cpp: requiere un fork específico del motor (1bit engine y su fork de llama.cpp) que incorpora el soporte de modelo Zamba2, un scan Mamba-2 para Vulkan y una corrección de un bug del conversor que asignaba una puntuación de -1000 a todos los tokens. Además, la propia model card advierte de un fallo conocido en la GPU HRX con la versión 1bit OS v2026.49-rc1, lo que condiciona su uso en producción con ese backend concreto.

El modelo base tiene 10.976.879.952 parámetros reales según los safetensors del modelo original (comercializado como "7B"), licencia Apache 2.0 y está pensado para uso conversacional. El repositorio GGUF ocupa 11,7 GB y acumula 296 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + bloques transformer compartidos |
| Parametros totales | 10.976.879.952 (según safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura de Zamba2 combina capas Mamba-2 (modelos de espacio de estados) con bloques transformer compartidos, siguiendo la línea de los modelos híbridos que intercalan mecanismos de estado recurrente con attention. La model card de esta conversión no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base de Zyphra, no incluida en la información disponible.

La innovación técnica relevante en este repositorio es de infraestructura más que de modelado: el fork de llama.cpp de 1bit-MONSTER incorpora el soporte de Zamba2 (referenciado como ggml-org/llama.cpp#21412), añade un scan Mamba-2 para Vulkan adaptado al tamaño de estado de este modelo y corrige un bug del conversor que puntuaba todos los tokens con -1000. Tras la corrección, la tokenización coincide con la del tokenizer original.

## Capacidades

- Generación de texto conversacional, orientada a instrucciones según el sufijo Instruct del modelo base.
- Razonamiento y respuesta multi-turno en formato chat (tag conversacional en el repo).
- Compatibilidad con endpoints declarada en los tags del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue conversacional en local con Vulkan: el modelo rinde a 17,1 tok/s de decodificación en una Radeon 8060S con Q8_0, suficiente para asistentes interactivos de un solo usuario en estaciones de trabajo con GPU integrada AMD.
- Evaluación de arquitecturas híbridas Mamba-2: útil para investigadores que quieran comparar el comportamiento de un híbrido frente a transformers puros con el mismo presupuesto de memoria, usando el fork de llama.cpp como referencia de implementación.
- Prototipado de pipelines de chat con contexto largo: la naturaleza híbrida del modelo reduce el coste de attention en secuencias largas, lo que lo hace adecuado para experimentos con documentos extensos, siempre que se valide la longitud de contexto efectiva (no declarada).
- Pruebas de integración con el motor 1bit: el repositorio sirve como caso de validación del soporte Zamba2 en el engine, útil para equipos que desplieguen ese stack y necesiten verificar el estado del backend HRX.
- Generación de texto en entornos con requisitos de licencia permisiva: al heredar Apache 2.0 del modelo base, puede integrarse en productos comerciales sin obligaciones de copyleft, sujeto a las condiciones de la licencia.
- Benchmarking de inferencia en hardware consumer: con una única cuantización Q8_0 y métricas publicadas de prefill (523 tok/s en pp256) y decode, sirve para comparar el rendimiento de kernels Mamba-2 en Vulkan frente a otras implementaciones.

## Benchmarks y rendimiento

La model card solo publica métricas de inferencia medidas con `llama-bench` sobre Vulkan (Radeon 8060S), cuantización Q8_0:

| Metrica | Valor | Configuracion |
|---|---|---|
| Prefill | 523 tok/s | pp256 |
| Decodificacion | 17,1 tok/s | tg64 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa aproximadamente 11,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead del runtime.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; la única medición publicada usa una Radeon 8060S (GPU integrada AMD con memoria unificada).
- GPU consumer: cabe en GPUs con 16 GB o más de VRAM (RTX 4080/4090, RX 7900 XTX) y en sistemas con memoria unificada amplia; en GPUs de 12 GB no cabría en Q8_0 sin offloading parcial.
- Opciones de despliegue: 1bit engine (`1bit serve -m ... --device hrx`) y la ruta GGUF de llama.cpp mediante el fork de 1bit-MONSTER. vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput: prefill de 523 tok/s y decodificación de 17,1 tok/s en Radeon 8060S con Vulkan y Q8_0.
- Advertencia de backend: en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura; todas las peticiones devuelven "Compute error" por un nodo de copia de estado no soportado (engine#3491). `llama-bench` sigue funcionando.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zamba2-7B-Instruct-GGUF (este) | 10,98 B | no disponible | Híbrida Mamba-2 + transformer | Apache 2.0 | GGUF Q8_0 en HF |
| Zyphra/Zamba2-7B-Instruct | 10,98 B | no disponible | Híbrida Mamba-2 + transformer | Apache 2.0 | Pesos originales en HF |
| Alternativas transformer de ~7-8B | no disponible | no disponible | Transformer | variable | no disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación de rendimiento con alternativas.

## Limitaciones y advertencias

- La model card documenta un fallo bloqueante en la GPU HRX con 1bit OS v2026.49-rc1: todas las peticiones devuelven "Compute error" por un nodo de copia de estado no soportado (engine#3491). El fix del mismo tipo de nodo (llama.cpp#510) está en el engine posterior a rc1, pero no se ha revalidado para Zamba2.
- Solo se distribuye la cuantización Q8_0; no hay opciones Q4, Q5 o Q6 para reducir memoria, lo que limita el despliegue en GPUs de menos de 16 GB.
- Requiere un fork específico de llama.cpp; no funciona con builds estándar de llama.cpp, Ollama o vLLM sin soporte previo de Zamba2.
- No se declaran los idiomas soportados ni la longitud de contexto, lo que impide garantizar comportamiento multilingüe o ventanas largas en producción.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos conversacionales.
- Licencia Apache 2.0 permisiva para uso comercial, heredada del modelo base; conviene conservar la atribución a Zyphra y al proyecto de conversión.
- El repositorio tiene un volumen de descargas bajo (296) y cero likes, sin señales de validación comunitaria amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Zamba2-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-7B-Instruct
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Issue del fallo en HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Pull request del fix de nodo de estado: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Referencia de soporte Zamba2 en llama.cpp: ggml-org/llama.cpp#21412
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
