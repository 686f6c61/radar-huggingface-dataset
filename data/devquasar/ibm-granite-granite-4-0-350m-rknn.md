# DevQuasar/ibm-granite.granite-4.0-350m-RKNN

## Resumen

`DevQuasar/ibm-granite.granite-4.0-350m-RKNN` es una conversión del modelo `ibm-granite/granite-4.0-350m` de IBM al formato RKNN3, realizada por DevQuasar, para ejecutarse sobre coprocesadores NPU de Rockchip de la familia RK182x (probado en el módulo RK1828, de 5 GB y 8 núcleos). No es un checkpoint genérico en GGUF ni en safetensors: solo funciona con el runtime RKNN3 de Rockchip (`rkllm3-server` o `rknn3_llm_cli`).

El modelo base es un GraniteMoeHybrid de 350 millones de parámetros con 28 capas de atención, orientado a generación de texto conversacional. La conversión aplica cuantización W4A16 (normal, group32) con caché KV en FP16 y una longitud de contexto de 4096 tokens, lo que reduce la huella de memoria para encajar en hardware embebido con NPU.

Su relevancia radica en que permite desplegar un LLM conversacional en dispositivos de borde basados en Rockchip con aceleración NPU, con un rendimiento medido de aproximadamente 170 tokens/s en generación y 1000 tokens/s en prefill sobre un RK1828. El repositorio ocupa 0,5 GB e incluye el modelo compilado, los pesos cuantizados, la tabla de embeddings, el tokenizador y los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybrid (28 capas de atención) |
| Parametros totales | 350 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | W4A16 (normal, group32); embeddings en FP16; KV cache en FP16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | RKNN3 (`.rknn`, `.weight`, `.embed.bin`, tokenizador `.gguf`) |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 (RK182x), 8 nucleos NPU |
| Runtime probado | RKNN3 runtime 1.2.0 |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-4.0-350m` emplea la arquitectura GraniteMoeHybrid, con 28 capas de atención y 350 millones de parámetros totales. La información disponible no detalla el número de parámetros activos ni la composición del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica el número de tokens de entrenamiento.

La conversión a RKNN3 no modifica la arquitectura, pero sí introduce cuantización W4A16 con agrupación group32, que comprime los pesos a 4 bits con escalas de 16 bits por grupo. Los embeddings se mantienen en FP16 y la caché KV también en FP16 con disposición contigua. La model card advierte explícitamente de que la cuantización W4A16 es con pérdida, por lo que las salidas pueden diferir ligeramente del modelo original. El tokenizador utiliza la plantilla de chat de Granite con los tokens especiales `start_of_role`, `end_of_role` y `end_of_text`.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de roles de Granite.
- Razonamiento y respuesta a preguntas generales dentro de la ventana de 4096 tokens.
- Ejecución sobre NPU de Rockchip RK182x con 8 núcleos, mediante el runtime RKNN3.
- Servidor compatible con la API de OpenAI a través de `rkllm3-server` (endpoint `/v1/chat/completions`).
- Interfaz de línea de comandos mediante `rknn3_llm_cli` para inferencia puntual.
- Soporte de decodificación greedy y control de temperatura y `max_tokens` en las peticiones.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivos de borde: el modelo puede gestionar diálogos multi-turno con hasta 4096 tokens de contexto sobre un módulo RK1828, lo que permite integrar un chatbot local en equipos industriales o domóticos sin depender de la nube.
- Preguntas y respuestas sobre documentación local: con 4096 tokens de contexto se pueden inyectar fragmentos de manuales o políticas internas y obtener respuestas en el propio dispositivo, útil en entornos con requisitos de privacidad.
- Automatización de atención al cliente en kioscos o terminales: el servidor `rkllm3-server` expone una API compatible con OpenAI, de modo que aplicaciones existentes pueden apuntar al endpoint local sin cambios mayores en el código cliente.
- Clasificación y extracción de información en pipelines embebidos: el modelo puede generar respuestas cortas y estructuradas (por ejemplo, extraer campos de un texto) con baja latencia gracias a los aproximadamente 170 tokens/s de generación medidos.
- Prototipado de aplicaciones de IA en hardware Rockchip: los desarrolladores pueden validar flujos conversacionales completos usando `rknn3_llm_cli` antes de portar la lógica a producción.
- Generación de texto en entornos sin conectividad: al ejecutarse íntegramente en la NPU local, el modelo es adecuado para escenarios offline como vehículos, equipos médicos o instalaciones remotas.
- Evaluación de cuantización W4A16: el repositorio sirve como referencia para medir la degradación de calidad frente al modelo base de IBM en tareas conversacionales concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento proporcionados son de velocidad de inferencia sobre un RK1828 con `rkllm3-server` y decodificación greedy:

| Metrica | Valor |
|---|---|
| Velocidad de generacion | ~170 tokens/s |
| Velocidad de prefill | ~1000 tokens/s |
| Plataforma medida | RK1828 (8 nucleos NPU) |
| Runtime | RKNN3 1.2.0 |

## Requisitos de hardware

- NPU Rockchip RK182x obligatoria; probado en el módulo RK1828 de 5 GB y 8 núcleos. No funciona en GPU convencional ni en CPU con los runtimes estándar.
- Runtime RKNN3 1.2.0 con el paquete `rknn3-rk182x-m2` (`librknn3_api`, `rkllm3-server`, `rknn3_llm_cli`).
- El modelo se compiló con el toolkit 1.1.0, combinación verificada contra el runtime 1.2.0 del dispositivo.
- Tamaño del repositorio: 0,5 GB, que incluye modelo compilado, pesos cuantizados, embeddings FP16 y tokenizador.
- No cabe en GPU de consumo (RTX 4090, etc.) porque el formato RKNN3 es específico de la NPU de Rockchip; no es un checkpoint GGUF ni safetensors ejecutable con llama.cpp, Ollama, vLLM o TGI.
- Opciones de despliegue: `rkllm3-server` (API compatible con OpenAI en el puerto configurado, por ejemplo 8100) o `rknn3_llm_cli` para inferencia por línea de comandos.
- Latencia y throughput medidos: ~170 tokens/s en generación y ~1000 tokens/s en prefill sobre RK1828.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/ibm-granite.granite-4.0-350m-RKNN | 350 M | 4096 | RKNN3 / NPU Rockchip RK182x | no disponible | Hugging Face (DevQuasar) |
| ibm-granite/granite-4.0-350m | 350 M | no disponible en esta ficha | safetensors (modelo base) | no disponible | Hugging Face (IBM) |
| Modelos GGUF de 350 M para llama.cpp | ~350 M | variable | GGUF / CPU y GPU | variable | Hugging Face |

La comparación directa con alternativas de la misma categoría (LLM de ~350 M para borde) no está disponible con datos de rendimiento en la información proporcionada. La diferencia clave frente al modelo base de IBM es el formato: el RKNN solo se ejecuta en NPU Rockchip, mientras que el original se distribuye en safetensors para frameworks estándar.

## Limitaciones y advertencias

- La cuantización W4A16 es con pérdida; la model card advierte de que las salidas pueden diferir ligeramente del modelo original de IBM.
- El modelo solo funciona con el runtime RKNN3 de Rockchip sobre NPU RK182x; no es portable a GPU, CPU ni a otros formatos sin reconversión.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial sin consultar el modelo base de IBM.
- Los idiomas soportados no están documentados; no se puede asumir multilingüismo.
- Ventana de contexto limitada a 4096 tokens, insuficiente para documentos largos o conversaciones extensas sin resumen previo.
- Con 350 millones de parámetros, es esperable una tasa de alucinación mayor que en modelos de mayor tamaño; no hay benchmarks de calidad publicados para cuantificarla.
- Los archivos deben mantenerse en el mismo directorio, ya que las herramientas derivan los nombres de los ficheros auxiliares a partir del nombre base `.rknn`.
- Requiere hardware específico (módulo RK1828) y el paquete `rknn3-rk182x-m2`; el soporte y la documentación del runtime dependen de Rockchip.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en flujos complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevQuasar/ibm-granite.granite-4.0-350m-RKNN
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-350m
- Sitio del autor: https://devquasar.com
- Repositorio del autor en GitHub: https://github.com/csabakecskemeti/devquasar
