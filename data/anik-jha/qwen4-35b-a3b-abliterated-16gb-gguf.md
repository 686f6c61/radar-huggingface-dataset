# anik-jha/Qwen4-35B-A3B-Abliterated-16GB-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-16GB-GGUF es una versión modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario anik-jha en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) al que se le ha aplicado una poda de expertos (REAP) para reducir su huella de memoria, y posteriormente una técnica de "abliteration" para eliminar los mecanismos de rechazo de peticiones dañinas. El resultado es un modelo de 18.900 millones de parámetros totales que cabe en una GPU de 16 GB con cuantización Q4_K_XL.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos por capa, de los cuales activa 8 por token. La versión aquí descrita conserva únicamente 128 expertos por capa (el 50%, de ahí el sufijo REAP50), lo que reduce el tamaño del archivo a 12,5 GB. Además, incorpora una tabla de n-gramas externa de 10,7 GB que permanece en disco y se lee mediante mmap, sin consumir VRAM.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión agresiva de modelos MoE para hardware de consumo; por otro, advierte de que el modelo ha sido deliberadamente descensurado, eliminando sus rechazos ante peticiones dañinas, lo que plantea riesgos significativos para uso en producción sin supervisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con poda de expertos REAP |
| Parámetros totales | 18.920.993.920 (según safetensors del modelo base; el GGUF podado conserva 128 de 256 expertos por capa) |
| Parámetros activos | 8 expertos por token de los 128 conservados (no disponible el número exacto de parámetros activos tras la poda) |
| Longitud de contexto | 32.768 tokens (hasta 128.000 según la model card) |
| Tipos de cuantización | Q4_K_XL para el modelo; IQ4_NL para la tabla de n-gramas; caché de contexto en q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 subredes (expertos) por capa, de las cuales se activan 8 por token. Esta versión aplica una poda REAP (expert pruning) que conserva 128 expertos por capa, seleccionados por su puntuación REAP, eliminando el resto. Adicionalmente, el modelo incorpora una tabla de n-gramas externa que actúa como mecanismo de consulta (lookup table) y que debe cargarse por separado mediante el flag `--ple` en llama.cpp.

