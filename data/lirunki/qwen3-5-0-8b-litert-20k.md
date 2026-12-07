# lirunki/Qwen3.5-0.8B-LiteRT-20K

## Resumen

Qwen3.5-0.8B-LiteRT-20K es una conversión del modelo base Qwen/Qwen3.5-0.8B al formato LiteRT-LM, orientada a inferencia en dispositivo (on-device). La publica el usuario lirunki en Hugging Face bajo licencia Apache 2.0 y no introduce ningún ajuste fino propio: se trata de un artefacto de conversión y cuantización del checkpoint original de Qwen, no de un modelo entrenado desde cero.

El interés de esta ficha está en el formato y en la configuración de caché, no en el modelo subyacente. El fichero incluido, `Qwen3.5-0.8B_int8_ekv20480.litertlm`, pesa 790.626.304 bytes (unos 0,79 GB) y fija una caché KV de 20.480 tokens, lo que permite mantener conversaciones o contextos largos en un runtime pensado para CPU y dispositivos móviles. La receta de cuantización es `dynamic_wi8_afp32` (pesos en int8 dinámico, activaciones en fp32).

Es relevante ahora porque LiteRT-LM es la vía de Google para ejecutar modelos generativos en Android y entornos embebidos, y este artefacto ofrece un decodificador de texto de 0,8B parámetros con contexto fijo de 20K en un único fichero listo para cargar con LiteRT-LM 0.20.1 o superior. Conviene subrayar que el autor solo verifica la aceptación del runtime con un prompt de 6.008 tokens; no aporta benchmarks de calidad, pruebas en móvil, mediciones de memoria ni de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); formato LiteRT-LM |
| Parametros totales | 0,8B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información aportada) |
| Longitud de contexto | 20.480 tokens (caché KV fija; override de metadatos 20.480) |
| Tipos de cuantizacion | int8 dinámico en pesos, fp32 en activaciones (`dynamic_wi8_afp32`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero `Qwen3.5-0.8B_int8_ekv20480.litertlm` |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`), un transformer decoder-only de aproximadamente 0,8B parámetros. Esta publicación no entrena ni ajusta el modelo: aplica una conversión a LiteRT-LM con cuantización dinámica de pesos a int8 y activaciones en fp32, y compila una caché KV de longitud fija de 20.480 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La única verificación declarada por el autor es una prueba de humo en CPU con LiteRT-LM usando un prompt de 6.008 tokens, que fue aceptado y devolvió la respuesta "READY". El propio autor aclara que se trata de una comprobación de aceptación del runtime, no de una evaluación de calidad en contexto largo, ni una prueba en teléfono, GPU, memoria o velocidad. El modelo es exclusivamente de texto: la conversión no habilita entrada de imagen.

## Capacidades

- Generación de texto autoregresiva en un runtime LiteRT-LM, pensada para ejecución local en CPU y dispositivos.
- Contexto de hasta 20.480 tokens gracias a la caché KV fija compilada en el artefacto.
- Hereda las capacidades del modelo base Qwen3.5-0.8B, aunque no se detallan en la información disponible.
- Tool calling / function calling: no disponible en la información aportada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información aportada.
- Capacidades multilingües: no disponible en la información aportada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la entrada de imagen está explícitamente descartada.
- Ajuste de instrucciones (chat template): no disponible en la información aportada.

## Casos de uso

- Asistentes de texto en dispositivo: el fichero `.litertlm` se carga con LiteRT-LM 0.20.1 o superior en entornos Android o embebidos, permitiendo generar texto sin conexión a un servidor y con una ventana de 20K tokens para conversaciones largas.
- Procesamiento de documentos medianos en local: con 20.480 tokens de caché se pueden resumir o extraer información de contratos, correos o artículos sin fragmentarlos agresivamente, manteniendo el contexto completo en memoria.
- Prototipado de aplicaciones móviles con IA: útil para validar flujos de generación de texto en un teléfono o placa antes de invertir en modelos mayores o en infraestructura cloud.
- Transcripción y reescritura de notas de voz o dictado: al ser un modelo pequeño y de texto, encaja en pipelines ligeros donde se convierte audio a texto con otro componente y se usa este modelo para limpiar, resumir o reformatear.
- Clasificación y etiquetado de texto en el borde: tareas de categorización de mensajes, moderación básica o extracción de entidades que requieren baja latencia y no pueden enviar datos a la nube.
- Educación y demostraciones de LiteRT-LM: sirve como ejemplo reproducible de conversión con caché KV fija y cuantización int8 dinámica para quienes estudian el despliegue de LLM en dispositivos.
- Generación de texto con privacidad estricta: al ejecutarse localmente, los datos no salen del dispositivo, lo que encaja en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta una prueba de humo en CPU de LiteRT-LM con un prompt de 6.008 tokens que fue aceptado y devolvió "READY", sin métricas de calidad, latencia, throughput ni consumo de memoria.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa unos 0,79 GB; a ello hay que sumar la caché KV de 20.480 tokens y el overhead del runtime, por lo que el consumo real de memoria será superior y depende del dispositivo (no cuantificado por el autor).
- GPU recomendadas: no disponible; la conversión está orientada a CPU y ejecución on-device, no se documenta soporte GPU.
- ¿Cabe en GPU de consumo? No hay datos. Por tamaño del fichero cabría en cualquier GPU con más de 1-2 GB de memoria, pero el formato LiteRT-LM no está pensado para ese escenario.
- Despliegue: exclusivamente mediante LiteRT-LM 0.20.1 o superior. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte que el rendimiento y la memoria variarán según el dispositivo y la caché de 20K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-LiteRT-20K (este) | 0,8B | 20.480 tokens (KV fija) | `.litertlm` (int8/fp32) | Apache 2.0 | Conversión on-device para LiteRT-LM; sin benchmarks publicados |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | safetensors (previsiblemente) | Apache 2.0 (según este derivado) | Checkpoint original; requiere runtime estándar de transformers |
| Otros modelos de ~1B en LiteRT-LM | no disponible | no disponible | `.litertlm` | variable | No se dispone de datos comparables en la información aportada |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de conversión, no un modelo entrenado: la calidad depende enteramente de Qwen/Qwen3.5-0.8B; no hay ajuste fino ni evaluación propia.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni de calidad en contexto largo; la única verificación es una prueba de humo del runtime.
- Contexto fijo: la caché KV está compilada a 20.480 tokens, por lo que no es adaptable ni ampliable sin reconvertir el modelo.
- Solo texto: la conversión no habilita entrada de imagen; no debe tratarse como multimodal.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir un rendimiento multilingüe sin verificación.
- Riesgo de alucinación: inherente a un modelo de 0,8B; no hay evaluación que lo acote.
- Sesgos: no documentados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia y las condiciones del modelo base Qwen/Qwen3.5-0.8B, de la que este derivado depende.
- Dependencia de runtime: requiere LiteRT-LM 0.20.1 o superior; no se garantiza compatibilidad con otras herramientas de inferencia.
- Rendimiento y memoria variables según dispositivo; el autor no aporta mediciones en teléfono, GPU ni consumo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lirunki/Qwen3.5-0.8B-LiteRT-20K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- LiteRT-LM (runtime de Google): no disponible en la información proporcionada
