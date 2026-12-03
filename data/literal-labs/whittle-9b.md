# literal-labs/whittle-9b

## Resumen

Whittle-9b es un modelo multimodal de tipo image-text-to-text desarrollado por literal-labs, derivado mediante fine-tuning del modelo base Qwen/Qwen3.5-9B. Su rasgo diferencial es que se distribuye y ejecuta con un formato de pesos propietario denominado whittlebin, basado en cuantizacion ternaria (1.58-bit), y con un motor de inferencia propio llamado whittle-engine, optimizado para Metal y Apple Silicon con el objetivo de habilitar inferencia on-device. El repositorio ocupa 5,5 GB, coherente con un modelo de aproximadamente 9.000 millones de parametros almacenado en formato ternario.

El modelo combina atencion hibrida (hybrid-attention) y prediccion multi-token (multi-token prediction), dos innovaciones arquitectonicas orientadas a reducir el coste computacional y mejorar la eficiencia de decodificacion. Incorpora tambien capacidad de vision, ya que su pipeline declarado es image-text-to-text.

Es relevante ahora porque representa una de las primeras propuestas de empaquetado ternario de un modelo de 9B con motor de inferencia dedicado para hardware de consumo Apple, un espacio donde la reduccion de huella de memoria y el ancho de banda son criticos. La licencia es restrictiva (literal-labs-non-production-1.0) y el acceso esta restringido mediante gating en Hugging Face, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (hybrid-attention) y prediccion multi-token; derivado de Qwen/Qwen3.5-9B |
| Parametros totales | aproximadamente 9.000 millones (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternaria (1.58-bit) en formato whittlebin; otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | literal-labs-non-production-1.0 (uso no productivo; acceso restringido con gating) |
| Formato de pesos | whittlebin (motor propietario whittle-engine); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Whittle-9b se construye sobre Qwen/Qwen3.5-9B mediante fine-tuning. La arquitectura declarada en las etiquetas incluye atencion hibrida, lo que implica una combinacion de mecanismos de atencion (probablemente atencion completa y algun esquema lineal o de ventana deslizante, aunque la distribucion exacta no esta documentada en la informacion disponible), y prediccion multi-token, una tecnica que permite al modelo predecir varios tokens por paso para acelerar la decodificacion.

El aspecto mas distintivo es la representacion de pesos en ternario (1.58-bit) empaquetada en el formato whittlebin, ejecutable unicamente con whittle-engine sobre Metal en Apple Silicon. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el proceso de cuantizacion ternaria ni las tecnicas de calibracion empleadas.

## Capacidades

- Generacion de texto en ingles con razonamiento y conocimiento general heredado del modelo base Qwen3.5-9B.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), lo que permite describir imagenes, responder preguntas sobre ellas y tareas de vision-lenguaje.
- Prediccion multi-token, que puede reducir la latencia de generacion al producir varios tokens por paso de decodificacion.
- Inferencia on-device en Apple Silicon mediante whittle-engine y Metal, sin necesidad de GPU dedicada de centro de datos.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque plausibles por herencia del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- Modo thinking explicito, audio u otras modalidades: no disponible.

## Casos de uso

- Asistentes locales en macOS: el modelo puede ejecutarse integramente en un Mac con Apple Silicon gracias al motor whittle-engine sobre Metal, lo que permite asistentes de texto y vision sin conexion a servicios en la nube y sin enviar datos a terceros.
- Descripcion y analisis de imagenes en el dispositivo: al ser image-text-to-text, puede procesar capturas de pantalla, fotos o documentos escaneados localmente, util para herramientas de accesibilidad o catalogacion de imagenes en aplicaciones de escritorio.
- Prototipado de aplicaciones de vision-lenguaje: investigadores pueden validar pipelines multimodales en hardware de consumo antes de escalar a modelos mayores en servidor, aprovechando el formato ternario para reducir requisitos de memoria.
- Investigacion sobre cuantizacion ternaria: el modelo sirve como caso de estudio para medir la perdida de calidad de un modelo de 9B al pasar a 1.58-bit, comparando contra el Qwen3.5-9B original en tareas de texto y vision.
- Evaluacion de decodificacion multi-token: util para experimentar con tecnicas de prediccion multi-token y medir su impacto en throughput y latencia real sobre Metal.
- Demostraciones y entornos educativos: al caber en un equipo de consumo, permite mostrar inferencia multimodal de un modelo de 9B en talleres, aulas o portatiles sin infraestructura de GPU.
- Procesamiento por lotes de documentos con imagenes en local: extraccion de informacion de facturas, formularios o capturas en flujos de trabajo de escritorio donde la privacidad es requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,5 GB en formato ternario (whittlebin), por lo que la huella de pesos en memoria es de aproximadamente esa cifra; el pico de memoria durante inferencia (KV cache, activaciones) no esta documentado.
- GPU recomendadas: el motor esta orientado a Metal y Apple Silicon, por lo que el hardware objetivo son chips Apple de la familia M (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No se indica soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (el tamano del repo, 5,5 GB, sugiere que 8 GB de memoria unificada podrian ser el minimo practico, aunque no esta confirmado).
- Opciones de despliegue: exclusivamente whittle-engine (libreria declarada en Hugging Face); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| literal-labs/whittle-9b | aproximadamente 9B | no disponible | whittlebin ternario (1.58-bit) | literal-labs-non-production-1.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | aproximadamente 9B | no disponible | safetensors (presumiblemente) | no disponible en esta ficha | Publico (presumiblemente) |
| Alternativas on-device de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con el modelo base en benchmarks no puede realizarse porque no se han publicado resultados en la informacion disponible.

## Limitaciones y advertencias

- Licencia literal-labs-non-production-1.0: restringe explicitamente el uso en produccion; cualquier despliegue comercial requiere revisar los terminos completos y posiblemente negociar una licencia aparte.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Solo ingles: la metadata declara unicamente el idioma ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Dependencia de un motor propietario: la inferencia requiere whittle-engine, lo que limita la portabilidad y la integracion con ecosistemas estandar como vLLM, llama.cpp u Ollama.
- Dependencia de hardware Apple: el soporte declarado es Metal y Apple Silicon; no hay evidencia de soporte para GPUs NVIDIA o AMD.
- Cuantizacion ternaria: la representacion a 1.58-bit puede degradar la precision en tareas sensibles (matematicas, codigo, vision detallada) respecto al modelo base, y no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al derivar de Qwen3.5-9B, hereda los sesgos de sus datos de entrenamiento, que no se detallan.
- Contexto maximo desconocido: no se especifica la longitud de contexto soportada, lo que impide planificar cargas con documentos largos.
- Madurez: el modelo se creo el 30 de noviembre de 2026 y se actualizo el 3 de diciembre de 2026, con 0 descargas y 8 likes, lo que indica una adopcion muy temprana y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/literal-labs/whittle-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog, repositorio de whittle-engine o demos: no disponibles en la informacion proporcionada.