Sobre el modelo podado se aplicó un proceso de abliteration: se midió la dirección interna que separa peticiones dañinas de peticiones inocuas (usando 256 peticiones dañinas y 101 inocuas, sobre las primeras 64 palabras del razonamiento), y se eliminó esa dirección de las matrices de pesos que escriben en ella, en las capas 6 a 29. Solo se recuantizaron las 72 matrices editadas; el resto de pesos son copia byte a byte del build de 16 GB sin descensurar. Se probaron 40 configuraciones de edición sobre 64 peticiones dañinas, seleccionando las 3 mejores y validando la ganadora sobre 200 peticiones de test independientes. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO en su desarrollo original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32K tokens (128K según la model card).
- Razonamiento en modo thinking: el modelo razona antes de responder por defecto, con etiquetas think.
- Generación de código: la model card indica que responde correctamente a un prompt de programación con una función Python tras razonar.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidad de operar sin rechazos ante peticiones dañinas (abliterated): el modelo no declina peticiones dañinas, según la model card.
- Integración con llama.cpp mediante tabla de n-gramas externa cargada con `--ple`.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, comparando sus respuestas con las del modelo base alineado para analizar qué direcciones internas codifican el rechazo. Es adecuado porque la model card documenta el proceso de abliteration y proporciona métricas de divergencia KL.
- Despliegue en hardware de consumo: al ocupar 13,1 GB de VRAM con contexto de 32K, puede ejecutarse en GPUs de 16 GB como la RTX 4080 o RTX 4060 Ti de 16 GB, permitiendo experimentar con un MoE de 18.900 millones de parámetros en equipos no profesionales.
- Generación de código en local: el modelo responde a prompts de programación con funciones Python correctas tras razonar, y puede integrarse en flujos de trabajo locales con llama.cpp para autocompletar o generar código sin depender de APIs externas.
- Análisis de robustez de filtros de seguridad: investigadores pueden usar el modelo para generar respuestas a peticiones dañinas y evaluar si sus propios clasificadores de contenido las detectan, ya que el modelo produce contenido que otros modelos rechazarían.
- Experimentación con poda de expertos: el repositorio incluye la carpeta `selections/` con los expertos conservados por capa, lo que permite reproducir y comparar estrategias de poda REAP sobre modelos MoE.
- Evaluación de latencia y throughput en llama.cpp: la model card documenta el uso de memoria (0,8 GB de RAM para el proceso servidor, tabla de n-gramas en disco mediante mmap) y permite medir el rendimiento de un MoE podado con caché de contexto en 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las puntuaciones de código "se están midiendo" y que se añadirán al repositorio. Se proporcionan métricas de divergencia KL: en 102 conversaciones de chat ordinarias, las predicciones del siguiente token de este build difieren de las del build de 16 GB sin descensurar en un 20% de lo que la poda misma cambió el modelo original (KL media de 0,041 frente a 0,202). También se documenta que 2 de 64 respuestas largas se rompieron en caracteres ilegibles, y 4 de 200 en el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,1 GB con contexto de 32K; 14,7 GB con contexto de 128K (según la model card, con la configuración de comandos indicada).
- GPU recomendadas: RTX 4080 (16 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB).
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más, usando cuantización Q4_K_XL y caché de contexto en q8_0.
- Opciones de despliegue: llama.cpp (versión con soporte Qwen4, PR #33626, commit `a274a3948`); se requiere el flag `--ple` para cargar la tabla de n-gramas y `-lm mmap -lzm on` para mantenerla en disco.
- Memoria RAM del proceso servidor: 0,8 GB, más la caché de archivos del sistema operativo para las filas de la tabla de n-gramas leídas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-16GB-GGUF (este) | 18.900 M totales, 128 expertos/capa | 32K (hasta 128K) | Apache 2.0 | GGUF en HF | Sin rechazos; poda REAP50; tabla n-gramas externa |
| Qwen4-35B-A3B-16GB-GGUF (anik-jha) | 18.900 M totales, 128 expertos/capa | 32K (hasta 128K) | Apache 2.0 | GGUF en HF | Mismo build sin abliteration; rechaza 62 de 64 peticiones dañinas |
| Qwen4-35B-A3B-Uncensored-16GB-GGUF (anik-jha) | 18.900 M totales, 128 expertos/capa | 32K (hasta 128K) | Apache 2.0 | GGUF en HF | Misma poda, descensurado por OpenUncensored en lugar de por edición propia |
| Qwen4-35B-A3B (base, Alibaba Qwen) | 35.000 M totales (aproximado por el nombre), 256 expertos/capa | No disponible | Apache 2.0 | Pesos originales en HF | Modelo sin podar; requiere más VRAM |

## Limitaciones y advertencias

- El modelo no rechaza peticiones dañinas: según la model card, produce contenido que puede causar daño real. El usuario es responsable del uso que haga del modelo.
- Riesgo elevado de alucinación y de respuestas incorrectas: la model card indica que una de las respuestas a una petición de bomba contestó con una manualidad de globos, lo que muestra que un modelo sin rechazos no siempre responde a lo solicitado.
- Degradación por la poda: la poda REAP50 elimina el 50% de los expertos por capa, lo que introduce una divergencia respecto al modelo original (KL media de 0,202 por la poda, y 0,041 adicional por la abliteration).
- Respuestas largas defectuosas: 2 de 64 respuestas largas se rompieron en caracteres ilegibles, y 4 de 200 en el conjunto de test.
- Dependencia de una tabla de n-gramas externa: sin el archivo `--ple` el modelo no arranca; la tabla ocupa 10,7 GB en disco y debe estar disponible para el servidor.
- Limitaciones de contexto: el contexto máximo práctico documentado es de 32K con 13,1 GB de VRAM; 128K requiere 14,7 GB y no se detalla el rendimiento a esa longitud.
- Idiomas soportados no disponibles: no se puede confirmar el soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede infringir normativas locales; se recomienda revisión legal antes de desplegar en producción.
- El método de detección de rechazos se basa en coincidencia de frases en los primeros 300 caracteres, lo que puede infrarreportar rechazos educados que no usen las frases listadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- [Hugging Face: anik-jha/Qwen4-35B-A3B-Abliterated-16GB-GGUF](https://huggingface.co/anik-jha/Qwen4-35B-A3B-Abliterated-16GB-GGUF)
- [Build de 16 GB sin descensurar: anik-jha/Qwen4-35B-A3B-16GB-GGUF](https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF)
- [Build descensurado por OpenUncensored: anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF](https://huggingface.co/anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [llama.cpp PR #33626 (soporte Qwen4)](https://github.com/ggml-org/llama.cpp/pull/33626)
